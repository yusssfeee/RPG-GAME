#!/usr/bin/env python3
"""Step 53 (needs steps 51 and 52): right bar icons back to their original size
(68px high, 93px wide) while staying one column; Gold uses the line coin icon
from the bag (same paths as gear_step16's COIN).

Edits "Project X.html"; sync_src.py then rebuilds src/. Backup: .bak53.
Run from the repo root:  python tools/patches/combat_sidebar_step53.py
"""
import pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
HTML = ROOT / "Project X.html"
MARK = "/*sb53*/"

COIN_SVG = (
    '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" '
    'stroke-linecap="round" stroke-linejoin="round">'
    '<circle cx="12" cy="12" r="9"/><path d="M12 6.5v11"/>'
    '<path d="M14.8 9.5c0-1.6-5.6-1.6-5.6 0 0 2.5 5.6 1.2 5.6 3.6 0 1.7-5.6 1.7-5.6 0"/></svg>'
)

OLD_WALLET = ("var wallet=mkDiv('rsk-wallet');wallet.appendChild(coin);"
              "wallet.appendChild(gear);topBar.appendChild(wallet);")
NEW_WALLET = (OLD_WALLET + "/*sb53*/var ci=coin.querySelector('i');if(ci)ci.innerHTML='" + COIN_SVG + "';")

EDITS = [
    ("'html body #rsk-right .rt-chip{height:64px}',", ""),
    ("'html body #rsk-right{width:112px!important;padding:6px!important;gap:6px!important}',",
     "'html body #rsk-right{width:109px!important}',"),
    ("'html body #rsk-wallet #rsk-coin i{flex:0 0 20px;width:20px;height:20px;box-shadow:0 0 5px rgba(255,200,80,.45)}',",
     "'html body #rsk-wallet #rsk-coin i{flex:0 0 20px;width:20px;height:20px;display:flex;background:none;border:0;border-radius:0;box-shadow:none;color:#f5c451;filter:drop-shadow(0 0 3px rgba(255,200,80,.45))}',"
     "'html body #rsk-wallet #rsk-coin i svg{width:100%;height:100%;display:block}',"),
    (OLD_WALLET, NEW_WALLET),
]


def main():
    if not HTML.exists():
        sys.exit(f"missing file: {HTML}")
    text = HTML.read_bytes().decode("utf-8")
    if MARK in text:
        print("skip: step 53 already applied")
        return
    if "/*sb52*/" not in text:
        print("ABORT: step 52 is not applied (marker /*sb52*/ missing)")
        sys.exit(1)
    nl = "\r\n" if "\r\n" in text else "\n"
    out = text
    for old, new in EDITS:
        n = out.count(old)
        if n != 1:
            print(f"ABORT: anchor found {n} times (need 1): {old[:70]}...")
            sys.exit(1)
        out = out.replace(old, new.replace("\r\n", "\n").replace("\n", nl))
    bak = HTML.with_suffix(HTML.suffix + ".bak53")
    if not bak.exists():
        bak.write_bytes(text.encode("utf-8"))
    HTML.write_bytes(out.encode("utf-8"))
    print(f"patched {HTML.name} (backup: {bak.name})")


if __name__ == "__main__":
    main()
