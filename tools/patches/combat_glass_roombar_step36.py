#!/usr/bin/env python3
"""Step 36 (CSS only): room bar on screen B becomes light glass (translucent + blur) so it blends with the
battlefield picture instead of a dark box. Text gets a soft shadow to stay readable.
Usage (repo root): python tools/patches/combat_glass_roombar_step36.py "Project X.html"
Refuses unless the marker occurs exactly once; makes .bak-glassbar; idempotent.
"""
import shutil, sys
from pathlib import Path

MARK = "/*rsk-frame-v1: Adventuring frames A/B/C share one size (940x430), desktop only*/"
TAG = "/*rsk-glassbar-v1"
CSS = (
    TAG + ": room bar = light glass over the battlefield*/\n"
    ".rsk-rbar{background:linear-gradient(180deg,#0b101c4d,#0b101c2e);border:1px solid #ffffff26;"
    "-webkit-backdrop-filter:blur(6px) saturate(1.15);backdrop-filter:blur(6px) saturate(1.15);"
    "box-shadow:0 4px 18px #00000033,inset 0 1px 0 #ffffff1f;text-shadow:0 1px 3px #000000cc}\n"
    ".rsk-rbar .rb-track{background:#00000040;border-color:#ffffff2e}\n"
    ".rsk-leave{background:#0000002e;border:1px solid #ffffff2e;-webkit-backdrop-filter:blur(4px);backdrop-filter:blur(4px);text-shadow:0 1px 3px #000000cc}\n"
    ".rsk-leave:hover{background:#ffffff26}\n"
)

def main():
    if len(sys.argv) < 2:
        print('Usage: python tools/patches/combat_glass_roombar_step36.py "Project X.html"'); sys.exit(1)
    p = Path(sys.argv[1])
    with open(p, encoding="utf-8", newline="") as f:
        s = f.read()
    if TAG in s:
        print("OK: already applied; nothing changed."); return
    if s.count(MARK) != 1:
        print(f"REFUSED: marker expected once, found {s.count(MARK)}. Nothing changed."); sys.exit(1)
    css = CSS.replace("\n", "\r\n") if "\r\n" in s else CSS
    shutil.copy2(p, p.with_name(p.name + ".bak-glassbar"))
    with open(p, "w", encoding="utf-8", newline="") as f:
        f.write(s.replace(MARK, css + MARK, 1))
    print("OK: patched. Backup: " + p.name + ".bak-glassbar")

if __name__ == "__main__":
    main()
