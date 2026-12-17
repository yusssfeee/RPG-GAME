#!/usr/bin/env python3
"""Step 56 (needs steps 51-55): Monster bubble.
- Fixes the 8px drop: '.rcp-win.open~.rcp-win.open{margin-top:8px}' hit the fixed bubble.
- No border; edges fade out (feathered mask); a bit more inner padding so text stays clear of the fade.

Edits "Project X.html"; sync_src.py then rebuilds src/. Backup: .bak56.
Run from the repo root:  python tools/patches/combat_sidebar_step56.py
"""
import pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
HTML = ROOT / "Project X.html"
MARK = "/*sb56*/"

OLD = ("border:1px solid #8a7049b3;border-radius:10px;box-shadow:none;"
       "-webkit-backdrop-filter:none;backdrop-filter:none;"
       "text-shadow:0 1px 2px #000,0 0 6px #000,0 0 14px #000b}")
NEW = ("border:0;border-radius:10px;box-shadow:none;"
       "-webkit-backdrop-filter:none;backdrop-filter:none;"
       "text-shadow:0 1px 2px #000,0 0 6px #000,0 0 14px #000b;"
       "-webkit-mask-image:linear-gradient(90deg,transparent 0,#000 18px,#000 calc(100% - 18px),transparent 100%),"
       "linear-gradient(180deg,transparent 0,#000 14px,#000 calc(100% - 14px),transparent 100%);"
       "-webkit-mask-composite:source-in;mask-composite:intersect}"
       "','#rcp-mon{margin-top:0!important}"
       "','#rcp-mon .rcp-head{padding:12px 18px 4px}"
       "','#rcp-mon .rcp-panes{padding:8px 18px 14px}/*sb56*/")

EDITS = [(OLD, NEW)]


def main():
    if not HTML.exists():
        sys.exit(f"missing file: {HTML}")
    text = HTML.read_bytes().decode("utf-8")
    if MARK in text:
        print("skip: step 56 already applied")
        return
    if "/*sb55*/" not in text:
        print("ABORT: step 55 is not applied (marker /*sb55*/ missing)")
        sys.exit(1)
    nl = "\r\n" if "\r\n" in text else "\n"
    out = text
    for old, new in EDITS:
        n = out.count(old)
        if n != 1:
            print(f"ABORT: anchor found {n} times (need 1): {old[:70]}...")
            sys.exit(1)
        out = out.replace(old, new.replace("\r\n", "\n").replace("\n", nl))
    bak = HTML.with_suffix(HTML.suffix + ".bak56")
    if not bak.exists():
        bak.write_bytes(text.encode("utf-8"))
    HTML.write_bytes(out.encode("utf-8"))
    print(f"patched {HTML.name} (backup: {bak.name})")


if __name__ == "__main__":
    main()
