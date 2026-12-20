# Patch 78 - Smelter quantity redesign (apply on top of patch 77)
#  - the big recipe row is the ONLY craft button; it crafts the selected quantity
#  - the right-hand button only shows/cycles the quantity mode: x1, x5, x10, x50, x100, Max (never crafts)
#  - resource chips always show what the selected quantity needs (no hover needed)
#  - an always-visible "Custom amount" box lets you type any quantity (overrides the mode button until cleared)
#  - Stop stays a separate button on the active row
# Run from the repository root:  python tools\patches\patch78.py
import os, sys, shutil

P = 'Project X.html'
MARK = '/* p78 */'

OLD_QS = "const QS=[5,10,50,100,'max'],STK=.005,STKMAX=.35;"
NEW_QS = "const QS=[1,5,10,50,100,'max'],STK=.005,STKMAX=.35;"

CHIPS = r'''const eq=r=>{const c=S.cq.smithC|0;if(c>0)return c;const q=QS[cqi()];return q==='max'?Math.max(1,avail(r)):q};
const rr=()=>{const a=document.activeElement,keep=!!(a&&a.id==='p78qty'),v=keep?a.value:'',ss=keep?a.selectionStart:0;render();if(keep){const i=document.getElementById('p78qty');if(i){i.value=v;i.focus();try{i.setSelectionRange(ss,ss)}catch(_){}}}};
const chipsFor=r=>{const n=eq(r),pd=pend(r);
 const rq=(ic,h,d,t)=>{const nd=d*n;return '<span class="rq '+hvCls(h,nd)+'" title="'+t+': have '+h+', need '+nd+' (\u00d7'+n+')">'+ic+'<b>'+fmtNum(h)+'/'+fmtNum(nd)+'</b></span>'};
 let ci='';try{ci=icon('coin')}catch(e){ci='\u{1FA99}'}
 try{return '<span class="reqs">'+r[4].map(x=>rq(gIcon(x[0]),inv(x[0])-pd*x[1],x[1],nm(x[0]))).join('')+rq(ci,S.coins-pd*r[3],r[3],'Coins')+'</span>'}
 catch(e){console.error('p78 chips:',e);return '<small>'+reqText(r[4])+', '+coinText(r[3])+'</small>'}};/* p78 */'''

SMV2 = r'''const smV2=()=>{const j=S.smJob,q=QS[cqi()],c=S.cq.smithC|0;
 return skillBar('smith')+'<div class="btns">'+[['bar','Smelter'],['w','Weapons'],['a','Armor'],['p','Tools']].map(x=>'<button class="btn '+(x[0]===forgeCat?'':'alt')+'" data-a="cat" data-i="'+x[0]+'">'+x[1]+'</button>').join('')+'</div>'
 +'<div class="p78q"><label>Custom amount <input id="p78qty" type="number" min="1" max="99999" step="1" inputmode="numeric" placeholder="e.g. 37" value="'+(c>0?c:'')+'"></label><span>Empty = use the quantity button. Click a recipe to craft.</span></div>'
 +'<p class="h">Smelt ore into bars using coal from the Mine. All weapons, armor and tools are forged from bars (1 bar = 2 ore).</p><div class="col">'
 +RB.map(r=>{const act=!!(j&&j.id===r[0]),p=act&&j.on?Math.min(100,100*(1-leftSec(j)/j.dur)):0,lab=c>0?'\u00d7'+fmtNum(c):(q==='max'?'Max ('+fmtNum(avail(r))+')':'\u00d7'+q);
  return '<div class="smelt-row'+(act?' act':'')+'" data-sr="'+r[0]+'" style="--p:'+p+'%"><button class="rec'+(L('smith')>=r[2]?'':' dim')+'" data-x="sx" data-i="'+r[0]+'" data-n="q">'+gIcon(r[0])+'<div><b>'+nm(r[0])+' \u00d7'+fmtNum(inv(r[0]))+'</b><span class="p74l"><small>Smithing '+r[2]+'</small>'+chipsFor(r)+'</span></div><span class="smt">'+(act&&j.on?lbl(j):'')+'</span></button>'
  +(act?'<button class="btn alt stp" data-x="sx" data-i="'+r[0]+'" data-stop="1">Stop</button>':'')
  +'<button class="btn alt cyc" data-x="sq" title="Click to change the quantity mode">'+lab+'</button></div>'}).join('')+'</div>'};
'''

