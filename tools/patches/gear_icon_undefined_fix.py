#!/usr/bin/env python3
"""Fix: the word "undefined" shows before some gear names (e.g. "undefinedIron Helm") in the Battle log (117)
and in the gain feed (053). iIcon(item) returns undefined for some gear, so a chest icon is used instead.
Undo: restore "Project X.html.bak-undef".

  python tools/patches/gear_icon_undefined_fix.py "Project X.html"
  python tools/sync_src.py "Project X.html"
"""
import shutil, sys
from pathlib import Path

EDITS = [
    ("return '<i class=\"rcl-ic\">'+(it?iIcon(it):gIcon(id))+'</i>'",
     "return '<i class=\"rcl-ic\">'+((it?iIcon(it):gIcon(id))||icon('chest','#d6ad62'))+'</i>'"),
    ("if(kind==='gear'){const it=IT.find(x=>x.id===id);if(it)return iIcon(it)}",
     "if(kind==='gear'){const it=IT.find(x=>x.id===id);if(it)return iIcon(it)||icon('chest','#d6ad62')}"),
]

def main():
    if len(sys.argv) < 2: sys.exit(__doc__)
    p = Path(sys.argv[1])
    if not p.is_file(): sys.exit(f"File not found: {p}")
    with open(p, encoding="utf-8", newline="") as f: s = f.read()
    done = [new in s for _, new in EDITS]
    if all(done): print("OK: already applied; nothing changed."); return
    for old, new in EDITS:
        if new in s: continue
        n = s.count(old)
        if n != 1: sys.exit(f"REFUSED: expected 1 match, found {n} for: {old}\nNothing changed.")
    for old, new in EDITS:
        if new not in s: s = s.replace(old, new, 1)
    shutil.copy2(p, p.with_name(p.name + ".bak-undef"))
    with open(p, "w", encoding="utf-8", newline="") as f: f.write(s)
    print('OK: patched -> now run: python tools/sync_src.py "%s"' % p.name)

if __name__ == "__main__": main()
