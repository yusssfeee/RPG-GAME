#!/usr/bin/env python3
"""Step 49 (run after step 48): Battle log styling. Display only; combat rules and saved data format stay compatible.
 - Bigger text (11px -> 12px) and icons (13px -> 15px, actor badge 14px -> 16px).
 - Damage color/icon follows the weapon-card stat style: physical = orange + axe icon, magic = blue + magic icon,
   true damage = white + diamond icon. Your hits AND monster hits use these (the game has no damage type for monsters,
   their hits are reduced by armor, so they are shown as physical). Monster hits are no longer red.
 - Shield absorb is shown as: "Acid Slime hit 20 [axe] (-18 [shield icon])". Old saved lines (", shield 18") display the same way.
 - New fight line shows the monster name: "New fight: Acid Slime".
Usage (repo root): python tools/patches/combat_log_style_step49.py "Project X.html"
Then: python tools/sync_src.py "Project X.html"  and  python tools/sync_src.py "Project X.html" --check
Refuses unless each anchor occurs exactly once; makes .bak-logstyle; idempotent. Undo: restore that backup."""
import shutil, sys
from pathlib import Path

TAG = "/*rsk-logstyle-v1*/"
CSS = (r'''.rce .ri svg{width:15px;height:15px}.rce .rs svg{fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}'''
       r'''.rce .rb{width:16px;height:16px}''' + TAG)

JS = r'''var DC={phys:'#ff9b45',magic:'#58baff','true':'#ffffff'},DN={phys:'Physical damage',magic:'Magic damage','true':'True damage'},SHC='#72d6a0';
  var TRUEI='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2.5l9.5 9.5-9.5 9.5L2.5 12z"/><path d="M12 8v8M8 12h8"/></svg>';
  RI.claw=RI.claw.replace(/#ff6b6b/g,'#ff9b45');
  function sico(t){var si=window.__statIcon,svg=t==='true'?TRUEI:(si?si(t==='magic'?'magic damage':'physical damage'):'');return svg?'<span class="ri rs" title="'+DN[t]+'" style="color:'+DC[t]+'">'+svg+'</span>':ic(t)}
  function shico(){var si=window.__statIcon;return si?'<span class="ri rs" title="Absorbed by shield" style="color:'+SHC+'">'+si('shield')+'</span>':ic('guard')}
  function col(c,h){return '<span style="color:'+c+'">'+h+'</span>'}
  function rowHtml2(e){
    var c=String(e[0]),t=String(e[1]),m,ty,sh;
    if(c==='you'||c==='crit'){m=t.match(/^(.*?) (\d+)(?: (magic|true))?((?: \(crit\))?)$/);
      if(m){ty=m[3]||'phys';return bg(false)+ic(c==='crit'?'crit':'sword')+col(DC[ty],esc(m[1])+' '+m[2])+' '+sico(ty)+col(DC[ty],esc(m[4]))}}
    if(c==='foe'){m=t.match(/^(.*? hit )(\d+)(.*?)(?:, shield (\d+)| \(-(\d+) shield\))?$/);
      if(m){sh=+(m[4]||m[5]||0);return bg(true)+ic('claw')+col(DC.phys,esc(m[1])+m[2])+' '+sico('phys')+col(DC.phys,esc(m[3]))+(sh?' '+col(SHC,'(-'+sh+' ')+shico()+col(SHC,')'):'')}
      if(/^Enraged/.test(t))return bg(true)+ic('rage')+col('#f8d99b',esc(t))}
    return rowHtml(e);
  }
  '''

EDITS = [
 ("log css", "/*rsk-logicons-v1*/</style>", "/*rsk-logicons-v1*/" + CSS + "</style>"),
 ("font size", "font-size:11px;overflow-wrap:anywhere}.rce-sep", "font-size:12px;overflow-wrap:anywhere}.rce-sep"),
 ("shield text", "(abs?', shield '+abs:'')", "(abs?' (-'+abs+' shield)':'')"),
 ("new fight name", "add('sep','New fight')", "add('sep','New fight'+(fight.n?': '+fight.n:''))"),
 ("helpers", "var seen=null,was=false,cnt=-1;", JS + "var seen=null,was=false,cnt=-1;"),
 ("row render", "+rowHtml(e)+", "+rowHtml2(e)+"),
]

def main():
    if len(sys.argv) < 2:
        print('Usage: python tools/patches/combat_log_style_step49.py "Project X.html"'); sys.exit(1)
    p = Path(sys.argv[1])
    with open(p, encoding="utf-8", newline="") as f:
        s = f.read()
    if TAG in s:
        print("OK: already applied; nothing changed."); return
    if "/*rsk-logicons-v1*/" not in s:
        print("REFUSED: run step 48 first. Nothing changed."); sys.exit(1)
    for name, old, new in EDITS:
        if s.count(old) != 1:
            print(f"REFUSED: {name} anchor expected once, found {s.count(old)}. Nothing changed."); sys.exit(1)
    for name, old, new in EDITS:
        s = s.replace(old, new, 1)
    shutil.copy2(p, p.with_name(p.name + ".bak-logstyle"))
    with open(p, "w", encoding="utf-8", newline="") as f:
        f.write(s)
    print("OK: patched. Backup: " + p.name + ".bak-logstyle")

if __name__ == "__main__":
    main()
