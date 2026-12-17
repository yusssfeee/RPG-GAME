#!/usr/bin/env python3
r"""Step 53 (run after step 52): rune-blue summoning circle with a breathing glow, and the circle/summon follow the
monster's REAL feet position.
 - Colours: rune blue (electric blue / ice cyan) for the circle, pillar, shockwaves and sparks (was violet).
 - Glow: the circle no longer just turns; it glows up and dims again in a loop (halo + light bloom + runes flickering
   against the rings), while the rings keep turning slowly.
 - Position: the circle (and the summon effects) were centred on the computed standing point; when the monster is pushed up
   to stay clear of the ability bar they were no longer under its feet. They now use the monster's actual feet point.
Usage (repo root): python tools/patches/slime_circle_blue_glow_step53.py "Project X.html"
Then: python tools/sync_src.py "Project X.html"   and   python tools/sync_src.py "Project X.html" --check
Refuses unless step 52 is present and each anchor occurs exactly once; makes .bak-bluecircle; idempotent."""
import shutil, sys
from pathlib import Path

T52 = "/*rsk-summon-v2*/"
T53 = "/*rsk-summon-v3*/"
START = "/*rsk-summon-v2*/\n      function rskRuneSvg(){"
END = "      function bubbles(cx,cy,w){"

JS = T53 + r"""
      function rskRuneSvg(){
        var sh=['M-3 -6L0 6M3 -6L0 6M-3 0H3','M-4 -6V6M-4 -6L4 0L-4 2','M0 -6V6M-4 -2L0 -6L4 -2','M-4 -6L4 6M4 -6L-4 6','M-4 6V-6L4 6V-6','M-3 -6H3L-3 6H3'],i,P='',t1='',t2='',a;
        for(i=0;i<12;i++)P+='<path d="'+sh[i%6]+'" transform="rotate('+(i*30)+' 100 100) translate(100 24)"/>';
        for(i=0;i<3;i++){a=(-90+i*120)*Math.PI/180;t1+=(100+58*Math.cos(a)).toFixed(1)+','+(100+58*Math.sin(a)).toFixed(1)+' ';
          a=(90+i*120)*Math.PI/180;t2+=(100+58*Math.cos(a)).toFixed(1)+','+(100+58*Math.sin(a)).toFixed(1)+' '}
        return '<svg viewBox="0 0 200 200" preserveAspectRatio="none" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg">'+
          '<defs><radialGradient id="rscg" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#6fd0ff" stop-opacity=".6"/><stop offset=".72" stop-color="#2f84ff" stop-opacity=".4"/><stop offset="1" stop-color="#1f5bff" stop-opacity=".06"/></radialGradient></defs>'+
          '<circle cx="100" cy="100" r="98" fill="url(#rscg)"/>'+
          '<g fill="none" stroke-linecap="round" stroke-linejoin="round">'+
          '<circle class="rsk-rg" cx="100" cy="100" r="96" stroke-width="4" stroke="#6fd0ff"/><circle class="rsk-rg" cx="100" cy="100" r="88" stroke-width="2" stroke="#3d9bff"/>'+
          '<g class="rsk-s1" stroke-width="3.4" stroke="#d6f2ff">'+P+'</g>'+
          '<circle class="rsk-rg" cx="100" cy="100" r="64" stroke-width="2.4" stroke-dasharray="6 6" stroke="#58b8ff"/>'+
          '<g class="rsk-s2" stroke-width="2.8" stroke="#a8e2ff"><polygon points="'+t1+'"/><polygon points="'+t2+'"/></g>'+
          '<circle class="rsk-rg" cx="100" cy="100" r="11" stroke-width="3" stroke="#e8f8ff"/></g></svg>';
      }
      var rscSt=document.createElement('style');
      rscSt.textContent='.rsk-rc{position:absolute;pointer-events:none;z-index:1;animation:rskGlow 2.4s ease-in-out infinite}.rsk-rc:before{content:"";position:absolute;left:-18%;right:-18%;top:-45%;bottom:-45%;border-radius:50%;background:radial-gradient(closest-side,rgba(90,190,255,.55),rgba(40,130,255,.22) 55%,rgba(30,110,255,0));animation:rskHalo 2.4s ease-in-out infinite}.rsk-rc svg{display:block;position:relative}.rsk-s1{transform-origin:100px 100px;animation:rskSpin 38s linear infinite,rskRune 2.4s ease-in-out -1.2s infinite}.rsk-s2{transform-origin:100px 100px;animation:rskSpin 26s linear infinite reverse,rskRune 2.4s ease-in-out infinite}.rsk-rg{animation:rskRune 2.4s ease-in-out infinite}@keyframes rskSpin{to{transform:rotate(360deg)}}@keyframes rskRune{0%,100%{stroke-opacity:.62}50%{stroke-opacity:1}}@keyframes rskHalo{0%,100%{opacity:.15;transform:scale(.9)}50%{opacity:1;transform:scale(1.08)}}@keyframes rskGlow{0%,100%{opacity:.72;filter:drop-shadow(0 0 3px rgba(60,160,255,.55)) drop-shadow(0 0 9px rgba(30,110,255,.3)) brightness(.85)}50%{opacity:1;filter:drop-shadow(0 0 9px rgba(120,210,255,1)) drop-shadow(0 0 24px rgba(50,150,255,.9)) drop-shadow(0 0 50px rgba(30,110,255,.55)) brightness(1.3)}}@media (prefers-reduced-motion:reduce){.rsk-rc,.rsk-rc:before,.rsk-s1,.rsk-s2,.rsk-rg{animation:none}}';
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
        if(c)c.animate([{transform:'scale(.5)'},{transform:'scale(1.08)',offset:.55},{transform:'scale(1)'}],{duration:700,easing:'ease-out'});
        E('left:'+(cx-gw*.55)+'px;top:'+(cy-gh*.55)+'px;width:'+(gw*1.1)+'px;height:'+(gh*1.1)+'px;border-radius:50%;background:radial-gradient(closest-side,#fff 0,rgba(170,225,255,.95) 30%,rgba(50,140,255,.5) 65%,rgba(50,140,255,0) 100%)',
          [{opacity:0,transform:'scale(.4)'},{opacity:1,transform:'scale(1)',offset:.35},{opacity:0,transform:'scale(1.25)'}],{duration:700,easing:'ease-out',fill:'forwards'});
        var pw=gw*.42,ph=w*.34;
        E('left:'+(cx-pw/2)+'px;top:'+(cy-ph)+'px;width:'+pw+'px;height:'+ph+'px;transform-origin:50% 100%;filter:blur(1.5px);-webkit-mask-image:linear-gradient(to right,transparent,#000 28%,#000 72%,transparent);mask-image:linear-gradient(to right,transparent,#000 28%,#000 72%,transparent);background:linear-gradient(to top,rgba(225,247,255,.95) 0,rgba(110,200,255,.65) 22%,rgba(50,140,255,.28) 62%,rgba(50,140,255,0) 100%)',
          [{opacity:0,transform:'scaleX(.3) scaleY(.04)'},{opacity:1,transform:'scaleX(1) scaleY(1)',offset:.3},{opacity:.85,transform:'scaleX(.9) scaleY(1.04)',offset:.62},{opacity:0,transform:'scaleX(.4) scaleY(1.1)'}],{duration:1100,easing:'ease-out',fill:'forwards'});
        E('left:'+(cx-pw*.17)+'px;top:'+(cy-ph*.9)+'px;width:'+(pw*.34)+'px;height:'+(ph*.9)+'px;transform-origin:50% 100%;filter:blur(1px);background:linear-gradient(to top,rgba(255,255,255,.95),rgba(200,238,255,.5) 40%,rgba(200,238,255,0))',
          [{opacity:0,transform:'scaleY(.05)'},{opacity:1,transform:'scaleY(1)',offset:.3},{opacity:0,transform:'scaleY(1.05)'}],{duration:900,easing:'ease-out',fill:'forwards'});
        [0,180].forEach(function(dl){
          E('left:'+(cx-gw*.25)+'px;top:'+(cy-gh*.25)+'px;width:'+(gw*.5)+'px;height:'+(gh*.5)+'px;border-radius:50%;border:3px solid rgba(140,215,255,.95);box-shadow:0 0 14px rgba(60,160,255,.9),inset 0 0 14px rgba(60,160,255,.6)',
            [{opacity:1,transform:'scale(.4)'},{opacity:0,transform:'scale(2.6)'}],{delay:dl,duration:900,easing:'ease-out',fill:'both'});
        });
        for(var i=0;i<16;i++){
          var sz=4+Math.random()*8,x0=(Math.random()-.5)*gw*.55,dx=(Math.random()-.5)*gw*.25,rise=ph*(.35+Math.random()*.6),dia=i%2;
          E('left:'+(cx+x0-sz/2)+'px;top:'+(cy-sz/2-Math.random()*gh*.3)+'px;width:'+sz+'px;height:'+(dia?sz*1.6:sz)+'px;opacity:0;'+
            (dia?'clip-path:polygon(50% 0,100% 50%,50% 100%,0 50%);background:linear-gradient(#fff,#58b8ff);':'border-radius:50%;background:radial-gradient(circle,#fff 0,rgba(110,200,255,.9) 45%,rgba(110,200,255,0) 100%);box-shadow:0 0 '+(sz*.8)+'px rgba(70,170,255,.8);'),
            [{opacity:0,transform:'translate(0,0) scale(.4)'},{opacity:1,transform:'translate(0,'+(-rise*.35)+'px) scale(1)',offset:.25},{opacity:0,transform:'translate('+dx+'px,'+(-rise)+'px) scale(.6)'}],
            {delay:150+Math.random()*500,duration:700+Math.random()*500,easing:'ease-out',fill:'both'});
        }
      }
"""

