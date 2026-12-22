#!/usr/bin/env python3
"""Patch 97: quality grades -3..+3. Each grade is its own item (id~gN), so
bag, equip and sell handle every copy independently. Old items stay grade 0."""
import datetime, os, shutil, sys

JS = r"""/*patch97-crafter-grades*/
try{(function(){
 if(typeof IT==='undefined'||!window.__crafterRecipes){console.warn('patch97: prerequisites missing, skipped');return}
 const ODDS=[[-3,4],[-2,8],[-1,15],[0,46],[1,15],[2,8],[3,4]],STEP=.08;
 const BASE=IT.filter(i=>i.r&&i.r.length&&['w','a','p','x'].includes(i.c)&&i.id.indexOf('_start_')<0);
 const map=new Map(BASE.map(i=>[i.id,i]));
 BASE.forEach(b=>ODDS.forEach(([g])=>{if(!g)return;
  const v=Object.assign({},b,{id:b.id+'~g'+g,n:b.n+' '+(g>0?'+'+g:g),base:b.id,grade:g,g:0,v:Math.round((b.v||0)*(1+g*STEP))});
  delete v.r;delete v.x;
  ['atk','def','sh','hp','dm','pw'].forEach(k=>{if(typeof b[k]==='number')v[k]=Math.round(b[k]*(1+g*STEP)*10)/10});
  IT.push(v)}));
 window.__gradeId=i=>{if(!map.has(i.id))return i.id;let x=Math.random()*100,g=0;
  for(const [k,p] of ODDS){if(x<p){g=k;break}x-=p}
  return g?i.id+'~g'+g:i.id};
 const draw=iIcon;
 iIcon=(it,cl)=>draw(it&&it.base?map.get(it.base):it,cl);
})()}catch(e){console.error('patch97 grades:',e)}"""

ANCHOR = "}catch(e){console.error('patch95 table:',e)}"
OLD = "deliver:()=>{const t=S.ctray||(S.ctray={});t[i.id]=(t[i.id]||0)+1},"
NEW = "deliver:()=>{const t=S.ctray||(S.ctray={}),k=window.__gradeId?window.__gradeId(i):i.id;t[k]=(t[k]||0)+1},"

def main():
    path = sys.argv[1] if len(sys.argv) > 1 else 'Project X.html'
    if not os.path.isfile(path):
        print('ERROR: file not found:', path); return 1
    with open(path, 'r', encoding='utf-8', newline='') as f:
        s = f.read()
    if '/*patch97-crafter-grades*/' in s:
        print('Already applied. Nothing changed.'); return 0
    if s.count(ANCHOR) != 1 or s.count(OLD) != 1:
        print('ERROR: apply patches 94-96 first. Nothing changed.'); return 1
    nl = '\r\n' if '\r\n' in s else '\n'
    s = s.replace(OLD, NEW).replace(ANCHOR, ANCHOR + nl + JS.replace('\n', nl))
    bdir = os.path.join(os.path.dirname(os.path.abspath(path)), '..', 'RPG-GAME-backups')
    os.makedirs(bdir, exist_ok=True)
    bk = os.path.join(bdir, 'Project X.before97.%s.html' % datetime.datetime.now().strftime('%Y%m%d-%H%M%S'))
    shutil.copy2(path, bk)
    with open(path, 'w', encoding='utf-8', newline='') as f:
        f.write(s)
    print('Patch 97 applied. Backup: %s' % os.path.normpath(bk))
    return 0

if __name__ == '__main__':
    sys.exit(main())
