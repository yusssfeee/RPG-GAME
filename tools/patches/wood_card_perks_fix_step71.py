#!/usr/bin/env python3
r"""Step 71: fix the item card of axes (needs step 68; works with or without step 70).
Bug: hovering an axe showed nothing, and clicking an axe (bag or Axe square) threw an error that dropped the game
back to the old "Equipment & Stats" page. Cause: the card code (a different script) called w5PerkList/w5PerkDesc
from the wood script, which it cannot see.
Fix: the wood script now exports both functions on window, and the card reads them from window inside a try/catch,
so an axe card can never break the screen again (worst case it just omits the perk lines).
Usage (repo root): python tools/patches/wood_card_perks_fix_step71.py "Project X.html"
Then: python tools/sync_src.py "Project X.html"   and   python tools/sync_src.py "Project X.html" --check
Refuses unless every anchor occurs exactly once; makes .bak-wood71; idempotent."""
import shutil, sys
from pathlib import Path

DONE = "/*rsk-card-fix-v71*/"
NEED = "/*rsk-axe-perks-v68*/"

REPL = [
 ("export", "function w5Pop(txt,col){",
  "/*rsk-card-fix-v71*/window.__w5PerkList=w5PerkList;window.__w5PerkDesc=w5PerkDesc;\nfunction w5Pop(txt,col){"),
 ("card", "w5PerkList(it.id).forEach(function(p){chips.push(chip(p[0],p[1]+'%',colors.special))});desc='Woodcutting tool'+w5PerkDesc(it.id)",
  "desc='Woodcutting tool';try{(window.__w5PerkList?window.__w5PerkList(it.id):[]).forEach(function(p){chips.push(chip(p[0],p[1]+'%',colors.special))});desc+=(window.__w5PerkDesc?window.__w5PerkDesc(it.id):'')}catch(_){}"),
]

def main():
    if len(sys.argv) < 2:
        print('Usage: python tools/patches/wood_card_perks_fix_step71.py "Project X.html"'); sys.exit(1)
    p = Path(sys.argv[1])
    with open(p, encoding="utf-8", newline="") as f:
        s = f.read()
    if DONE in s:
        print("OK: already applied; nothing changed."); return
    if NEED not in s:
        print("REFUSED: step 68 is not applied yet. Nothing changed."); sys.exit(1)
    for name, a, b in REPL:
        if s.count(a) != 1:
            print(f"REFUSED: {name} anchor expected once, found {s.count(a)}. Nothing changed."); sys.exit(1)
    eol = "\r\n" if "\r\n" in s else "\n"
    for name, a, b in REPL:
        s = s.replace(a, b.replace("\n", eol), 1)
    shutil.copy2(p, p.with_name(p.name + ".bak-wood71"))
    with open(p, "w", encoding="utf-8", newline="") as f:
        f.write(s)
    print("OK: patched. Backup: " + p.name + ".bak-wood71")

if __name__ == "__main__":
    main()
