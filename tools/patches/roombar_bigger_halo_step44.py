#!/usr/bin/env python3
"""Step 44: dungeon room bar (.rsk-trail) - bigger and easier to read.
 - larger dungeon name + "Room N of M" (same font, name 21px / room 14px)
 - slightly taller bar, bigger room nodes and progress line
 - softer wide halo behind the bar (blends into the cave picture) + stronger text shadow
Usage (repo root): python tools/patches/roombar_bigger_halo_step44.py "Project X.html"
CSS only. Refuses unless the anchor occurs exactly once; makes .bak-roombar; idempotent.
"""
import shutil, sys
from pathlib import Path

TAG = "/*rsk-trail-v2*/"
ANCHOR = '<script id="rpg-combat-log-v1">'
CSS = TAG + """
body .rsk-trail{height:104px!important;margin:0 auto -112px!important;
 background:radial-gradient(ellipse 64% 80% at 50% 46%,rgba(7,16,31,.78) 0%,rgba(7,16,31,.5) 55%,rgba(7,16,31,0) 100%)!important;
 text-shadow:0 1px 2px #000,0 0 6px #000,0 0 14px #000b!important}
body .rsk-trail .tr-name{font-size:21px!important;font-weight:800!important;letter-spacing:.3px;line-height:1.2!important}
body .rsk-trail .tr-sub{font-size:14px!important;font-weight:600!important;opacity:1!important;color:#f3e3bd;line-height:1.3!important}
body .rsk-trail .tr-road{height:46px!important}
body .rsk-trail .tr-line,body .rsk-trail .tr-fill{top:20px!important;height:5px!important}
body .rsk-trail .tn{width:28px!important;height:28px!important}
body .rsk-trail .tn.big{width:35px!important;height:35px!important}
body .rsk-trail .tn svg{width:16px!important;height:16px!important}
body .rsk-trail .tn.big svg{width:21px!important;height:21px!important}
body .rsk-trail .tr-leave{font-size:14px!important;padding:9px 14px!important}
"""

def main():
    if len(sys.argv) < 2:
        print('Usage: python tools/patches/roombar_bigger_halo_step44.py "Project X.html"'); sys.exit(1)
    p = Path(sys.argv[1])
    with open(p, encoding="utf-8", newline="") as f:
        s = f.read()
    if TAG in s:
        print("OK: already applied; nothing changed."); return
    crlf = "\r\n" in s
    block = "<style id=\"rsk-trail-v2\">" + CSS + "</style>\n"
    if crlf:
        block = block.replace("\n", "\r\n")
    if s.count(ANCHOR) != 1:
        print(f"REFUSED: anchor expected once, found {s.count(ANCHOR)}. Nothing changed."); sys.exit(1)
    s = s.replace(ANCHOR, block + ANCHOR, 1)
    shutil.copy2(p, p.with_name(p.name + ".bak-roombar"))
    with open(p, "w", encoding="utf-8", newline="") as f:
        f.write(s)
    print("OK: patched. Backup: " + p.name + ".bak-roombar")

if __name__ == "__main__":
    main()
