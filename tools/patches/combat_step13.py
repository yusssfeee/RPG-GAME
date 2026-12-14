#!/usr/bin/env python3
"""Step 13:
  1) Clear log / Reset log buttons sit at the bottom of their window; no text shows under them.
  2) Losing a fight no longer takes 20% of the coins (the dungeon run still ends).
  3) Right bar: "+N" appears next to the Gold label when coins are gained.

  python tools/patches/combat_step13.py "Project X.html"
  python tools/sync_src.py "Project X.html"

Undo: restore "Project X.html.bak-step13"."""
import shutil, sys
from pathlib import Path

GAIN = r"""  /*s13: log buttons and coin gain counter*/
  (function(){
    var st=document.createElement('style');st.id='s13-css';
    st.textContent='#rcp-blog .rcp-body,#rcp-loot .rcp-body{padding-bottom:12px}'+
      '#rcp-blog .rcp-panes,#rcp-loot .rcp-panes{padding-bottom:0}'+
      '#rcp-blog .rce-x,#rcp-loot .rcl-reset{position:sticky;bottom:0;z-index:2;box-shadow:0 -8px 0 0 #0b131d}'+
      '#rsk-coin small em{font-style:normal;margin-left:8px;font-size:12px;letter-spacing:0;color:#7dffa0}';
    document.head.appendChild(st);
    var obj=null,prev=0,sum=0,until=0;
    setInterval(function(){
      var lbl=document.querySelector('#rsk-coin small');if(!lbl)return;
      var s=safe(function(){return S},null),intro=document.getElementById('intro');
      var el=lbl.querySelector('em'),now=Date.now();
      /* title screen or a different save: take a new starting value, show nothing */
      if(!s||s!==obj||(intro&&!intro.hidden)){obj=s;prev=s?Math.floor(s.coins||0):0;sum=0;if(el)el.remove();return}
      var c=Math.floor(s.coins||0);
      if(c>prev){sum=(now<until?sum:0)+(c-prev);until=now+4000;
        if(!el){el=document.createElement('em');lbl.appendChild(el)}
        el.textContent='+'+sum.toLocaleString('en-US')}
      else if(el&&now>=until)el.remove();
      prev=c;
    },200);
  })();

"""

EDITS = [
 ("S.sh=0;S.coins=Math.floor(S.coins*.8);fight=null;", "S.sh=0;/*s13: no coin loss*/fight=null;"),
 ("say('You were knocked out and lost 20% of your coins.'+", "say('You were knocked out.'+"),
 ("  window.RPX={get cur(){return cur}", GAIN + "  window.RPX={get cur(){return cur}"),
]

def main():
    if len(sys.argv) < 2: sys.exit(__doc__)
    p = Path(sys.argv[1])
    if not p.is_file(): sys.exit(f"File not found: {p}")
    with open(p, encoding="utf-8", newline="") as f: s = f.read()
    if '/*s13:' in s: print("OK: already applied; nothing changed."); return
    nl = "\r\n" if "\r\n" in s else "\n"
    for old, new in EDITS:
        if s.count(old) != 1: sys.exit(f"REFUSED: expected once, found {s.count(old)}: {old[:60]!r}. Nothing changed.")
        s = s.replace(old, new.replace("\n", nl))
    shutil.copy2(p, p.with_name(p.name + ".bak-step13"))
    with open(p, "w", encoding="utf-8", newline="") as f: f.write(s)
    print('OK: patched -> now run: python tools/sync_src.py "Project X.html"')

if __name__ == "__main__": main()
