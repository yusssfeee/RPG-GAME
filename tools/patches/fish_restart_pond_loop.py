#!/usr/bin/env python3
"""Fix: pond-fishing ripples do not come back after leaving and re-entering the Fishing tab.

Cause (READ + reproduced in a jsdom harness): the pond loop (`loop` in the pond-fishing
script, `pondLoopRaf`) stops itself when S.tab !== 'fish'. It is restarted only by clicks
inside `#tabs` and `#pane`. Navigation through the side rail / top bar is outside both, so
the loop stays stopped until the player clicks the screen.

Change: VIEWS.fish (which runs every time the fishing view is drawn) also schedules
`startPondLoop` (idempotent: it does nothing if the loop already runs).

Usage (from the repo root):  python tools/patches/fish_restart_pond_loop.py "Project X.html"
Safe: checks the NEW text first (it contains the old text), refuses unless the old text
occurs exactly once, makes a .bak-fishpond (never `git add` it), keeps line endings.
"""
import shutil, sys
from pathlib import Path

OLD = "PS={spots:[],n:0,spawnT:.3,line:null,caught:0};"
NEW = OLD + "setTimeout(startPondLoop,0);"

def main():
    if len(sys.argv) < 2:
        print('Usage: python tools/patches/fish_restart_pond_loop.py "Project X.html"'); sys.exit(1)
    p = Path(sys.argv[1])
    if not p.is_file():
        print(f"File not found: {p}"); sys.exit(1)
    with open(p, encoding="utf-8", newline="") as f:
        s = f.read()
    if NEW in s:
        print("OK: already applied; nothing changed."); return
    n = s.count(OLD)
    if n != 1:
        print(f"REFUSED: expected the target text exactly once, found {n} times. Nothing changed."); sys.exit(1)
    shutil.copy2(p, p.with_name(p.name + ".bak-fishpond"))
    with open(p, "w", encoding="utf-8", newline="") as f:
        f.write(s.replace(OLD, NEW, 1))
    print("OK: patched. Backup: " + p.name + ".bak-fishpond")

if __name__ == "__main__":
    main()
