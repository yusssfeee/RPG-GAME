#!/usr/bin/env python3
r"""Step 65: axes live in the Adventurer's TOOLS bag tab, not in a grid slot (needs step 64 applied first).
 - Adventurer screen: removes the Axe slot that step 64 added to GRID_ORDER (back to the pre-64 grid)
 - Adventurer gear bag: the Tools tab now lists pickaxes AND axes (class 'x'); double-click / Equip works as for any gear
 - Axes cannot be unequipped (Stone Axe is the fallback), like Weapon/Body/Tool
 - "Sort by slot" puts axes right after tools
 - Character panel (combat) Axe slot from step 64 is kept as is
Usage (repo root): python tools/patches/wood_axe_bag_step65.py "Project X.html"
Then: python tools/sync_src.py "Project X.html"   and   python tools/sync_src.py "Project X.html" --check
Refuses unless every anchor occurs exactly once; makes .bak-wood65; idempotent."""
import shutil, sys
from pathlib import Path

DONE = "/*rsk-axe-bag-v65*/"
NEED = "/*rsk-axe-slot-v64*/"

# (name, old, new) single replacements, each old must occur exactly once
REPL = [
 ("adv-grid", "'boots','p',null,null,'x'];/*rsk-axe-slot-v64*/", "'boots','p'];/*rsk-axe-slot-v64*/" + DONE),
 ("tools-tab", "ids.filter(function(id){return gearOf(id).c===ast.tab})",
  "ids.filter(function(id){var c=gearOf(id).c;return c===ast.tab||(ast.tab==='p'&&c==='x')})"),
 ("keep", "AKEEP={w:1,a:1,p:1};", "AKEEP={w:1,a:1,p:1,x:1};"),
 ("sort-slot", "else if(how==='slot')ord.sort(function(a,b){return AORDER.indexOf(gearOf(a).c)-AORDER.indexOf(gearOf(b).c)});",
  "else if(how==='slot'){var so=function(id){var c=gearOf(id).c;return AORDER.indexOf(c==='x'?'p':c)*2+(c==='x'?1:0)};ord.sort(function(a,b){return so(a)-so(b)})}"),
]

def main():
    if len(sys.argv) < 2:
        print('Usage: python tools/patches/wood_axe_bag_step65.py "Project X.html"'); sys.exit(1)
    p = Path(sys.argv[1])
    with open(p, encoding="utf-8", newline="") as f:
        s = f.read()
    if DONE in s:
        print("OK: already applied; nothing changed."); return
    if NEED not in s:
        print("REFUSED: step 64 (wood_axe_slot_step64.py) is not applied yet. Nothing changed."); sys.exit(1)
    for name, a, b in REPL:
        if s.count(a) != 1:
            print(f"REFUSED: {name} anchor expected once, found {s.count(a)}. Nothing changed."); sys.exit(1)
    for name, a, b in REPL:
        s = s.replace(a, b, 1)
    shutil.copy2(p, p.with_name(p.name + ".bak-wood65"))
    with open(p, "w", encoding="utf-8", newline="") as f:
        f.write(s)
    print("OK: patched. Backup: " + p.name + ".bak-wood65")

if __name__ == "__main__":
    main()
