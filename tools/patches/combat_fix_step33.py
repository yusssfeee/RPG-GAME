#!/usr/bin/env python3
"""Step 33 (desktop dungeon combat): fixes on top of step 32 v2.
 - the HUD strip is anchored to the VISIBLE Battle log box (.rcp-body) instead of the wider #rcp-bottom container,
   and uses the viewport size without scrollbars, so the hero icon/bars and the ability row no longer spill over
   the neighbouring panels
 - the monster / rune / fountain / chest stand with their FEET (bottom of the art) on one shared point: the
   target marked with the purple line (a bit right of and below the circle centre). Tune AIM_DX / AIM_DY
   (fractions of the background width) to move that point.
 - screen B door = rune pillar (feet at the bottom of the art), camp = healing fountain, treasure room = treasure
   chest (all inline SVG, glowing). The camp hint text says "healing fountain" instead of "campfire".
 - the entrance glow and bubbles start at that shared point.
Needs step 32 v2. Usage (repo root): python tools/patches/combat_fix_step33.py "Project X.html"
Refuses unless each anchor occurs exactly once; makes .bak-fix; idempotent.
"""
import shutil, sys
from pathlib import Path

NEED = "/*rsk-hud-v2*/"
TAG = "/*rsk-fix-v1*/"
J_START = "      var RUNE='"
J_END = "      var RAISE=56;"
CSS_A = "/*rsk-hud-css-v2:"

EDITS = [
    ("var r=bot.getBoundingClientRect();",
     "var bb=bot.querySelector('.rcp-body'),r=(bb||bot).getBoundingClientRect();"),
    ("Math.round(innerWidth-r.right)", "Math.round(document.documentElement.clientWidth-r.right)"),
    ("Math.round(innerHeight-r.top+8)", "Math.round(document.documentElement.clientHeight-r.top+8)"),
    ("var feet={},mids={},aimObs=null;", "var AIM_DX=.0237,AIM_DY=.0146,feet={},mids={},aimObs=null;"),
    ("var dx=cx-(left+el.offsetWidth/2),dy=cy-(top+el.offsetHeight*midFrac(el));",
     "var dx=cx+w*AIM_DX-(left+el.offsetWidth/2),dy=cy+w*AIM_DY-(top+el.offsetHeight*footFrac(el));"),
    ("if(hp)entrance(el,cx,cy,w);", "if(hp)entrance(el,cx+w*AIM_DX,cy+w*AIM_DY,w);"),
]

