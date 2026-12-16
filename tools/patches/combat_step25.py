#!/usr/bin/env python3
"""Step 25 (1/n): remove the Stats box that sits above the gear grid in the Character window (Gear tab).

  python tools/patches/combat_step25.py "Project X.html"
  python tools/sync_src.py "Project X.html"

Undo: restore "Project X.html.bak-step25"."""
import shutil, sys
from pathlib import Path

EDITS = [
 ("return '<div class=\"rch-st\">'+stats()+'</div><div class=\"rch-g\">'+cells+'</div>';",
  "return /*s25*/'<div class=\"rch-g\">'+cells+'</div>';"),
]

def main():
    if len(sys.argv) < 2: sys.exit(__doc__)
    p = Path(sys.argv[1])
    if not p.is_file(): sys.exit(f"File not found: {p}")
    with open(p, encoding="utf-8", newline="") as f: s = f.read()
    if '/*s25*/' in s: print("OK: already applied; nothing changed."); return
    nl = "\r\n" if "\r\n" in s else "\n"
    for old, new in EDITS:
        a, b = old, new
        if s.count(a) != 1: a, b = old.replace("\n", nl), new.replace("\n", nl)
        if s.count(a) != 1: sys.exit(f"REFUSED: expected once, found {s.count(a)}: {old[:60]!r}. Nothing changed.")
        s = s.replace(a, b)
    shutil.copy2(p, p.with_name(p.name + ".bak-step25"))
    with open(p, "w", encoding="utf-8", newline="") as f: f.write(s)
    print('OK: patched -> now run: python tools/sync_src.py "Project X.html"')

if __name__ == "__main__": main()
