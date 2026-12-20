#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Patch 80 - Crafter skill shell (data layer + placeholder screen + bottom-bar entry).
Run from the project folder:  python tools\\patches\\patch_80_crafter_shell.py
Optional:  --dry  (verify anchors only, write nothing)   --file "path\\to\\Project X.html"
Stops without touching anything if any anchor is missing or ambiguous.
"""
import os, sys, shutil, datetime

ICON = 'spr:hammer2'   # placeholder icon (same as Carpenter); change here later
args = sys.argv[1:]
dry = '--dry' in args
path = 'Project X.html'
if '--file' in args:
    path = args[args.index('--file') + 1]

with open(path, 'r', encoding='utf-8', newline='') as f:
    src = f.read()
nl = '\r\n' if '\r\n' in src else '\n'

# ---- anchors -------------------------------------------------------------
A1 = "SKI.cook=['spr:basket'];SKI.carp=['spr:hammer2'];"
A2 = "['trade','wagon','Trading','trade'],"
A3 = "const xpKeyMap={farm:'farm',fish:'fish',barn:'barn',mine:'mine',wood:'wood',combat:'fight',trade:'trade'};"

c1, c2, c3 = src.count(A1), src.count(A2), src.count(A3)
print('anchor counts  A1(skill registry)=%d  A2(bottom bar item)=%d  A3(xpKeyMap)=%d' % (c1, c2, c3))
if c1 != 1 or c2 < 1 or c3 < 1:
    print('STOP: anchors not found as expected (A1 must be exactly 1, A2/A3 at least 1). Nothing was changed.')
    sys.exit(1)
if "SKN.craft=" in src or "'craft','" in src:
    print('STOP: Crafter already appears to be registered. Nothing was changed.')
    sys.exit(1)

# ---- replacements --------------------------------------------------------
block = (
    A1 + nl +
    "/*patch80-crafter-shell*/" + nl +
    "try{['craft'].forEach(k=>{if(!SK.includes(k))SK.push(k);if(S.xp[k]==null)S.xp[k]=0});" + nl +
    "SKN.craft='Crafter';SKI.craft=['" + ICON + "'];" + nl +
    "VIEWS.craft=()=>skillBar('craft')+'<div class=\"card2\"><b>Crafter</b><br><small>Coming soon: assemble components into finished gear.</small></div>'}" + nl +
    "catch(e){console.error('patch80 crafter shell:',e)}"
)
out = src.replace(A1, block, 1)
out = out.replace(A2, A2 + nl + "    ['craft','" + ICON + "','Crafter','craft'],")
out = out.replace(A3, A3.replace("trade:'trade'};", "trade:'trade',craft:'craft'};"))

if dry:
    print('DRY RUN OK: all anchors verified, nothing written.')
    sys.exit(0)

# ---- backup outside the repo, then atomic write --------------------------
bdir = os.path.join(os.path.dirname(os.path.abspath(path)), '..', 'RPG-GAME-backups')
os.makedirs(bdir, exist_ok=True)
stamp = datetime.datetime.now().strftime('%Y%m%d-%H%M%S')
bak = os.path.join(bdir, 'Project X.html.patch80.' + stamp + '.bak')
shutil.copy2(path, bak)
tmp = path + '.tmp80'
with open(tmp, 'w', encoding='utf-8', newline='') as f:
    f.write(out)
os.replace(tmp, path)
print('DONE. Backup: ' + os.path.abspath(bak))
print('Next: sync_src, then --check, then test (Crafter button in the bottom bar next to Trading).')
