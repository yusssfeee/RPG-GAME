#!/usr/bin/env python3
r"""Step 66: woodcutting scene works like mining (needs step 64 applied; step 65 recommended).
 - Forest picker keeps its cards; the "Tree type" choice is removed: trees are RANDOM from what the forest grows (and your level)
 - All trees are redrawn in code (no images): oak/birch/maple/ironwood/elder (round crowns), pine/cedar/redwood (tiered cones), willow (hanging strands).
   Every tree gets a random variant (size, lean, crown shape); strong trees keep the golden glow.
 - Hits land on the trunk; notches are trunk-sized.
 - After a tree falls: first-person walk through the forest (path, trees rushing past, camera bob), it slows, stops, and the next tree appears.
 - Axe swing animation is unchanged; a cooldown ring around the axe fills during the swing delay and turns green when the next swing is ready.
 Tunables: W5_WALK_SCALE (1 = about 2.2 s walk; 0.6 = faster).
Usage (repo root): python tools/patches/wood_walk_trees_step66.py "Project X.html"
Then: python tools/sync_src.py "Project X.html"   and   python tools/sync_src.py "Project X.html" --check
Refuses unless every anchor occurs exactly once; makes .bak-wood66; idempotent."""
import shutil, sys
from pathlib import Path

DONE = "/*rsk-wood-walk-v66*/"
NEED = "/*rsk-axe-slot-v64*/"

