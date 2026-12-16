#!/usr/bin/env python3
"""Step 47 (run after step 46):
 - Battle log shows events in chronological order: oldest on top, newest appended at the bottom.
   Display only: the saved log (S.clog) is unchanged. Auto-scrolls to the newest event unless you scrolled up.
 - Clear log gets the same soft glow as the Loot history buttons.
 - Fix: Loot history buttons (Total/Latest/Reset) blinked on hover because the pane was rebuilt every second
   while it showed an empty message ('No drops yet.' / 'No fights yet.'). It now rebuilds only when content changes.
Usage (repo root): python tools/patches/combat_log_order_step47.py "Project X.html"
Refuses unless each anchor occurs exactly once; makes .bak-logorder; idempotent.
"""
import shutil, sys
from pathlib import Path

TAG = "/*rsk-logorder-v1*/"
CSS = (r'''.rcp-body .rce-x{transition:box-shadow .2s,background .2s,color .2s}'''
       r'''.rcp-body .rce-x:hover{box-shadow:0 0 9px rgba(215,177,105,.4)!important;background:rgba(215,177,105,.16)!important;color:#fff!important}'''
       + TAG)

EDITS = [
 ("log chronological + stick to bottom",
  "el.innerHTML=l.length?l.map(function(e){",
  "var sc=el.parentNode,stick=cnt<0||!sc||sc.scrollHeight-sc.scrollTop-sc.clientHeight<30;cnt=l.length;"
  "setTimeout(function(){if(stick&&sc)sc.scrollTop=sc.scrollHeight},0);"
  "el.innerHTML=l.length?l.slice().reverse().map(function(e){"),
 ("loot pane: rebuild only on change",
  "el.firstChild&&!el.querySelector('.rcp-soon:only-child')",
  "el.querySelector('.rcl-tabs')"),
 ("clear-log glow css", "/*rsk-panel-fold-v1*/</style>", CSS + "</style>"),
]

def main():
    if len(sys.argv) < 2:
        print('Usage: python tools/patches/combat_log_order_step47.py "Project X.html"'); sys.exit(1)
    p = Path(sys.argv[1])
    with open(p, encoding="utf-8", newline="") as f:
        s = f.read()
    if TAG in s:
        print("OK: already applied; nothing changed."); return
    if "/*rsk-panel-fold-v1*/" not in s:
        print("REFUSED: run step 46 first. Nothing changed."); sys.exit(1)
    for name, old, new in EDITS:
        if s.count(old) != 1:
            print(f"REFUSED: {name} anchor expected once, found {s.count(old)}. Nothing changed."); sys.exit(1)
        s = s.replace(old, new, 1)
    shutil.copy2(p, p.with_name(p.name + ".bak-logorder"))
    with open(p, "w", encoding="utf-8", newline="") as f:
        f.write(s)
    print("OK: patched. Backup: " + p.name + ".bak-logorder")

if __name__ == "__main__":
    main()
