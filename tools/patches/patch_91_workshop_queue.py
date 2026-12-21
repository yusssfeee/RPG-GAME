#!/usr/bin/env python3
"""Patch 91 - Workshop of Carpentry, Tailoring, Arcana and Leatherworking uses CraftEngine
(filling row bar, queue, quantity button). Needs Patch 89+90.
Run from the project folder:  python tools\\patches\\patch_91_workshop_queue.py"""
import sys, os, shutil, datetime

NEW = '/*patch91-workshop-queue*/'
ANCHOR = "console.error('patch89-90 parts:',e)}"

EDITS = [
 ("const lvl=c=>L(c.skill);", "const lvl=c=>c.lv?c.lv():L(c.skill);"),
 ("(r.out||[[r.id,1]]).forEach(o=>S.inv[o[0]]=inv(o[0])+o[1]);addXp(c.skill,r.xp);",
  "if(r.item)S.items[r.item]=cnt(r.item)+1;else (r.out||[[r.id,1]]).forEach(o=>S.inv[o[0]]=inv(o[0])+o[1]);if(r.after)try{r.after()}catch(_){}addXp(c.skill,r.xp);"),
 ("<small>'+c.missName+' '+r.lvl+'</small>'", "<small>'+c.missName+' '+r.lvl+'</small>'+(r.note?'<small>'+r.note+'</small>':'')"),
]

JS = r'''/*patch91-workshop-queue*/
try{(function(){
 const CE=window.CraftEngine,pane=document.getElementById('pane');
 if(!CE||!CE.reg||!pane||typeof RM==='undefined'||typeof GOODS==='undefined'){console.warn('patch91: prerequisites missing, skipped');return}
 const tab={carp:'main',tailor:'main',arcane:'main',leather:'main'};
 /* capture phase: runs before the tab handlers call render() */
 pane.addEventListener('click',e=>{const b=e.target&&e.target.closest?e.target.closest('[data-cpcat],[data-mpcat],[data-lpcat]'):null;if(!b)return;
  if(b.dataset.cpcat)tab.carp=b.dataset.cpcat;else if(b.dataset.lpcat)tab.leather=b.dataset.lpcat;else{const [k,v]=b.dataset.mpcat.split(':');tab[k]=v}},true);
 const gear=(i,lv)=>({id:i.id,item:i.id,name:i.n,icon:iIcon(i),note:stat(i),have:cnt(i.id),lvl:i.l,coins:i.g,reqs:i.r,sec:craftSec(i.l),xp:lv});
 const reg=(k,o)=>{const base=VIEWS[k];
  CE.reg(Object.assign({key:k+'shop',skill:k,view:k,sfx:'forge',active:()=>tab[k]==='main',
   head:()=>{const m=String(base()).match(/<div class="btns"><button[^>]*data-(?:cp|mp|lp)cat=[\s\S]*?<\/div>/);
    return (k==='carp'?jobCard('carp'):'')+skillBar(k)+(m?m[0]:'')}},o))};
 reg('carp',{verb:'Built',missName:'Carpentry',lv:cLv,speed:()=>{try{return spd('carp')}catch(_){return 1}},
  recipes:()=>GOODS.map(g=>({id:g.id,name:g.n+(g.out>1?' \u00d7'+g.out:''),icon:icon(g.ic,g.col||null),have:inv(g.give||g.id),lvl:g.l,coins:0,reqs:g.r,sec:craftSec(g.l),xp:g.xp,out:[[g.give||g.id,g.out]]}))
   .concat(IT.filter(i=>i.x==='wood').map(i=>Object.assign(gear(i,10+i.l*3),{after:()=>{if(sc(i)>sc(item(i.c)))S.eq[i.c]=i.id}})))});
 [['tailor','Sewn','Tailoring'],['arcane','Infused','Arcana'],['leather','Crafted','Leatherworking']].forEach(([k,verb,n])=>
  reg(k,{verb:verb,missName:n,speed:()=>1,
   recipes:()=>RM[k].map(r=>({id:r[0],name:r[1],lvl:r[2],coins:r[3],reqs:r[4],sec:craftSec(r[2]),xp:6+r[2]*3,out:[[r[0],r[5]]]}))
    .concat(IT.filter(i=>i.x===k).map(i=>gear(i,6+i.l*3)))}));
})()}catch(e){console.error('patch91 workshop:',e)}'''

def main():
    path = sys.argv[1] if len(sys.argv) > 1 else 'Project X.html'
    if not os.path.isfile(path):
        print('ERROR: file not found:', path); return 1
    with open(path, 'r', encoding='utf-8', newline='') as f:
        s = f.read()
    if NEW in s:
        print('Already applied. Nothing changed.'); return 0
    for old, _ in EDITS + [(ANCHOR, '')]:
        if s.count(old) != 1:
            print('ERROR: anchor found %d times (expected 1): %s. Nothing changed.' % (s.count(old), old[:50])); return 1
    for old, new in EDITS:
        s = s.replace(old, new)
    i = s.index(ANCHOR) + len(ANCHOR)
    nl = '\r\n' if '\r\n' in s else '\n'
    s = s[:i] + nl + JS.replace('\n', nl) + s[i:]
    bdir = os.path.join(os.path.dirname(os.path.abspath(path)), '..', 'RPG-GAME-backups')
    os.makedirs(bdir, exist_ok=True)
    bk = os.path.join(bdir, 'Project X.before91.%s.html' % datetime.datetime.now().strftime('%Y%m%d-%H%M%S'))
    shutil.copy2(path, bk)
    with open(path, 'w', encoding='utf-8', newline='') as f:
        f.write(s)
    print('Patch 91 applied. Backup: %s' % os.path.normpath(bk))
    return 0

if __name__ == '__main__':
    sys.exit(main())