NEWCODE = r'''  setTimeout(w5Walk,1100);
}
/*rsk-wood-walk-v66*/
var W5_WALK_SCALE=1;
(function(){
  if(document.getElementById('w5-walk-css'))return;
  const st=document.createElement('style');st.id='w5-walk-css';
  st.textContent='.w5-walk{position:absolute;inset:0;z-index:4;display:none;overflow:hidden;pointer-events:none}'
  +'.w5-wk-cam{position:absolute;left:0;top:0;width:100%;height:100%}'
  +'.w5-wk-sky{position:absolute;left:0;right:0;top:-20px;background:linear-gradient(#17301f,#2f5a3c 55%,#a3c8ae)}'
  +'.w5-wk-ground{position:absolute;left:0;right:0;bottom:-20px;background:radial-gradient(ellipse at 50% 0,#6b5a3a 0,#4a3f27 28%,#2d3a1d 62%,#18220f 100%)}'
  +'.w5-wk-path{position:absolute;left:0;right:0;bottom:-20px;background:linear-gradient(#9a835c,#5a4a32);clip-path:polygon(47% 0,53% 0,94% 100%,6% 100%)}'
  +'.w5-wk-fog{position:absolute;left:0;right:0;height:64px;background:linear-gradient(transparent,#d4e8d877,transparent);z-index:200}'
  +'.w5-wt{position:absolute;width:100px;height:120px;transform-origin:50% 100%;will-change:transform}'
  +'.w5-wt svg{width:100%;height:100%;overflow:visible}'
  +'.w5-wst{position:absolute;left:40%;right:40%;height:5px;border-radius:3px;background:#efe0b066;transform-origin:50% 0;will-change:transform}'
  +'.w5-cd{position:absolute;right:calc(6% - 6px);bottom:38px;width:132px;height:132px;transform:rotate(-90deg);z-index:8;pointer-events:none}'
  +'.w5-cd circle{fill:none;stroke-width:3;stroke-linecap:round}'
  +'.w5-cd .bg{stroke:#0008}'
  +'.w5-cd .fg{stroke:#ffb347;stroke-dasharray:100;stroke-dashoffset:0;filter:drop-shadow(0 0 2px #ffb347aa)}'
  +'.w5-cd.rdy .fg{stroke:#6ff09a;filter:drop-shadow(0 0 3px #6ff09a)}';
  document.head.appendChild(st);
})();
function w5Mix(c,p){const n=parseInt(String(c).slice(1),16),t=p<0?0:255,a=Math.abs(p),f=function(v){return Math.round((t-v)*a+v)};return '#'+((1<<24)+(f(n>>16)<<16)+(f(n>>8&255)<<8)+f(n&255)).toString(16).slice(1)}
function w5Var(){return {s:.9+Math.random()*.24,lean:(Math.random()-.5)*7,c:Math.floor(Math.random()*3),d:Math.random()}}
function w5TreeSvg(t,T){
  const v=(T&&T.v)||{s:1,lean:0,c:0,d:.5},id=t.id,k=t.k||'round',lf=t.leaf,L1=w5Mix(lf,.3),D1=w5Mix(lf,-.25),D2=w5Mix(lf,-.5),tk=t.trunk,tkD=w5Mix(tk,-.35);
  const bw=id==='redwood'?19:(id==='ironwood'||id==='cedar')?15:12,tw=bw*.62,top=k==='cone'?(id==='redwood'?150:185):k==='willow'?115:125;
  let g='<ellipse cx="105" cy="246" rx="'+(bw*3.4)+'" ry="9" fill="#000" opacity=".28"/>';
  g+='<path d="M'+(105-bw)+' 246 C'+(105-bw+3)+' 215 '+(105-tw)+' '+(top+40)+' '+(105-tw)+' '+top+' L'+(105+tw)+' '+top+' C'+(105+tw)+' '+(top+40)+' '+(105+bw-3)+' 215 '+(105+bw)+' 246 Z" fill="'+tk+'"/>';
  g+='<path d="M'+(105+tw*.1)+' '+top+' L'+(105+tw)+' '+top+' C'+(105+tw)+' '+(top+40)+' '+(105+bw-3)+' 215 '+(105+bw)+' 246 L'+(105+bw*.35)+' 246 C'+(105+bw*.3)+' 210 '+(105+tw*.2)+' '+(top+40)+' '+(105+tw*.1)+' '+top+' Z" fill="'+tkD+'" opacity=".55"/>';
  g+='<path d="M'+(105-bw)+' 244 q-10 1 -15 6 q10 0 16 -3z M'+(105+bw)+' 244 q10 1 15 6 q-10 0 -16 -3z" fill="'+tk+'"/>';
  if(id==='birch'){for(let j=0;j<5;j++)g+='<rect x="'+(105-bw*.6+((j*7)%9))+'" y="'+(top+25+j*22)+'" width="7" height="3" rx="1" fill="#3a3a3a" opacity=".8"/>'}
  else{for(let j=0;j<3&&top+30+j*38<226;j++)g+='<path d="M'+(105-tw+j*bw*.55)+' '+(top+30+j*38)+' q2 10 -1 22" fill="none" stroke="'+tkD+'" stroke-width="1.7" opacity=".6" stroke-linecap="round"/>'}
  if(k==='cone'){
    const n=3+v.c%3,sp=150/n,off=id==='redwood'?-20:0;
    for(let i=0;i<n;i++){
      const by=212-i*sp*.86+off,hw=(64-i*(40/n))*(id==='cedar'?1.1:id==='redwood'?.85:1),h=sp*1.35+14;
      g+='<polygon points="'+(105-hw)+','+by+' 105,'+(by-h)+' '+(105+hw)+','+by+'" fill="'+lf+'"/>'
       +'<polygon points="105,'+(by-h)+' '+(105+hw)+','+by+' 105,'+by+'" fill="'+D1+'"/>'
       +'<ellipse cx="105" cy="'+by+'" rx="'+hw+'" ry="5" fill="'+D2+'" opacity=".5"/>'
       +'<path d="M105 '+(by-h)+' L'+(105-hw)+' '+by+'" stroke="'+L1+'" stroke-width="2" opacity=".6" fill="none"/>';
    }
  }else if(k==='willow'){
    const nS=9+2*(v.c%3);
    g+='<ellipse cx="105" cy="98" rx="64" ry="46" fill="'+D1+'"/><ellipse cx="105" cy="92" rx="62" ry="42" fill="'+lf+'"/><ellipse cx="88" cy="72" rx="28" ry="14" fill="'+L1+'" opacity=".55"/>';
    for(let i=0;i<nS;i++){
      const x=48+i*(114/(nS-1)),len=62+((i*37+Math.round(v.d*50))%42),y0=96+Math.abs(x-105)*.28;
      g+='<path d="M'+x+' '+y0+' q'+(i%2?7:-7)+' '+(len*.5)+' '+(i%2?-3:3)+' '+len+'" fill="none" stroke="'+(i%2?L1:lf)+'" stroke-width="4.2" stroke-linecap="round"/>';
    }
  }else{
    const CR=[[[105,92,50],[66,120,36],[144,120,36],[105,58,35]],[[105,100,46],[62,112,34],[148,112,34],[80,70,32],[130,72,32],[105,52,30]],[[105,88,44],[75,112,32],[135,112,32],[105,58,36],[105,126,30]]][v.c%3];
    if(id==='elder')g+='<circle cx="105" cy="90" r="68" fill="'+lf+'" opacity=".2"/>';
    CR.forEach(function(c){g+='<circle cx="'+c[0]+'" cy="'+(c[1]+5)+'" r="'+c[2]+'" fill="'+D1+'"/>'});
    CR.forEach(function(c){g+='<circle cx="'+c[0]+'" cy="'+c[1]+'" r="'+(c[2]*.94)+'" fill="'+lf+'"/>'});
    CR.forEach(function(c){g+='<circle cx="'+(c[0]-c[2]*.28)+'" cy="'+(c[1]-c[2]*.32)+'" r="'+(c[2]*.5)+'" fill="'+L1+'" opacity=".8"/>'});
    if(id==='maple')CR.forEach(function(c){g+='<circle cx="'+(c[0]+c[2]*.35)+'" cy="'+(c[1]+c[2]*.2)+'" r="4.5" fill="#f2b23a" opacity=".8"/>'});
    if(id==='ironwood')CR.forEach(function(c){g+='<circle cx="'+(c[0]+c[2]*.2)+'" cy="'+(c[1]-c[2]*.2)+'" r="'+(c[2]*.4)+'" fill="#b9cbc4" opacity=".22"/>'});
    if(id==='elder')CR.forEach(function(c){g+='<circle cx="'+(c[0]-c[2]*.2)+'" cy="'+(c[1]+c[2]*.3)+'" r="2.8" fill="#efe0ff"/>'});
  }
  return '<svg viewBox="0 0 210 250" style="overflow:visible"><g transform="translate(105 246) rotate('+v.lean.toFixed(1)+') scale('+v.s.toFixed(2)+') translate(-105 -246)">'+g+'</g></svg>';
}
function w5CdRing(ms){
  const r=document.getElementById('w5cd'),fg=r&&r.querySelector('.fg');if(!fg)return;
  r.classList.remove('rdy');
  if(W5.cdAnim)try{W5.cdAnim.cancel()}catch(e){}
  const a=fg.animate([{strokeDashoffset:100},{strokeDashoffset:0}],{duration:ms,easing:'linear',fill:'forwards'});
  W5.cdAnim=a;
  a.onfinish=function(){r.classList.add('rdy');r.animate([{transform:'rotate(-90deg) scale(1.12)'},{transform:'rotate(-90deg) scale(1)'}],{duration:240})};
}
function w5Walk(){
  newTree5();W5.streak=0;
  const s=$s(),tr=document.getElementById('w5tree'),wk=document.getElementById('w5walk');
  if(!s||!tr||!wk||S.tab!=='wood'||W5.st!=='scene'){W5.busy=false;return}
  const T=W5.tree,W=s.clientWidth||360,H=s.clientHeight||360,hz=Math.round(H*.44),K=W5_WALK_SCALE;
  tr.getAnimations&&tr.getAnimations().forEach(function(a){a.cancel()});
  tr.style.opacity='0';tr.style.filter=T.strong?'drop-shadow(0 0 8px #ffd35a)':'';
  tr.innerHTML=w5TreeSvg(T.t,T)+'<div class="w5-notches" id="w5notch"></div>';
  const nm=document.getElementById('w5nm'),hp=document.getElementById('w5hp'),bar=s.querySelector('.w5-hpbar');
  if(nm){nm.textContent=w5Nm(T);nm.style.opacity='0'}if(hp)hp.style.width='100%';if(bar)bar.style.opacity='0';
  const cd=document.getElementById('w5cd');if(W5.cdAnim)try{W5.cdAnim.cancel()}catch(e){}if(cd)cd.classList.add('rdy');W5.cd=0;
  wmsg('Walking deeper into the forest...');
  const sp=pool5().map(function(x){return x[0]});
  let html='<div class="w5-wk-cam" id="w5cam"><div class="w5-wk-sky" style="height:'+(hz+20)+'px"></div><div class="w5-wk-ground" style="top:'+hz+'px"></div><div class="w5-wk-path" style="top:'+hz+'px"></div>';
  for(let i=0;i<7;i++)html+='<i class="w5-wst" style="top:'+hz+'px"></i>';
  for(let i=0;i<10;i++){const tt=sp[Math.floor(Math.random()*sp.length)];html+='<div class="w5-wt" style="left:'+(W/2-50)+'px;top:'+(hz-120)+'px;z-index:'+(60-i)+'">'+w5TreeSvg(tt,{v:w5Var()})+'</div>'}
  html+='</div><div class="w5-wk-fog" style="top:'+(hz-32)+'px"></div>';
  wk.innerHTML=html;wk.style.display='block';
  wk.animate([{opacity:0},{opacity:1}],{duration:260,fill:'forwards'});
  const ease='cubic-bezier(.55,.05,.9,.6)';let end=0;
  wk.querySelectorAll('.w5-wt').forEach(function(el,i){
    const side=i%2?1:-1,dx=side*(W*.5+Math.random()*W*.16),dy=H-hz+14,d=(650+i*60)*K,dl=i*110*K;
    el.animate([{transform:'translate('+(side*8)+'px,0) scale(.07)',opacity:0},{opacity:1,offset:.18},{transform:'translate('+dx+'px,'+dy+'px) scale(3.3)',opacity:1}],{duration:d,delay:dl,easing:ease,fill:'both'});
    end=Math.max(end,dl+d);
  });
  wk.querySelectorAll('.w5-wst').forEach(function(el,i){
    const d=(620+i*80)*K,dl=i*150*K;
    el.animate([{transform:'translateY(0) scale(.3,.4)',opacity:0},{opacity:.45,offset:.3},{transform:'translateY('+(H-hz)+'px) scale(2.6,4)',opacity:0}],{duration:d,delay:dl,easing:ease,fill:'both'});
    end=Math.max(end,dl+d);
  });
  const cam=document.getElementById('w5cam');
  if(cam)cam.animate([{transform:'translateY(0)'},{transform:'translateY(-7px)'},{transform:'translateY(0)'}],{duration:340,iterations:Math.max(1,Math.ceil(end/340)),easing:'ease-in-out'});
  setTimeout(function(){
    const k=document.getElementById('w5walk');
    if(k){k.animate([{opacity:1},{opacity:0}],{duration:380,fill:'forwards'});setTimeout(function(){k.style.display='none';k.innerHTML='';k.getAnimations().forEach(function(a){a.cancel()})},420)}
    const t2=document.getElementById('w5tree');
    if(t2){t2.style.opacity='1';t2.animate([{transform:'scale(.35) translateY(26px)',opacity:0},{transform:'scale(1) translateY(0)',opacity:1}],{duration:560,easing:'cubic-bezier(.2,.8,.3,1)'})}
    const n2=document.getElementById('w5nm'),b2=document.querySelector('#w5s .w5-hpbar');
    if(n2)n2.style.opacity='';if(b2)b2.style.opacity='';
    wmsg(T.strong?'A strong tree stands ahead!':'A '+T.t.n+' tree stands ahead. Tap to chop.');
    W5.busy=false;
  },end+60);
}
'''

