#!/usr/bin/env python3
"""Step 41: small "Clear log" / "Reset log" buttons beside the panel titles; Loot history split into
two tabs: Total loot and Latest loot.
Usage (repo root): python tools/patches/log_tabs_top_buttons_step41.py "Project X.html"
Refuses unless each anchor occurs exactly once; makes .bak-logtabs; idempotent.
"""
import shutil, sys
from pathlib import Path

TAG = "/*rsk-logtabs-v1*/"
BTN = "(armed>Date.now()?'Click again to clear':'Reset log')"
EDITS = [
 ("state", "var MAX=20,shown=null,armed=0;", "var MAX=20,shown=null,armed=0,view='total';" + TAG),
 ("summary",
  "return '<div class=\"rcl-sum\"><span>Wins <b>'",
  "var sum='<div class=\"rcl-sum\"><span>Wins <b>'"),
 ("total head",
  "+'</b></span></div>'+\n      '<div class=\"rcl-h\">Total drops</div>'+(ids.length?",
  "+'</b></span></div>';\n    var total=sum+(ids.length?"),
 ("latest",
  "'<p class=\"rcp-soon\">No drops yet.</p>')+\n      '<div class=\"rcl-h\">Last fights</div>'+b.last.map(",
  "'<p class=\"rcp-soon\">No drops yet.</p>');\n    var latest=b.last.map("),
 ("assemble",
  "}).join('')+\n      '<button type=\"button\" class=\"rcl-reset\">'+" + BTN + "+'</button>';",
  "}).join('');\n    return '<div class=\"rcl-tabs\">'+[['total','Total loot'],['latest','Latest loot']].map(function(t){"
  "return '<button type=\"button\" class=\"rcl-tab'+(view===t[0]?' on':'')+'\" data-v=\"'+t[0]+'\">'+t[1]+'</button>'}).join('')+'</div>'+"
  "(view==='total'?total:latest)+\n      '<button type=\"button\" class=\"rcl-reset\">'+(armed>Date.now()?'Confirm?':'Reset log')+'</button>';"),
 ("click",
  "if(!ev.target.closest||!ev.target.closest('.rcl-reset'))return;",
  "if(!ev.target.closest)return;var tb=ev.target.closest('.rcl-tab');if(tb){view=tb.getAttribute('data-v');draw();return}"
  "if(!ev.target.closest('.rcl-reset'))return;"),
 ("css",
  "document.head.appendChild(tag);\n  document.addEventListener('click',function(ev){",
  "tag.textContent+='.rcl-tabs{position:sticky;top:-10px;z-index:2;display:flex;gap:4px;margin:-10px 0 6px;padding:8px 0 4px;background:#0b131d}'+\n"
  "    '.rcl-tab{flex:1;padding:4px;border:1px solid #8a704988;border-radius:8px;background:#132238;color:#cfe3f5;font:600 11px system-ui,Arial,sans-serif;cursor:pointer}'+\n"
  "    '.rcl-tab.on{background:#2a4a6e;color:#fff;border-color:#d7b169}'+\n"
  "    '.rcp-body .rce-x,.rcp-body .rcl-reset{position:absolute!important;top:6px!important;right:10px!important;bottom:auto!important;width:auto!important;margin:0!important;z-index:5!important;'+\n"
  "    'padding:2px 8px!important;font:600 10px system-ui,Arial,sans-serif!important;border:1px solid #8a704988!important;border-radius:999px!important;background:#132238!important;color:#cfe3f5!important;box-shadow:none!important;cursor:pointer}';\n"
  "  document.head.appendChild(tag);\n  document.addEventListener('click',function(ev){"),
]

def main():
    if len(sys.argv) < 2:
        print('Usage: python tools/patches/log_tabs_top_buttons_step41.py "Project X.html"'); sys.exit(1)
    p = Path(sys.argv[1])
    with open(p, encoding="utf-8", newline="") as f:
        s = f.read()
    if TAG in s:
        print("OK: already applied; nothing changed."); return
    crlf = "\r\n" in s
    for name, old, new in EDITS:
        if crlf:
            old, new = old.replace("\n", "\r\n"), new.replace("\n", "\r\n")
        if s.count(old) != 1:
            print(f"REFUSED: {name} anchor expected once, found {s.count(old)}. Nothing changed."); sys.exit(1)
        s = s.replace(old, new, 1)
    shutil.copy2(p, p.with_name(p.name + ".bak-logtabs"))
    with open(p, "w", encoding="utf-8", newline="") as f:
        f.write(s)
    print("OK: patched. Backup: " + p.name + ".bak-logtabs")

if __name__ == "__main__":
    main()
