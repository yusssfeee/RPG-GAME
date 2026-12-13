#!/usr/bin/env python3
"""Apply the first reversible glass-skin pilot to the Adventuring side panels only.

The patch changes appearance only: one CSS block is appended to the canonical game.
It does not change HTML structure, JavaScript, gameplay, save data, or mobile styling.

Usage from the repository root:
  python tools/patches/ui_skin_adventuring_pilot.py "Project X.html"
  python tools/add_new_blocks.py "Project X.html"
  python tools/sync_src.py "Project X.html"
  python tools/sync_src.py "Project X.html" --check
  cd tests ; node run.js

Rollback: remove the <style id="rpg-skin-v1">...</style> block.
"""
import shutil
import sys
from pathlib import Path

ID = "rpg-skin-v1"
CSS = r'''<style id="rpg-skin-v1">
/* Pilot U2: Adventuring side panels only. CSS-only; desktop only. */
@media (min-width:901px){
  html body #rcp-l, html body #rcp-r{
    --skin-glass:rgba(8,32,48,.92);
    --skin-cyan:#3fe0ff;
    --skin-gold:#ffd36b;
    --skin-edge:rgba(120,230,255,.38);
    --skin-text:#eaf6ff;
    --skin-muted:#9fc4d8;
  }
  html body #rcp-l .rcp-body,
  html body #rcp-r .rcp-body{
    background:linear-gradient(145deg,rgba(10,43,62,.96),rgba(5,24,42,.94));
    border:1px solid var(--skin-edge);
    border-radius:16px;
    box-shadow:0 12px 30px rgba(0,0,0,.46),
      inset 0 0 0 1px rgba(63,224,255,.10),
      inset 0 0 22px rgba(63,224,255,.055),
      0 0 14px rgba(63,224,255,.09);
    -webkit-backdrop-filter:blur(10px);
    backdrop-filter:blur(10px);
  }
  html body #rcp-l .rcp-head,
  html body #rcp-r .rcp-head{
    padding:10px 13px 6px;
    color:var(--skin-text);
    font:700 14px/1.25 system-ui,"Segoe UI",Arial,sans-serif;
    letter-spacing:.2px;
    text-shadow:0 0 10px rgba(63,224,255,.20);
  }
  html body #rcp-l .rcp-tabs,
  html body #rcp-r .rcp-tabs{
    gap:5px;
    padding:2px 9px 8px;
    border-bottom:1px solid rgba(120,230,255,.22);
  }
  html body #rcp-l .rcp-tab,
  html body #rcp-r .rcp-tab{
    min-height:32px;
    padding:6px 7px;
    border:1px solid rgba(120,210,245,.22);
    border-radius:999px;
    background:linear-gradient(180deg,rgba(22,67,91,.86),rgba(13,45,67,.88));
    color:#c9e6f5;
    font:650 11px/1.2 system-ui,"Segoe UI",Arial,sans-serif;
    box-shadow:inset 0 1px 0 rgba(255,255,255,.06);
    transition:background .18s ease,border-color .18s ease,box-shadow .18s ease,color .18s ease;
  }
  html body #rcp-l .rcp-tab:hover,
  html body #rcp-r .rcp-tab:hover{
    border-color:rgba(63,224,255,.58);
    color:#fff;
    background:linear-gradient(180deg,rgba(27,91,121,.94),rgba(15,58,83,.94));
  }
  html body #rcp-l .rcp-tab.on,
  html body #rcp-r .rcp-tab.on{
    color:#fff;
    border-color:rgba(63,224,255,.92);
    background:linear-gradient(180deg,#218fc0,#12618f);
    box-shadow:0 0 0 1px rgba(63,224,255,.18),0 0 13px rgba(63,224,255,.30),inset 0 1px 0 rgba(255,255,255,.22);
  }
  html body #rcp-l .rcp-panes,
  html body #rcp-r .rcp-panes{padding:11px 12px;color:var(--skin-text)}
  html body #rcp-l .rcp-soon,
  html body #rcp-r .rcp-soon{color:var(--skin-muted);font-size:11px}
  html body #rcp-l .rcp-h,
  html body #rcp-r .rcp-h{
    border:1px solid rgba(63,224,255,.52);
    border-radius:10px;
    background:linear-gradient(180deg,rgba(14,56,79,.98),rgba(7,30,48,.98));
    color:#c9f5ff;
    box-shadow:0 5px 17px rgba(0,0,0,.40),inset 0 0 12px rgba(63,224,255,.10),0 0 10px rgba(63,224,255,.12);
  }
  html body #rcp-l .rcp-h:hover,
  html body #rcp-r .rcp-h:hover{
    border-color:var(--skin-cyan);
    color:#fff;
    background:linear-gradient(180deg,rgba(25,94,125,.98),rgba(9,43,65,.98));
  }
  html body #rcp-l .rcl-sum{gap:5px 10px;color:var(--skin-muted)}
  html body #rcp-l .rcl-sum b{color:var(--skin-gold)}
  html body #rcp-l .rcl-h{color:#74e8ff;text-shadow:0 0 8px rgba(63,224,255,.18)}
  html body #rcp-l .rcl-row{padding:5px 2px;border-bottom:1px solid rgba(120,230,255,.12);color:var(--skin-text)}
  html body #rcp-l .rcl-f{padding:7px 2px;border-top:1px solid rgba(120,230,255,.16)}
  html body #rcp-l .rcl-f small{color:var(--skin-muted)}
  html body #rcp-l .rcl-reset{
    position:sticky;
    bottom:0;
    margin-top:10px;
    padding:8px 10px;
    border:1px solid rgba(63,224,255,.42);
    border-radius:999px;
    background:linear-gradient(180deg,rgba(23,78,108,.98),rgba(10,43,66,.98));
    color:#eafaff;
    box-shadow:0 -5px 12px rgba(5,24,42,.65),inset 0 1px 0 rgba(255,255,255,.10);
  }
  html body #rcp-l .rcl-reset:hover{border-color:var(--skin-cyan);box-shadow:0 0 12px rgba(63,224,255,.20)}
}
</style>
'''

