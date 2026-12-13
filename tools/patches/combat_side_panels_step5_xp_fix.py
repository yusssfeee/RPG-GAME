#!/usr/bin/env python3
"""Step 5: (1) green XP bubble shows the combat total incl. bonus (keys 'fight' vs 'combat');
(2) left panel no longer shifts ~15px when the page scrollbar appears. Needs step 4.

  python tools/patches/combat_side_panels_step5_xp_fix.py "Project X.html"
  python tools/sync_src.py "Project X.html"
"""
import shutil, sys
from pathlib import Path

EDITS = [
 ("""function applyXp(k){
  var f=rows[k]&&rows[k].__f;if(!f)return;
  var base=xnum(document.getElementById('rpg-xp-flash-'+k)),total=xnum(document.getElementById('rsk-side-xp-'+k));
  if(total==null)total=xnum(document.querySelector('.v4x[data-xk="'+k+'"] b'));
""",
  """function applyXp(k){
  var x=k==='fight'?'combat':k,a=k==='combat'?'fight':k;/*xp-key-alias*/
  var f=(rows[k]&&rows[k].__f)||(rows[a]&&rows[a].__f)||(rows[x]&&rows[x].__f);if(!f)return;
  var base=xnum(document.getElementById('rpg-xp-flash-'+a)||document.getElementById('rpg-xp-flash-'+x)),total=xnum(document.getElementById('rsk-side-xp-'+x)||document.getElementById('rsk-side-xp-'+a));
  if(total==null)total=xnum(document.querySelector('.v4x[data-xk="'+x+'"] b'));
"""),
 ("""if(k==='l'){r.style.right=Math.round(cw-(pr.left-GAP))+'px';r.style.left='auto'}""",
  """if(k==='l'){r.style.left=Math.round(pr.left-GAP-HND-w)+'px';r.style.right='auto'}"""),
]

def main():
    if len(sys.argv) < 2: sys.exit(__doc__)
    p = Path(sys.argv[1])
    if not p.is_file(): sys.exit(f"File not found: {p}")
    with open(p, encoding="utf-8", newline="") as f: s = f.read()
    nl = "\r\n" if "\r\n" in s else "\n"
    edits = [(a.replace("\n", nl), b.replace("\n", nl)) for a, b in EDITS]
    if all(b in s for a, b in edits): print("OK: already applied; nothing changed."); return
    for a, b in edits:
        if s.count(a) != 1: sys.exit("REFUSED: expected code not found once: %r. Nothing changed." % a[:60])
        s = s.replace(a, b)
    shutil.copy2(p, p.with_name(p.name + ".bak-panels5"))
    with open(p, "w", encoding="utf-8", newline="") as f: f.write(s)
    print('OK: patched -> now run: python tools/sync_src.py "%s"' % p.name)

if __name__ == "__main__": main()
