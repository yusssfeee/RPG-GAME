#!/usr/bin/env python3
"""Fix: the glow on the nav bars jumps back to the previous section a moment after opening Farming/Husbandry.
Cause (script 115-anon.js): when the only .rpg-skill-ring[title] in the page is a HIDDEN one left over from
another section, it was treated as the active skill and beat the real active button once the 1.5 s click
grace period ended. Now a hidden ring is only used as a last resort, and never when it disagrees with
the button that is really active.
Undo: restore "Project X.html.bak-glow".

  python tools/patches/nav_glow_hidden_ring_fix.py "Project X.html"
  python tools/sync_src.py "Project X.html"
"""
import shutil, sys
from pathlib import Path

EDITS = [
    ("else if(ring)actKey=ring.k;",
     "else if(ring&&ring.vis)actKey=ring.k;"),
    ("else if(actL.length===1)actKey=actL[0].k;",
     "else if(actL.length===1)actKey=actL[0].k;else if(ring)actKey=ring.k;"),
    ("if(picked&&ring&&ring.k===pick)pick=null;",
     "if(picked&&ring&&ring.k===pick)pick=null;if(ring&&!ring.vis&&actKey&&actKey!=='-'&&ring.k!==actKey)ring=null;/*glow-fix-v1*/"),
]

def main():
    if len(sys.argv) < 2: sys.exit(__doc__)
    p = Path(sys.argv[1])
    if not p.is_file(): sys.exit(f"File not found: {p}")
    with open(p, encoding="utf-8", newline="") as f: s = f.read()
    if "/*glow-fix-v1*/" in s: print("OK: already applied; nothing changed."); return
    for old, _ in EDITS:
        n = s.count(old)
        if n != 1: sys.exit(f"REFUSED: expected 1 match, found {n} for: {old}\nNothing changed.")
    for old, new in EDITS: s = s.replace(old, new, 1)
    shutil.copy2(p, p.with_name(p.name + ".bak-glow"))
    with open(p, "w", encoding="utf-8", newline="") as f: f.write(s)
    print('OK: patched -> now run: python tools/sync_src.py "%s"' % p.name)

if __name__ == "__main__": main()
