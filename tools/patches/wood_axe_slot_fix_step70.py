#!/usr/bin/env python3
r"""Step 70: fix the Axe slot in the Adventurer window (needs step 69).
Bug: clicking the Axe square threw an error and the game fell back to the old "Equipment & Stats" page.
Fix:
 A) The Axe square no longer carries data-slot="x" (old popup/tooltip code did not know that slot); it keeps data-aslot.
 B) Clicking it opens the Tools tab of the equipment bag (axes + pickaxes), and selects your equipped axe. Click again = back to All.
 C) The Axe square lights up while the Tools tab is open.
Usage (repo root): python tools/patches/wood_axe_slot_fix_step70.py "Project X.html"
Then: python tools/sync_src.py "Project X.html"   and   python tools/sync_src.py "Project X.html" --check
Refuses unless every anchor occurs exactly once; makes .bak-wood70; idempotent."""
import shutil, sys
from pathlib import Path

DONE = "/*rsk-axe-fix-v70*/"
NEED = "/*rsk-axe-handles-v69*/"

REPL = [
 ("data-slot", """'" data-slot="'+k+'" data-aslot="'+k+'" style=""",
  """'" '+(k==='x'?'':'data-slot="'+k+'" ')+'data-aslot="'+k+'" style="""),
 ("sel", """(ast.tab===k?' sel':'')""", """(ast.tab===(k==='x'?'p':k)?' sel':'')"""),
 ("click", """ast.tab=ast.tab===k?'all':k;ast.id=eqId(k)||ast.id;""",
  """/*rsk-axe-fix-v70*/var tk=(k==='x'?'p':k);ast.tab=ast.tab===tk?'all':tk;ast.id=eqId(k)||ast.id;"""),
]

def main():
    if len(sys.argv) < 2:
        print('Usage: python tools/patches/wood_axe_slot_fix_step70.py "Project X.html"'); sys.exit(1)
    p = Path(sys.argv[1])
    with open(p, encoding="utf-8", newline="") as f:
        s = f.read()
    if DONE in s:
        print("OK: already applied; nothing changed."); return
    if NEED not in s:
        print("REFUSED: step 69 is not applied yet. Nothing changed."); sys.exit(1)
    for name, a, b in REPL:
        if s.count(a) != 1:
            print(f"REFUSED: {name} anchor expected once, found {s.count(a)}. Nothing changed."); sys.exit(1)
    for name, a, b in REPL:
        s = s.replace(a, b, 1)
    shutil.copy2(p, p.with_name(p.name + ".bak-wood70"))
    with open(p, "w", encoding="utf-8", newline="") as f:
        f.write(s)
    print("OK: patched. Backup: " + p.name + ".bak-wood70")

if __name__ == "__main__":
    main()
