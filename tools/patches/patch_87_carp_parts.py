#!/usr/bin/env python3
"""Patch 87 - Carpentry produces components (Parts tab on the Carpentry screen).
Run from the project folder:  python tools\\patches\\patch_87_carp_parts.py
Safe: checks the anchor exactly once, backs up outside the repo, skips if already applied."""
import sys, os, shutil, datetime

MARK = '/*patch87-carp-parts*/'
ANCHOR = "VIEWS.carp=()=>jobCard('carp')+_c()}"

JS = r'''/*patch87-carp-parts*/
try{(function(){
 const CC=window.CraftComponents,CE=window.CraftEngine;
 if(!CC||!CE||!CE.reg||typeof VIEWS==='undefined'||!VIEWS.carp||typeof craftSec==='undefined'||typeof skillBar==='undefined'){console.warn('patch87: prerequisites missing, skipped');return}
 /* existing handles become components (same ids, so saves are untouched) */
 [['handle','Wooden Handle',1,8],['handle_hard','Hardwood Handle',6,22],['handle_heart','Heartwood Handle',11,45]]
  .forEach(h=>CC.reg({id:h[0],n:h[1],ic:'spr:log',col:null,skill:'carp',lvl:h[2],v:h[3]}));
 /* new wood parts (option A: few, merged parts) */
 const P=[
  ['limb_oak','Oak Bow Limb',2,[['plank',3]],18],
  ['limb_pine','Pine Bow Limb',6,[['plank_hard',3]],48],
  ['limb_elder','Elder Bow Limb',12,[['elder',8]],150],
  ['shaft_oak','Oak Staff Shaft',2,[['plank',3]],18],
  ['shaft_birch','Birch Staff Shaft',4,[['plank',4]],30],
  ['shaft_elder','Elder Staff Shaft',12,[['elder',8]],150],
  ['hilt_birch','Birch Dagger Hilt',3,[['plank',2]],14],
  ['hilt_ironwood','Ironwood Dagger Hilt',8,[['ironwood',4]],70],
  ['arrowshaft','Arrow Shaft',3,[['birch',1]],6]
 ];
 const PARTS=[];
 P.forEach(p=>{if(CC.reg({id:p[0],n:p[1],ic:'spr:log',col:null,skill:'carp',lvl:p[2],v:p[4]}))PARTS.push({id:p[0],n:p[1],lvl:p[2],reqs:p[3]})});
 let cat='main';
 const tabs=()=>'<div class="btns">'+[['main','Workshop'],['parts','Parts']].map(x=>'<button class="btn '+(x[0]===cat?'':'alt')+'" data-cpcat="'+x[0]+'">'+x[1]+'</button>').join('')+'</div>';
 CE.reg({key:'carpparts',skill:'carp',view:'carp',verb:'Carved',missName:'Carpentry',sfx:'forge',
  hint:'Turn planks and logs into parts: bow limbs, staff shafts, dagger hilts and arrow shafts. Assemble them into finished gear at the Crafter. Parts give XP when they are used there.',
  active:()=>cat==='parts',
  head:()=>skillBar('carp')+tabs(),
  speed:()=>{try{return typeof spd==='function'?spd('carp'):1}catch(_){return 1}},
  recipes:()=>PARTS.map(p=>({id:p.id,name:p.n,lvl:p.lvl,coins:0,reqs:p.reqs,sec:craftSec(p.lvl),xp:0,out:[[p.id,1]]}))});
 /* add the tab buttons to the normal Workshop view (idempotent) */
 const _w=VIEWS.carp;
 VIEWS.carp=()=>{let h=_w();try{if(typeof h==='string'&&h.indexOf('data-cpcat')<0){const k='<p class="h">Chop logs';h=h.indexOf(k)>=0?h.replace(k,tabs()+k):tabs()+h}}catch(e){console.error('patch87 tabs:',e)}return h};
 const pane=document.getElementById('pane');
 if(pane)pane.addEventListener('click',e=>{const b=e.target&&e.target.closest?e.target.closest('[data-cpcat]'):null;if(!b)return;cat=b.getAttribute('data-cpcat')==='parts'?'parts':'main';render()});
 window.__carpParts=PARTS;
})()}catch(e){console.error('patch87 carp parts:',e)}'''

def main():
    path = sys.argv[1] if len(sys.argv) > 1 else 'Project X.html'
    if not os.path.isfile(path):
        print('ERROR: file not found:', path); return 1
    with open(path, 'r', encoding='utf-8', newline='') as f:
        s = f.read()
    if MARK in s:
        print('Already applied (marker found). Nothing changed.'); return 0
    n = s.count(ANCHOR)
    if n != 1:
        print('ERROR: anchor found %d times (expected 1). Nothing changed.' % n); return 1
    idx = s.index(ANCHOR) + len(ANCHOR)
    nl = '\r\n' if s[idx:idx+2] == '\r\n' else '\n'
    end = s.find('\n', idx)
    if end < 0:
        print('ERROR: no line end after anchor. Nothing changed.'); return 1
    block = JS.replace('\n', nl) + nl
    out = s[:end+1] + block + s[end+1:]
    # backup outside the repo
    bdir = os.path.join(os.path.dirname(os.path.abspath(path)), '..', 'RPG-GAME-backups')
    os.makedirs(bdir, exist_ok=True)
    bk = os.path.join(bdir, 'Project X.before87.%s.html' % datetime.datetime.now().strftime('%Y%m%d-%H%M%S'))
    shutil.copy2(path, bk)
    with open(path, 'w', encoding='utf-8', newline='') as f:
        f.write(out)
    with open(path, 'r', encoding='utf-8', newline='') as f:
        chk = f.read()
    if chk.count(MARK) != 1:
        shutil.copy2(bk, path); print('ERROR: verification failed, restored backup.'); return 1
    print('Patch 87 applied. Backup:', os.path.normpath(bk))
    return 0

if __name__ == '__main__':
    sys.exit(main())
