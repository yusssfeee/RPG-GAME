#!/usr/bin/env python3
"""Step 18 (needs step 17):
  Only the TOP stats part of the item card (damage etc.), not the skills below:
  1) Each stat becomes one list row: [icon] VALUE label  (value bold and coloured, label light), single column.
  2) New original icons per stat type (physical damage, magic, armor, health, speed, crit, cooldown haste,
     penetration, mana). Any stat name not recognised keeps its old icon.
  Everything lives inside the same block that step17 added, so sync_src.py keeps working.

  python tools/patches/gear_step18.py "Project X.html"
  python tools/sync_src.py "Project X.html"

Undo: restore "Project X.html.bak-step18"."""
import shutil, sys
from pathlib import Path

JS18 = r"""    /*s18*/
    (function(){
      var S=function(p){return '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">'+p+'</svg>'};
      var I={
        dmg:S('<path d="M19 5l-9 9"/><path d="M19 5h-4M19 5v4"/><path d="M8 12l4 4"/><path d="M10 14l-5 5"/>'),
        magic:S('<circle cx="12" cy="12" r="4"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3M5 5l2 2M17 17l2 2M19 5l-2 2M7 17l-2 2"/>'),
        armor:S('<path d="M12 2.5l8 4.5v10l-8 4.5-8-4.5V7z"/><path d="M12 8v8M8.5 12h7"/>'),
        hp:S('<path d="M12 20s-7-4.5-7-10a4 4 0 0 1 7-2.5A4 4 0 0 1 19 10c0 5.5-7 10-7 10z"/>'),
        speed:S('<path d="M5 6l6 6-6 6"/><path d="M12 6l6 6-6 6"/>'),
        crit:S('<circle cx="12" cy="12" r="7"/><path d="M12 2v6M12 16v6M2 12h6M16 12h6"/>'),
        haste:S('<path d="M20 12a8 8 0 1 1-3-6.2"/><path d="M20 4v4h-4"/><path d="M12 8v4l3 2"/>'),
        pen:S('<path d="M3 12h14"/><path d="M13 7l5 5-5 5"/><path d="M20 6v12"/>'),
        mana:S('<path d="M12 3s6 6.5 6 11a6 6 0 0 1-12 0c0-4.5 6-11 6-11z"/>')
      };
      function pick(n){
        n=String(n||'').toLowerCase();
        if(/crit/.test(n))return I.crit;
        if(/haste|cooldown/.test(n))return I.haste;
        if(/penetr|leth|pierce/.test(n))return I.pen;
        if(/magic|spell|arcane|\bap\b|^ap/.test(n))return I.magic;
        if(/speed|move|agil/.test(n))return I.speed;
        if(/armou?r|defen|resist/.test(n))return I.armor;
        if(/health|\bhp\b|^hp|life|vital/.test(n))return I.hp;
        if(/mana|energy|^mp\b/.test(n))return I.mana;
        if(/damage|attack|\batk\b|phys|power|strength|^str/.test(n))return I.dmg;
        return null;
      }
      function wrap(){
        var o=window.__statIcon;
        if(o&&o.__s18)return;
        var f=function(n){var r=pick(n);return r||(o?o(n):'')};
        f.__s18=1;
        window.__statIcon=f;
      }
      wrap();
      window.addEventListener('DOMContentLoaded',wrap);
      window.addEventListener('load',wrap);
      setTimeout(wrap,800);
      var st5=document.createElement('style');
      var K='html body:not(.s18x) :is(#rpg-item-tooltip-v2,#cmp-tip)';
      st5.textContent=
        K+' .stats{display:flex;flex-direction:column;gap:3px;margin-top:10px;padding-top:8px;border-top:1px solid #ffffff18}'+
        K+' .st{display:flex;align-items:center;gap:8px;padding:1px 0;border:0;background:none;border-radius:0}'+
        K+' .st .ic svg{width:18px;height:18px}'+
        K+' .st .tx{display:flex;flex-direction:row;align-items:baseline;gap:6px;flex-wrap:wrap}'+
        K+' .st b{order:-1;font-size:15px;font-weight:700;color:var(--c)}'+
        K+' .st em{font-size:14px;color:#e8dfca}';
      document.head.appendChild(st5);
    })();
"""

def main():
    if len(sys.argv) < 2: sys.exit(__doc__)
    p = Path(sys.argv[1])
    if not p.is_file(): sys.exit(f"File not found: {p}")
    with open(p, encoding="utf-8", newline="") as f: s = f.read()
    if '/*s18*/' in s: print("OK: already applied; nothing changed."); return
    if '/*s17*/' not in s: sys.exit("REFUSED: step17 is not applied. Nothing changed.")
    nl = "\r\n" if "\r\n" in s else "\n"
    anchor = "    document.head.appendChild(st4);" + nl
    if s.count(anchor) != 1: sys.exit(f"REFUSED: step17 style block expected once, found {s.count(anchor)}. Nothing changed.")
    s = s.replace(anchor, anchor + JS18.replace("\n", nl))
    shutil.copy2(p, p.with_name(p.name + ".bak-step18"))
    with open(p, "w", encoding="utf-8", newline="") as f: f.write(s)
    print('OK: patched -> now run: python tools/sync_src.py "Project X.html"')

if __name__ == "__main__": main()
