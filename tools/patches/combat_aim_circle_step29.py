#!/usr/bin/env python3
"""Step 29 (desktop): monster feet / door base stand on the centre of the magic circle painted in the
battlefield picture. Uses CSS `translate` (composes with existing transform animations). Clamped so the
art never covers the ability bar or the monster HP bar.
Usage (repo root): python tools/patches/combat_aim_circle_step29.py "Project X.html"
Refuses unless each anchor occurs exactly once; makes .bak-aim; idempotent.
"""
import shutil, sys
from pathlib import Path

TAG = "/*rsk-aim-v1*/"
A1 = "      function statsHtml(){"
A2 = "moveLog(true);place();"
JS = TAG + r"""
      var feet={},aimObs=null;
      function footFrac(el){
        var im=el.querySelector('image,img'),src=im&&(im.getAttribute('href')||im.getAttribute('src'));
        if(!src||src.indexOf('data:')!==0)return 1;
        if(feet[src]!==undefined)return feet[src];
        feet[src]=1;
        var i=new Image();
        i.onload=function(){
          try{
            var c=document.createElement('canvas'),w=c.width=i.naturalWidth,h=c.height=i.naturalHeight,x=c.getContext('2d');
            x.drawImage(i,0,0);var d=x.getImageData(0,0,w,h).data,y,k,n;
            for(y=h-1;y>0;y--){for(k=0,n=0;k<w;k++)if(d[(y*w+k)*4+3]>60)n++;if(n>w*.04)break}
            var side=Math.max(w,h);feet[src]=((side-h)/2+y+1)/side;aim();
          }catch(e){}
        };
        i.src=src;return 1;
      }
      function aim(){
        var st=document.getElementById('stg'),el=document.getElementById('eo');
        if(!el)return;
        if(!st||!bgEl||!document.body.classList.contains('rpg-bf')||innerWidth<901){el.style.translate='';return}
        var size=parseFloat(bgEl.style.backgroundSize),pos=(bgEl.style.backgroundPosition||'').split(' ');
        var w=size,h=size*IH/IW,cx=parseFloat(pos[0])+AX*w,cy=parseFloat(pos[1])+AY*h;
        if(!isFinite(cx)||!isFinite(cy))return;
        var x=0,y=0,n=el;
        while(n&&n!==st){x+=n.offsetLeft;y+=n.offsetTop;n=n.offsetParent}
        if(!n)return;
        var sr=st.getBoundingClientRect(),top=sr.top+(window.scrollY||0)+st.clientTop+y,left=sr.left+st.clientLeft+x;
        var dx=cx-(left+el.offsetWidth/2),dy=cy-(top+el.offsetHeight*footFrac(el));
        var ab=st.querySelector('.v4ab');
        if(ab){var a=ab.getBoundingClientRect(),l=left+dx,r=l+el.offsetWidth,p=ab.parentElement.getBoundingClientRect();
          if(r>p.left&&l<p.right)dy=Math.min(dy,a.top+(window.scrollY||0)-4-(top+el.offsetHeight*footFrac(el)))}
        var hp=st.querySelector('#ehp');
        if(hp){var b=hp.parentElement.parentElement.nextElementSibling||hp.parentElement;
          dy=Math.max(dy,b.getBoundingClientRect().bottom+(window.scrollY||0)+4-top)}
        var t=Math.round(dx)+'px '+Math.round(dy)+'px';
        if(el.style.translate!==t)el.style.translate=t;
        if(!hp)[].forEach.call(st.querySelectorAll('.tip'),function(q){if(q.style.translate!==t)q.style.translate=t});
        if(!aimObs){var pn=document.getElementById('pane');if(pn){aimObs=new MutationObserver(aim);aimObs.observe(pn,{childList:true,subtree:true})}}
      }
"""

def main():
    if len(sys.argv) < 2:
        print('Usage: python tools/patches/combat_aim_circle_step29.py "Project X.html"'); sys.exit(1)
    p = Path(sys.argv[1])
    with open(p, encoding="utf-8", newline="") as f:
        s = f.read()
    if TAG in s:
        print("OK: already applied; nothing changed."); return
    for name, a in (("statsHtml anchor", A1), ("tick anchor", A2)):
        if s.count(a) != 1:
            print(f"REFUSED: {name} expected once, found {s.count(a)}. Nothing changed."); sys.exit(1)
    js = JS.replace("\n", "\r\n") if "\r\n" in s else JS
    shutil.copy2(p, p.with_name(p.name + ".bak-aim"))
    with open(p, "w", encoding="utf-8", newline="") as f:
        f.write(s.replace(A2, A2 + "aim();", 1).replace(A1, "      " + js + A1, 1))
    print("OK: patched. Backup: " + p.name + ".bak-aim")

if __name__ == "__main__":
    main()
