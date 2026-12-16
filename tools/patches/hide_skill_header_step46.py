#!/usr/bin/env python3
"""Step 46 (CSS only): hides the skill header strip (.sk: icon, name, level, XP numbers)
on every skill screen (Adventuring and all the others).
Usage (repo root): python tools/patches/hide_skill_header_step46.py "Project X.html"
Refuses unless the anchor occurs exactly once; makes .bak-hidesk; idempotent.
"""
import shutil, sys
from pathlib import Path

TAG = "/*rsk-hide-sk-v1*/"
ANCHOR = '<script id="rpg-combat-log-v1">'
CSS = TAG + "\nbody .sk{display:none!important}\n"


def main():
    if len(sys.argv) < 2:
        print('Usage: python tools/patches/hide_skill_header_step46.py "Project X.html"')
        sys.exit(1)
    p = Path(sys.argv[1])
    with open(p, encoding="utf-8", newline="") as f:
        s = f.read()
    if TAG in s:
        print("OK: already applied; nothing changed.")
        return
    block = '<style id="rsk-hide-sk-v1">' + CSS + "</style>\n"
    if "\r\n" in s:
        block = block.replace("\n", "\r\n")
    if s.count(ANCHOR) != 1:
        print(f"REFUSED: anchor expected once, found {s.count(ANCHOR)}. Nothing changed.")
        sys.exit(1)
    s = s.replace(ANCHOR, block + ANCHOR, 1)
    shutil.copy2(p, p.with_name(p.name + ".bak-hidesk"))
    with open(p, "w", encoding="utf-8", newline="") as f:
        f.write(s)
    print("OK: patched. Backup: " + p.name + ".bak-hidesk")


if __name__ == "__main__":
    main()
