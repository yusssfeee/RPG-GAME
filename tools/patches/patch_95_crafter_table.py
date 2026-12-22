#!/usr/bin/env python3
"""Patch 95: Crafter table with slots, one item at a time (no queue)."""
import datetime, os, shutil, sys

JS = r"""/*patch95-crafter-table*/
try{(function(){
 const CE=window.CraftEngine,pane=document.getElementById('pane'),c=CE&&CE.st&&CE.st.crafter;
 if(!c||!VIEWS.craft||!pane){console.warn('patch95: prerequisites missing, skipped');return}
 let sel=null;const put=new Set();
 const css=document.createElement('style');
 css.textContent='.ct-wrap{display:flex;flex-wrap:wrap;gap:8px;align-items:flex-start;margin-top:6px}'
 +'.ct-list{flex:1 1 170px;display:flex;flex-direction:column;gap:5px;max-height:420px;overflow:auto}.ct-mid{flex:2 1 260px;text-align:center}.ct-bag{flex:1 1 150px;display:flex;flex-direction:column;gap:5px;max-height:420px;overflow:auto}'
 +'.ct-wrap button.ct-it{display:flex;align-items:center;gap:6px;text-align:left;padding:6px 8px;border-radius:10px;border:1px solid #ffffff22;background:#0b1626;color:#e7f0fa;cursor:pointer}'
 +'.ct-it.on{border-color:#ffe9a8!important}.ct-it.dim{opacity:.35}'
 +'.ct-table{position:relative;height:270px;border-radius:14px;background:linear-gradient(#5a3b24,#7a5032);border:3px solid #a8764a;overflow:hidden}'
 +'.ct-ghost{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;pointer-events:none}.ct-ghost>*{transform:scale(4.5);filter:grayscale(1) contrast(1.4) brightness(1.3);mix-blend-mode:screen;opacity:var(--o)}'
 +'.ct-ghost.full>*{filter:drop-shadow(0 0 4px #ffc43d);mix-blend-mode:normal;opacity:1;animation:ct-glow 1.4s infinite}@keyframes ct-glow{50%{filter:drop-shadow(0 0 10px #fff2b0)}}'
 +'.ct-wrap button.ct-slot{position:absolute;transform:translate(-50%,-50%);width:58px;height:58px;border-radius:12px;border:2px dashed #ffe9a8aa;background:#0b1626bb;color:#e7f0fa;display:flex;flex-direction:column;align-items:center;justify-content:center;font-size:10px;cursor:pointer}'
 +'.ct-wrap button.ct-slot.full{border-style:solid;border-color:#48d68c}.ct-bar{height:10px;border-radius:5px;background:#ffffff22;margin:6px 0;overflow:hidden}.ct-bar>i{display:block;height:100%;background:#f2b134}';
 document.head.appendChild(css);
 const POS={w:[[72,22],[46,50],[22,78],[78,72],[24,24]],a:[[50,20],[24,52],[76,52],[50,82],[18,18]]};
 const jobOf=()=>S.cj&&S.cj.crafter;
 const trayIds=()=>Object.keys(S.ctray||{}).filter(id=>S.ctray[id]>0&&IT.some(i=>i.id===id));
 const recs=()=>c.recipes();
 const ready=r=>r&&r.reqs.every(x=>put.has(x[0])&&inv(x[0])>=x[1])&&(!r.gate||r.gate())&&S.coins>=r.coins;
 const prev=VIEWS.craft;
 const view=()=>{
  const old=String(prev()),anim=(old.match(/<div class="cfa"[\s\S]*?<\/small><\/div>/)||[''])[0];
  const j=jobOf();if(j&&j.left>1)j.left=1;
  const all=recs(),list=all.filter(r=>!r.hidden),tray=trayIds(),busy=!!j||tray.length>0;
  let r=all.find(x=>x.id===(j?j.id:sel));
  if(!busy&&(!r||r.hidden)){r=list[0];sel=r&&r.id;put.clear()}
  const left='<div class="ct-list">'+list.map(x=>'<button class="ct-it'+(r&&x.id===r.id?' on':'')+(x.gate&&!x.gate()?' dim':'')+'" data-ctr="'+x.id+'">'+x.icon+'<b>'+x.name+'</b></button>').join('')+'</div>';
  let mid='',bag='';
  if(j&&r){
   const p=j.on?Math.min(100,100*(1-(j.t0+j.dur*1000-Date.now())/1000/j.dur)):0;
   mid=anim+'<div class="ct-bar"><i id="ct-fill" style="width:'+p+'%"></i></div><b>Assembling '+r.name+'</b><br><button class="btn alt" data-cx="stop" data-st="crafter">Stop</button>';
  }else if(tray.length){
   mid=tray.map(id=>{const i=IT.find(x=>x.id===id);return '<div class="ct-table"><div class="ct-ghost full">'+iIcon(i)+'</div></div><p><b>'+i.n+' \u00d7'+S.ctray[id]+'</b> is ready</p><button class="btn" data-crtake="'+id+'">Take</button>'}).join('');
  }else if(r){
   const it=IT.find(x=>x.id===r.id),pos=POS[it&&it.c==='a'?'a':'w'],n=r.reqs.filter(x=>put.has(x[0])).length;
   mid='<div class="ct-table"><div class="ct-ghost" style="--o:'+(.3+.5*n/r.reqs.length)+'">'+r.icon+'</div>'
    +r.reqs.map((x,k)=>{const q=pos[k%pos.length],f=put.has(x[0]);return '<button class="ct-slot'+(f?' full':'')+'" style="left:'+q[0]+'%;top:'+q[1]+'%" data-ctslot="'+x[0]+'" title="'+nm(x[0])+'">'+(f?gIcon(x[0]):'+')+'<span>'+(f?'\u00d7'+x[1]:nm(x[0]))+'</span></button>'}).join('')
    +'</div><p>'+(r.note||'')+(r.coins?' \u00b7 '+coinText(r.coins):'')+'</p><button class="btn" data-ctgo="1"'+(ready(r)?'':' disabled style="opacity:.45"')+'>Craft</button>';
   const need={};r.reqs.forEach(x=>need[x[0]]=x[1]);
   const owned=new Set();all.forEach(x=>x.reqs.forEach(q=>{if(inv(q[0])>0)owned.add(q[0])}));
   const ids=Object.keys(need).concat([...owned].filter(id=>!need[id]));
   bag='<div class="ct-bag">'+ids.map(id=>'<button class="ct-it'+(need[id]?(put.has(id)?' on':''):' dim')+'" data-ctadd="'+id+'">'+gIcon(id)+'<span><b>'+nm(id)+'</b><br>'+inv(id)+(need[id]?' / '+need[id]:'')+'</span></button>').join('')+'</div>';
  }
  return c.head()+'<div class="ct-wrap">'+left+'<div class="ct-mid">'+mid+'</div>'+bag+'</div>'};
 VIEWS.craft=()=>{try{return view()}catch(e){console.error('patch95 view:',e);return prev()}};
 const err=m=>{say(m);try{SFX.err()}catch(_){}};
 pane.addEventListener('click',e=>{const b=e.target&&e.target.closest?e.target.closest('[data-ctr],[data-ctadd],[data-ctslot],[data-ctgo]'):null;if(!b)return;
  const d=b.dataset;
  if(jobOf()||trayIds().length){err(jobOf()?'One item at a time. Wait or press Stop.':'Take the finished item first.');return}
  if(d.ctr){sel=d.ctr;put.clear();render();return}
  const r=recs().find(x=>x.id===sel);if(!r)return;
  if(d.ctadd){const q=r.reqs.find(x=>x[0]===d.ctadd);if(!q){err('Not part of this recipe.');return}
   if(inv(q[0])<q[1]){err('Not enough '+nm(q[0])+': '+inv(q[0])+' / '+q[1]+'.');return}put.add(q[0])}
  else if(d.ctslot){if(put.has(d.ctslot))put.delete(d.ctslot);else{err('Pick '+nm(d.ctslot)+' from the parts panel.');return}}
  else{if(!ready(r)){err('Fill every slot and check levels and coins.');return}
   (S.cj||(S.cj={})).crafter={id:r.id,left:1,done:0,k:0,t0:Date.now(),dur:0,on:0};put.clear();save()}
  render()});
 setInterval(()=>{const j=jobOf(),f=document.getElementById('ct-fill');if(j&&j.on&&f)f.style.width=Math.min(100,100*(1-(j.t0+j.dur*1000-Date.now())/1000/j.dur))+'%'},300);
})()}catch(e){console.error('patch95 table:',e)}"""