def main() -> None:
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    path = Path(sys.argv[1])
    if not path.is_file():
        raise SystemExit(f"File not found: {path}")

    with path.open("r", encoding="utf-8", newline="") as f:
        source = f.read()

    crlf = "\r\n" in source
    block = CSS.replace("\n", "\r\n") if crlf else CSS

    if block in source:
        print("OK: Adventuring glass-skin pilot already applied; nothing changed.")
        return
    if f'id="{ID}"' in source:
        raise SystemExit("REFUSED: rpg-skin-v1 exists but differs. Nothing changed.")
    for marker in ('id="rpg-combat-panels-v1"', 'id="rpg-combat-log-v1"', 'id="rpg-combat-fit-v1"'):
        if marker not in source:
            raise SystemExit(f"REFUSED: required Adventuring panel block {marker} is missing. Nothing changed.")
    if "</html>" not in source:
        raise SystemExit("REFUSED: canonical HTML closing tag was not found. Nothing changed.")

    backup = path.with_name(path.name + ".bak-skin")
    if backup.exists():
        raise SystemExit(f"REFUSED: backup already exists: {backup}. Nothing changed.")
    shutil.copy2(path, backup)
    sep = "" if source.endswith(("\n", "\r")) else ("\r\n" if crlf else "\n")
    with path.open("w", encoding="utf-8", newline="") as f:
        f.write(source + sep + block)
    print(f"OK: Adventuring glass-skin pilot appended. Backup: {backup.name}")
    print(f'Next: python tools/add_new_blocks.py "{path.name}"')
    print(f'Next: python tools/sync_src.py "{path.name}"')
    print(f'Next: python tools/sync_src.py "{path.name}" --check')
    print("Then: cd tests ; node run.js")

if __name__ == "__main__":
    main()
