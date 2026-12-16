#!/usr/bin/env python3
"""Step 43 (run after step 42): Loot history
 - Total/Latest tabs + Wins/XP/Coins stay fixed on top; the drops list scrolls under them and is cut at the Wins line.
 - Wins/XP/Coins also shown in Latest loot.
 - Reset log sets Wins/XP/Coins to 0 (row stays visible) instead of deleting the log.
 - Soft glow on hover for Total loot / Latest loot / Reset log.
Usage (repo root): python tools/patches/loot_header_reset_glow_step43.py "Project X.html"
Refuses unless each anchor occurs exactly once; makes .bak-lootfix; idempotent.
"""
import shutil, sys
from pathlib import Path

TAG = "/*rsk-lootfix-v1*/"

CSS = (r'''.rcl-row[data-i],.rcl-d[data-i]{cursor:help}'''
 r'''#rcp-loot .rcp-panes{overflow:hidden}'''
 r'''#rcp-loot .rcp-pane.on[data-t="log"]{display:flex;flex-direction:column;height:100%;min-height:0}'''
 r'''#rcp-loot .rcl-tabs{position:static;margin:0 0 6px;padding:0;flex:none}'''
 r'''#rcp-loot .rcl-sum{flex:none;padding:0 0 6px;margin:0 0 4px;border-bottom:1px solid #8a704966}'''
 r'''#rcp-loot .rcl-list{flex:1;min-height:0;overflow:auto;padding-right:4px}'''
 r'''.rcl-tab,.rcp-body .rcl-reset{transition:box-shadow .2s,background .2s,color .2s}'''
 r'''.rcl-tab:hover,.rcp-body .rcl-reset:hover{box-shadow:0 0 9px rgba(215,177,105,.4)!important;background:rgba(215,177,105,.16)!important;color:#fff!important}'''
 + TAG)

EDITS = [
 ("css", ".rcl-row[data-i],.rcl-d[data-i]{cursor:help}", CSS),
 ("no early return",
  """    if(!b.n)return '<p class="rcp-soon">No victories yet.</p>';
    var ids=Object.keys(b.items)""",
  """    b.items=b.items||{};b.last=b.last||[];
    var ids=Object.keys(b.items)"""),
 ("summary zero-safe",
  "Wins <b>'+num(b.n)+'</b></span><span>XP <b>'+num(b.xp)+'</b></span><span>Coins <b>'+num(b.coins)+'</b>",
  "Wins <b>'+num(b.n||0)+'</b></span><span>XP <b>'+num(b.xp||0)+'</b></span><span>Coins <b>'+num(b.coins||0)+'</b>"),
 ("total list only", "var total=sum+(ids.length?", "var total=(ids.length?"),
 ("latest empty",
  "}).join('');\n    return '<div class=\"rcl-tabs\">'",
  "}).join('')||'<p class=\"rcp-soon\">No fights yet.</p>';\n    return '<div class=\"rcl-tabs\">'"),
 ("assemble",
  "'</div>'+(view==='total'?total:latest)+",
  "'</div>'+sum+'<div class=\"rcl-list\">'+(view==='total'?total:latest)+'</div>'+"),
 ("reset to zero",
  "armed=0;delete S.blog;save()",
  "armed=0;S.blog={n:0,xp:0,coins:0,items:{},last:[]};save()"),
]

def main():
    if len(sys.argv) < 2:
        print('Usage: python tools/patches/loot_header_reset_glow_step43.py "Project X.html"'); sys.exit(1)
    p = Path(sys.argv[1])
    with open(p, encoding="utf-8", newline="") as f:
        s = f.read()
    if TAG in s:
        print("OK: already applied; nothing changed."); return
    if "/*rsk-lootrar-v1*/" not in s:
        print("REFUSED: run step 42 first. Nothing changed."); sys.exit(1)
    crlf = "\r\n" in s
    for name, old, new in EDITS:
        if crlf:
            old, new = old.replace("\n", "\r\n"), new.replace("\n", "\r\n")
        if s.count(old) != 1:
            print(f"REFUSED: {name} anchor expected once, found {s.count(old)}. Nothing changed."); sys.exit(1)
        s = s.replace(old, new, 1)
    shutil.copy2(p, p.with_name(p.name + ".bak-lootfix"))
    with open(p, "w", encoding="utf-8", newline="") as f:
        f.write(s)
    print("OK: patched. Backup: " + p.name + ".bak-lootfix")

if __name__ == "__main__":
    main()
