#!/usr/bin/env python3
"""Step 42: Loot history - (1) transparent background behind the Total/Latest tab buttons,
(2) item names coloured by rarity, (3) hover card (same card as backpack) on loot items.
Usage (repo root): python tools/patches/loot_clear_bg_rarity_step42.py "Project X.html"
Refuses unless each anchor occurs exactly once; makes .bak-lootrar; idempotent.
"""
import shutil, sys
from pathlib import Path

TAG = "/*rsk-lootrar-v1*/"

HOVER = r'''/*rsk-lootrar-v1*/
  function rc(id){try{return rar(id)[1]}catch(e){return '#cfcfc4'}}
  (function(){
    function T(){return document.getElementById('rpg-item-tooltip-v2')}
    document.addEventListener('pointerover',function(e){
      if(e.pointerType==='touch')return;
      var b=e.target.closest&&e.target.closest('#rcp-loot [data-i]');
      if(!b||b.contains(e.relatedTarget))return;
      var t=T();if(!t||!window.__rpgCardHtml)return;
      try{
        var id=b.getAttribute('data-i');
        t.style.setProperty('--tip-rarity',rc(id));
        t.innerHTML=window.__rpgCardHtml(id,{});
        t.classList.add('show');
        var r=b.getBoundingClientRect(),w=Math.min(350,innerWidth-24),h=t.offsetHeight||150,x=r.right+12;
        if(x+w>innerWidth-8)x=Math.max(8,r.left-w-12);
        t.style.left=x+'px';t.style.top=Math.max(8,Math.min(innerHeight-h-8,r.top-h/2))+'px';
      }catch(er){}
    });
    document.addEventListener('pointerout',function(e){
      var b=e.target.closest&&e.target.closest('#rcp-loot [data-i]');
      if(!b||b.contains(e.relatedTarget))return;
      var t=T();if(t)t.classList.remove('show');
    });
  })();
  function get(){'''

EDITS = [
 ("tabs bg",
  "padding:8px 0 4px;background:#0b131d}",
  "padding:8px 0 4px;background:transparent}.rcl-row[data-i],.rcl-d[data-i]{cursor:help}"),
 ("total row",
  """'<div class="rcl-row"><span>'+ico(id)+esc(name(id))+'</span><b>""",
  """'<div class="rcl-row" data-i="'+esc(id)+'"><span>'+ico(id)+'<span style="color:'+rc(id)+'">'+esc(name(id))+'</span></span><b>"""),
 ("latest item",
  """'<span class="rcl-d">'+ico(d[0])+esc(name(d[0]))+' \\u00d7'+d[1]+'</span>'""",
  """'<span class="rcl-d" data-i="'+esc(d[0])+'">'+ico(d[0])+'<span style="color:'+rc(d[0])+'">'+esc(name(d[0]))+'</span> \\u00d7'+d[1]+'</span>'"""),
 ("helpers",
  "/*rsk-logtabs-v1*/\n  function get(){",
  HOVER),
]

def main():
    if len(sys.argv) < 2:
        print('Usage: python tools/patches/loot_clear_bg_rarity_step42.py "Project X.html"'); sys.exit(1)
    p = Path(sys.argv[1])
    with open(p, encoding="utf-8", newline="") as f:
        s = f.read()
    if TAG in s:
        print("OK: already applied; nothing changed."); return
    crlf = "\r\n" in s
    for name, old, new in EDITS:
        if crlf:
            old, new = old.replace("\n", "\r\n"), new.replace("\n", "\r\n")
        if s.count(old) != 1:
            print(f"REFUSED: {name} anchor expected once, found {s.count(old)}. Nothing changed."); sys.exit(1)
        s = s.replace(old, new, 1)
    shutil.copy2(p, p.with_name(p.name + ".bak-lootrar"))
    with open(p, "w", encoding="utf-8", newline="") as f:
        f.write(s)
    print("OK: patched. Backup: " + p.name + ".bak-lootrar")

if __name__ == "__main__":
    main()
