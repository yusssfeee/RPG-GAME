#!/usr/bin/env python3
r"""Step 52: magic summoning for the Slime Cave battlefield (display only; no game rules touched).
 - A blue-violet rune circle (slowly turning rings, hexagram, runes, soft pulse) stays under the monster for the whole fight.
 - When a monster appears: the circle flashes in, a light pillar rises, two energy shockwave rings expand, and violet
   sparks and small crystal shards float up. Replaces the old cyan glow + bubbles of the entrance (step 30/31).
 - Follows the monster's feet automatically (same point as the monster placement), so it moves with any later placement change.
 - Honors prefers-reduced-motion (no entrance animation, circle stays still).
Usage (repo root): python tools/patches/slime_summon_circle_step52.py "Project X.html"
Then: python tools/sync_src.py "Project X.html"   and   python tools/sync_src.py "Project X.html" --check
Refuses unless each anchor occurs exactly once; makes .bak-summon; idempotent. Undo: restore that backup."""
import shutil, sys
from pathlib import Path

TAG = "/*rsk-summon-v2*/"

JS = TAG + r"""
      function rskRuneSvg(){
        var sh=['M-3 -6L0 6M3 -6L0 6M-3 0H3','M-4 -6V6M-4 -6L4 0L-4 2','M0 -6V6M-4 -2L0 -6L4 -2','M-4 -6L4 6M4 -6L-4 6','M-4 6V-6L4 6V-6','M-3 -6H3L-3 6H3'],i,P='',t1='',t2='',a;
        for(i=0;i<12;i++)P+='<path d="'+sh[i%6]+'" transform="rotate('+(i*30)+' 100 100) translate(100 24)"/>';
        for(i=0;i<3;i++){a=(-90+i*120)*Math.PI/180;t1+=(100+58*Math.cos(a)).toFixed(1)+','+(100+58*Math.sin(a)).toFixed(1)+' ';
          a=(90+i*120)*Math.PI/180;t2+=(100+58*Math.cos(a)).toFixed(1)+','+(100+58*Math.sin(a)).toFixed(1)+' '}
        return '<svg viewBox="0 0 200 200" preserveAspectRatio="none" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg">'+
          '<defs><radialGradient id="rscg" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#9d8bff" stop-opacity=".55"/><stop offset=".72" stop-color="#6a58f0" stop-opacity=".38"/><stop offset="1" stop-color="#5a48e6" stop-opacity=".05"/></radialGradient></defs>'+
          '<circle cx="100" cy="100" r="98" fill="url(#rscg)"/>'+
          '<g fill="none" stroke="#a99cff" stroke-opacity="1" stroke-linecap="round" stroke-linejoin="round">'+
          '<circle cx="100" cy="100" r="96" stroke-width="4" stroke="#b3a5ff"/><circle cx="100" cy="100" r="88" stroke-width="2" stroke="#8f9bff"/>'+
          '<g class="rsk-s1" stroke-width="3.4" stroke="#ece6ff">'+P+'</g>'+
          '<circle cx="100" cy="100" r="64" stroke-width="2.4" stroke-dasharray="6 6" stroke="#a6aeff"/>'+
          '<g class="rsk-s2" stroke-width="2.8" stroke="#d9d0ff"><polygon points="'+t1+'"/><polygon points="'+t2+'"/></g>'+
          '<circle cx="100" cy="100" r="11" stroke-width="3" stroke="#f1edff"/></g></svg>';
      }
      var rscSt=document.createElement('style');
      rscSt.textContent='.rsk-rc{position:absolute;pointer-events:none;z-index:1;filter:drop-shadow(0 0 7px rgba(125,108,255,.95)) drop-shadow(0 0 20px rgba(105,92,255,.6));animation:rskPulse 2.6s ease-in-out infinite}.rsk-rc svg{display:block}.rsk-s1{transform-origin:100px 100px;animation:rskSpin 38s linear infinite}.rsk-s2{transform-origin:100px 100px;animation:rskSpin 26s linear infinite reverse}@keyframes rskSpin{to{transform:rotate(360deg)}}@keyframes rskPulse{0%,100%{opacity:.7}50%{opacity:1}}@media (prefers-reduced-motion:reduce){.rsk-rc,.rsk-s1,.rsk-s2{animation:none}}';
      document.head.appendChild(rscSt);
      function rskCircle(cx,cy,w){
        var c=document.getElementById('rsk-rc');
        if(!w||!bgEl){if(c)c.style.display='none';return}
        if(!c){c=document.createElement('div');c.id='rsk-rc';c.className='rsk-rc';c.innerHTML=rskRuneSvg();bgEl.appendChild(c)}
        else if(c.parentNode!==bgEl)bgEl.appendChild(c);
        var gw=w*.27,gh=gw*.3;
        c.style.display='block';c.style.left=(cx-gw/2)+'px';c.style.top=(cy-gh/2)+'px';c.style.width=gw+'px';c.style.height=gh+'px';
      }
      function rskSummon(cx,cy,w){
        var gw=w*.27,gh=gw*.3;
        function E(css,kf,opt){var d=document.createElement('div');d.style.cssText='position:absolute;pointer-events:none;z-index:1;mix-blend-mode:screen;'+css;bgEl.appendChild(d);d.animate(kf,opt).onfinish=function(){d.remove()};return d}
        var c=document.getElementById('rsk-rc');
        if(c)c.animate([{opacity:0,transform:'scale(.5)'},{opacity:1,transform:'scale(1.08)',offset:.55},{opacity:1,transform:'scale(1)'}],{duration:700,easing:'ease-out'});
        E('left:'+(cx-gw*.55)+'px;top:'+(cy-gh*.55)+'px;width:'+(gw*1.1)+'px;height:'+(gh*1.1)+'px;border-radius:50%;background:radial-gradient(closest-side,#fff 0,rgba(200,185,255,.95) 30%,rgba(110,100,255,.5) 65%,rgba(110,100,255,0) 100%)',
          [{opacity:0,transform:'scale(.4)'},{opacity:1,transform:'scale(1)',offset:.35},{opacity:0,transform:'scale(1.25)'}],{duration:700,easing:'ease-out',fill:'forwards'});
        var pw=gw*.42,ph=w*.34;
        E('left:'+(cx-pw/2)+'px;top:'+(cy-ph)+'px;width:'+pw+'px;height:'+ph+'px;transform-origin:50% 100%;filter:blur(1.5px);-webkit-mask-image:linear-gradient(to right,transparent,#000 28%,#000 72%,transparent);mask-image:linear-gradient(to right,transparent,#000 28%,#000 72%,transparent);background:linear-gradient(to top,rgba(238,232,255,.95) 0,rgba(150,140,255,.65) 22%,rgba(110,120,255,.28) 62%,rgba(110,120,255,0) 100%)',
          [{opacity:0,transform:'scaleX(.3) scaleY(.04)'},{opacity:1,transform:'scaleX(1) scaleY(1)',offset:.3},{opacity:.85,transform:'scaleX(.9) scaleY(1.04)',offset:.62},{opacity:0,transform:'scaleX(.4) scaleY(1.1)'}],{duration:1100,easing:'ease-out',fill:'forwards'});
        E('left:'+(cx-pw*.17)+'px;top:'+(cy-ph*.9)+'px;width:'+(pw*.34)+'px;height:'+(ph*.9)+'px;transform-origin:50% 100%;filter:blur(1px);background:linear-gradient(to top,rgba(255,255,255,.95),rgba(220,210,255,.5) 40%,rgba(220,210,255,0))',
          [{opacity:0,transform:'scaleY(.05)'},{opacity:1,transform:'scaleY(1)',offset:.3},{opacity:0,transform:'scaleY(1.05)'}],{duration:900,easing:'ease-out',fill:'forwards'});
        [0,180].forEach(function(dl){
          E('left:'+(cx-gw*.25)+'px;top:'+(cy-gh*.25)+'px;width:'+(gw*.5)+'px;height:'+(gh*.5)+'px;border-radius:50%;border:3px solid rgba(190,175,255,.95);box-shadow:0 0 14px rgba(140,125,255,.9),inset 0 0 14px rgba(140,125,255,.6)',
            [{opacity:1,transform:'scale(.4)'},{opacity:0,transform:'scale(2.6)'}],{delay:dl,duration:900,easing:'ease-out',fill:'both'});
        });
        for(var i=0;i<16;i++){
          var sz=4+Math.random()*8,x0=(Math.random()-.5)*gw*.55,dx=(Math.random()-.5)*gw*.25,rise=ph*(.35+Math.random()*.6),dia=i%2;
          E('left:'+(cx+x0-sz/2)+'px;top:'+(cy-sz/2-Math.random()*gh*.3)+'px;width:'+sz+'px;height:'+(dia?sz*1.6:sz)+'px;opacity:0;'+
            (dia?'clip-path:polygon(50% 0,100% 50%,50% 100%,0 50%);background:linear-gradient(#fff,#a99cff);':'border-radius:50%;background:radial-gradient(circle,#fff 0,rgba(170,150,255,.9) 45%,rgba(170,150,255,0) 100%);box-shadow:0 0 '+(sz*.8)+'px rgba(150,130,255,.8);'),
            [{opacity:0,transform:'translate(0,0) scale(.4)'},{opacity:1,transform:'translate(0,'+(-rise*.35)+'px) scale(1)',offset:.25},{opacity:0,transform:'translate('+dx+'px,'+(-rise)+'px) scale(.6)'}],
            {delay:150+Math.random()*500,duration:700+Math.random()*500,easing:'ease-out',fill:'both'});
        }
      }
"""

