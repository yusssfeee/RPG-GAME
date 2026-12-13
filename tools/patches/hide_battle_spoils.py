#!/usr/bin/env python3
"""Hide the old Battle spoils panel (#battle-loot-feed) at the bottom of the Adventuring screen on desktop.
The new Battle log panel (combat side panels) replaces it. Nothing is deleted: the game scripts that fill the
panel keep working, it is only hidden. Undo: delete the <style id="rpg-no-spoils-v1"> block.

  python tools/patches/hide_battle_spoils.py "Project X.html"
  python tools/add_new_blocks.py "Project X.html"
  python tools/sync_src.py "Project X.html"
"""
import shutil, sys
from pathlib import Path

BLOCK = '<style id="rpg-no-spoils-v1">\n@media (min-width:901px){#battle-loot-feed{display:none!important}}\n</style>\n'

def main():
    if len(sys.argv) < 2: sys.exit(__doc__)
    p = Path(sys.argv[1])
    if not p.is_file(): sys.exit(f"File not found: {p}")
    with open(p, encoding="utf-8", newline="") as f: s = f.read()
    crlf = "\r\n" in s
    block = BLOCK.replace("\n", "\r\n") if crlf else BLOCK
    if block in s: print("OK: already applied; nothing changed."); return
    if 'id="rpg-no-spoils-v1"' in s: sys.exit("REFUSED: block exists but differs. Nothing changed.")
    shutil.copy2(p, p.with_name(p.name + ".bak-spoils"))
    sep = '' if s.endswith('\n') else ('\r\n' if crlf else '\n')
    with open(p, "w", encoding="utf-8", newline="") as f: f.write(s + sep + block)
    print('OK: patched -> now run: python tools/add_new_blocks.py "%s"' % p.name)

if __name__ == "__main__": main()
