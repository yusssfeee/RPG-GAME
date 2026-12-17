#!/usr/bin/env python3
"""Step 57 (needs steps 51-56): Monster bubble background = the Stats/Character
window background (rgba(10,18,28,.95)); inner boxes back to their original dark
blue; heavy text shadow removed. Border stays off, edges stay faded.

Edits "Project X.html"; sync_src.py then rebuilds src/. Backup: .bak57.
Run from the repo root:  python tools/patches/combat_sidebar_step57.py
"""
import pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
HTML = ROOT / "Project X.html"
MARK = "/*sb57*/"

EDITS = [
    ("#rcp-mon .rcp-body{height:auto;background:linear-gradient(145deg,#2a2013a6,#16110aa6);border:0;",
     "#rcp-mon .rcp-body{height:auto;background:rgba(10,18,28,.95);border:0;"),
    ("text-shadow:0 1px 2px #000,0 0 6px #000,0 0 14px #000b;-webkit-mask-image",
     "text-shadow:none;-webkit-mask-image"),
    ("#rcp-mon .rmp-st div,#rcp-mon .rmp-art{background:rgba(0,0,0,.28)}",
     "#rcp-mon .rmp-st div{background:#132238}','#rcp-mon .rmp-art{background:#0b1522}/*sb57*/"),
]


def main():
    if not HTML.exists():
        sys.exit(f"missing file: {HTML}")
    text = HTML.read_bytes().decode("utf-8")
    if MARK in text:
        print("skip: step 57 already applied")
        return
    if "/*sb56*/" not in text:
        print("ABORT: step 56 is not applied (marker /*sb56*/ missing)")
        sys.exit(1)
    nl = "\r\n" if "\r\n" in text else "\n"
    out = text
    for old, new in EDITS:
        n = out.count(old)
        if n != 1:
            print(f"ABORT: anchor found {n} times (need 1): {old[:70]}...")
            sys.exit(1)
        out = out.replace(old, new.replace("\r\n", "\n").replace("\n", nl))
    bak = HTML.with_suffix(HTML.suffix + ".bak57")
    if not bak.exists():
        bak.write_bytes(text.encode("utf-8"))
    HTML.write_bytes(out.encode("utf-8"))
    print(f"patched {HTML.name} (backup: {bak.name})")


if __name__ == "__main__":
    main()
