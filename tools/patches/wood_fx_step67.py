#!/usr/bin/env python3
r"""Step 67: woodcutting polish (needs step 66 applied first).
 - Walk between trees is about 1 second (starts 0.8 s after the fall); tune W5_WALK_SCALE (0.45 now; 1 = old speed)
 - New chop mark on the trunk: a wood gash with bark edge, pale wood core and splinters (golden for sharp/crit hits), replaces the white notch band
 - Tree health bar is compact (170 px) above the tree, shows "hp / max · percent" and turns orange/red as it drops
 - Cooldown ring is small (46 px), sits above the axe picture and is no longer clipped to a square
Usage (repo root): python tools/patches/wood_fx_step67.py "Project X.html"
Then: python tools/sync_src.py "Project X.html"   and   python tools/sync_src.py "Project X.html" --check
Refuses unless every anchor occurs exactly once; makes .bak-wood67; idempotent."""
import shutil, sys
from pathlib import Path

DONE = "/*rsk-wood-fx-v67*/"
NEED = "/*rsk-wood-walk-v66*/"

FX = r'''/*rsk-wood-fx-v67*/
(function(){
  if(document.getElementById('w5-fx-css'))return;
  const st=document.createElement('style');st.id='w5-fx-css';
  st.textContent='#w5s .w5-hpbar{left:50%;right:auto;width:170px;margin-left:-85px;top:78px;height:17px;border-radius:9px}'
  +'#w5s .w5-name{top:57px;font-size:12px}'
  +'.w5-hpt{position:absolute;left:0;right:0;top:0;bottom:0;display:flex;align-items:center;justify-content:center;font-size:10.5px;font-weight:800;font-style:normal;color:#fff;text-shadow:0 1px 2px #000,0 0 3px #000;pointer-events:none}'
  +'.w5-scar{position:absolute;pointer-events:none}.w5-scar svg{width:100%;height:100%;overflow:visible}'
  +'.w5-cd{right:calc(6% + 37px);bottom:170px;width:46px;height:46px;overflow:visible}'
  +'.w5-cd circle{stroke-width:3.4}.w5-cd .dk{fill:#000b;stroke:none}'
  +'.w5-cd .fg,.w5-cd.rdy .fg{filter:none}';
  document.head.appendChild(st);
})();
function w5HpTxt(T){return Math.max(0,Math.ceil(T.hp-1e-9))+' / '+T.max+' \u00b7 '+Math.max(0,Math.round(T.hp/T.max*100))+'%'}
function w5HpUI(T){
  const h=document.getElementById('w5hp'),x=document.getElementById('w5hpt');if(!h)return;
  const f=Math.max(0,T.hp/T.max);h.style.width=(f*100)+'%';
  h.style.background=f>.6?'linear-gradient(#7fe08a,#2f9b5a)':f>.3?'linear-gradient(#ffd36a,#d98a1c)':'linear-gradient(#ff8a7a,#c0392b)';
  if(x)x.textContent=w5HpTxt(T);
}
function w5Scar(nb,rx,ry,dmg,crit){
  while(nb.children.length>14)nb.removeChild(nb.firstChild);
  const sz=Math.round(15+Math.min(9,dmg*1.5)+(crit?6:0)),e=document.createElement('div'),rot='rotate('+(Math.random()*60-30).toFixed(0)+'deg)';
  e.className='w5-scar';e.style.cssText='left:'+(rx-sz/2)+'px;top:'+(ry-sz/2)+'px;width:'+sz+'px;height:'+sz+'px;transform:'+rot;
  const c1=crit?'#ffd95a':'#f2cf8f',c2=crit?'#fff3b0':'#fff0c8';
  e.innerHTML='<svg viewBox="0 0 20 20"><path d="M1 10 L10 4 L19 10 L10 16Z" fill="#2b1809"/><path d="M4 10 L10 6.2 L16 10 L10 13.8Z" fill="'+c1+'"/><path d="M7 10 L10 8.2 L13 10 L10 11.8Z" fill="'+c2+'"/><path d="M2 5 L5 7 M18 5 L15 7 M3 16 L6 13.5 M17 16 L14 13.5" stroke="#5a3a1a" stroke-width="1.2" stroke-linecap="round" fill="none"/></svg>';
  nb.appendChild(e);
  if(e.animate)e.animate([{transform:rot+' scale(.2)',opacity:0},{transform:rot+' scale(1.25)',opacity:1,offset:.5},{transform:rot+' scale(1)',opacity:1}],{duration:200,easing:'ease-out'});
}
function w5Mix(c,p){'''

