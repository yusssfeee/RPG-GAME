#!/usr/bin/env python3
"""Step 45 (CSS only, independent of step 44):
 - removes the green XP bar (.bar2) inside the skill header strip on every skill screen (name, level and XP numbers stay)
 - raises the dungeon room bar a little
 - halo behind the room bar becomes a soft blurred ellipse with no visible edges
Usage (repo root): python tools/patches/skillbar_roombar_halo_step45.py "Project X.html"
Refuses unless the anchor occurs exactly once; makes .bak-skillbar; idempotent.
"""
import shutil, sys
from pathlib import Path

TAG = "/*rsk-trail-v3*/"
ANCHOR = '<script id="rpg-combat-log-v1">'
CSS = TAG + """
.sk>.bar2{display:none!important}
.sk{display:flex!important;align-items:center;gap:14px}
.sk small{text-align:left}
body .rsk-trail{top:-4px!important;background:none!important}
body .rsk-trail::before{content:"";position:absolute;inset:-22px -3%;z-index:-1;pointer-events:none;
 background:radial-gradient(ellipse closest-side,rgba(7,16,31,.66) 0%,rgba(7,16,31,.42) 45%,rgba(7,16,31,.14) 75%,rgba(7,16,31,0) 100%);
 -webkit-filter:blur(10px);filter:blur(10px)}
"""

def main():
    if len(sys.argv) < 2:
        print('Usage: python tools/patches/skillbar_roombar_halo_step45.py "Project X.html"'); sys.exit(1)
    p = Path(sys.argv[1])
    with open(p, encoding="utf-8", newline="") as f:
        s = f.read()
    if TAG in s:
        print("OK: already applied; nothing changed."); return
    crlf = "\r\n" in s
    block = '<style id="rsk-trail-v3">' + CSS + "</style>\n"
    if crlf:
        block = block.replace("\n", "\r\n")
    if s.count(ANCHOR) != 1:
        print(f"REFUSED: anchor expected once, found {s.count(ANCHOR)}. Nothing changed."); sys.exit(1)
    s = s.replace(ANCHOR, block + ANCHOR, 1)
    shutil.copy2(p, p.with_name(p.name + ".bak-skillbar"))
    with open(p, "w", encoding="utf-8", newline="") as f:
        f.write(s)
    print("OK: patched. Backup: " + p.name + ".bak-skillbar")

if __name__ == "__main__":
    main()