JS = TAG + r"""
      var RUNE='<svg class="rsk-rune" viewBox="0 0 120 170" width="104" height="147" xmlns="http://www.w3.org/2000/svg">'+
        '<defs><linearGradient id="rskst" x1="0" x2="1"><stop offset="0" stop-color="#5d667c"/><stop offset=".5" stop-color="#8c96ad"/><stop offset="1" stop-color="#4c546a"/></linearGradient>'+
        '<radialGradient id="rskrg" cx="50%" cy="45%" r="60%"><stop offset="0" stop-color="#bff3ff" stop-opacity=".65"/><stop offset="1" stop-color="#3a9bff" stop-opacity="0"/></radialGradient></defs>'+
        '<ellipse cx="60" cy="168" rx="54" ry="6" fill="rgba(5,14,30,.55)"/>'+
        '<rect x="20" y="150" width="80" height="20" rx="3" fill="#464d62" stroke="#2b3142" stroke-width="2"/>'+
        '<path d="M33 150 L40 100 H80 L87 150 Z" fill="url(#rskst)" stroke="#2b3142" stroke-width="2"/>'+
        '<rect x="24" y="12" width="72" height="92" rx="16" fill="url(#rskst)" stroke="#2b3142" stroke-width="3"/>'+
        '<ellipse class="rsk-gl" cx="60" cy="58" rx="44" ry="52" fill="url(#rskrg)"/>'+
        '<g class="rsk-gl" stroke="#9eeeff" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round" fill="none">'+
        '<path d="M60 27 V89"/><path d="M60 41 L44 55"/><path d="M60 41 L76 55"/><path d="M44 71 L60 83 L76 71"/><path d="M46 29 H74"/></g></svg>';
      var FOUNT='<svg class="rsk-fount" viewBox="0 0 140 170" width="128" height="155" xmlns="http://www.w3.org/2000/svg">'+
        '<defs><linearGradient id="rskfs" x1="0" x2="1"><stop offset="0" stop-color="#6b7388"/><stop offset=".5" stop-color="#a3adc4"/><stop offset="1" stop-color="#586079"/></linearGradient>'+
        '<radialGradient id="rskfg" cx="50%" cy="50%" r="55%"><stop offset="0" stop-color="#b6ffd8" stop-opacity=".6"/><stop offset="1" stop-color="#3fd6a0" stop-opacity="0"/></radialGradient></defs>'+
        '<ellipse class="rsk-gl" cx="70" cy="86" rx="64" ry="76" fill="url(#rskfg)"/>'+
        '<path d="M8 142 Q8 170 70 170 Q132 170 132 142 Z" fill="url(#rskfs)" stroke="#2b3142" stroke-width="2.5"/>'+
        '<ellipse cx="70" cy="142" rx="62" ry="12" fill="#8892ab" stroke="#2b3142" stroke-width="2.5"/>'+
        '<ellipse class="rsk-wt" cx="70" cy="143" rx="54" ry="8" fill="#5fe0c0" opacity=".85"/>'+
        '<path d="M60 142 L64 98 H76 L80 142 Z" fill="url(#rskfs)" stroke="#2b3142" stroke-width="2.5"/>'+
        '<path d="M38 94 Q38 110 70 110 Q102 110 102 94 Z" fill="url(#rskfs)" stroke="#2b3142" stroke-width="2.5"/>'+
        '<ellipse cx="70" cy="94" rx="32" ry="7" fill="#8892ab" stroke="#2b3142" stroke-width="2.5"/>'+
        '<ellipse class="rsk-wt" cx="70" cy="95" rx="26" ry="4.5" fill="#5fe0c0" opacity=".9"/>'+
        '<g class="rsk-wt" stroke="#c8fff0" stroke-width="4.5" stroke-linecap="round" fill="none">'+
        '<path d="M70 94 V58"/><path d="M70 58 Q50 52 44 92"/><path d="M70 58 Q90 52 96 92"/></g>'+
        '<g stroke="#b6ffd8" stroke-width="2.6" stroke-linecap="round" fill="none">'+
        '<path class="rsk-sp" d="M26 52 h9 M30.5 47.5 v9"/><path class="rsk-sp" d="M110 40 h9 M114.5 35.5 v9"/><path class="rsk-sp" d="M82 20 h9 M86.5 15.5 v9"/></g></svg>';
      var CHEST='<svg class="rsk-chest" viewBox="0 0 140 120" width="124" height="106" xmlns="http://www.w3.org/2000/svg">'+
        '<defs><linearGradient id="rskcw" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#a8702f"/><stop offset="1" stop-color="#6b4220"/></linearGradient>'+
        '<radialGradient id="rskcg" cx="50%" cy="60%" r="60%"><stop offset="0" stop-color="#fff2b0" stop-opacity=".75"/><stop offset="1" stop-color="#ffb940" stop-opacity="0"/></radialGradient></defs>'+
        '<ellipse class="rsk-gl" cx="70" cy="58" rx="68" ry="54" fill="url(#rskcg)"/>'+
        '<ellipse cx="70" cy="119" rx="60" ry="5" fill="rgba(5,14,30,.55)"/>'+
        '<rect x="14" y="58" width="112" height="60" rx="7" fill="url(#rskcw)" stroke="#3a2410" stroke-width="3"/>'+
        '<path d="M14 62 Q14 22 70 22 Q126 22 126 62 Z" fill="url(#rskcw)" stroke="#3a2410" stroke-width="3"/>'+
        '<rect x="30" y="30" width="10" height="88" rx="2" fill="#e8b93e" stroke="#7a5412" stroke-width="2"/>'+
        '<rect x="100" y="30" width="10" height="88" rx="2" fill="#e8b93e" stroke="#7a5412" stroke-width="2"/>'+
        '<rect x="14" y="58" width="112" height="7" fill="#e8b93e" stroke="#7a5412" stroke-width="2"/>'+
        '<rect x="60" y="52" width="20" height="24" rx="4" fill="#ffd45a" stroke="#7a5412" stroke-width="2.5"/>'+
        '<circle cx="70" cy="63" r="3.5" fill="#3a2410"/><rect x="68.5" y="64" width="3" height="8" fill="#3a2410"/>'+
        '<g stroke="#fff2b0" stroke-width="2.6" stroke-linecap="round" fill="none">'+
        '<path class="rsk-sp" d="M20 20 h9 M24.5 15.5 v9"/><path class="rsk-sp" d="M112 24 h9 M116.5 19.5 v9"/><path class="rsk-sp" d="M66 6 h9 M70.5 1.5 v9"/></g></svg>';
      function rune(){
        var st=document.getElementById('stg');
        if(!st)return;
        var a=st.getAttribute('data-a'),art=a==='dgdoor'?RUNE:a==='dgchest'?CHEST:a==='camp'?FOUNT:'';
        if(!art)return;
        var eo=document.getElementById('eo');
        if(!eo||eo.getAttribute('data-rune'))return;
        eo.setAttribute('data-rune','1');eo.innerHTML=art;
        if(a==='camp')[].forEach.call(st.querySelectorAll('.tip'),function(q){q.textContent=q.textContent.replace('campfire','healing fountain')});
      }
"""