START = "  setTimeout(()=>{\n    newTree5();W5.streak=0;W5.busy=false;"
END = "/* ---------- ambient loop (hit-based chopping, step 61) ---------- */"

CD_SVG = r'''+'<svg class="w5-cd rdy" id="w5cd" viewBox="0 0 44 44"><circle class="bg" cx="22" cy="22" r="21" pathLength="100"/><circle class="fg" cx="22" cy="22" r="21" pathLength="100"/></svg>'+'<div class="w5-walk" id="w5walk"></div>\''''

# (name, old, new) single replacements, each old must occur exactly once
REPL = [
 ("pool5-random", "if(W5.sp!=='any'){const t=TR2.find(x=>x.id===W5.sp);if(t&&L('wood')>=t.l&&f.t.some(x=>x[0]===t.id))return[[t,1]]}", ""),
 ("pick-no-type", '<div class="ttl" style="margin:0 0 6px">Tree type</div><div class="w5-sps">\'+sp+\'</div>',
  '<p class="h" style="margin:0 0 8px">Trees grow at random here, like ore veins in a mine.</p>'),
 ("tree-variant", "W5.tree={t,hp,max:hp,hits:0,perf:0,strong};", "W5.tree={t,hp,max:hp,hits:0,perf:0,strong,v:w5Var()};"),
 ("scene-target", "'<br>Target: '+spn+'</div></div>'", "'<br>Trees grow at random here</div></div>'"),
 ("scene-tree", "'>'+treeSvg(t)+'<div class=\"w5-notches\" id=\"w5notch\"></div></div>'", "'>'+w5TreeSvg(t,T)+'<div class=\"w5-notches\" id=\"w5notch\"></div></div>'"),
 ("scene-axe-cd", "+'<div class=\"w5-axe\" id=\"w5axe\">'+icon('spr:axe')+'</div>'",
  "+'<div class=\"w5-axe\" id=\"w5axe\">'+icon('spr:axe')+'</div>'" + CD_SVG[:-2] + "'"),
 ("cd-hook", "W5.cd=now+w5Delay();", "W5.cd=now+w5Delay();w5CdRing(w5Delay());"),
 ("hit-pos", "const rx=78+Math.random()*60,ry=70+Math.random()*130;", "const rx=96+Math.random()*18,ry=150+Math.random()*70;"),
 ("notch", "n.className='w5-notch';n.style.left=(rx-19)+'px';n.style.top=(ry-4)+'px';n.style.width=(26+Math.min(30,dmg*4))+'px';",
  "n.className='w5-notch';n.style.left=(rx-10)+'px';n.style.top=(ry-4)+'px';n.style.width=(14+Math.min(10,dmg*2))+'px';"),
]

