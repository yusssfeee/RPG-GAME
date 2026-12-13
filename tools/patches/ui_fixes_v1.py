#!/usr/bin/env python3
"""Three small UI fixes.

 1. Right feed (under Settings): the slide-in/out animation moves a card 18px to the right, which made a
    horizontal scrollbar flash in the right panel. Now the feed and the panel clip sideways overflow.
 2. Top bar click lost (Farming / Husbandry): a click on a skill icon moved the glow at once but then called a
    stored source button that may already have been re-rendered (detached), so nothing happened and the glow
    returned. Now the button is looked up fresh at click time, and retried up to 5 times (80 ms apart) if needed.
    window.__rskGoStale counts how many times a stale button was found (for diagnosing).
 3. Battle log panel: the "Reset log" button is pinned to the bottom of the panel (sticky) so it is always visible.

Undo: restore "Project X.html.bak-uifix" (and/or delete the <style id="rpg-ui-fixes-v1"> block).

  python tools/patches/ui_fixes_v1.py "Project X.html"
  python tools/add_new_blocks.py "Project X.html"
  python tools/sync_src.py "Project X.html"
"""
import shutil, sys
from pathlib import Path

CSS = '''<style id="rpg-ui-fixes-v1">
#rsk-feed{overflow:hidden}
#rsk-right{overflow-x:hidden}
#rcp-l .rcl-reset{position:sticky;bottom:0;z-index:2;box-shadow:0 -8px 0 0 #0b131d}
</style>
'''

EDITS = [
    ("function mkChip(k){",
     "function rskGo(k,n){var b=srcs[k];if(!b||!b.isConnected){window.__rskGoStale=(window.__rskGoStale||0)+1;b=null;"
     "try{var d=collect(),a=d.sk.concat(d.ot),i;for(i=0;i<a.length;i++)if(a[i].k===k){b=a[i].it;break;}}catch(e){}}"
     "if(b&&b.isConnected){b.click();return;}if((n||0)<5)setTimeout(function(){rskGo(k,(n||0)+1);},80);}/*go-fix-v1*/"
     "function mkChip(k){"),
    ("var b=srcs[k];if(b)requestAnimationFrame(function(){setTimeout(function(){b.click();},0);});",
     "requestAnimationFrame(function(){setTimeout(function(){rskGo(k,0);},0);});"),
]

def main():
    if len(sys.argv) < 2: sys.exit(__doc__)
    p = Path(sys.argv[1])
    if not p.is_file(): sys.exit(f"File not found: {p}")
    with open(p, encoding="utf-8", newline="") as f: s = f.read()
    crlf = "\r\n" in s
    block = CSS.replace("\n", "\r\n") if crlf else CSS
    css_done = block in s
    if not css_done and 'id="rpg-ui-fixes-v1"' in s:
        sys.exit("REFUSED: CSS block exists but differs. Nothing changed.")
    js_done = "/*go-fix-v1*/" in s
    if not js_done:
        for old, _ in EDITS:
            n = s.count(old)
            if n != 1: sys.exit(f"REFUSED: expected 1 match, found {n} for: {old}\nNothing changed.")
    if css_done and js_done: print("OK: already applied; nothing changed."); return
    if not js_done:
        for old, new in EDITS: s = s.replace(old, new, 1)
    if not css_done:
        s = s + ('' if s.endswith('\n') else ('\r\n' if crlf else '\n')) + block
    shutil.copy2(p, p.with_name(p.name + ".bak-uifix"))
    with open(p, "w", encoding="utf-8", newline="") as f: f.write(s)
    print('OK: patched -> now run: python tools/add_new_blocks.py "%s"' % p.name)

if __name__ == "__main__": main()