A1 = "var dx=cx+w*AIM_DX-(left+el.offsetWidth/2),dy=cy+w*AIM_DY-(top+el.offsetHeight*footFrac(el));"
N1 = A1 + "var dy0=dy;"
A2 = "if(hp){rskCircle(cx+w*AIM_DX,cy+w*AIM_DY,w);entrance(el,cx+w*AIM_DX,cy+w*AIM_DY,w)}else rskCircle(0,0,0);"
N2 = "if(hp){var fy=cy+w*AIM_DY+(dy-dy0);rskCircle(cx+w*AIM_DX,fy,w);entrance(el,cx+w*AIM_DX,fy,w)}else rskCircle(0,0,0);"

def main():
    if len(sys.argv) < 2:
        print('Usage: python tools/patches/slime_circle_blue_glow_step53.py "Project X.html"'); sys.exit(1)
    p = Path(sys.argv[1])
    with open(p, encoding="utf-8", newline="") as f:
        s = f.read()
    if T53 in s:
        print("OK: already applied; nothing changed."); return
    if T52 not in s:
        print("REFUSED: run step 52 first. Nothing changed."); sys.exit(1)
    for name, a in (("block-start", START), ("block-end", END), ("dy", A1), ("aim-call", A2)):
        if s.count(a) != 1:
            print(f"REFUSED: {name} anchor expected once, found {s.count(a)}. Nothing changed."); sys.exit(1)
    i, j = s.index(START), s.index(END)
    if not (0 < j - i < 12000):
        print("REFUSED: step 52 block has an unexpected size. Nothing changed."); sys.exit(1)
    s = s[:i] + JS + s[j:]
    s = s.replace(A1, N1, 1).replace(A2, N2, 1)
    shutil.copy2(p, p.with_name(p.name + ".bak-bluecircle"))
    with open(p, "w", encoding="utf-8", newline="") as f:
        f.write(s)
    print("OK: patched. Backup: " + p.name + ".bak-bluecircle")

if __name__ == "__main__":
    main()
