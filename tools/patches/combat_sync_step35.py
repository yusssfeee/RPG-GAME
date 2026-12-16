#!/usr/bin/env python3
"""Step 35 (desktop dungeon combat): removes the remaining flash of the old layout when opening / returning to
the Adventuring tab.
 - tick() now runs synchronously in the #pane MutationObserver callback (a microtask, i.e. BEFORE the browser
   paints the new screen) instead of after a 60ms timer; a small loop guard limits it to 8 runs per 100ms
 - enter() no longer re-assigns the big background image (a multi-megabyte data URI) on every visit: it is set
   once per dungeon name, so returning to the tab does not freeze while the string is parsed again
 - a preload decodes the background image shortly after page load (idle), so the first visit is faster too
Needs step 34. Usage (repo root): python tools/patches/combat_sync_step35.py "Project X.html"
Refuses unless each anchor occurs exactly once; makes .bak-sync2; idempotent.
"""
import shutil, sys
from pathlib import Path

NEED = "/*rsk-sync-v1*/"
TAG = "/*rsk-sync-v2*/"
F_START = "      function tickSoon(){"
F_END = "      function watchPane(){"
BG_OLD = "bgEl.style.backgroundImage='url(\"'+BGS[name]+'\")';"
BG_NEW = "if(bgEl.__n!==name){bgEl.style.backgroundImage='url(\"'+BGS[name]+'\")';bgEl.__n=name}"
W_OLD = "      watchPane();setInterval(watchPane,1000);"

FUNC = TAG + r"""
      var tkN=0,tkR=0;
      function tickSoon(){
        if(++tkN>8)return;
        if(!tkR){tkR=1;setTimeout(function(){tkR=0;tkN=0},100)}
        tick();
      }
"""
W_NEW = W_OLD + r"""
      setTimeout(function(){try{for(var k in BGS){var im=new Image();im.src=BGS[k];if(im.decode)im.decode().catch(function(){})}}catch(e){}},700);"""


def main():
    if len(sys.argv) < 2:
        print('Usage: python tools/patches/combat_sync_step35.py "Project X.html"'); sys.exit(1)
    p = Path(sys.argv[1])
    with open(p, encoding="utf-8", newline="") as f:
        s = f.read()
    if TAG in s:
        print("OK: already applied; nothing changed."); return
    if NEED not in s:
        print("REFUSED: step 34 is not applied. Nothing changed."); sys.exit(1)
    for name, a in (("tickSoon start", F_START), ("watchPane start", F_END), ("background assignment", BG_OLD),
                    ("watchPane call", W_OLD)):
        if s.count(a) != 1:
            print(f"REFUSED: {name} expected once, found {s.count(a)}. Nothing changed."); sys.exit(1)
    i, j = s.index(F_START), s.index(F_END)
    if i > j:
        print("REFUSED: tickSoon is not before watchPane. Nothing changed."); sys.exit(1)
    crlf = "\r\n" in s
    fix = (lambda t: t.replace("\n", "\r\n")) if crlf else (lambda t: t)
    shutil.copy2(p, p.with_name(p.name + ".bak-sync2"))
    out = s[:i] + "      " + fix(FUNC) + s[j:]
    out = out.replace(BG_OLD, BG_NEW, 1).replace(W_OLD, fix(W_NEW), 1)
    with open(p, "w", encoding="utf-8", newline="") as f:
        f.write(out)
    print("OK: patched. Backup: " + p.name + ".bak-sync2")


if __name__ == "__main__":
    main()
