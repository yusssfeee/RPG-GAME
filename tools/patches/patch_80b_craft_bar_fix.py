#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Patch 80b - add the Crafter button to the ACTIVE bottom bar
(script rpg-custom-bottom-and-progress-sidebar). Run after patch 80.
Usage:  python tools\\patches\\patch_80b_craft_bar_fix.py [--dry] [--file "Project X.html"]
"""
import os, sys, shutil, datetime

ICON = 'spr:hammer2'   # same placeholder icon as patch 80
args = sys.argv[1:]
dry = '--dry' in args
path = args[args.index('--file') + 1] if '--file' in args else 'Project X.html'

with open(path, 'r', encoding='utf-8', newline='') as f:
    src = f.read()
nl = '\r\n' if '\r\n' in src else '\n'

A = "['trade','wagon','Trading'],"
c = src.count(A)
print('anchor count (active bar list) = %d' % c)
if c != 1:
    print('STOP: expected exactly 1 anchor. Nothing was changed.')
    sys.exit(1)
if "patch80-crafter-shell" not in src:
    print('STOP: patch 80 is not applied yet. Nothing was changed.')
    sys.exit(1)
if "['craft','" + ICON + "','Crafter']," in src:
    print('STOP: Crafter is already in the active bar. Nothing was changed.')
    sys.exit(1)

out = src.replace(A, A + nl + "    ['craft','" + ICON + "','Crafter'],", 1)

if dry:
    print('DRY RUN OK: nothing written.')
    sys.exit(0)

bdir = os.path.join(os.path.dirname(os.path.abspath(path)), '..', 'RPG-GAME-backups')
os.makedirs(bdir, exist_ok=True)
bak = os.path.join(bdir, 'Project X.html.patch80b.' + datetime.datetime.now().strftime('%Y%m%d-%H%M%S') + '.bak')
shutil.copy2(path, bak)
tmp = path + '.tmp80b'
with open(tmp, 'w', encoding='utf-8', newline='') as f:
    f.write(out)
os.replace(tmp, path)
print('DONE. Backup: ' + os.path.abspath(bak))
print('Next: sync_src, then --check, then reload the game: Crafter should appear after Trading in the bottom bar.')
