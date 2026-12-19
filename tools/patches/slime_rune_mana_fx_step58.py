#!/usr/bin/env python3
r"""Step 58 (run after step 55): rune letters and mana particles on the magic circle under the monster.
 6 rune glyphs rise slowly from the circle's lower area and fade out; 10 calm mana particles drift up.
 CSS-only animation (no timers). Colour follows the monster type (read from the fight's name; default blue).
 The effect layer lives INSIDE .rsk-rc, so it follows the circle's position and size automatically.
Usage (repo root): python tools/patches/slime_rune_mana_fx_step58.py "Project X.html"
Then: python tools/sync_src.py "Project X.html"   and   python tools/sync_src.py "Project X.html" --check
Refuses unless step 55 is present and every anchor occurs exactly once; makes .bak-fx; idempotent."""
import shutil, sys
from pathlib import Path

MARK = "/*rsk-fx-v1*/"
PREREQ = "rskGlow 2.6s ease-in-out infinite alternate"

JS = r'''/*rsk-fx-v1*/
(function(){if(document.getElementById('rsk-fx-css'))return;var s=document.createElement('style');s.id='rsk-fx-css';
s.textContent='.rsk-fx{position:absolute;left:0;top:0;width:100%;height:100%;pointer-events:none;container-type:size;overflow:visible}'
+'.rsk-fr{position:absolute;font-style:normal;font-size:clamp(10px,10cqh,20px);line-height:1;color:rgba(var(--fx),.95);text-shadow:0 0 6px rgba(var(--fx),.9),0 0 14px rgba(var(--fx),.5);font-family:Segoe UI Historic,Noto Sans Runic,Segoe UI Symbol,serif;opacity:0;animation:rskRuneUp 9s ease-in-out infinite}'
+'@keyframes rskRuneUp{0%{opacity:0;transform:translateY(0) scale(.8)}18%{opacity:.9}70%{opacity:.5}100%{opacity:0;transform:translateY(-95cqh) scale(1.1)}}'
+'.rsk-fm{position:absolute;bottom:25%;width:4px;height:4px;border-radius:50%;background:rgba(var(--fx),.95);box-shadow:0 0 6px 2px rgba(var(--fx),.6);opacity:0;animation:rskManaUp 6s ease-in-out infinite}'
+'@keyframes rskManaUp{0%{opacity:0;transform:translate(0,0)}20%{opacity:.9}100%{opacity:0;transform:translate(6px,-70cqh)}}';
document.head.appendChild(s)})();
function rskFxRgb(f){var n=String((f&&(f.name||f.n||(f.foe&&f.foe.name)||f.id))||'').toLowerCase();
 if(/acid/.test(n))return '140,255,90';
 if(/frost|ice|frozen/.test(n))return '170,235,255';
 if(/magma|cinder|ember|dragon|infernal|fire|flame/.test(n))return '255,140,60';
 if(/void|lich|shadow|ghost|banshee|crown|imp/.test(n))return '185,115,255';
 if(/thorn|wolf|bramble|guardian|goblin|forest/.test(n))return '120,230,130';
 return '110,200,255'}
function rskFxHtml(){var R=['\u16A0','\u16A2','\u16A6','\u16B1','\u16B7','\u16C9'],h='<div class="rsk-fx" style="--fx:'+rskFxRgb(lastFoe)+'">',i;
 for(i=0;i<6;i++)h+='<i class="rsk-fr" style="left:'+(14+i*14.5)+'%;bottom:'+(18+(i%3)*8)+'%;animation-delay:-'+(i*1.5).toFixed(1)+'s">'+R[i]+'</i>';
 for(i=0;i<10;i++)h+='<b class="rsk-fm" style="left:'+(10+((i*37)%80))+'%;animation-delay:-'+(i*0.9).toFixed(1)+'s;animation-duration:'+(5+(i%4))+'s"></b>';
 return h+'</div>'}
function rskFxTint(f){var c=rskFxRgb(f),a=document.querySelectorAll('.rsk-fx'),i;for(i=0;i<a.length;i++)a[i].style.setProperty('--fx',c)}
'''

EDITS = [
 ("fn-anchor", "function rskRuneSvg(){", JS + "function rskRuneSvg(){"),
 ("svg-end", "stroke=\"#e8f8ff\"/></g></svg>';", "stroke=\"#e8f8ff\"/></g></svg>'+rskFxHtml();"),
 ("foe-tint", "lastFoe=fight;", "lastFoe=fight;try{rskFxTint(fight)}catch(e){}"),
]

def main():
    if len(sys.argv) < 2:
        print('Usage: python tools/patches/slime_rune_mana_fx_step58.py "Project X.html"'); sys.exit(1)
    p = Path(sys.argv[1])
    with open(p, encoding="utf-8", newline="") as f:
        s = f.read()
    if MARK in s:
        print("OK: already applied; nothing changed."); return
    if PREREQ not in s:
        print("REFUSED: run step 55 first. Nothing changed."); sys.exit(1)
    for name, a, b in EDITS:
        if s.count(a) != 1:
            print(f"REFUSED: {name} anchor expected once, found {s.count(a)}. Nothing changed."); sys.exit(1)
    for name, a, b in EDITS:
        s = s.replace(a, b, 1)
    shutil.copy2(p, p.with_name(p.name + ".bak-fx"))
    with open(p, "w", encoding="utf-8", newline="") as f:
        f.write(s)
    print("OK: patched. Backup: " + p.name + ".bak-fx")

if __name__ == "__main__":
    main()
