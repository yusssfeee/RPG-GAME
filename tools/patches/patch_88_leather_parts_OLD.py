#!/usr/bin/env python3
"""Patch 88 (final) - Leatherworking by animal size + Parts tab + Arrow Shaft x10.
 * New "Tanning" tab: hides + Rock Salt -> leather; the leather type depends on the animal's size:
   small -> Leather, medium -> Tough Leather, large -> Heavy Leather, monster hide / wolf fur -> Beast Leather (rare).
 * "Parts" tab: 10 leather parts (grips, straps, lining, one panel per leather type).
 * Carpentry: Arrow Shaft crafts 10 per craft.
Needs Patch 87 and Patch 88b (Rock Salt). If the earlier test version of Patch 88 is present it is replaced.
Run from the project folder:  python tools\\patches\\patch_88_leather_parts.py
Every anchor must be found exactly once, otherwise nothing changes; backup is saved outside the repo."""
import sys, os, shutil, datetime

MARK87 = '/*patch87-carp-parts*/'
MARK88B = '/*patch88b-salt*/'
OLD88 = '/*patch88-leather-parts*/'
OLD88_END = "console.error('patch88 leather parts:',e)}"
NEW88 = '/*patch88-leather-sizes*/'
END87 = "})()}catch(e){console.error('patch87 carp parts:',e)}"

ARROW_EDITS = [
 ("['arrowshaft','Arrow Shaft',3,[['birch',1]],6]",
  "['arrowshaft','Arrow Shaft',3,[['birch',1]],6,10]"),
 ("PARTS.push({id:p[0],n:p[1],lvl:p[2],reqs:p[3]})",
  "PARTS.push({id:p[0],n:p[1],lvl:p[2],reqs:p[3],out:p[5]||1})"),
 ("recipes:()=>PARTS.map(p=>({id:p.id,name:p.n,lvl:p.lvl,coins:0,reqs:p.reqs,sec:craftSec(p.lvl),xp:0,out:[[p.id,1]]}))",
  "recipes:()=>PARTS.map(p=>({id:p.id,name:p.n+(p.out>1?' \\u00d7'+p.out:''),lvl:p.lvl,coins:0,reqs:p.reqs,sec:craftSec(p.lvl),xp:0,out:[[p.id,p.out||1]]}))"),
]

JS = r'''/*patch88-leather-sizes*/
try{(function(){
 const CC=window.CraftComponents,CE=window.CraftEngine;
 if(!CC||!CE||!CE.reg||typeof VIEWS==='undefined'||!VIEWS.leather||typeof craftSec==='undefined'||typeof skillBar==='undefined'||typeof addMat!=='function'||typeof gIcon!=='function'||typeof inv!=='function'){console.warn('patch88: prerequisites missing, skipped');return}
 /* leather tiers by animal size (Leather already exists) */
 [['tough_leather','Tough Leather',18,'#a47c4f'],['heavy_leather','Heavy Leather',30,'#7c5a3a'],['beast_leather','Beast Leather',60,'#5b5f6b']].forEach(m=>addMat(m[0],m[1],'hide',m[3],m[2]));
 addMat('salt','Rock Salt','ore','#f4f1ea',6);
 /* tanning moves to the Tanning tab, so the old salt-free recipe is removed from the Workshop list */
 if(typeof RM!=='undefined'&&RM.leather)RM.leather=RM.leather.filter(r=>r[0]!=='leather');
 /* [hide id, hide name, leather id, leather name, level, salt] - the row id is the hide id */
 const T=[
  ['rabbit_hide','Rabbit Hide','leather','Leather',1,1],
  ['goat_hide','Goat Hide','tough_leather','Tough Leather',3,1],
  ['deer_hide','Deer Hide','tough_leather','Tough Leather',3,1],
  ['cow_hide','Cow Hide','heavy_leather','Heavy Leather',5,2],
  ['horse_hide','Horse Hide','heavy_leather','Heavy Leather',5,2],
  ['hide','Monster Hide','beast_leather','Beast Leather',7,3],
  ['fur','Wolf Fur','beast_leather','Beast Leather',7,3]
 ];
 /* parts */
 const P=[
  ['lgrip_leather','Leather Grip',1,[['leather',2]],8],
  ['lstrap_leather','Leather Strap',1,[['leather',1]],5],
  ['lpanel_leather','Leather Panel',2,[['leather',4]],14],
  ['llining','Padded Lining',3,[['leather',1],['wool',2]],20],
  ['lgrip_cured','Cured Leather Grip',4,[['cured',2]],22],
  ['lstrap_cured','Cured Leather Strap',4,[['cured',1]],14],
  ['lpanel_tough','Tough Leather Panel',4,[['tough_leather',4]],30],
  ['lpanel_cured','Cured Leather Panel',5,[['cured',4]],40],
  ['lpanel_heavy','Heavy Leather Panel',6,[['heavy_leather',4]],58],
  ['lpanel_beast','Beast Leather Panel',8,[['beast_leather',4]],150]
 ];
 const PARTS=[];
 P.forEach(p=>{if(CC.reg({id:p[0],n:p[1],ic:'hide',col:null,skill:'leather',lvl:p[2],v:p[4]}))PARTS.push({id:p[0],n:p[1],lvl:p[2],reqs:p[3]})});
 let cat='main';
 const tabs=()=>'<div class="btns">'+[['main','Workshop'],['tan','Tanning'],['parts','Parts']].map(x=>'<button class="btn '+(x[0]===cat?'':'alt')+'" data-lpcat="'+x[0]+'">'+x[1]+'</button>').join('')+'</div>';
 CE.reg({key:'tan',skill:'leather',view:'leather',verb:'Tanned',missName:'Leatherworking',sfx:'forge',
  hint:'Tan hides with Rock Salt. Small animals give Leather, medium ones Tough Leather, large ones Heavy Leather. Monster hide and wolf fur give rare Beast Leather.',
  active:()=>cat==='tan',
  head:()=>skillBar('leather')+tabs(),
  speed:()=>1,
  recipes:()=>T.map(t=>({id:t[0],name:t[3]+' ('+t[1]+')',lvl:t[4],coins:0,reqs:[[t[0],2],['salt',t[5]]],sec:craftSec(t[4]),xp:6+3*t[4],out:[[t[2],1]],have:inv(t[2]),icon:gIcon(t[2])}))});
 CE.reg({key:'leatherparts',skill:'leather',view:'leather',verb:'Stitched',missName:'Leatherworking',sfx:'forge',
  hint:'Cut leather into parts: grips, straps, a lining and one armor panel per leather type. Assemble them into finished gear at the Crafter. Parts give XP when they are used there.',
  active:()=>cat==='parts',
  head:()=>skillBar('leather')+tabs(),
  speed:()=>1,
  recipes:()=>PARTS.map(p=>({id:p.id,name:p.n,lvl:p.lvl,coins:0,reqs:p.reqs,sec:craftSec(p.lvl),xp:0,out:[[p.id,1]]}))});
 /* add the tab buttons to the normal Workshop view (idempotent) */
 const _w=VIEWS.leather;
 VIEWS.leather=()=>{let h=_w();try{if(typeof h==='string'&&h.indexOf('data-lpcat')<0){const k='<p class="h">Tan hides';h=h.indexOf(k)>=0?h.replace(k,tabs()+k):tabs()+h}}catch(e){console.error('patch88 tabs:',e)}return h};
 const pane=document.getElementById('pane');
 if(pane)pane.addEventListener('click',e=>{const b=e.target&&e.target.closest?e.target.closest('[data-lpcat]'):null;if(!b)return;const v=b.getAttribute('data-lpcat');cat=v==='parts'?'parts':v==='tan'?'tan':'main';render()});
 window.__leatherParts=PARTS;window.__leatherTan=T;
})()}catch(e){console.error('patch88 leather sizes:',e)}'''

