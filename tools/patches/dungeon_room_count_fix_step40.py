#!/usr/bin/env python3
"""Step 40: only dungeon fights advance the dungeon room (a mining monster beaten while a dungeon was
open also advanced it, past room 7 -> "undefined" rooms and endless monsters).
A save already stuck past the last room is put back at the greater-boss room.
Usage (repo root): python tools/patches/dungeon_room_count_fix_step40.py "Project X.html"
Refuses unless each anchor occurs exactly once; makes .bak-roomfix; idempotent.
"""
import re, shutil, sys
from pathlib import Path

FIX = "if(!S.dg.chest&&S.dg.room>=DGR.length)S.dg.room=DGR.length-1;"
EDITS = [
    ("dungeon fight tag", r"startFight\(f\);(?=\s*if\(r==='z'\))", "f.dgf=1;/*rsk-roomfix-v1*/startFight(f);"),
    ("win", r"if\(S\.dg\)\{S\.dg\.room\+\+;if\(f\.fin\)S\.dg\.chest=true\}",
     "if(S.dg&&f.dgf){S.dg.room++;if(f.fin)S.dg.chest=true}"),
    ("dgDoor", r"(?=const d=dgDef\(\),r=DGR\[S\.dg\.room\],m=d\.dm)", FIX),
    ("dungeon view", r"(?=const d=dgDef\(\),r=DGR\[S\.dg\.room\],dots=)", FIX),
]

def main():
    if len(sys.argv) < 2:
        print('Usage: python tools/patches/dungeon_room_count_fix_step40.py "Project X.html"'); sys.exit(1)
    p = Path(sys.argv[1])
    with open(p, encoding="utf-8", newline="") as f:
        s = f.read()
    if "/*rsk-roomfix-v1*/" in s:
        print("OK: already applied; nothing changed."); return
    for name, rx, new in EDITS:
        s, n = re.subn(rx, lambda m: new, s)
        if n != 1:
            print(f"REFUSED: {name} anchor expected once, found {n}. Nothing changed."); sys.exit(1)
    shutil.copy2(p, p.with_name(p.name + ".bak-roomfix"))
    with open(p, "w", encoding="utf-8", newline="") as f:
        f.write(s)
    print("OK: patched. Backup: " + p.name + ".bak-roomfix")

if __name__ == "__main__":
    main()
