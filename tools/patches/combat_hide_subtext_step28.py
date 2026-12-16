#!/usr/bin/env python3
"""Step 28 (CSS only): hide the faint lines under the arena in combat (status, ATK/DEF/CRIT, potion
effects). Elements stay in the DOM so upd() keeps writing to them.
Usage (repo root): python tools/patches/combat_hide_subtext_step28.py "Project X.html"
Refuses unless the marker occurs exactly once; makes .bak-subtext; idempotent.
"""
import shutil, sys
from pathlib import Path

MARK = "/*rsk-frame-v1: Adventuring frames A/B/C share one size (940x430), desktop only*/"
TAG = "/*rsk-subtext-v1"
CSS = TAG + ": no text under the arena in combat*/\n#pane #st,#pane #st+p.h,#pane #bf{display:none!important}\n"

def main():
    if len(sys.argv) < 2:
        print('Usage: python tools/patches/combat_hide_subtext_step28.py "Project X.html"'); sys.exit(1)
    p = Path(sys.argv[1])
    with open(p, encoding="utf-8", newline="") as f:
        s = f.read()
    if TAG in s:
        print("OK: already applied; nothing changed."); return
    if s.count(MARK) != 1:
        print(f"REFUSED: marker expected once, found {s.count(MARK)}. Nothing changed."); sys.exit(1)
    css = CSS.replace("\n", "\r\n") if "\r\n" in s else CSS
    shutil.copy2(p, p.with_name(p.name + ".bak-subtext"))
    with open(p, "w", encoding="utf-8", newline="") as f:
        f.write(s.replace(MARK, css + MARK, 1))
    print("OK: patched. Backup: " + p.name + ".bak-subtext")

if __name__ == "__main__":
    main()