def main():
    path = sys.argv[1] if len(sys.argv) > 1 else 'Project X.html'
    if not os.path.isfile(path):
        print('ERROR: file not found:', path); return 1
    with open(path, 'r', encoding='utf-8', newline='') as f:
        s = f.read()
    if NEW88 in s:
        print('Already applied (marker found). Nothing changed.'); return 0
    if MARK87 not in s:
        print('ERROR: Patch 87 is not applied. Nothing changed.'); return 1
    if MARK88B not in s:
        print('ERROR: Patch 88b (Rock Salt) is not applied. Run patch_88b_salt_fix.py first. Nothing changed.'); return 1
    out = s
    # 1) remove the earlier test version of Patch 88 if present
    replaced_old = False
    if OLD88 in out:
        a = out.index(OLD88)
        if out.count(OLD88) != 1 or out.count(OLD88_END) != 1:
            print('ERROR: earlier Patch 88 block not found exactly once. Nothing changed.'); return 1
        b = out.index(OLD88_END) + len(OLD88_END)
        if b < a:
            print('ERROR: earlier Patch 88 block is malformed. Nothing changed.'); return 1
        if out[a-2:a] == '\r\n': a -= 2
        elif a > 0 and out[a-1] == '\n': a -= 1
        out = out[:a] + out[b:]
        replaced_old = True
        if OLD88 in out:
            print('ERROR: removal of the earlier block failed. Nothing changed.'); return 1
    # 2) arrow shaft x10 (skip an edit that is already applied)
    for old, new in ARROW_EDITS:
        if out.count(new) == 1 and out.count(old) == 0:
            continue
        if out.count(old) != 1:
            print('ERROR: anchor found %d times (expected 1): %s... Nothing changed.' % (out.count(old), old[:50])); return 1
        out = out.replace(old, new, 1)
    # 3) insert the new block after the Patch 87 block
    if out.count(END87) != 1:
        print('ERROR: Patch 87 end anchor not unique. Nothing changed.'); return 1
    idx = out.index(END87) + len(END87)
    nl = '\r\n' if out[idx:idx+2] == '\r\n' else '\n'
    out = out[:idx] + nl + JS.replace('\n', nl) + out[idx:]
    bdir = os.path.join(os.path.dirname(os.path.abspath(path)), '..', 'RPG-GAME-backups')
    os.makedirs(bdir, exist_ok=True)
    bk = os.path.join(bdir, 'Project X.before88.%s.html' % datetime.datetime.now().strftime('%Y%m%d-%H%M%S'))
    shutil.copy2(path, bk)
    with open(path, 'w', encoding='utf-8', newline='') as f:
        f.write(out)
    with open(path, 'r', encoding='utf-8', newline='') as f:
        chk = f.read()
    if chk.count(NEW88) != 1 or chk.count(OLD88) != 0 or chk.count("6,10]") < 1 or chk.count(MARK88B) != 1:
        shutil.copy2(bk, path); print('ERROR: verification failed, restored backup.'); return 1
    print('Patch 88 applied%s. Backup: %s' % (' (replaced the earlier test version)' if replaced_old else '', os.path.normpath(bk)))
    return 0

if __name__ == '__main__':
    sys.exit(main())
