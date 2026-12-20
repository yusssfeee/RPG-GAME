# Patch 73 - Smelter: filling progress bar, sequential batches, stacking speed-up, quantity button
# Run from the repository root:   python patch73.py
# Then:  python tools/sync_src.py "Project X.html"   and   python tools/sync_src.py "Project X.html" --check
import os, sys, shutil

P = 'Project X.html'
ANCHOR = "say('Smelted '+done+' '+nm(r[0])+'. Next bar in '+craftSec(r[2])+'s.')}save();render()});"
MARK = 'patch 73: smelter progress'

NEW = r'''
/* ---------- patch 73: smelter progress bar, sequential batches, stacking speed-up ---------- */
(()=>{
const QS=[5,10,50,100,'max'],STK=.005,STKMAX=.35;
S.cq=S.cq||{};
const cqi=()=>QS[S.cq.smith]!=null?S.cq.smith:0;
const rec=id=>RB.find(x=>x[0]===id);
const spdMul=()=>{let m=1;try{m=1-.03*(nl('smeltspeed')||0)}catch(_){}return Math.max(.4,m)};
const pieceSec=(r,k)=>Math.max(1,craftSec(r[2])*spdMul()*(1-Math.min(STKMAX,STK*k)));
const canMake=r=>L('smith')>=r[2]&&S.coins>=r[3]&&r[4].every(x=>inv(x[0])>=x[1]);
const maxN=r=>{if(L('smith')<r[2])return 0;let n=1e9;r[4].forEach(x=>{n=Math.min(n,Math.floor(inv(x[0])/x[1]))});if(r[3]>0)n=Math.min(n,Math.floor(S.coins/r[3]));return n>=1e9?0:Math.max(0,n)};
const fmtT=s=>{s=Math.ceil(Math.max(0,s));return Math.floor(s/60)+':'+String(s%60).padStart(2,'0')};
const leftSec=j=>Math.max(0,(j.t0+j.dur*1000-Date.now())/1000);
const lbl=j=>fmtT(leftSec(j))+(j.left>1?' · '+j.left+' left':'');
const css=document.createElement('style');css.id='p73css';
css.textContent='.smelt-row{position:relative}.smelt-row .rec{position:relative;overflow:hidden}'
+'.smelt-row.act .rec{background-image:linear-gradient(90deg,rgba(72,214,140,.5) var(--p),rgba(72,214,140,.12) var(--p))!important;border-color:#48d68c!important}'
+'.smelt-row .smt{position:absolute;right:12px;top:50%;transform:translateY(-50%);font-weight:800;font-size:13px;color:#ffe9a8;white-space:nowrap;text-shadow:0 1px 2px #000}'
+'.smelt-row .cyc{min-width:0;padding-left:9px;padding-right:9px}';
document.head.appendChild(css);
const stepJob=()=>{let ch=0,g=0;
 while(S.smJob&&g++<500){const j=S.smJob,r=rec(j.id);
  if(!r){S.smJob=null;ch=1;break}
  if(!j.on){
   if(!canMake(r)){const d=j.done;S.smJob=null;ch=1;say((d?'Smelted '+d+' '+nm(r[0])+'. ':'')+'Stopped: '+missMsg('Smithing','smith',r[2],r[4],r[3]));try{SFX.err()}catch(_){}break}
   r[4].forEach(x=>S.inv[x[0]]-=x[1]);S.coins-=r[3];j.dur=pieceSec(r,j.k);j.on=1;ch=1}
  if(Date.now()<j.t0+j.dur*1000)break;
  S.inv[r[0]]=inv(r[0])+1;addXp('smith',4+r[2]*2);j.done++;j.left--;j.k++;j.t0+=j.dur*1000;j.on=0;ch=1;try{SFX.forge()}catch(_){}
  if(j.left<=0){S.smJob=null;say('Smelted '+j.done+' '+nm(r[0])+'.');break}
 }
 if(ch){save();if(S.tab==='smith')render()}};
const updRow=()=>{const j=S.smJob;if(!j||!j.on)return;
 const row=document.querySelector('.smelt-row[data-sr="'+j.id+'"]');if(!row)return;
 row.style.setProperty('--p',Math.min(100,100*(1-leftSec(j)/j.dur))+'%');
 const t=row.querySelector('.smt');if(t)t.textContent=lbl(j)};
setInterval(()=>{if(!S.smJob)return;stepJob();updRow()},100);
const cancelJob=()=>{const j=S.smJob;if(!j)return;const r=rec(j.id);
 if(j.on&&r){r[4].forEach(x=>S.inv[x[0]]=inv(x[0])+x[1]);S.coins+=r[3]}
 const d=j.done;S.smJob=null;say(d?'Stopped. Smelted '+d+' '+nm(r[0])+'.':'Smelting cancelled. Materials returned.');save();render()};
const smV2=()=>{const j=S.smJob,q=QS[cqi()];
 return skillBar('smith')+'<div class="btns">'+[['bar','Smelter'],['w','Weapons'],['a','Armor'],['p','Tools']].map(c=>'<button class="btn '+(c[0]===forgeCat?'':'alt')+'" data-a="cat" data-i="'+c[0]+'">'+c[1]+'</button>').join('')+'</div><p class="h">Smelt ore into bars using coal from the Mine. All weapons, armor and tools are forged from bars (1 bar = 2 ore).</p><div class="col">'
 +RB.map(r=>{const act=!!(j&&j.id===r[0]),p=act&&j.on?Math.min(100,100*(1-leftSec(j)/j.dur)):0;
  return '<div class="smelt-row'+(act?' act':'')+'" data-sr="'+r[0]+'" style="--p:'+p+'%"><button class="rec'+(L('smith')>=r[2]?'':' dim')+'" data-x="sx" data-i="'+r[0]+'" data-n="1">'+gIcon(r[0])+'<div><b>'+nm(r[0])+' ×'+inv(r[0])+'</b><small>Smithing '+r[2]+': '+reqText(r[4])+', '+coinText(r[3])+'</small></div><span class="smt">'+(act&&j.on?lbl(j):'')+'</span></button>'
  +(act?'<button class="btn alt" data-x="sx" data-i="'+r[0]+'" data-stop="1">Stop</button>':'<button class="btn alt" data-x="sx" data-i="'+r[0]+'" data-n="q" title="Can make now: '+maxN(r)+'">'+(q==='max'?'×max':'×'+q)+'</button>')
  +'<button class="btn alt cyc" data-x="sq" title="Change batch size (5 / 10 / 50 / 100 / max)">⇄</button></div>'}).join('')+'</div>'};
const _sm3=VIEWS.smith;VIEWS.smith=()=>forgeCat==='bar'?smV2():_sm3();
$('pane').addEventListener('click',e=>{
 if(e.target.closest('[data-x="sq"]')){S.cq.smith=(cqi()+1)%QS.length;save();render();return}
 const b=e.target.closest('[data-x="sx"]');if(!b)return;
 if(b.dataset.stop){cancelJob();return}
 const r=rec(b.dataset.i);if(!r)return;
 if(S.smJob){say('The forge is busy. Press Stop on the running batch first.');try{SFX.err()}catch(_){}return}
 if(!canMake(r)){say(missMsg('Smithing','smith',r[2],r[4],r[3]));try{SFX.err()}catch(_){}return}
 let n=b.dataset.n==='q'?QS[cqi()]:+b.dataset.n;if(n==='max')n=maxN(r);n=Math.max(1,Math.min(n,maxN(r)));
 S.smJob={id:r[0],left:n,done:0,k:0,t0:Date.now(),dur:0,on:0};
 try{SFX.forge()}catch(_){}
 stepJob();render()});
})();
'''

def main():
    if not os.path.exists(P):
        print('ABORT: run this from the repository root (Project X.html not found).'); sys.exit(1)
    with open(P, 'r', encoding='utf-8', newline='') as f:
        s = f.read()
    if MARK in s:
        print('ABORT: patch 73 is already applied.'); sys.exit(1)
    c = s.count(ANCHOR)
    if c != 1:
        print('ABORT: anchor found %d times (expected 1). Nothing was changed.' % c); sys.exit(1)
    nl = '\r\n' if '\r\n' in s else '\n'
    bak = os.path.join('..', 'Project-X-before-patch73.html')
    shutil.copyfile(P, bak)
    s = s.replace(ANCHOR, ANCHOR + nl + NEW.strip('\n').replace('\n', nl))
    with open(P, 'w', encoding='utf-8', newline='') as f:
        f.write(s)
    print('OK: patch 73 applied. Backup saved at', os.path.abspath(bak))
    print('Next: python tools/sync_src.py "Project X.html"  then  --check  then  node tests/run.js (inside tests)')

main()