# (name, old, new) single replacements, each old must occur exactly once
REPL = [
 ("fx-code", "function w5Mix(c,p){", FX),
 ("walk-scale", "var W5_WALK_SCALE=1;", "var W5_WALK_SCALE=.45;"),
 ("walk-delay", "setTimeout(w5Walk,1100);", "setTimeout(w5Walk,800);"),
 ("fade-in", "wk.animate([{opacity:0},{opacity:1}],{duration:260,fill:'forwards'});", "wk.animate([{opacity:0},{opacity:1}],{duration:150,fill:'forwards'});"),
 ("fade-out", "k.animate([{opacity:1},{opacity:0}],{duration:380,fill:'forwards'});setTimeout(function(){k.style.display='none';k.innerHTML='';k.getAnimations().forEach(function(a){a.cancel()})},420)",
  "k.animate([{opacity:1},{opacity:0}],{duration:240,fill:'forwards'});setTimeout(function(){k.style.display='none';k.innerHTML='';k.getAnimations().forEach(function(a){a.cancel()})},280)"),
 ("scar", "const n=document.createElement('i');n.className='w5-notch';n.style.left=(rx-10)+'px';n.style.top=(ry-4)+'px';n.style.width=(14+Math.min(10,dmg*2))+'px';n.style.transform='rotate('+(Math.random()*24-12)+'deg)';nb.appendChild(n)",
  "w5Scar(nb,rx,ry,dmg,crit)"),
 ("hp-swing", "const hp=document.getElementById('w5hp');if(hp)hp.style.width=Math.max(0,T.hp/T.max*100)+'%';", "w5HpUI(T);"),
 ("hp-scene", "(T.hp/T.max*100)+'%\"></i></div>", "(T.hp/T.max*100)+'%\"></i><b id=\"w5hpt\" class=\"w5-hpt\">'+w5HpTxt(T)+'</b></div>"),
 ("hp-walk", "if(hp)hp.style.width='100%';if(bar)bar.style.opacity='0';", "w5HpUI(T);if(bar)bar.style.opacity='0';"),
 ("ring-circles", '<circle class="bg" cx="22" cy="22" r="21" pathLength="100"/><circle class="fg" cx="22" cy="22" r="21" pathLength="100"/>',
  '<circle class="dk" cx="22" cy="22" r="17"/><circle class="bg" cx="22" cy="22" r="17" pathLength="100"/><circle class="fg" cx="22" cy="22" r="17" pathLength="100"/>'),
 ("end-delay", "},end+60);", "},end+30);"),
]

def main():
    if len(sys.argv) < 2:
        print('Usage: python tools/patches/wood_fx_step67.py "Project X.html"'); sys.exit(1)
    p = Path(sys.argv[1])
    with open(p, encoding="utf-8", newline="") as f:
        s = f.read()
    if DONE in s:
        print("OK: already applied; nothing changed."); return
    if NEED not in s:
        print("REFUSED: step 66 (wood_walk_trees_step66.py) is not applied yet. Nothing changed."); sys.exit(1)
    for name, a, b in REPL:
        if s.count(a) != 1:
            print(f"REFUSED: {name} anchor expected once, found {s.count(a)}. Nothing changed."); sys.exit(1)
    eol = "\r\n" if "\r\n" in s else "\n"
    for name, a, b in REPL:
        s = s.replace(a, b.replace("\n", eol), 1)
    shutil.copy2(p, p.with_name(p.name + ".bak-wood67"))
    with open(p, "w", encoding="utf-8", newline="") as f:
        f.write(s)
    print("OK: patched. Backup: " + p.name + ".bak-wood67")

if __name__ == "__main__":
    main()
