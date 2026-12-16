#!/usr/bin/env python3
"""Step 31 (desktop dungeon combat): rework of the step 30 monster entrance.
 - removes the screen shake
 - adds magic bubbles rising from the monster while it is summoned
 - faster entrance (glow 900ms, monster appears after 300ms over 400ms)
 - the monster cannot be attacked until the summon ends (gate in strike() and power(), so no energy is wasted)
Needs step 30. Replaces the step 30 block in place.
Usage (repo root): python tools/patches/combat_entrance_step31.py "Project X.html"
Refuses unless each anchor occurs exactly once; makes .bak-entrance2; idempotent.
"""
import shutil, sys
from pathlib import Path

TAG1 = "/*rsk-entrance-v1*/"
TAG2 = "/*rsk-entrance-v2*/"
A_END = "      function statsHtml(){"
S1 = "function strike(mult,heavy){"
P1 = "function power(){if(!fight)return false;"
GATE = "if(window.__rskSumm&&performance.now()<window.__rskSumm)return false;"

JS = TAG2 + r"""
      var lastFoe=null,SUMMON_MS=700,BUB='140,225,255';
      function bubbles(cx,cy,w){
        for(var i=0;i<12;i++){
          var b=document.createElement('div'),sz=5+Math.random()*9,
              x0=(Math.random()-.5)*w*.09,dx=(Math.random()-.5)*w*.05,rise=w*(.06+Math.random()*.07);
          b.style.cssText='position:absolute;pointer-events:none;border-radius:50%;z-index:2;mix-blend-mode:screen;'+
            'left:'+(cx+x0-sz/2)+'px;top:'+(cy-sz/2)+'px;width:'+sz+'px;height:'+sz+'px;opacity:0;'+
            'background:radial-gradient(circle at 35% 30%,#fff 0,rgba('+BUB+',.9) 35%,rgba('+BUB+',.25) 70%,rgba('+BUB+',0) 100%);'+
            'box-shadow:0 0 '+(sz*.8)+'px rgba('+BUB+',.7)';
          bgEl.appendChild(b);
          (function(b,dx,rise){
            b.animate([{opacity:0,transform:'translate(0,0) scale(.4)'},
              {opacity:1,transform:'translate(0,'+(-rise*.4)+'px) scale(1)',offset:.25},
              {opacity:0,transform:'translate('+dx+'px,'+(-rise)+'px) scale(.7)'}],
              {delay:150+Math.random()*450,duration:600+Math.random()*400,easing:'ease-out',fill:'both'}).onfinish=function(){b.remove()};
          })(b,dx,rise);
        }
      }
      function entrance(el,cx,cy,w){
        if(typeof fight==='undefined'||!fight||fight===lastFoe)return;
        lastFoe=fight;
        if(!el.animate||(window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches))return;
        window.__rskSumm=performance.now()+SUMMON_MS;
        var g=document.createElement('div'),gw=w*.34,gh=w*.09;
        g.style.cssText='position:absolute;pointer-events:none;border-radius:50%;z-index:1;mix-blend-mode:screen;'+
          'left:'+(cx-gw/2)+'px;top:'+(cy-gh/2)+'px;width:'+gw+'px;height:'+gh+'px;'+
          'background:radial-gradient(closest-side,#fff 0,rgba(150,235,255,.95) 30%,rgba(60,160,255,.55) 65%,rgba(60,160,255,0) 100%)';
        bgEl.appendChild(g);
        g.animate([{opacity:0,transform:'scale(.35)'},{opacity:1,transform:'scale(1)',offset:.4},
          {opacity:.85,transform:'scale(1.08)',offset:.65},{opacity:0,transform:'scale(1.2)'}],
          {duration:900,easing:'ease-out',fill:'forwards'}).onfinish=function(){g.remove()};
        el.animate([{opacity:0,scale:'.55',filter:'brightness(4)'},{opacity:1,scale:'1.06',filter:'brightness(2)',offset:.65},
          {opacity:1,scale:'1',filter:'brightness(1)'}],{delay:300,duration:400,easing:'ease-out',fill:'backwards'});
        bubbles(cx,cy,w);
      }
"""


def main():
    if len(sys.argv) < 2:
        print('Usage: python tools/patches/combat_entrance_step31.py "Project X.html"'); sys.exit(1)
    p = Path(sys.argv[1])
    with open(p, encoding="utf-8", newline="") as f:
        s = f.read()
    if TAG2 in s:
        print("OK: already applied; nothing changed."); return
    for name, a in (("step 30 block", TAG1), ("statsHtml anchor", A_END),
                    ("strike anchor", S1), ("power anchor", P1)):
        if s.count(a) != 1:
            print(f"REFUSED: {name} expected once, found {s.count(a)}. Nothing changed."); sys.exit(1)
    i, j = s.index(TAG1), s.index(A_END)
    if i > j:
        print("REFUSED: step 30 block is not before the statsHtml anchor. Nothing changed."); sys.exit(1)
    js = JS.replace("\n", "\r\n") if "\r\n" in s else JS
    shutil.copy2(p, p.with_name(p.name + ".bak-entrance2"))
    out = s[:i] + js + s[j:]
    out = out.replace(S1, S1 + GATE, 1).replace(P1, P1 + GATE, 1)
    with open(p, "w", encoding="utf-8", newline="") as f:
        f.write(out)
    print("OK: patched. Backup: " + p.name + ".bak-entrance2")


if __name__ == "__main__":
    main()
