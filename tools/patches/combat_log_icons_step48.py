#!/usr/bin/env python3
"""Step 48 (run after step 47): icons in the Battle log. Display only: saved log (S.clog) and combat rules are unchanged.
 - Actor badge before each line: blue = you, red = monster.
 - Event icon: hit, crit, guard, heal, focus, dodge, miss, used ability, monster hit, enraged, defeat/knocked out/left fight.
 - Damage-type icon after the number on your hits: physical / magic / true (only the types that exist in the game).
 - Effect icons: burning, poisoned, bleeding, slowed. All icons are inline SVG drawn here; no external files.
Usage (repo root): python tools/patches/combat_log_icons_step48.py "Project X.html"
Then: python tools/sync_src.py "Project X.html"   and   python tools/sync_src.py "Project X.html" --check
Refuses unless each anchor occurs exactly once; makes .bak-logicons; idempotent. Undo: restore that backup."""
import shutil, sys
from pathlib import Path

TAG = "/*rsk-logicons-v1*/"
CSS = (r'''.rce .ri{display:inline-block;vertical-align:-2px;margin-right:4px;line-height:0}.rce .ri svg{display:block}'''
       r'''.rce .rb{display:inline-block;width:14px;height:14px;border-radius:50%;box-sizing:border-box;padding:2px;vertical-align:-3px;margin-right:4px;border:1px solid}'''
       r'''.rce .rb svg{display:block;width:100%;height:100%}.rce .rb-you{background:#2f6fd6;border-color:#8fb8ff}.rce .rb-foe{background:#b3262e;border-color:#ff9a9a}'''
       + TAG)

