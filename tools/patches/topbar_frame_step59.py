#!/usr/bin/env python3
r"""Step 59 (v2, no new <style> block): the top tab bar (<nav><div id="tabs">) gets the ornate glass frame.
 The CSS is injected at runtime from an EXISTING script block (same trick as step 58), so the number of
 script/style blocks stays the same and tools/sync_src.py keeps working.
 Uses RPG_Pixel_Art_Assets/ui/panel_frame.png as a 9-slice border-image (slice 232, drawn 36px wide),
 a dark blue glass background in CSS, transparent tab buttons, a soft glow on the active tab.
Usage (repo root): python tools/patches/topbar_frame_step59.py "Project X.html"
Then: python tools/sync_src.py "Project X.html"   and   python tools/sync_src.py "Project X.html" --check
Refuses unless the frame image exists and the anchor occurs exactly once; makes .bak-topbar; idempotent."""
import shutil, sys
from pathlib import Path

MARK = "s.id='rsk-nav-v1'"
OLD = 'id="rsk-nav-v1"'   # the first (rejected) version added a <style> block with this id
ANCHOR = "function rskRuneSvg(){"
JS = (
 "/*rsk-nav-v1*/\n"
 "(function(){if(document.getElementById('rsk-nav-v1'))return;var s=document.createElement('style');s.id='rsk-nav-v1';\n"
 "s.textContent='nav:has(>#tabs){border:6px solid transparent;border-image:url(RPG_Pixel_Art_Assets/ui/panel_frame.png) 232 / 36px / 0 stretch;background:linear-gradient(180deg,rgba(16,40,66,.94),rgba(8,22,40,.96));box-sizing:border-box;padding:2px 22px}'\n"
 "+'nav:has(>#tabs) #tabs button{background:transparent;border-color:transparent;box-shadow:none;color:#cfe6ff;text-shadow:0 1px 3px #000;transition:filter .2s,color .2s}'\n"
 "+'nav:has(>#tabs) #tabs button:hover{color:#fff;filter:drop-shadow(0 0 5px rgba(120,210,255,.7))}'\n"
 "+'nav:has(>#tabs) #tabs button.on{color:#fff;filter:drop-shadow(0 0 7px rgba(120,210,255,.95));box-shadow:inset 0 -2px 0 #6fd0ff}';\n"
 "document.head.appendChild(s)})();\n"
)

def main():
    if len(sys.argv) < 2:
        print('Usage: python tools/patches/topbar_frame_step59.py "Project X.html"'); sys.exit(1)
    p = Path(sys.argv[1])
    with open(p, encoding="utf-8", newline="") as f:
        s = f.read()
    if MARK in s:
        print("OK: already applied; nothing changed."); return
    if OLD in s:
        print('REFUSED: the first version of step 59 is still in the file. Restore it first: Copy-Item "Project X.html.bak-topbar" "Project X.html" -Force. Nothing changed.'); sys.exit(1)
    img = p.parent / "RPG_Pixel_Art_Assets" / "ui" / "panel_frame.png"
    if not img.exists():
        print("REFUSED: missing " + str(img) + ". Nothing changed."); sys.exit(1)
    if s.count(ANCHOR) != 1:
        print(f"REFUSED: anchor expected once, found {s.count(ANCHOR)}. Nothing changed."); sys.exit(1)
    s = s.replace(ANCHOR, JS + ANCHOR, 1)
    shutil.copy2(p, p.with_name(p.name + ".bak-topbar"))
    with open(p, "w", encoding="utf-8", newline="") as f:
        f.write(s)
    print("OK: patched. Backup: " + p.name + ".bak-topbar")

if __name__ == "__main__":
    main()
