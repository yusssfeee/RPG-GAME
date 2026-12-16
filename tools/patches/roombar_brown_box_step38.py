#!/usr/bin/env python3
"""Step 38 (CSS only): room bar. The outer strip disappears (no background, border, shadow, blur).
The progress track moves inside the brown box with the dungeon name; "Leave dungeon" is a separate
button of the same height. Faint contrast, no blur. Outer height is unchanged, so the arena and the
background keep their position. Needs step 36.
Usage (repo root): python tools/patches/roombar_brown_box_step38.py "Project X.html"
Refuses unless the marker occurs exactly once; makes .bak-brownbox; idempotent.
"""
import shutil, sys
from pathlib import Path

MARK = "/*rsk-frame-v1: Adventuring frames A/B/C share one size (940x430), desktop only*/"
TAG = "/*rsk-brownbox-v1"
BOX = ("box-sizing:border-box!important;height:60px!important;margin:0!important;border-radius:10px!important;"
       "background:linear-gradient(145deg,#2a2013a6,#16110aa6)!important;border:1px solid #8a7049b3!important;"
       "box-shadow:none!important;-webkit-backdrop-filter:none!important;backdrop-filter:none!important")
CSS = (TAG + ": brown box + separate leave button*/\n"
 ".rsk-rbar{background:none!important;border:0!important;box-shadow:none!important;padding:0!important;"
 "-webkit-backdrop-filter:none!important;backdrop-filter:none!important;align-items:center!important;gap:8px!important}\n"
 ".rsk-rbar .rb-main{" + BOX + ";padding:7px 12px!important;justify-content:center;gap:6px!important}\n"
 ".rsk-rbar .rb-top{background:none!important;border:0!important;box-shadow:none!important;padding:0!important;"
 "margin:0!important;min-height:0!important;height:auto!important;border-radius:0!important}\n"
 ".rsk-rbar .rb-track{height:12px!important}\n"
 ".rsk-rbar .rsk-leave{" + BOX + ";padding:0 14px!important}\n"
 ".rsk-rbar .rsk-leave:hover{filter:brightness(1.35)}\n")

def main():
    if len(sys.argv) < 2:
        print('Usage: python tools/patches/roombar_brown_box_step38.py "Project X.html"'); sys.exit(1)
    p = Path(sys.argv[1])
    with open(p, encoding="utf-8", newline="") as f:
        s = f.read()
    if TAG in s:
        print("OK: already applied; nothing changed."); return
    for name, a, want in (("marker", MARK, 1), ("step 36", "/*rsk-glassbar-v1", 1)):
        if s.count(a) != want:
            print(f"REFUSED: {name} expected once, found {s.count(a)}. Nothing changed."); sys.exit(1)
    css = CSS.replace("\n", "\r\n") if "\r\n" in s else CSS
    # step 36 CSS may sit after the marker, so add ours at the end of that same <style> block
    end = s.index("</style>", s.index("/*rsk-glassbar-v1"))
    shutil.copy2(p, p.with_name(p.name + ".bak-brownbox"))
    with open(p, "w", encoding="utf-8", newline="") as f:
        f.write(s[:end] + css + s[end:])
    print("OK: patched. Backup: " + p.name + ".bak-brownbox")

if __name__ == "__main__":
    main()
