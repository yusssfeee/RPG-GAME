#!/usr/bin/env python3
"""Hide the old popup notifications (#toasts) that cover the gold box on desktop. The feed under Settings,
the XP bubble and Battle spoils stay. Undo: delete the <style id="rpg-no-toasts-v1"> block.

  python tools/patches/hide_old_toasts.py "Project X.html"
  python tools/add_new_blocks.py "Project X.html"
"""
import shutil, sys
from pathlib import Path

BLOCK = '<style id="rpg-no-toasts-v1">\n@media (min-width:901px){#toasts{display:none!important}}\n</style>\n'

def main():
    if len(sys.argv) < 2: sys.exit(__doc__)
    p = Path(sys.argv[1])
    if not p.is_file(): sys.exit(f"File not found: {p}")
    with open(p, encoding="utf-8", newline="") as f: s = f.read()
    crlf = "\r\n" in s
    block = BLOCK.replace("\n", "\r\n") if crlf else BLOCK
    if block in s: print("OK: already applied; nothing changed."); return
    if 'id="rpg-no-toasts-v1"' in s: sys.exit("REFUSED: block exists but differs. Nothing changed.")
    shutil.copy2(p, p.with_name(p.name + ".bak-toasts"))
    sep = '' if s.endswith('\n') else ('\r\n' if crlf else '\n')
    with open(p, "w", encoding="utf-8", newline="") as f: f.write(s + sep + block)
    print('OK: patched -> now run: python tools/add_new_blocks.py "%s"' % p.name)

if __name__ == "__main__": main()