JS = r'''var RI={sword:'<path d="M3 13L12 4" stroke="#dbe8f5" stroke-width="2.2" stroke-linecap="round"/><path d="M4.5 8.5l3 3" stroke="#d7b169" stroke-width="1.8" stroke-linecap="round"/><circle cx="2.8" cy="13.2" r="1.2" fill="#d7b169"/>',crit:'<polygon points="8,1 10,6 15,6.2 11,9.5 12.5,15 8,11.8 3.5,15 5,9.5 1,6.2 6,6" fill="#ffd84d"/>',guard:'<path d="M8 1l6 2v4c0 4-3 7-6 8-3-1-6-4-6-8V3z" fill="#6ec1ff"/>',heal:'<path d="M8 14S1.5 10 1.5 5.8A3.3 3.3 0 0 1 8 4.2 3.3 3.3 0 0 1 14.5 5.8C14.5 10 8 14 8 14z" fill="#7dffa0"/>',focus:'<path d="M1 8s2.7-5 7-5 7 5 7 5-2.7 5-7 5-7-5-7-5z" fill="none" stroke="#ffd84d" stroke-width="1.5"/><circle cx="8" cy="8" r="2.2" fill="#ffd84d"/>',dodge:'<path d="M13 2C7 2 3 6 3 11l-1 3 3-1c5 0 8-5 8-11z" fill="#9fb6cc"/>',miss:'<path d="M3.5 3.5l9 9M12.5 3.5l-9 9" stroke="#9fb6cc" stroke-width="2" stroke-linecap="round"/>',used:'<path d="M9 1L3 9h4l-1 6 7-9H9z" fill="#cfe3f5"/>',claw:'<path d="M3 2l3 12M7.5 2l3 12M12 2l3 12" stroke="#ff6b6b" stroke-width="1.7" stroke-linecap="round"/>',rage:'<path d="M8 1.5L15 14H1z" fill="#ff6b6b"/><rect x="7.2" y="6" width="1.6" height="4.5" fill="#0b131d"/><circle cx="8" cy="12" r="1" fill="#0b131d"/>',skull:'<path d="M8 1.5C4.7 1.5 3 3.8 3 6.4c0 1.7.8 2.8 2 3.4V12h6V9.8c1.2-.6 2-1.7 2-3.4C13 3.8 11.3 1.5 8 1.5z" fill="#f8d99b"/><circle cx="6" cy="6.5" r="1.3" fill="#0b131d"/><circle cx="10" cy="6.5" r="1.3" fill="#0b131d"/>',exit:'<path d="M6 3H3v10h3M7 8h7m-3-3l3 3-3 3" fill="none" stroke="#f8d99b" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>',burn:'<path d="M8 1c1 3 4 4.5 4 8a4 4 0 0 1-8 0c0-1.7.8-2.8 1.8-3.6C6 6.8 6.6 7.6 7 8 7.6 5.8 7.6 3.4 8 1z" fill="#ffb02a"/>',psn:'<path d="M7 2C5.2 5.2 3 7 3 9.8a4 4 0 0 0 8 0C11 7 8.8 5.2 7 2z" fill="#7dff6a"/><circle cx="12.5" cy="3.5" r="1.5" fill="none" stroke="#7dff6a" stroke-width="1.2"/><circle cx="13" cy="8" r="1" fill="none" stroke="#7dff6a" stroke-width="1.1"/>',bleed:'<path d="M6.5 2C4.8 5 3 6.8 3 9.4a3.7 3.7 0 0 0 7.4 0C10.4 6.8 8.2 5 6.5 2z" fill="#ff6a6a"/><path d="M12.5 8c-.8 1.4-1.6 2-1.6 3.2a1.6 1.6 0 0 0 3.2 0c0-1.2-.8-1.8-1.6-3.2z" fill="#ff6a6a"/>',slow:'<circle cx="8" cy="8" r="6" fill="none" stroke="#9fe6ff" stroke-width="1.6"/><path d="M8 4.5V8l2.8 1.8" fill="none" stroke="#9fe6ff" stroke-width="1.6" stroke-linecap="round"/>',phys:'<circle cx="8" cy="8" r="3.4" fill="#c8ccd2"/><path d="M8 1v2.4M8 12.6V15M1 8h2.4M12.6 8H15M3 3l1.7 1.7M11.3 11.3L13 13M13 3l-1.7 1.7M4.7 11.3L3 13" stroke="#c8ccd2" stroke-width="1.4" stroke-linecap="round"/>',magic:'<path d="M8 1l1.6 5.4L15 8l-5.4 1.6L8 15l-1.6-5.4L1 8l5.4-1.6z" fill="#b98cff"/>',true:'<path d="M8 1l7 7-7 7-7-7z" fill="#ffffff" stroke="#d7b169" stroke-width="1.2"/>'};
  var RT={sword:'Your hit',crit:'Critical hit',guard:'Guard',heal:'Healing',focus:'Focus',dodge:'Dodged',miss:'Missed',used:'Ability used',claw:'Monster hit',rage:'Enraged',skull:'End of fight',exit:'Left the fight',burn:'Burning',psn:'Poisoned',bleed:'Bleeding',slow:'Slowed',phys:'Physical damage',magic:'Magic damage','true':'True damage'};
  var YB='<svg viewBox="0 0 10 10"><circle cx="5" cy="3.2" r="1.8" fill="#fff"/><path d="M1.5 9c0-2 1.5-3.2 3.5-3.2S8.5 7 8.5 9z" fill="#fff"/></svg>',MB='<svg viewBox="0 0 10 10"><path d="M1 2l2 1.5h4L9 2 8.5 6 7 9 5 7.5 3 9 1.5 6z" fill="#fff"/></svg>';
  function ic(k){return '<span class="ri" title="'+RT[k]+'"><svg viewBox="0 0 16 16" width="13" height="13">'+RI[k]+'</svg></span>'}
  function bg(f){return f?'<span class="rb rb-foe" title="Monster">'+MB+'</span>':'<span class="rb rb-you" title="You">'+YB+'</span>'}
  function rowHtml(e){
    var c=String(e[0]),t=String(e[1]),f={foe:1,slow:1,burn:1,psn:1,bleed:1}[c]===1,k,h=esc(t),m;
    if(c==='sep')return h;
    if(c==='end')return ic(/left/.test(t)?'exit':'skull')+h;
    k={you:'sword',crit:'crit',foe:'claw',heal:'heal',guard:'guard',focus:'focus',slow:'slow',burn:'burn',psn:'psn',bleed:'bleed',info:'used'}[c];
    if(c==='info')k=/^Missed/.test(t)?'miss':/^Dodged/.test(t)?'dodge':'used';
    if(c==='foe'&&/^Enraged/.test(t))k='rage';
    if(!k)return h;
    if(c==='you'||c==='crit'){m=t.match(/^(.*?) (\d+)(?: (magic|true))?((?: \(crit\))?)$/);if(m)h=esc(m[1])+' '+m[2]+' '+ic(m[3]||'phys')+esc(m[4])}
    return bg(f)+ic(k)+h;
  }
  '''

EDITS = [
 ("icon css", "/*rsk-logorder-v1*/</style>", "/*rsk-logorder-v1*/" + CSS + "</style>"),
 ("icon helpers", "var seen=null,was=false,cnt=-1;", JS + "var seen=null,was=false,cnt=-1;"),
 ("row render", "+'\">'+esc(e[1])+'</div>'}).join('')", "+'\">'+rowHtml(e)+'</div>'}).join('')"),
]

def main():
    if len(sys.argv) < 2:
        print('Usage: python tools/patches/combat_log_icons_step48.py "Project X.html"'); sys.exit(1)
    p = Path(sys.argv[1])
    with open(p, encoding="utf-8", newline="") as f:
        s = f.read()
    if TAG in s:
        print("OK: already applied; nothing changed."); return
    if "/*rsk-logorder-v1*/" not in s:
        print("REFUSED: run step 47 first. Nothing changed."); sys.exit(1)
    for name, old, new in EDITS:
        if s.count(old) != 1:
            print(f"REFUSED: {name} anchor expected once, found {s.count(old)}. Nothing changed."); sys.exit(1)
    for name, old, new in EDITS:
        s = s.replace(old, new, 1)
    shutil.copy2(p, p.with_name(p.name + ".bak-logicons"))
    with open(p, "w", encoding="utf-8", newline="") as f:
        f.write(s)
    print("OK: patched. Backup: " + p.name + ".bak-logicons")

if __name__ == "__main__":
    main()
