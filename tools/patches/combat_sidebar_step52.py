#!/usr/bin/env python3
"""Step 52 (on top of step 51): Gold + Settings(icon only) move to the top bar
after Trading; right bar keeps the other icons (Chronicle hidden) in a separate
bar under it; item feed becomes its own panel below the right bar, top-down.

Edits "Project X.html" (canonical); sync_src.py then rebuilds src/ from it.
All anchors must appear exactly once or nothing is written. Backup: .bak52.
Run from the repo root:  python tools/patches/combat_sidebar_step52.py
"""
import pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
HTML = ROOT / "Project X.html"
MARK = "/*sb52*/"

KEYF = r"""'@keyframes rfUp{from{opacity:0;transform:translateY(18px) scale(.96)}to{opacity:1;transform:none}}'"""
NEW_RULES = KEYF + r""",
    /*sb52*/'html body #rsk-wallet{order:99;flex:none;display:flex;align-items:center;gap:6px}',
    'html body #rsk-wallet #rsk-coin{flex-direction:row;gap:7px;padding:4px 10px 4px 8px;border-radius:11px}',
    'html body #rsk-wallet #rsk-coin i{flex:0 0 20px;width:20px;height:20px;box-shadow:0 0 5px rgba(255,200,80,.45)}',
    'html body #rsk-wallet #rsk-coin span{align-items:flex-start;gap:2px}',
    'html body #rsk-wallet #rsk-coin small{font-size:9px}',
    'html body #rsk-wallet #rsk-coin b{font:800 18px/1 Bahnschrift,"Segoe UI Variable Display","Segoe UI",system-ui,sans-serif;font-variant-numeric:tabular-nums;letter-spacing:.02em}',
    'html body #rsk-wallet #rsk-gear{width:34px;height:34px;padding:0;flex:none}',
    'html body #rsk-wallet #rsk-gear span:nth-child(2){display:none}',
    'html body #rsk-wallet #rsk-gear span:first-child{font-size:18px}'"""

OLD_RIGHT = r"""'html body #rsk-right{top:0!important;right:0!important;width:112px!important;padding:6px!important;gap:6px!important;border-radius:0 0 0 14px!important;border-width:0 0 1px 1px!important;max-height:100vh!important;z-index:91!important}',"""
NEW_RIGHT = r"""'html body #rsk-right{width:112px!important;padding:6px!important;gap:6px!important}',"""

OLD_FEED = r"""'html body #rsk-feed{position:fixed;right:12px;bottom:12px;width:250px;max-height:max(60px,min(300px,calc(100vh - 760px)));overflow:hidden;justify-content:flex-end;margin:0;z-index:82;pointer-events:none}',"""
NEW_FEED = r"""'html body #rsk-feed{position:fixed;right:8px;top:200px;width:210px;box-sizing:border-box;padding:6px 8px 8px;border-radius:16px;background:rgba(10,18,28,.8);border:1px solid rgba(255,255,255,.1);box-shadow:0 6px 18px rgba(0,0,0,.45);overflow:hidden;justify-content:flex-start;margin:0;z-index:82;pointer-events:none}',"""

JS_NEW = r"""/*sb52*/
var wallet=mkDiv('rsk-wallet');wallet.appendChild(coin);wallet.appendChild(gear);topBar.appendChild(wallet);
function rrFeedPos(){
  try{
    var rr=document.getElementById('rsk-right');if(!rr||!feed)return;
    var r=rr.getBoundingClientRect();if(r.width<2||r.height<2)return;
    var t=Math.round(r.bottom+8),h=innerHeight-t-8;
    feed.style.top=t+'px';feed.style.maxHeight=Math.max(0,h)+'px';
    feed.style.visibility=h<70?'hidden':'visible';
  }catch(e){}
}
setInterval(rrFeedPos,400);window.addEventListener('resize',rrFeedPos);
function rrOrder(){"""

OLD_GEAR = "if(g===gear){var r=gear.getBoundingClientRect();"
NEW_GEAR = ("if(g===gear&&gear.closest('#rsk-top')){var q2=gear.getBoundingClientRect();"
            "menu.style.top=(q2.bottom+6)+'px';menu.style.left='auto';menu.style.bottom='auto';"
            "menu.style.right=Math.max(8,innerWidth-q2.right)+'px';}"
            "else if(g===gear){var r=gear.getBoundingClientRect();")

EDITS = [
    ("s.textContent='@media '+MIN+'{'+[",
     "s.textContent='#rsk-wallet{display:none}@media '+MIN+'{'+["),
    ("'html body #rsk-top{right:112px!important}',",
     "'html body #rsk-top{right:0!important}',"),
    (OLD_RIGHT, NEW_RIGHT),
    (OLD_FEED, NEW_FEED),
    ("'html body #rsk-feed .rf-i{margin-top:4px;animation-name:rfUp;background:rgba(8,14,24,.88)}',",
     "'html body #rsk-feed .rf-i{margin-top:4px}',"),
    ("'html body #rsk-feed .rf-i.out{transform:translateY(-12px)}',", ""),
    (KEYF, NEW_RULES),
    ("i=W.indexOf(t);return i<0?99:i;}",
     "i=W.indexOf(t);if(t==='chronicle')c.style.display='none';return i<0?99:i;}"),
    ("function rrOrder(){", JS_NEW),
    (OLD_GEAR, NEW_GEAR),
]


def main():
    if not HTML.exists():
        sys.exit(f"missing file: {HTML}")
    text = HTML.read_bytes().decode("utf-8")
    if MARK in text:
        print("skip: step 52 already applied")
        return
    if "/*sb51*/" not in text:
        print("ABORT: step 51 is not applied (marker /*sb51*/ missing)")
        sys.exit(1)
    nl = "\r\n" if "\r\n" in text else "\n"
    out = text
    for old, new in EDITS:
        n = out.count(old)
        if n != 1:
            print(f"ABORT: anchor found {n} times (need 1): {old[:70]}...")
            sys.exit(1)
        out = out.replace(old, new.replace("\r\n", "\n").replace("\n", nl))
    bak = HTML.with_suffix(HTML.suffix + ".bak52")
    if not bak.exists():
        bak.write_bytes(text.encode("utf-8"))
    HTML.write_bytes(out.encode("utf-8"))
    print(f"patched {HTML.name} (backup: {bak.name})")


if __name__ == "__main__":
    main()
