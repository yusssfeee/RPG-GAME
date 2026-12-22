#!/usr/bin/env python3
"""Patch 98: optional magic catalyst that improves Crafter grade odds, shown on the table."""
import datetime, os, shutil, sys

JS = r"""/*patch98-crafter-catalysts*/
try{(function(){
 const pane=document.getElementById('pane');
 if(!window.__gradeId||!VIEWS.craft||!pane){console.warn('patch98: prerequisites missing, skipped');return}
 const G=[-3,-2,-1,0,1,2,3];
 const ODDS={'':[4,8,15,46,15,8,4],mana:[3,6,12,46,18,10,5],rune:[2,4,9,44,22,13,6],
  essence:[1,2,6,40,27,16,8],starstone:[0,1,3,34,30,21,11]};
 let use='';
 const job=()=>S.cj&&S.cj.crafter;
 const need=id=>{const q=need.id&&need.id.reqs.find(a=>a[0]===id);return q?q[1]:0};
 window.__gradeId=i=>{if(!IT.some(x=>x.id===i.id+'~g1'))return i.id;
  const j=job(),odds=ODDS[(j&&j.cat)||'']||ODDS[''];let x=Math.random()*100,g=0;
  for(let k=0;k<G.length;k++){if(x<odds[k]){g=G[k];break}x-=odds[k]}
  return g?i.id+'~g'+g:i.id};
 const panel=()=>{const n=need(use);if(use&&inv(use)<n+1)use='';
  const btn=id=>{const have=id?inv(id):0,ok=!id||have>=need(id)+1;
   return '<button class="btn'+(use===id?'':' alt')+'" data-ctcat="'+id+'"'+(ok?'':' disabled style="opacity:.4"')+'>'+(id?gIcon(id)+' '+nm(id)+' ('+have+')':'No catalyst')+'</button>'};
  return '<div style="display:flex;flex-wrap:wrap;gap:4px;justify-content:center;margin:6px 0">'+Object.keys(ODDS).map(btn).join('')+'</div>'
   +'<div style="display:flex;gap:6px;justify-content:center;margin:6px 0;font-size:12px">'+G.map((g,k)=>'<span style="color:'+(g>0?'#48d68c':g<0?'#ff8a80':'#ffe9a8')+'"><b>'+(g>0?'+'+g:g)+'</b><br>'+ODDS[use][k]+'%</span>').join('')+'</div>'};
 const v=VIEWS.craft,MARK='<button class="btn" data-ctgo="1"';
 VIEWS.craft=()=>{const h=String(v());try{if(h.indexOf(MARK)<0)return h;
  /* the selected recipe is read from the new html, the pane may still show the old one */
  const m=h.match(/class="ct-it on[^"]*" data-ctr="([^"]+)"/),r=m&&window.__crafterRecipes().find(x=>x.id===m[1]);
  need.id=r;return h.replace(MARK,panel()+MARK)}catch(e){console.error('patch98 view:',e);return h}};
 pane.addEventListener('click',e=>{const t=e.target&&e.target.closest?e.target:null;if(!t)return;
  if(t.closest('[data-cx="stop"][data-st="crafter"]')){const j=job();if(j&&j.cat){S.inv[j.cat]=inv(j.cat)+1;delete j.cat}}},true);
 pane.addEventListener('click',e=>{const t=e.target&&e.target.closest?e.target:null;if(!t)return;
  const b=t.closest('[data-ctcat]');if(b){use=b.dataset.ctcat;render();return}
  if(t.closest('[data-ctgo]')){const j=job();if(j&&use&&!j.cat&&inv(use)>0){S.inv[use]-=1;j.cat=use;use='';save();render()}}});
})()}catch(e){console.error('patch98 catalysts:',e)}"""

ANCHOR = "}catch(e){console.error('patch97 grades:',e)}"

def main():
    path = sys.argv[1] if len(sys.argv) > 1 else 'Project X.html'
    if not os.path.isfile(path):
        print('ERROR: file not found:', path); return 1
    with open(path, 'r', encoding='utf-8', newline='') as f:
        s = f.read()
    if '/*patch98-crafter-catalysts*/' in s:
        print('Already applied. Nothing changed.'); return 0
    if s.count(ANCHOR) != 1:
        print('ERROR: apply patch 97 first. Nothing changed.'); return 1
    nl = '\r\n' if '\r\n' in s else '\n'
    bdir = os.path.join(os.path.dirname(os.path.abspath(path)), '..', 'RPG-GAME-backups')
    os.makedirs(bdir, exist_ok=True)
    bk = os.path.join(bdir, 'Project X.before98.%s.html' % datetime.datetime.now().strftime('%Y%m%d-%H%M%S'))
    shutil.copy2(path, bk)
    with open(path, 'w', encoding='utf-8', newline='') as f:
        f.write(s.replace(ANCHOR, ANCHOR + nl + JS.replace('\n', nl)))
    print('Patch 98 applied. Backup: %s' % os.path.normpath(bk))
    return 0

if __name__ == '__main__':
    sys.exit(main())
