#!/usr/bin/env python3
r"""Step 54 (run after step 53):
 1) The monster (and the summon effects) now really stand in the CENTRE of the circle. Cause found by running the game:
    the battle pane has CSS zoom (0.91 at 1920 px), so the monster's offset was applied scaled and it stood ~45 px left of
    and ~20 px above the circle centre. The placement now divides by the pane zoom (and ignores page scroll).
 2) The circle no longer turns. Its glow is lighter: a gentle rise and fade of light, runes and rings glowing alternately.
 3) New: faint, tiny mana particles float up continuously around the circle (about 22, very soft, hidden when the
    system asks for reduced motion).
Usage (repo root): python tools/patches/slime_circle_center_mana_step54.py "Project X.html"
Then: python tools/sync_src.py "Project X.html"   and   python tools/sync_src.py "Project X.html" --check
Refuses unless step 53 is present and every anchor occurs exactly once; makes .bak-centermana; idempotent."""
import shutil, sys
from pathlib import Path

T53 = "/*rsk-summon-v3*/"
T54 = "/*rsk-summon-v4*/"

CSS = ('.rsk-rc{position:absolute;pointer-events:none;z-index:1;animation:rskGlow 3.2s ease-in-out infinite}'
 '.rsk-rc:before{content:"";position:absolute;left:-14%;right:-14%;top:-40%;bottom:-40%;border-radius:50%;background:radial-gradient(closest-side,rgba(90,190,255,.4),rgba(40,130,255,.14) 55%,rgba(30,110,255,0));animation:rskHalo 3.2s ease-in-out infinite}'
 '.rsk-rc svg{display:block;position:relative}'
 '.rsk-s1,.rsk-s2,.rsk-rg{animation:rskRune 3.2s ease-in-out infinite}.rsk-s1{animation-delay:-1.6s}'
 '@keyframes rskRune{0%,100%{stroke-opacity:.6}50%{stroke-opacity:1}}'
 '@keyframes rskHalo{0%,100%{opacity:.1}50%{opacity:.5}}'
 '@keyframes rskGlow{0%,100%{opacity:.68;filter:drop-shadow(0 0 2px rgba(60,160,255,.35)) brightness(.92)}50%{opacity:.92;filter:drop-shadow(0 0 6px rgba(110,200,255,.7)) drop-shadow(0 0 14px rgba(50,150,255,.4)) brightness(1.1)}}'
 '#rsk-mn{position:absolute;pointer-events:none;z-index:1;mix-blend-mode:screen}'
 '#rsk-mn i{position:absolute;display:block;border-radius:50%;opacity:0;background:radial-gradient(circle,#fff 0,rgba(150,215,255,.85) 40%,rgba(150,215,255,0) 100%);animation:rskMana var(--d) ease-in-out var(--dl) infinite}'
 '@keyframes rskMana{0%{opacity:0;transform:translate(0,0) scale(.6)}18%{opacity:var(--o)}70%{opacity:calc(var(--o)*.6)}100%{opacity:0;transform:translate(var(--dx),calc(var(--u)*var(--r)*-1)) scale(.3)}}'
 '@media (prefers-reduced-motion:reduce){.rsk-rc,.rsk-rc:before,.rsk-s1,.rsk-s2,.rsk-rg{animation:none}#rsk-mn{display:none}}')

NEW_CIRCLE = T54 + r"""
      function rskMana(){
        var m=document.getElementById('rsk-mn');
        if(m){if(m.parentNode!==bgEl)bgEl.appendChild(m);return m}
        m=document.createElement('div');m.id='rsk-mn';
        for(var i=0;i<22;i++){
          var d=document.createElement('i'),sz=2+Math.random()*2.6;
          d.style.cssText='left:'+(6+Math.random()*88)+'%;top:'+(35+Math.random()*60)+'%;width:'+sz+'px;height:'+sz+'px;'+
            '--d:'+(3.8+Math.random()*3.6).toFixed(2)+'s;--dl:-'+(Math.random()*6).toFixed(2)+'s;--dx:'+((Math.random()-.5)*28).toFixed(1)+'px;--r:'+(.05+Math.random()*.08).toFixed(3)+';--o:'+(.28+Math.random()*.27).toFixed(2);
          m.appendChild(d);
        }
        bgEl.appendChild(m);return m;
      }
      function rskCircle(cx,cy,w){
        var c=document.getElementById('rsk-rc'),m=document.getElementById('rsk-mn');
        if(!w||!bgEl){if(c)c.style.display='none';if(m)m.style.display='none';return}
        if(!c){c=document.createElement('div');c.id='rsk-rc';c.className='rsk-rc';c.innerHTML=rskRuneSvg();bgEl.appendChild(c)}
        else if(c.parentNode!==bgEl)bgEl.appendChild(c);
        m=rskMana();
        var gw=w*.27,gh=gw*.3;
        c.style.display='block';c.style.left=(cx-gw/2)+'px';c.style.top=(cy-gh/2)+'px';c.style.width=gw+'px';c.style.height=gh+'px';
        m.style.display='block';m.style.left=(cx-gw*.55)+'px';m.style.top=(cy-gh*.9)+'px';m.style.width=(gw*1.1)+'px';m.style.height=(gh*1.5)+'px';m.style.setProperty('--u',w+'px');
      }
"""

