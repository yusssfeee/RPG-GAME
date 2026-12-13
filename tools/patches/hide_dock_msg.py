#!/usr/bin/env python3
"""Hide the old status line (#msg inside #rpg-dock) that still pops up above the gold box on desktop:
"Harvested Radish for 8 coins.", "Level up! Mining is now level 64.", "Defeated the Acid Slime...",
"Smelted 1 Copper Bar...", "You were knocked out...". Gains still show in the feed under Settings.
NOTE: level-up and knocked-out messages are NOT in the feed, so they will no longer be shown anywhere.
Undo: delete the <style id="rpg-no-msg-v1"> block.

  python tools/patches/hide_dock_msg.py "Project X.html"
  python tools/add_new_blocks.py "Project X.html"
  python tools/sync_src.py "Project X.html"
"""
import shutil, sys
from pathlib import Path

BLOCK = '<style id="rpg-no-msg-v1">\n@media (min-width:901px){#rpg-dock #msg{display:none!important}}\n</style>\n'

def main():
    if len(sys.argv) < 2: sys.exit(__doc__)
    p = Path(sys.argv[1])
    if not p.is_file(): sys.exit(f"File not found: {p}")
    with open(p, encoding="utf-8", newline="") as f: s = f.read()
    crlf = "\r\n" in s
    block = BLOCK.replace("\n", "\r\n") if crlf else BLOCK
    if block in s: print("OK: already applied; nothing changed."); return
    if 'id="rpg-no-msg-v1"' in s: sys.exit("REFUSED: block exists but differs. Nothing changed.")
    shutil.copy2(p, p.with_name(p.name + ".bak-msg"))
    sep = '' if s.endswith('\n') else ('\r\n' if crlf else '\n')
    with open(p, "w", encoding="utf-8", newline="") as f: f.write(s + sep + block)
    print('OK: patched -> now run: python tools/add_new_blocks.py "%s"' % p.name)

if __name__ == "__main__": main()
