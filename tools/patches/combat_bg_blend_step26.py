#!/usr/bin/env python3
"""Combat background fix, step 26 (CSS only).

Problem: during dungeon combat the page-wide battlefield picture (#rpg-bf-bg, z-index:-1, from
src/scripts/127-rpg-panel-extras-v1.js) is hidden behind the opaque radial-gradient background of <body>
(that script clears backgrounds from #pane up to, but NOT including, <body>). The arena's own picture is
deliberately removed by the same script, so no background was visible at all.
Fix: while body.rpg-bf is on, body is transparent (the picture shows through), and the leftover dark
vignette box of the arena (.bgs:after inside #stg) is removed so the monsters blend into the picture.
Only active in battlefield mode (body.rpg-bf); every other screen is unchanged.

Usage (repo root):  python tools/patches/combat_bg_blend_step26.py "Project X.html"
Then:               python tools/sync_src.py "Project X.html"   and   --check
Safe: refuses unless the marker occurs exactly once; makes .bak-bgblend (never `git add` it); idempotent.
"""
import shutil, sys
from pathlib import Path

MARK = "/*rsk-frame-v1: Adventuring frames A/B/C share one size (940x430), desktop only*/"
TAG = "/*rsk-bgblend-v1"
CSS = (
 TAG + ": battlefield picture visible behind the monsters*/\n"
 "body.rpg-bf{background:transparent!important}\n"
 "body.rpg-bf #stg .bgs,body.rpg-bf #stg .bgs:before,body.rpg-bf #stg .bgs:after{background:none!important;box-shadow:none!important}\n"
)

def main():
    if len(sys.argv) < 2:
        print('Usage: python tools/patches/combat_bg_blend_step26.py "Project X.html"'); sys.exit(1)
    p = Path(sys.argv[1])
    if not p.is_file():
        print(f"File not found: {p}"); sys.exit(1)
    with open(p, encoding="utf-8", newline="") as f:
        s = f.read()
    if TAG in s:
        print("OK: already applied; nothing changed."); return
    n = s.count(MARK)
    if n != 1:
        print(f"REFUSED: marker expected once, found {n}. Nothing changed."); sys.exit(1)
    css = CSS.replace("\n", "\r\n") if "\r\n" in s else CSS
    shutil.copy2(p, p.with_name(p.name + ".bak-bgblend"))
    with open(p, "w", encoding="utf-8", newline="") as f:
        f.write(s.replace(MARK, css + MARK, 1))
    print("OK: patched. Backup: " + p.name + ".bak-bgblend")

if __name__ == "__main__":
    main()