HANDLER = r'''if(e.target.closest('[data-x="sq"]')){S.cq.smithC=0;S.cq.smith=(cqi()+1)%QS.length;save();render();return}
 const b=e.target.closest('[data-x="sx"]');if(!b)return;
 if(b.dataset.stop){cancelJob();return}
 const r=rec(b.dataset.i);if(!r)return;
 const j=S.smJob;
 if(j&&j.id!==r[0]){say('The forge is busy with another recipe. Press Stop first.');try{SFX.err()}catch(_){}return}
 const av=avail(r);
 if(av<1){say(j?'Not enough materials to queue more.':missMsg('Smithing','smith',r[2],r[4],r[3]));try{SFX.err()}catch(_){}return}
 const c=S.cq.smithC|0,q=QS[cqi()],n=c>0?c:(q==='max'?av:q);
 if(n>av){say('Not enough materials for '+n+'. You can make '+av+'.');try{SFX.err()}catch(_){}return}
 if(j){j.left+=n;save();render();return}
 S.smJob={id:r[0],left:n,done:0,k:0,t0:Date.now(),dur:0,on:0};
 try{SFX.forge()}catch(_){}
 stepJob();render()});
$('pane').addEventListener('input',e=>{const t=e.target;if(!t||t.id!=='p78qty')return;let v=Math.floor(+t.value);if(!(v>0))v=0;S.cq.smithC=Math.min(v,99999);rr()});'''

OLD_STEP = "if(ch){save();if(S.tab==='smith')render()}};"
NEW_STEP = "if(ch){save();if(S.tab==='smith')rr()}};"

OLD_CSS = ".rq.qno b{color:#ff8a7a}';"
NEW_CSS = (".rq.qno b{color:#ff8a7a}'\n"
           "+'.p78q{display:flex;align-items:center;gap:12px;margin:6px 0;font-size:12px;color:#9fb3c8}'\n"
           "+'.p78q input{width:110px;padding:5px 8px;border-radius:8px;border:1px solid #ffffff33;background:#0b1626;color:#e7f0fa;font-size:13px}'\n"
           "+'.smelt-row .cyc{min-width:74px;padding-left:10px;padding-right:10px}';")

def main():
    if not os.path.exists(P):
        print('ABORT: run this from the repository root (Project X.html not found).'); sys.exit(1)
    with open(P, 'r', encoding='utf-8', newline='') as f:
        s = f.read()
    if MARK in s:
        print('ABORT: patch 78 is already applied.'); sys.exit(1)
    if '/* p77 */' not in s:
        print('ABORT: patch 77 is not applied. Apply patches 75, 76, 77 first.'); sys.exit(1)

    for old in (OLD_QS, OLD_STEP, OLD_CSS, 'const chipsFor=', 'const smV2=()=>{', "if(e.target.closest('[data-x=\"sq\"]'))"):
        if s.count(old) != 1:
            print('ABORT: anchor not found exactly once: ' + old); sys.exit(1)

    def span(start, end, inclusive):
        a = s.index(start)
        b = s.find(end, a)
        if b < 0:
            print('ABORT: end marker not found for ' + start); sys.exit(1)
        return a, (b + len(end) if inclusive else b)

    nl = '\r\n' if '\r\n' in s else '\n'
    fix = lambda t: t.replace('\n', nl)

    spans = [
        span('const chipsFor=', '/* p77 */', True) + (CHIPS,),
        span('const smV2=()=>{', 'const _sm3=VIEWS.smith;', False) + (SMV2,),
        span("if(e.target.closest('[data-x=\"sq\"]'))", 'stepJob();render()});', True) + (HANDLER,),
    ]
    spans.sort(key=lambda x: x[0])
    for i in range(len(spans) - 1):
        if spans[i][1] > spans[i + 1][0]:
            print('ABORT: blocks overlap unexpectedly.'); sys.exit(1)

    bak = os.path.join('..', 'Project-X-before-patch78.html')
    shutil.copyfile(P, bak)
    for a, b, new in sorted(spans, key=lambda x: -x[0]):
        s = s[:a] + fix(new) + s[b:]
    s = s.replace(OLD_QS, NEW_QS).replace(OLD_STEP, NEW_STEP).replace(OLD_CSS, fix(NEW_CSS))
    with open(P, 'w', encoding='utf-8', newline='') as f:
        f.write(s)
    print('OK: patch 78 applied. Backup saved at', os.path.abspath(bak))
    print('Next: python tools\\sync_src.py "Project X.html"  then  --check')

main()
