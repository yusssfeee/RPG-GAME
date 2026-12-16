#!/usr/bin/env python3
"""Step 27: desktop room bar floats over the top of the arena (screen B), so #stg sits where it does
in combat (C); battlefield background no longer moves when the page scrolls.
Usage (repo root): python tools/patches/screen_b_float_bg_fixed_step27.py "Project X.html"
Needs steps 25 and 26. Refuses unless each anchor occurs exactly once; makes .bak-float; idempotent.
"""
import shutil, sys
from pathlib import Path

MARK = "/*rsk-frame-v1: Adventuring frames A/B/C share one size (940x430), desktop only*/"
TAG = "/*rsk-roomfloat-v1"
CSS = (TAG + ": bar floats over the arena, desktop only*/\n"
       "@media (min-width:901px){.rsk-rbar{position:relative;z-index:6;top:8px;height:90px;"
       "width:calc(100% - 16px);margin:0 auto -98px}}\n")
OLD = "ty=r.top+r.height*.66}"
NEW = "ty=r.top+(window.scrollY||0)+r.height*.66}"

def main():
    if len(sys.argv) < 2:
        print('Usage: python tools/patches/screen_b_float_bg_fixed_step27.py "Project X.html"'); sys.exit(1)
    p = Path(sys.argv[1])
    with open(p, encoding="utf-8", newline="") as f:
        s = f.read()
    if TAG in s:
        print("OK: already applied; nothing changed."); return
    for name, a in (("CSS marker (step 25/26 file)", MARK), ("place() anchor", OLD),
                    ("step 25", "/*rsk-roombar-v1")):
        if s.count(a) != 1:
            print(f"REFUSED: {name} expected once, found {s.count(a)}. Nothing changed."); sys.exit(1)
    css = CSS.replace("\n", "\r\n") if "\r\n" in s else CSS
    shutil.copy2(p, p.with_name(p.name + ".bak-float"))
    with open(p, "w", encoding="utf-8", newline="") as f:
        f.write(s.replace(OLD, NEW, 1).replace(MARK, css + MARK, 1))
    print("OK: patched. Backup: " + p.name + ".bak-float")

if __name__ == "__main__":
    main()
