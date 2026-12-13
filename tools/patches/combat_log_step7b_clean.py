#!/usr/bin/env python3
"""Combat side panels, step 7b: Battle log shows only YOUR combat events.
Removes monster info (name/HP/armor header, regen, drain) and loose floating-text lines.
Edits the existing step-7 block in place.

  python tools/patches/combat_log_step7b_clean.py "Project X.html"
  python tools/sync_src.py "Project X.html"

Undo: restore "Project X.html.bak-step7b"."""
import shutil, sys
from pathlib import Path

EDITS = [
 # 1. fight header: no monster name / HP / armor
 ("add('sep',(foe.b?'Boss: ':foe.elite?'Elite: ':'')+foe.n+' ('+Math.ceil(foe.hp)+' HP'+(foe.def?', armor '+foe.def:'')+')')",
  "add('sep','New fight')"),
 # 2. no monster regen summary
 ("if(regen>=1)add('info',foe.n+' regenerated about '+Math.round(regen)+' HP during the fight');", ""),
 # 3. end of fight without monster name
 ("end('end',f.n+' was defeated')", "end('end','Enemy defeated')"),
 # 4. no loose floating-text lines (these can carry XP / drop messages)
 ("else if(kind==='info'&&s!=='Block!'&&s!=='Dodge!')add('info',s);", ""),
 # 5. no monster-drain lines (monster healing is monster info)
 ("if(f.hp>hp)add('foe',f.n+' drained '+Math.round(f.hp-hp)+' HP');", ""),
 ("queueMicrotask(function(){safe(function(){if(fight===f&&f.ab==='drain'&&f.hp>hp)add('foe',f.n+' drained '+Math.round(f.hp-hp)+' HP')})});", ""),
]

def main():
    if len(sys.argv) < 2: sys.exit(__doc__)
    p = Path(sys.argv[1])
    if not p.is_file(): sys.exit(f"File not found: {p}")
    with open(p, encoding="utf-8", newline="") as f: s = f.read()
    if 'id="rpg-combat-events-v1"' not in s: sys.exit("REFUSED: run step 7 first. Nothing changed.")
    if "New fight')" in s and "regenerated about" not in s: print("OK: already applied; nothing changed."); return
    a = s.index('id="rpg-combat-events-v1"'); b = s.index("</script>", a)
    blk = s[a:b]
    for old, _ in EDITS:
        if blk.count(old) != 1: sys.exit(f"REFUSED: expected 1 match in step-7 block for:\n{old}\nNothing changed.")
    for old, new in EDITS: blk = blk.replace(old, new, 1)
    shutil.copy2(p, p.with_name(p.name + ".bak-step7b"))
    with open(p, "w", encoding="utf-8", newline="") as f: f.write(s[:a] + blk + s[b:])
    print('OK: patched -> now run: python tools/sync_src.py "%s"' % p.name)

if __name__ == "__main__": main()
