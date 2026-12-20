#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Patch 86 - Smithing "Parts" station (option A: 4 parts x 5 metals = 20 components).
Same system as the Smelter (CraftEngine): progress bar, queue, custom amount, Stop. NO anvil tapping.
Additive only: the old Weapons/Armor/Tools forge is untouched.
Parts are made from BARS (cbar/ibar/sbar/gbar/mbar), give NO xp when forged
(xp is granted when the part is used at the Crafter - patch 96), and are registered in CraftComponents.
Requires patch 80 and 85.
Usage: python tools\\patches\\patch_86_smith_parts.py [--dry] [--file "Project X.html"]
"""
import os, sys, shutil, datetime

args = sys.argv[1:]
dry = '--dry' in args
path = args[args.index('--file') + 1] if '--file' in args else 'Project X.html'

with open(path, 'r', encoding='utf-8', newline='') as f:
    src = f.read()
nl = '\r\n' if '\r\n' in src else '\n'

ANCHOR = "console.error('patch85 components:',e)}"
c = src.count(ANCHOR)
print('anchor count (end of patch 85 block) = %d' % c)
if c != 1:
    print('STOP: patch 85 block not found exactly once (apply patch 85 first). Nothing was changed.')
    sys.exit(1)
if 'patch86-smith-parts' in src:
    print('STOP: patch 86 already applied. Nothing was changed.')
    sys.exit(1)

JS = r"""/*patch86-smith-parts*/
try{(function(){
 const CC=window.CraftComponents,CE=window.CraftEngine;
 if(!CC||!CE||!CE.st||!CE.st.smith||typeof forgeCat==='undefined'){console.warn('patch86: prerequisites missing, skipped');return}
 const METALS=[['copper','cbar',1,'Copper','#e0833f'],['iron','ibar',3,'Iron','#d6e0ec'],['silver','sbar',6,'Silver','#f2f6ff'],['gold','gbar',7,'Gold','#ffcc33'],['mithril','mbar',10,'Mithril','#7ad8ff']];
 const KINDS=[['blade','Blade','sword',2],['pickhead','Pick Head','pick',2],['axehead','Axe Head','axe',2],['plate','Armor Plate','plate',3]];
 const PARTS=[];
 METALS.forEach(m=>KINDS.forEach(k=>{
  const id=k[0]+'_'+m[0],v=Math.round(k[3]*((typeof VAL!=='undefined'&&VAL[m[1]])||20)*1.2);
  const p={id:id,n:m[3]+' '+k[1],lvl:m[2],bar:m[1],nb:k[3]};
  if(CC.reg({id:id,n:p.n,ic:k[2],col:m[4],skill:'smith',lvl:m[2],v:v}))PARTS.push(p)}));
 CE.reg({key:'smparts',skill:'smith',view:'smith',verb:'Forged',missName:'Smithing',sfx:'forge',rowCls:'smelt-row',
  hint:'Forge bars into parts: blades, pick heads, axe heads and armor plates. Assemble them into finished gear at the Crafter. Parts give XP when they are used there.',
  active:()=>forgeCat==='parts',
  head:()=>CE.st.smith.head(),
  speed:()=>CE.st.smith.speed(),
  recipes:()=>PARTS.map(p=>({id:p.id,name:p.n,lvl:p.lvl,coins:0,reqs:[[p.bar,p.nb]],sec:craftSec(p.lvl),xp:0,out:[[p.id,1]]}))});
 /* add the "Parts" button next to Tools on every smith sub-screen (idempotent) */
 const addParts=h=>{if(typeof h!=='string'||h.indexOf('data-i="parts"')>=0)return h;
  return h.replace(/(<button[^>]*data-a="cat"[^>]*data-i="p"[^>]*>[^<]*<\/button>)/,'$1<button class="btn '+(forgeCat==='parts'?'':'alt')+'" data-a="cat" data-i="parts">Parts</button>')};
 const _v=VIEWS.smith;VIEWS.smith=()=>addParts(_v());
 window.__smithParts=PARTS;
 })()}catch(e){console.error('patch86 smith parts:',e)}"""

out = src.replace(ANCHOR, ANCHOR + nl + JS.replace('\n', nl), 1)

if dry:
    print('DRY RUN OK: anchor verified, nothing written.')
    sys.exit(0)

bdir = os.path.join(os.path.dirname(os.path.abspath(path)), '..', 'RPG-GAME-backups')
os.makedirs(bdir, exist_ok=True)
bak = os.path.join(bdir, 'Project X.html.patch86.' + datetime.datetime.now().strftime('%Y%m%d-%H%M%S') + '.bak')
shutil.copy2(path, bak)
tmp = path + '.tmp86'
with open(tmp, 'w', encoding='utf-8', newline='') as f:
    f.write(out)
os.replace(tmp, path)
print('DONE. Backup: ' + os.path.abspath(bak))
print('Next: sync_src, --check, reload. Blacksmith screen should now have a "Parts" button after Tools.')