ANCHOR = "}catch(e){console.error('patch94 take:',e)}"

def main():
    path = sys.argv[1] if len(sys.argv) > 1 else 'Project X.html'
    if not os.path.isfile(path):
        print('ERROR: file not found:', path); return 1
    with open(path, 'r', encoding='utf-8', newline='') as f:
        s = f.read()
    if '/*patch95-crafter-table*/' in s:
        print('Already applied. Nothing changed.'); return 0
    if s.count(ANCHOR) != 1:
        print('ERROR: apply patch 94 first. Nothing changed.'); return 1
    nl = '\r\n' if '\r\n' in s else '\n'
    bdir = os.path.join(os.path.dirname(os.path.abspath(path)), '..', 'RPG-GAME-backups')
    os.makedirs(bdir, exist_ok=True)
    bk = os.path.join(bdir, 'Project X.before95.%s.html' % datetime.datetime.now().strftime('%Y%m%d-%H%M%S'))
    shutil.copy2(path, bk)
    with open(path, 'w', encoding='utf-8', newline='') as f:
        f.write(s.replace(ANCHOR, ANCHOR + nl + JS.replace('\n', nl)))
    print('Patch 95 applied. Backup: %s' % os.path.normpath(bk))
    return 0

if __name__ == '__main__':
    sys.exit(main())
