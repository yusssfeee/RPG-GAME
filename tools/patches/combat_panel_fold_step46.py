#!/usr/bin/env python3
"""Step 46: fold/unfold the combat side panels (Stats, Loot history, Character, Monster).
 - Click a panel title bar -> panel folds to its title bar in place (dimmed, arrow on the right); click again to open.
 - Other panels keep their place; the free space is shared by the open ones.
 - Fold state is saved between sessions (localStorage 'rsk-panel-fold-v1').
 - Handles and open/close of windows are untouched (fold only applies to already open panels).
Usage (repo root): python tools/patches/combat_panel_fold_step46.py "Project X.html"
Refuses unless the anchor occurs exactly once; makes .bak-fold; idempotent.
"""
import shutil, sys
from pathlib import Path

TAG = "/*rsk-panel-fold-v1*/"
ANCHOR = '<script id="rpg-combat-log-v1">'

CSS = r'''
.rcp-win.open.rsk-fold,body.rpg-bf .rcp-win.rsk-fold{flex:0 0 auto!important;height:auto!important;min-height:0!important}
.rcp-win.rsk-fold .rcp-body{height:auto!important}
.rcp-win.rsk-fold .rcp-body>:not(.rcp-head){display:none!important}
.rcp-win.rsk-fold .rcp-head{border-bottom-color:transparent!important;opacity:.6}
:is(#rcp-stats,#rcp-loot,#rcp-char,#rcp-mon) .rcp-head{cursor:pointer;user-select:none;position:relative;transition:opacity .2s,filter .2s}
:is(#rcp-stats,#rcp-loot,#rcp-char,#rcp-mon) .rcp-head:hover{filter:brightness(1.2)}
:is(#rcp-stats,#rcp-loot,#rcp-char,#rcp-mon) .rcp-head::after{content:"\25BE";position:absolute;right:6px;top:50%;margin-top:-8px;font:12px/16px Arial,sans-serif;opacity:.7;pointer-events:none}
:is(#rcp-stats,#rcp-loot,#rcp-char,#rcp-mon).rsk-fold .rcp-head::after{content:"\25B8"}
'''

JS = r'''
(function(){
  if(window.__RSK_FOLD)return;window.__RSK_FOLD=1;
  var KEY='rsk-panel-fold-v1',IDS=['rcp-stats','rcp-loot','rcp-char','rcp-mon'],st={};
  try{var sv=JSON.parse(localStorage.getItem(KEY)||'null');if(sv&&typeof sv==='object')IDS.forEach(function(i){if(sv[i]===true)st[i]=true})}catch(e){}
  function save(){try{localStorage.setItem(KEY,JSON.stringify(st))}catch(e){}}
  function apply(){IDS.forEach(function(i){var w=document.getElementById(i);if(w&&w.classList.contains('rsk-fold')!==!!st[i])w.classList.toggle('rsk-fold',!!st[i])})}
  document.addEventListener('click',function(e){
    var h=e.target.closest&&e.target.closest('.rcp-head');if(!h)return;
    if(e.target.closest('button,a,input'))return;
    var w=h.closest('.rcp-win');if(!w||IDS.indexOf(w.id)<0)return;
    st[w.id]=!st[w.id];save();apply();
    try{window.RCP&&window.RCP.layout&&window.RCP.layout()}catch(x){}
  });
  setInterval(apply,700);
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',apply);else apply();
})();
'''

def main():
    if len(sys.argv) < 2:
        print('Usage: python tools/patches/combat_panel_fold_step46.py "Project X.html"'); sys.exit(1)
    p = Path(sys.argv[1])
    with open(p, encoding="utf-8", newline="") as f:
        s = f.read()
    if TAG in s:
        print("OK: already applied; nothing changed."); return
    crlf = "\r\n" in s
    block = '<style id="rsk-panel-fold-v1">' + CSS + TAG + '</style>\n<script id="rsk-panel-fold-v1-js">' + JS + '</script>\n'
    if crlf:
        block = block.replace("\n", "\r\n")
    if s.count(ANCHOR) != 1:
        print(f"REFUSED: anchor expected once, found {s.count(ANCHOR)}. Nothing changed."); sys.exit(1)
    s = s.replace(ANCHOR, block + ANCHOR, 1)
    shutil.copy2(p, p.with_name(p.name + ".bak-fold"))
    with open(p, "w", encoding="utf-8", newline="") as f:
        f.write(s)
    print("OK: patched. Backup: " + p.name + ".bak-fold")

if __name__ == "__main__":
    main()
