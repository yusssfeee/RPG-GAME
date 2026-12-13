#!/usr/bin/env python3
"""Appends a note about the Battle log / Monster panel status to docs/combat-side-panels-roadmap.md.
Only adds text at the end of the file; changes nothing else. Safe to run twice.

  python tools/patches/roadmap_note_battle_log.py

Undo: restore "docs/combat-side-panels-roadmap.md.bak-note"."""
import shutil, sys
from pathlib import Path

MARK = "### ملاحظة: Battle log وحسابات الضرر (قرار مؤقت)"
NOTE = """
### ملاحظة: Battle log وحسابات الضرر (قرار مؤقت)

- **القرار:** صيغة Battle log الحالية (السكربت `combat_log_step7c_simple.py`) مقبولة مؤقتاً. حسابات الضرر في اللعبة ستتغير لاحقاً، فلا نطوّر عرض الضرر المستمر الآن.
- **ما تم:** سطور قصيرة، بلا معلومات وحش ولا دروبات، وألوان مأخوذة من ألوان حالات اللعبة. الضرر المستمر (Burning / Poisoned / Bleeding) سطر واحد يتعدل ويكبر بدل سطر لكل ثانية.
- **حد معروف:** إن تجدد التأثير بأكثر من ضربة، أو طال القتال، قد ينزل سطر الضرر المستمر إلى أسفل السجل ويبقى رقمه يتحدث دون أن يراه اللاعب. لم يُعالَج بعد.
- **أفكار مؤجلة (لم تُجرَّب):** نقل السطر المتحدث إلى أعلى السجل، أو شريط ثابت أعلى اللوحة للتأثيرات النشطة مع مجموع ضررها. تُراجَع عند تغيير حسابات الضرر.
- **Monster:** تعرض الصورة والمستوى وXP والعملات والدرع والمراوغة والدروبات بأيقوناتها (`combat_monster_step8_panel.py`). صور الوحوش والأيقونات الحالية قديمة ومؤقتة، وستُستبدل لاحقاً.
- **ترتيب تشغيل السكربتات:** step6 ثم step7 ثم step7c (يستبدل كتلة step7) ثم step8.
"""

def main():
    p = Path("docs/combat-side-panels-roadmap.md")
    if not p.is_file(): sys.exit(f"File not found: {p} (run from the project folder). Nothing changed.")
    with open(p, encoding="utf-8", newline="") as f: s = f.read()
    if MARK in s: print("OK: note already present; nothing changed."); return
    nl = "\r\n" if "\r\n" in s else "\n"
    shutil.copy2(p, p.with_name(p.name + ".bak-note"))
    out = s + ("" if s.endswith(("\n", "\r\n")) else nl) + NOTE.replace("\n", nl)
    with open(p, "w", encoding="utf-8", newline="") as f: f.write(out)
    print("OK: note added to", p)

if __name__ == "__main__": main()
