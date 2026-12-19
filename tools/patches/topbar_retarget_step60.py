#!/usr/bin/env python3
r"""Step 60 (run after step 59): retargets the ornate frame to the REAL visible top bar, div#rsk-top (buttons .rt-chip, active .on).
 Step 59 aimed at the hidden <nav>. This replaces step 59's injected CSS block (same id, still injected from an existing
 script block, so the number of blocks does not change and tools/sync_src.py keeps working).
 The frame is drawn by #rsk-top::before BEHIND the buttons (z-index:-1), so layout and clicks are untouched.
 Chips lose their grey boxes; hover/active get a soft blue glow.
Usage (repo root): python tools/patches/topbar_retarget_step60.py "Project X.html"
Then: python tools/sync_src.py "Project X.html"   and   python tools/sync_src.py "Project X.html" --check
Refuses unless the frame image exists and the anchors occur exactly once; makes .bak-retarget; idempotent."""
import shutil, sys
from pathlib import Path

V2 = "/*rsk-nav-v2*/"
V1 = "/*rsk-nav-v1*/"
END = "document.head.appendChild(s)})();\n"
ANCHOR = "function rskRuneSvg(){"
JS = r'''/*rsk-nav-v2*/
(function(){if(document.getElementById('rsk-nav-v1'))return;var s=document.createElement('style');s.id='rsk-nav-v1';
s.textContent='#rsk-top::before{content:"";position:absolute;left:0;top:0;right:0;bottom:0;z-index:-1;pointer-events:none;box-sizing:border-box;border:6px solid transparent;border-image:url(RPG_Pixel_Art_Assets/ui/panel_frame.png) 232 / 36px / 0 stretch}'
+'#rsk-top .rt-chip{background:transparent!important;border-color:transparent!important;box-shadow:none!important;text-shadow:0 1px 3px #000;transition:filter .2s}'
+'#rsk-top .rt-chip:hover{filter:drop-shadow(0 0 5px rgba(120,210,255,.7))}'
+'#rsk-top .rt-chip.on{filter:drop-shadow(0 0 7px rgba(120,210,255,.95));box-shadow:inset 0 -2px 0 #6fd0ff!important}';
document.head.appendChild(s)})();
'''

def main():
    if len(sys.argv) < 2:
        print('Usage: python tools/patches/topbar_retarget_step60.py "Project X.html"'); sys.exit(1)
    p = Path(sys.argv[1])
    with open(p, encoding="utf-8", newline="") as f:
        s = f.read()
    if V2 in s:
        print("OK: already applied; nothing changed."); return
    img = p.parent / "RPG_Pixel_Art_Assets" / "ui" / "panel_frame.png"
    if not img.exists():
        print("REFUSED: missing " + str(img) + ". Nothing changed."); sys.exit(1)
    n1 = s.count(V1)
    if n1 == 1:
        i = s.index(V1)
        j = s.find(END, i)
        if j < 0:
            print("REFUSED: end of the step-59 block not found. Nothing changed."); sys.exit(1)
        out = s[:i] + JS + s[j + len(END):]
    elif n1 == 0:
        if s.count(ANCHOR) != 1:
            print(f"REFUSED: anchor expected once, found {s.count(ANCHOR)}. Nothing changed."); sys.exit(1)
        out = s.replace(ANCHOR, JS + ANCHOR, 1)
    else:
        print(f"REFUSED: step-59 marker found {n1} times. Nothing changed."); sys.exit(1)
    shutil.copy2(p, p.with_name(p.name + ".bak-retarget"))
    with open(p, "w", encoding="utf-8", newline="") as f:
        f.write(out)
    print("OK: patched. Backup: " + p.name + ".bak-retarget")

if __name__ == "__main__":
    main()
