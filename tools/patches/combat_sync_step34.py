#!/usr/bin/env python3
"""Step 34 (desktop dungeon combat): removes the half-second flashes of the old layout.
 - the HUD dock no longer switches off when the hero icon is not on screen (e.g. the door room), so when a fight
   renders its hero icon + bars + ability row are already docked above the Battle log
 - dock() also runs whenever the arena DOM changes (inside aim()), not only every 400ms
 - the battle-scene tick() now also runs (throttled to ~60ms) as soon as the main #pane content is replaced, so
   entering a dungeon room and leaving to another section no longer wait up to 400ms (no old 4-window layout,
   no Battle log lingering over other sections)
Needs step 33. Usage (repo root): python tools/patches/combat_sync_step34.py "Project X.html"
Refuses unless each anchor occurs exactly once; makes .bak-sync; idempotent.
"""
import shutil, sys
from pathlib import Path

NEED = "/*rsk-fix-v1*/"
TAG = "/*rsk-sync-v1*/"
E1 = ("          if(hero&&bar){", "          if(true){")
E2 = ("function aim(){rune();", "function aim(){rune();dock();")
E3_OLD = "      var RAISE=56;"
E3_NEW = TAG + r"""
      var RAISE=56,tkObs=null,tkPn=null,tkQ=0,tkT=0;
      function tickSoon(){
        if(tkQ)return;tkQ=1;
        setTimeout(function(){tkQ=0;tkT=performance.now();tick()},Math.max(0,60-(performance.now()-tkT)));
      }
      function watchPane(){
        var pn=document.getElementById('pane');
        if(!pn||pn===tkPn)return;
        if(tkObs)tkObs.disconnect();
        tkPn=pn;tkObs=new MutationObserver(tickSoon);tkObs.observe(pn,{childList:true});
      }
      watchPane();setInterval(watchPane,1000);
"""


def main():
    if len(sys.argv) < 2:
        print('Usage: python tools/patches/combat_sync_step34.py "Project X.html"'); sys.exit(1)
    p = Path(sys.argv[1])
    with open(p, encoding="utf-8", newline="") as f:
        s = f.read()
    if TAG in s:
        print("OK: already applied; nothing changed."); return
    if NEED not in s:
        print("REFUSED: step 33 is not applied. Nothing changed."); sys.exit(1)
    for name, a in (("dock condition", E1[0]), ("aim anchor", E2[0]), ("RAISE anchor", E3_OLD)):
        if s.count(a) != 1:
            print(f"REFUSED: {name} expected once, found {s.count(a)}. Nothing changed."); sys.exit(1)
    crlf = "\r\n" in s
    new3 = E3_NEW.replace("\n", "\r\n") if crlf else E3_NEW
    shutil.copy2(p, p.with_name(p.name + ".bak-sync"))
    out = s.replace(E1[0], E1[1], 1).replace(E2[0], E2[1], 1).replace(E3_OLD, "      " + new3, 1)
    with open(p, "w", encoding="utf-8", newline="") as f:
        f.write(out)
    print("OK: patched. Backup: " + p.name + ".bak-sync")


if __name__ == "__main__":
    main()