POS = [
 ("pos1", "var sr=st.getBoundingClientRect(),top=sr.top+(window.scrollY||0)+st.clientTop+y,left=sr.left+st.clientLeft+x;",
  "var pz=document.getElementById('pane'),z=pz?(parseFloat(getComputedStyle(pz).zoom)||1):1;var sr=st.getBoundingClientRect(),top=sr.top+(st.clientTop+y)*z,left=sr.left+(st.clientLeft+x)*z;"),
 ("pos2", "var dx=cx+w*AIM_DX-(left+el.offsetWidth/2),dy=cy+w*AIM_DY-(top+el.offsetHeight*footFrac(el));var dy0=dy;",
  "var dx=(cx+w*AIM_DX-(left+el.offsetWidth*z/2))/z,dy=(cy+w*AIM_DY-(top+el.offsetHeight*footFrac(el)*z))/z;var dy0=dy;"),
 ("clamp1", "l=left+dx,r=l+el.offsetWidth,p=ab.parentElement", "l=left+dx*z,r=l+el.offsetWidth*z,p=ab.parentElement"),
 ("clamp2", "dy=Math.min(dy,a.top+(window.scrollY||0)-4-(top+el.offsetHeight*footFrac(el)))",
  "dy=Math.min(dy,(a.top-4-(top+el.offsetHeight*footFrac(el)*z))/z)"),
 ("circle-call", "var fy=cy+w*AIM_DY+(dy-dy0);", "var fy=cy+w*AIM_DY+(dy-dy0)*z;"),
]

def main():
    if len(sys.argv) < 2:
        print('Usage: python tools/patches/slime_circle_center_mana_step54.py "Project X.html"'); sys.exit(1)
    p = Path(sys.argv[1])
    with open(p, encoding="utf-8", newline="") as f:
        s = f.read()
    if T54 in s:
        print("OK: already applied; nothing changed."); return
    if T53 not in s:
        print("REFUSED: run step 53 first. Nothing changed."); sys.exit(1)
    for name, a, b in POS:
        if s.count(a) != 1:
            print(f"REFUSED: {name} anchor expected once, found {s.count(a)}. Nothing changed."); sys.exit(1)
    C0 = "rscSt.textContent='"; C1 = "';\n      document.head.appendChild(rscSt);"
    F0 = "      function rskCircle(cx,cy,w){"; F1 = "      function rskSummon(cx,cy,w){"
    for name, a in (("css-start", C0), ("css-end", C1), ("circle-start", F0), ("circle-end", F1)):
        if s.count(a) != 1:
            print(f"REFUSED: {name} anchor expected once, found {s.count(a)}. Nothing changed."); sys.exit(1)
    i = s.index(C0) + len(C0); j = s.index(C1)
    if not (0 < j - i < 6000):
        print("REFUSED: css block has an unexpected size. Nothing changed."); sys.exit(1)
    s = s[:i] + CSS + s[j:]
    i, j = s.index(F0), s.index(F1)
    if not (0 < j - i < 3000):
        print("REFUSED: circle function has an unexpected size. Nothing changed."); sys.exit(1)
    s = s[:i] + NEW_CIRCLE + s[j:]
    for name, a, b in POS:
        s = s.replace(a, b, 1)
    shutil.copy2(p, p.with_name(p.name + ".bak-centermana"))
    with open(p, "w", encoding="utf-8", newline="") as f:
        f.write(s)
    print("OK: patched. Backup: " + p.name + ".bak-centermana")

if __name__ == "__main__":
    main()
