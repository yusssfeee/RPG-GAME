#!/usr/bin/env python3
"""Step 55 (needs steps 51-54): Monster bubble gets the room-bar look (brown
gradient box, thin border, no blur, strong text shadow, darker inner boxes) and
now blocks clicks on whatever is under it, like the other panels.

Edits "Project X.html"; sync_src.py then rebuilds src/. Backup: .bak55.
Run from the repo root:  python tools/patches/combat_sidebar_step55.py
"""
import pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
HTML = ROOT / "Project X.html"
MARK = "/*sb55*/"

OLD_BG = ("background:rgba(10,18,28,.38);border:0;border-radius:18px;box-shadow:none;"
          "-webkit-backdrop-filter:blur(6px);backdrop-filter:blur(6px);"
          "text-shadow:0 1px 3px rgba(0,0,0,.85)}")
NEW_BG = ("background:linear-gradient(145deg,#2a2013a6,#16110aa6);border:1px solid #8a7049b3;"
          "border-radius:10px;box-shadow:none;-webkit-backdrop-filter:none;backdrop-filter:none;"
          "text-shadow:0 1px 2px #000,0 0 6px #000,0 0 14px #000b}"
          "','#rcp-mon .rmp-st div,#rcp-mon .rmp-art{background:rgba(0,0,0,.28)}/*sb55*/")

EDITS = [
    (OLD_BG, NEW_BG),
    ("flex:none;pointer-events:none';", "flex:none;pointer-events:auto';"),
]


def main():
    if not HTML.exists():
        sys.exit(f"missing file: {HTML}")
    text = HTML.read_bytes().decode("utf-8")
    if MARK in text:
        print("skip: step 55 already applied")
        return
    if "/*sb54*/" not in text:
        print("ABORT: step 54 is not applied (marker /*sb54*/ missing)")
        sys.exit(1)
    nl = "\r\n" if "\r\n" in text else "\n"
    out = text
    for old, new in EDITS:
        n = out.count(old)
        if n != 1:
            print(f"ABORT: anchor found {n} times (need 1): {old[:70]}...")
            sys.exit(1)
        out = out.replace(old, new.replace("\r\n", "\n").replace("\n", nl))
    bak = HTML.with_suffix(HTML.suffix + ".bak55")
    if not bak.exists():
        bak.write_bytes(text.encode("utf-8"))
    HTML.write_bytes(out.encode("utf-8"))
    print(f"patched {HTML.name} (backup: {bak.name})")


if __name__ == "__main__":
    main()
