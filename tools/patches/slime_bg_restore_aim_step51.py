#!/usr/bin/env python3
r"""Step 51: put the monster / door / summon runes back where they stood before step 50.
Restores the original placement values (AX/AY and the AIM offsets). The new external Slime Cave picture from step 50 stays.
Works whether or not step 50 was applied (if the values are already the originals it changes nothing).
Usage (repo root): python tools/patches/slime_bg_restore_aim_step51.py "Project X.html"
Then: python tools/sync_src.py "Project X.html"   and   python tools/sync_src.py "Project X.html" --check
Refuses unless each value line occurs exactly once; makes .bak-aimrestore. Undo: restore that backup."""
import shutil, sys
from pathlib import Path

PAIRS = [
    ("anchor", "var AX=.5,AY=.72,IW=1672,IH=941;", "var AX=.508,AY=.638,IW=1672,IH=941;"),
    ("aim-offsets", "var AIM_DX=0,AIM_DY=0,feet={}", "var AIM_DX=.0237,AIM_DY=.0146,feet={}"),
]

def main():
    if len(sys.argv) < 2:
        print('Usage: python tools/patches/slime_bg_restore_aim_step51.py "Project X.html"'); sys.exit(1)
    p = Path(sys.argv[1])
    with open(p, encoding="utf-8", newline="") as f:
        s = f.read()
    todo = []
    for name, changed, original in PAIRS:
        c, o = s.count(changed), s.count(original)
        if c == 1 and o == 0:
            todo.append((changed, original))
        elif c == 0 and o == 1:
            continue
        else:
            print(f"REFUSED: {name}: unexpected state (changed={c}, original={o}). Nothing changed."); sys.exit(1)
    if not todo:
        print("OK: already at the original values; nothing changed."); return
    for changed, original in todo:
        s = s.replace(changed, original, 1)
    shutil.copy2(p, p.with_name(p.name + ".bak-aimrestore"))
    with open(p, "w", encoding="utf-8", newline="") as f:
        f.write(s)
    print("OK: monster/runes placement restored. Backup: " + p.name + ".bak-aimrestore")

if __name__ == "__main__":
    main()
