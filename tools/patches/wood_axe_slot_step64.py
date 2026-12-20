#!/usr/bin/env python3
r"""Step 64: dedicated AXE slot in the equipment screens (needs step 63 applied first).
 - Character panel gear grid (Weapon/Body/Gloves/Legs/Tool ...): new "Axe" slot directly under the Tool slot
 - Adventurer screen gear grid: new "Axe" slot directly under the Tool slot
 - Only axes (class 'x') can go into it; the Stone Axe is owned from the start (also for old saves) and can be re-equipped
 - The Axe slot has no "Unequip" button (like Weapon/Body/Tool: the Stone Axe is the fallback)
Usage (repo root): python tools/patches/wood_axe_slot_step64.py "Project X.html"
Then: python tools/sync_src.py "Project X.html"   and   python tools/sync_src.py "Project X.html" --check
Refuses unless every anchor occurs exactly once; makes .bak-wood64; idempotent."""
import shutil, sys
from pathlib import Path

DONE = "/*rsk-axe-slot-v64*/"
NEED = "/*rsk-wood-axes-v63*/"

# (name, old, new) single replacements, each old must occur exactly once
REPL = [
 ("start-items", "items:{w_rusty:1,a_cloth:1,p_stone:1},eq:{w:'w_rusty',a:'a_cloth',p:'p_stone'}",
  "items:{w_rusty:1,a_cloth:1,p_stone:1,x_stone:1},eq:{w:'w_rusty',a:'a_cloth',p:'p_stone',x:'x_stone'}"),
 ("adv-order", "const GRID_ORDER=[null,'head',null,'amulet','a','offhand','gloves','legs','w','ring','boots','p'];",
  "const GRID_ORDER=[null,'head',null,'amulet','a','offhand','gloves','legs','w','ring','boots','p',null,null,'x'];/*rsk-axe-slot-v64*/"),
 ("slot-meta", "p:{label:'Tool',ico:", "x:{label:'Axe',ico:'\U0001FA93'},\n    p:{label:'Tool',ico:"),
 ("rch-meta", r"p:['Tool','\u26CF\uFE0F']};", r"p:['Tool','\u26CF\uFE0F'],x:['Axe','\uD83E\uDE93']};"),
 ("rch-cells", "var cells=LCOL.map(function(k,i){return slot2(k,1,i+1)}).join('')", "var cells=LCOL.map(function(k,i){return slot2(k,1,i+1)}).join('')+slot2('x',1,6)"),
 ("rch-rows", "grid-template-rows:repeat(5,48px)", "grid-template-rows:repeat(6,48px)"),
 ("unequip-adv", "if(eqId&&!['w','a','p'].includes(slot)){", "if(eqId&&!['w','a','p','x'].includes(slot)){"),
 ("unequip-rx", "if(eq&&['w','a','p'].indexOf(slot)<0)", "if(eq&&['w','a','p','x'].indexOf(slot)<0)"),
 ("rx-label", "boots:'Boots',p:'Tool'};", "boots:'Boots',p:'Tool',x:'Axe'};"),
 ("rx-icon", r"p:'\u26CF\uFE0F'};", r"p:'\u26CF\uFE0F',x:'\uD83E\uDE93'};"),
]

def main():
    if len(sys.argv) < 2:
        print('Usage: python tools/patches/wood_axe_slot_step64.py "Project X.html"'); sys.exit(1)
    p = Path(sys.argv[1])
    with open(p, encoding="utf-8", newline="") as f:
        s = f.read()
    if DONE in s:
        print("OK: already applied; nothing changed."); return
    if NEED not in s:
        print("REFUSED: step 63 (wood_axes_step63.py) is not applied yet. Nothing changed."); sys.exit(1)
    for name, a, b in REPL:
        if s.count(a) != 1:
            print(f"REFUSED: {name} anchor expected once, found {s.count(a)}. Nothing changed."); sys.exit(1)
    for name, a, b in REPL:
        s = s.replace(a, b, 1)
    shutil.copy2(p, p.with_name(p.name + ".bak-wood64"))
    with open(p, "w", encoding="utf-8", newline="") as f:
        f.write(s)
    print("OK: patched. Backup: " + p.name + ".bak-wood64")

if __name__ == "__main__":
    main()
