#!/usr/bin/env python3
"""Patch 89+90 - "Parts" tab for Tailoring (5 parts) and Arcana (4 cores).
Needs Patch 88. Run from the project folder:  python tools\\patches\\patch_89_90_tailor_arcane_parts.py
Nothing changes unless every check passes; the backup is saved outside the repo."""
import sys, os, shutil, datetime

NEW = '/*patch89-90-tailor-arcane-parts*/'
END88 = "console.error('patch88 leather sizes:',e)}"

JS = r'''/*patch89-90-tailor-arcane-parts*/
try{(function(){
 const CC=window.CraftComponents,CE=window.CraftEngine;
 if(!CC||!CE||!CE.reg||typeof VIEWS==='undefined'||!VIEWS.tailor||!VIEWS.arcane||typeof craftSec==='undefined'||typeof skillBar==='undefined'||typeof inv!=='function'||typeof gIcon!=='function'){console.warn('patch89-90: prerequisites missing, skipped');return}
 /* [id, name, level, requirements, value, output count, icon, color] */
 const DEF={
  tailor:{verb:'Sewn',list:[
   ['bowstring','Bowstring',1,[['thread',3]],6,1,'wool','#e8e2cf'],
   ['fletching','Fletching',1,[['feather',10],['thread',1]],2,10,'feather','#d9e6f2'],
   ['cloth_lining','Cloth Lining',2,[['cloth',2]],18,1,'wool','#c9b79a'],
   ['robe_panel','Robe Panel',3,[['cloth',3]],28,1,'wool','#9fb8a0'],
   ['silk_panel','Silk Panel',5,[['silkcloth',2]],48,1,'wool','#d7a6d9']],
   hint:'Sew parts: bowstrings, fletching, a lining and robe panels. Assemble them into finished gear at the Crafter. Parts give XP when they are used there.'},
  arcane:{verb:'Infused',list:[
   ['core_mana','Mana Core',1,[['mana',4]],30,1,'core','#7ad8ff'],
   ['core_rune','Rune Core',3,[['rune',3]],60,1,'core','#6fe0a8'],
   ['core_essence','Essence Core',6,[['essence',2]],110,1,'core','#b36bff'],
   ['core_storm','Storm Core',10,[['essence',3],['starstone',1]],260,1,'core','#ffd166']],
   hint:'Bind refined magic into cores for staffs and wands. Assemble them at the Crafter. Cores give XP when they are used there.'}
 };
 const cat={tailor:'main',arcane:'main'};
 const tabs=k=>'<div class="btns">'+[['main','Workshop'],['parts','Parts']].map(x=>'<button class="btn '+(x[0]===cat[k]?'':'alt')+'" data-mpcat="'+k+':'+x[0]+'">'+x[1]+'</button>').join('')+'</div>';
 ['tailor','arcane'].forEach(k=>{
  const d=DEF[k],PARTS=[];
  d.list.forEach(p=>{if(CC.reg({id:p[0],n:p[1],ic:p[6],col:p[7],skill:k,lvl:p[2],v:p[4]}))PARTS.push({id:p[0],n:p[1],lvl:p[2],reqs:p[3],out:p[5]})});
  CE.reg({key:k+'parts',skill:k,view:k,verb:d.verb,missName:k==='tailor'?'Tailoring':'Arcana',sfx:'forge',hint:d.hint,
   active:()=>cat[k]==='parts',
   head:()=>skillBar(k)+tabs(k),
   speed:()=>1,
   recipes:()=>PARTS.map(p=>({id:p.id,name:p.n+(p.out>1?' \u00d7'+p.out:''),lvl:p.lvl,coins:0,reqs:p.reqs,sec:craftSec(p.lvl),xp:0,out:[[p.id,p.out]]}))});
  const w=VIEWS[k];
  VIEWS[k]=()=>{let h=w();try{if(typeof h==='string'&&h.indexOf('data-mpcat')<0){const m='<div class="ttl">Materials</div>';h=h.indexOf(m)>=0?h.replace(m,tabs(k)+m):tabs(k)+h}}catch(e){console.error('patch89-90 tabs:',e)}return h};
  window['__'+k+'Parts']=PARTS;
 });
 const pane=document.getElementById('pane');
 if(pane)pane.addEventListener('click',e=>{const b=e.target&&e.target.closest?e.target.closest('[data-mpcat]'):null;if(!b)return;const [k,v]=b.getAttribute('data-mpcat').split(':');cat[k]=v==='parts'?'parts':'main';render()});
})()}catch(e){console.error('patch89-90 parts:',e)}'''

def main():
    path = sys.argv[1] if len(sys.argv) > 1 else 'Project X.html'
    if not os.path.isfile(path):
        print('ERROR: file not found:', path); return 1
    with open(path, 'r', encoding='utf-8', newline='') as f:
        s = f.read()
    if NEW in s:
        print('Already applied. Nothing changed.'); return 0
    if s.count(END88) != 1:
        print('ERROR: Patch 88 end anchor found %d times (expected 1). Nothing changed.' % s.count(END88)); return 1
    i = s.index(END88) + len(END88)
    nl = '\r\n' if '\r\n' in s else '\n'
    out = s[:i] + nl + JS.replace('\n', nl) + s[i:]
    bdir = os.path.join(os.path.dirname(os.path.abspath(path)), '..', 'RPG-GAME-backups')
    os.makedirs(bdir, exist_ok=True)
    bk = os.path.join(bdir, 'Project X.before89.%s.html' % datetime.datetime.now().strftime('%Y%m%d-%H%M%S'))
    shutil.copy2(path, bk)
    with open(path, 'w', encoding='utf-8', newline='') as f:
        f.write(out)
    print('Patch 89+90 applied. Backup: %s' % os.path.normpath(bk))
    return 0

if __name__ == '__main__':
    sys.exit(main())
