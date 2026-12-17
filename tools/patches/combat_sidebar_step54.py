#!/usr/bin/env python3
"""Step 54 (needs steps 51-53): Character panel sits right next to the right bar
(on its left); the Monster bubble follows it. While the item feed is showing,
Character ends above the feed panel.

Edits "Project X.html"; sync_src.py then rebuilds src/. Backup: .bak54.
Run from the repo root:  python tools/patches/combat_sidebar_step54.py
"""
import pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
HTML = ROOT / "Project X.html"
MARK = "/*sb54*/"

CHARH = r"""/*sb54*/
  function charH(H,top){
    var f=document.getElementById('rsk-feed');
    if(!f||f.children.length<1||f.style.visibility==='hidden')return H;
    var ft=parseFloat(f.style.top);if(!ft)return H;
    return Math.max(260,Math.min(H,Math.round(ft-8-top)));
  }
  function monPlace(k,r,w,top,H){"""

EDITS = [
    ("r.style.left=Math.round(k==='l'?pr.left-GAP-HND-w:pr.right+GAP)+'px';",
     "r.style.left=Math.round(k==='l'?pr.left-GAP-HND-w:(rr?rr.left-GAP-HND-w:pr.right+GAP))+'px';"),
    ("r.style.top=top+'px';r.style.height=H+'px';",
     "r.style.top=top+'px';r.style.height=(k==='r'?charH(H,top):H)+'px';"),
    ("function monPlace(k,r,w,top,H){", CHARH),
    ("text-shadow:0 1px 3px rgba(0,0,0,.85)}'",
     "text-shadow:0 1px 3px rgba(0,0,0,.85)}','#rcp-r{transition:height .2s}'"),
]


def main():
    if not HTML.exists():
        sys.exit(f"missing file: {HTML}")
    text = HTML.read_bytes().decode("utf-8")
    if MARK in text:
        print("skip: step 54 already applied")
        return
    if "/*sb53*/" not in text:
        print("ABORT: step 53 is not applied (marker /*sb53*/ missing)")
        sys.exit(1)
    nl = "\r\n" if "\r\n" in text else "\n"
    out = text
    for old, new in EDITS:
        n = out.count(old)
        if n != 1:
            print(f"ABORT: anchor found {n} times (need 1): {old[:70]}...")
            sys.exit(1)
        out = out.replace(old, new.replace("\r\n", "\n").replace("\n", nl))
    bak = HTML.with_suffix(HTML.suffix + ".bak54")
    if not bak.exists():
        bak.write_bytes(text.encode("utf-8"))
    HTML.write_bytes(out.encode("utf-8"))
    print(f"patched {HTML.name} (backup: {bak.name})")


if __name__ == "__main__":
    main()
