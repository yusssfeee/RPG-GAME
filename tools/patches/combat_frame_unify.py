#!/usr/bin/env python3
"""Combat side panels, step 1: give the three Adventuring screens ONE frame size (desktop).

Screens (all are VIEWS.fight inside #pane):
  A  outside combat   #stg.rpg-road-stage          was height:clamp(280px,43vh,440px)  (changes with window height)
  B  between rooms    #stg[data-a=dgdoor|dgchest|camp]   was min-height:360px, height by content
  C  during combat    #stg[data-a=atk] (#pane.v4fighting)  min-height:430px!important  (measured 940x430)

Change (CSS only): A and B get height 430px like C, so the page does not jump when moving between
them and the outer edge of #pane stays put. C is not touched. Desktop only (min-width:901px and
not data-device=mobile); the phone layout keeps its own sizes. Other stages (fishing, map) are not
selected, so they keep their size.

The CSS is added right after the marker comment of the existing <style> block "rsk-layout"
(no new <style> block, so src/ needs only `sync_src.py`, not a re-split).

Usage (from the repo root):  python tools/patches/combat_frame_unify.py "Project X.html"
Then:                        python tools/sync_src.py "Project X.html"   and   --check
Safe: refuses unless the marker occurs exactly once; makes a .bak-frame (never `git add` it);
keeps line endings; running it twice changes nothing.
"""
import shutil, sys
from pathlib import Path

OLD = "/*rsk-layout-v3*/"
CSS = (
    "\n/*rsk-frame-v1: Adventuring frames A/B/C share one size (940x430), desktop only*/\n"
    "@media (min-width:901px){\n"
    'html:not([data-device="mobile"]) #pane .stage.rpg-road-stage,'
    'html:not([data-device="mobile"]) #pane #stg[data-a="dgdoor"],'
    'html:not([data-device="mobile"]) #pane #stg[data-a="dgchest"],'
    'html:not([data-device="mobile"]) #pane #stg[data-a="camp"]'
    "{height:430px;min-height:430px;max-height:430px}\n"
    "}\n"
)
NEW = OLD + CSS

def main():
    if len(sys.argv) < 2:
        print('Usage: python tools/patches/combat_frame_unify.py "Project X.html"'); sys.exit(1)
    p = Path(sys.argv[1])
    if not p.is_file():
        print(f"File not found: {p}"); sys.exit(1)
    with open(p, encoding="utf-8", newline="") as f:
        s = f.read()
    crlf = "\r\n" in s
    new = NEW.replace("\n", "\r\n") if crlf else NEW
    if new in s:
        print("OK: already applied; nothing changed."); return
    n = s.count(OLD)
    if n != 1:
        print(f"REFUSED: expected the marker exactly once, found {n} times. Nothing changed."); sys.exit(1)
    shutil.copy2(p, p.with_name(p.name + ".bak-frame"))
    with open(p, "w", encoding="utf-8", newline="") as f:
        f.write(s.replace(OLD, new, 1))
    print("OK: patched. Backup: " + p.name + ".bak-frame")

if __name__ == "__main__":
    main()