A_START = "        var g=document.createElement('div'),gw=w*.34,gh=w*.09;"
A_END = "{duration:900,easing:'ease-out',fill:'forwards'}).onfinish=function(){g.remove()};"
A_BUB = "        bubbles(cx,cy,w);"
A_JS = "      var lastFoe=null,SUMMON_MS=700,BUB='140,225,255';"
A_AIM = "if(hp)entrance(el,cx+w*AIM_DX,cy+w*AIM_DY,w);"
N_AIM = "if(hp){rskCircle(cx+w*AIM_DX,cy+w*AIM_DY,w);entrance(el,cx+w*AIM_DX,cy+w*AIM_DY,w)}else rskCircle(0,0,0);"

def main():
    if len(sys.argv) < 2:
        print('Usage: python tools/patches/slime_summon_circle_step52.py "Project X.html"'); sys.exit(1)
    p = Path(sys.argv[1])
    with open(p, encoding="utf-8", newline="") as f:
        s = f.read()
    if TAG in s:
        print("OK: already applied; nothing changed."); return
    for name, a in (("glow-start", A_START), ("glow-end", A_END), ("bubbles", A_BUB), ("insert-point", A_JS), ("aim-call", A_AIM)):
        if s.count(a) != 1:
            print(f"REFUSED: {name} anchor expected once, found {s.count(a)}. Nothing changed."); sys.exit(1)
    i, j = s.index(A_START), s.index(A_END) + len(A_END)
    if not (0 < j - i < 1500):
        print("REFUSED: old glow block has an unexpected size. Nothing changed."); sys.exit(1)
    s = s[:i] + "        rskSummon(cx,cy,w);" + s[j:]
    s = s.replace(A_BUB, "        " + TAG, 1)
    s = s.replace(A_JS, A_JS + JS, 1)
    s = s.replace(A_AIM, N_AIM, 1)
    shutil.copy2(p, p.with_name(p.name + ".bak-summon"))
    with open(p, "w", encoding="utf-8", newline="") as f:
        f.write(s)
    print("OK: patched. Backup: " + p.name + ".bak-summon")

if __name__ == "__main__":
    main()