CSS = r"""/*rsk-fix-css-v1: fountain and chest animation*/
@keyframes rsksp{0%,100%{opacity:.15;transform:translateY(0)}50%{opacity:1;transform:translateY(-4px)}}
@keyframes rskwt{0%,100%{opacity:.65}50%{opacity:1}}
.rsk-sp{animation:rsksp 1.8s ease-in-out infinite}
.rsk-wt{animation:rskwt 1.6s ease-in-out infinite}
.rsk-fount .rsk-gl,.rsk-chest .rsk-gl{animation:rskrune 2.4s ease-in-out infinite}
@media (prefers-reduced-motion:reduce){.rsk-sp,.rsk-wt,.rsk-fount .rsk-gl,.rsk-chest .rsk-gl{animation:none}}
"""


def main():
    if len(sys.argv) < 2:
        print('Usage: python tools/patches/combat_fix_step33.py "Project X.html"'); sys.exit(1)
    p = Path(sys.argv[1])
    with open(p, encoding="utf-8", newline="") as f:
        s = f.read()
    if TAG in s:
        print("OK: already applied; nothing changed."); return
    if NEED not in s:
        print("REFUSED: step 32 v2 is not applied. Nothing changed."); sys.exit(1)
    anchors = [("rune block start", J_START), ("rune block end", J_END), ("css anchor", CSS_A)] + \
              [("edit " + o[:30], o) for o, _ in EDITS]
    for name, a in anchors:
        if s.count(a) != 1:
            print(f"REFUSED: {name} expected once, found {s.count(a)}. Nothing changed."); sys.exit(1)
    i, j = s.index(J_START), s.index(J_END)
    if i > j:
        print("REFUSED: rune block is not before the RAISE anchor. Nothing changed."); sys.exit(1)
    crlf = "\r\n" in s
    fix = (lambda t: t.replace("\n", "\r\n")) if crlf else (lambda t: t)
    shutil.copy2(p, p.with_name(p.name + ".bak-fix"))
    out = s[:i] + "      " + fix(JS).lstrip(" ") + s[j:]
    for old, new in EDITS:
        out = out.replace(old, new, 1)
    out = out.replace(CSS_A, fix(CSS) + CSS_A, 1)
    with open(p, "w", encoding="utf-8", newline="") as f:
        f.write(out)
    print("OK: patched. Backup: " + p.name + ".bak-fix")


if __name__ == "__main__":
    main()