def main():
    if len(sys.argv) < 2:
        print('Usage: python tools/patches/wood_walk_trees_step66.py "Project X.html"'); sys.exit(1)
    p = Path(sys.argv[1])
    with open(p, encoding="utf-8", newline="") as f:
        s = f.read()
    if DONE in s:
        print("OK: already applied; nothing changed."); return
    if NEED not in s:
        print("REFUSED: step 64 (wood_axe_slot_step64.py) is not applied yet. Nothing changed."); sys.exit(1)
    eol = "\r\n" if "\r\n" in s else "\n"
    start = START.replace("\n", eol)
    if s.count(start) != 1 or s.find(END, s.find(start)) < 0:
        print(f"REFUSED: fell/respawn anchor expected once, found {s.count(start)}. Nothing changed."); sys.exit(1)
    for name, a, b in REPL:
        if s.count(a) != 1:
            print(f"REFUSED: {name} anchor expected once, found {s.count(a)}. Nothing changed."); sys.exit(1)
    i = s.index(start); j = s.index(END, i)
    s = s[:i] + NEWCODE.replace("\n", eol) + s[j:]
    for name, a, b in REPL:
        s = s.replace(a, b, 1)
    shutil.copy2(p, p.with_name(p.name + ".bak-wood66"))
    with open(p, "w", encoding="utf-8", newline="") as f:
        f.write(s)
    print("OK: patched. Backup: " + p.name + ".bak-wood66")

if __name__ == "__main__":
    main()
