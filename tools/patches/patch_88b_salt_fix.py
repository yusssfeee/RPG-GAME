#!/usr/bin/env python3
"""Patch 88b - Rock Salt wiring fix.
The game now mines with the "mine-expedition-v7" system (one resource per depth), so salt must be rolled in
rollResource() and drawn by oreArt(). Also makes sure fishing can drop salt.
Standalone: needs Patch 87 only. Run from the project folder:
  python tools\\patches\\patch_88b_salt_fix.py
Every anchor must be found exactly once, otherwise nothing changes. Backup is saved outside the repo."""
import sys, os, shutil, datetime

MARK = '/*patch88b-salt*/'
END87 = "})()}catch(e){console.error('patch87 carp parts:',e)}"

SALT_ART = r"""const oreArt=id=>{/*patch88b-salt*/if(id==='salt'){const cube=(tx,ty,s)=>'<g transform="translate('+tx+' '+ty+') scale('+s+')" stroke="#fff8" stroke-width="'+(2/s)+'" stroke-linejoin="round"><path d="M70 28 100 44 70 60 40 44Z" fill="#ffffff"/><path d="M40 44 70 60 70 96 40 80Z" fill="#efe6df"/><path d="M70 60 100 44 100 80 70 96Z" fill="#c4aca8"/><path d="M46 62 62 70" stroke="#e8a8a0" stroke-width="2.5" fill="none"/></g>';return '<svg viewBox="0 0 140 120" aria-label="salt ore"><defs><linearGradient id="oreSpecsalt" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#ffffff"/><stop offset=".5" stop-color="#f1e9e2"/><stop offset="1" stop-color="#bfa6a2"/></linearGradient></defs><ellipse cx="70" cy="105" rx="48" ry="8" fill="#0008"/>'+cube(0,0,1)+cube(4,52,.55)+cube(84,58,.5)+'<path d="M108 20l3 8 8 3-8 3-3 8-3-8-8-3 8-3z" fill="#fff"/></svg>'}const p={"""

EDITS = [
 ("if(Math.random()<.08)id='agem';const vein=",
  "if(Math.random()<.08)id='agem';else if(Math.random()<.12)id='salt';const vein="),
 ("obsidian:10,agem:8}[id]||5", "obsidian:10,agem:8,salt:4}[id]||5"),
 ("const oreArt=id=>{const p={", SALT_ART),
 ("agem:1,stone:1,tin:1}", "agem:1,stone:1,tin:1,salt:1}"),
]
FISH_OLD = "function fishBonus(){const z=S.fz||0,r=Math.random();"
FISH_NEW = r"""function fishBonus(){const z=S.fz||0,r=Math.random();if(Math.random()<.04+.015*z){const q=Math.random()<.35?2:1;S.inv.salt=inv('salt')+q;toast('<b style="color:#f2f0ea">Rock Salt</b> \u00d7'+q+' <small>washed up</small>','bonus','#f2f0ea')}"""

JS = r'''/*patch88b-salt-material*/
try{if(typeof addMat==='function')addMat('salt','Rock Salt','ore','#f4f1ea',6)}catch(e){console.error('patch88b salt:',e)}'''

def main():
    path = sys.argv[1] if len(sys.argv) > 1 else 'Project X.html'
    if not os.path.isfile(path):
        print('ERROR: file not found:', path); return 1
    with open(path, 'r', encoding='utf-8', newline='') as f:
        s = f.read()
    if MARK in s:
        print('Already applied (marker found). Nothing changed.'); return 0
    for old, _ in EDITS + [(END87, None)]:
        n = s.count(old)
        if n != 1:
            print('ERROR: anchor found %d times (expected 1): %s... Nothing changed.' % (n, old[:50])); return 1
    out = s
    for old, new in EDITS:
        out = out.replace(old, new, 1)
    if 'Rock Salt</b>' not in out:                      # fishing drop (skipped if Patch 88 already added it)
        if out.count(FISH_OLD) != 1:
            print('ERROR: fishBonus anchor not unique. Nothing changed.'); return 1
        out = out.replace(FISH_OLD, FISH_NEW, 1)
    idx = out.index(END87) + len(END87)
    nl = '\r\n' if out[idx:idx+2] == '\r\n' else '\n'
    out = out[:idx] + nl + JS.replace('\n', nl) + out[idx:]
    bdir = os.path.join(os.path.dirname(os.path.abspath(path)), '..', 'RPG-GAME-backups')
    os.makedirs(bdir, exist_ok=True)
    bk = os.path.join(bdir, 'Project X.before88b.%s.html' % datetime.datetime.now().strftime('%Y%m%d-%H%M%S'))
    shutil.copy2(path, bk)
    with open(path, 'w', encoding='utf-8', newline='') as f:
        f.write(out)
    with open(path, 'r', encoding='utf-8', newline='') as f:
        chk = f.read()
    if chk.count(MARK) != 1 or chk.count("id='salt'") < 1 or chk.count('Rock Salt</b>') != 1:
        shutil.copy2(bk, path); print('ERROR: verification failed, restored backup.'); return 1
    print('Patch 88b applied. Backup:', os.path.normpath(bk))
    return 0

if __name__ == '__main__':
    sys.exit(main())
