#!/usr/bin/env python3
"""Step 30 (desktop dungeon combat): when a new fight starts the magic circle glows, the monster then
rises inside it, with a light screen shake. Plays once per `fight` object; clicks are never blocked.
Honours prefers-reduced-motion (no shake, no glow). Needs step 29.
Usage (repo root): python tools/patches/combat_entrance_step30.py "Project X.html"
Refuses unless each anchor occurs exactly once; makes .bak-entrance; idempotent.
"""
import shutil, sys
from pathlib import Path

TAG = "/*rsk-entrance-v1*/"
A1 = "      function statsHtml(){"
A2 = "if(el.style.translate!==t)el.style.translate=t;"
JS = TAG + r"""
      var lastFoe=null;
      function entrance(el,cx,cy,w){
        if(typeof fight==='undefined'||!fight||fight===lastFoe)return;
        lastFoe=fight;
        if(!el.animate||(window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches))return;
        var g=document.createElement('div'),gw=w*.34,gh=w*.09;
        g.style.cssText='position:absolute;pointer-events:none;border-radius:50%;z-index:1;mix-blend-mode:screen;'+
          'left:'+(cx-gw/2)+'px;top:'+(cy-gh/2)+'px;width:'+gw+'px;height:'+gh+'px;'+
          'background:radial-gradient(closest-side,#fff 0,rgba(150,235,255,.95) 30%,rgba(60,160,255,.55) 65%,rgba(60,160,255,0) 100%)';
        bgEl.appendChild(g);
        g.animate([{opacity:0,transform:'scale(.35)'},{opacity:1,transform:'scale(1)',offset:.4},
          {opacity:.85,transform:'scale(1.08)',offset:.65},{opacity:0,transform:'scale(1.2)'}],
          {duration:1300,easing:'ease-out',fill:'forwards'}).onfinish=function(){g.remove()};
        el.animate([{opacity:0,scale:'.55',filter:'brightness(4)'},{opacity:1,scale:'1.06',filter:'brightness(2)',offset:.65},
          {opacity:1,scale:'1',filter:'brightness(1)'}],{delay:500,duration:550,easing:'ease-out',fill:'backwards'});
        var sh=[0,-5,5,-3,3,-1,0].map(function(x){return{translate:x+'px '+(-x/2)+'px',scale:'1.015'}});
        [bgEl,document.getElementById('pane')].forEach(function(n){
          if(n)n.animate(n===bgEl?sh:sh.map(function(f){return{translate:f.translate}}),{delay:850,duration:320});
        });
      }
"""

def main():
    if len(sys.argv) < 2:
        print('Usage: python tools/patches/combat_entrance_step30.py "Project X.html"'); sys.exit(1)
    p = Path(sys.argv[1])
    with open(p, encoding="utf-8", newline="") as f:
        s = f.read()
    if TAG in s:
        print("OK: already applied; nothing changed."); return
    for name, a in (("statsHtml anchor", A1), ("step 29 anchor", A2)):
        if s.count(a) != 1:
            print(f"REFUSED: {name} expected once, found {s.count(a)}. Nothing changed."); sys.exit(1)
    js = JS.replace("\n", "\r\n") if "\r\n" in s else JS
    shutil.copy2(p, p.with_name(p.name + ".bak-entrance"))
    with open(p, "w", encoding="utf-8", newline="") as f:
        f.write(s.replace(A2, A2 + "if(hp)entrance(el,cx,cy,w);", 1).replace(A1, "      " + js + A1, 1))
    print("OK: patched. Backup: " + p.name + ".bak-entrance")

if __name__ == "__main__":
    main()
