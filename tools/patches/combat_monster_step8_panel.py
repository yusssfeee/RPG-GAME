#!/usr/bin/env python3
"""Combat side panels, step 8: Monster window = monster picture, level, XP, coins, possible drops with icons.
Reads game data only (fight, DROPS, mon, gIcon, nm); changes no combat rules.

  python tools/patches/combat_monster_step8_panel.py "Project X.html"
  python tools/add_new_blocks.py "Project X.html"
  python tools/sync_src.py "Project X.html"

Undo: restore "Project X.html.bak-step8"."""
import shutil, sys
from pathlib import Path

BLOCK = r'''<script id="rpg-monster-panel-v1">
/*rmp-v1: Monster window content.*/
(function(){
  if(window.__RMP_V1)return;window.__RMP_V1=1;
  var shown=null,drawn=false;
  function esc(s){return String(s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
  function safe(f,d){try{return f()}catch(e){return d}}
  function pct(x){return Math.round(x*1000)/10}
  function icon(id){return safe(function(){return typeof gIcon==='function'?gIcon(id):''},'')}
  function nameOf(id){return safe(function(){return typeof nm==='function'?nm(id):id},id)}
  function art(f){return safe(function(){return typeof mon==='function'?mon(f.a,'art'):''},'')}
  function table(f){return safe(function(){return(typeof DROPS!=='undefined'&&DROPS[f.n])||[]},[])}
  function qty(a,b,m){a*=m;b*=m;return a===b?'x'+a:'x'+a+'\u2013'+b}
  function row(id,chance,a,b,m){
    return '<div class="rmp-d"><span class="rmp-di">'+icon(id)+'</span><span class="rmp-dn">'+esc(nameOf(id))+'</span><span class="rmp-dc">'+pct(chance)+'%</span><span class="rmp-dq">'+qty(a,b,m)+'</span></div>';
  }
  function view(f){
    var tag=f.fin?'Greater boss':f.b?'Boss':f.elite?'Elite':'',mult=f.elite?2:1,h='';
    h+='<div class="rmp-top"><div class="rmp-art">'+art(f)+'</div><div class="rmp-id"><b>'+esc(f.n)+'</b>'+(tag?'<span class="rmp-tag">'+tag+'</span>':'')+(f.l?'<small>Level '+esc(f.l)+'</small>':'')+'</div></div>';
    h+='<div class="rmp-st"><div><span>XP</span><b>'+Math.round(f.xp)+'</b></div><div><span>Coins</span><b>'+Math.round(f.c)+'</b></div>'+
       (f.def?'<div><span>Armor</span><b>'+f.def+'</b></div>':'')+(f.dodge?'<div><span>Dodge</span><b>'+pct(f.dodge)+'%</b></div>':'')+'</div>';
    var t=table(f),rows=t.map(function(d){return row(d[0],f.b?1:Math.min(1,d[1]*(f.elite?1.5:1)),d[2],d[3],mult)}).join('');
    rows+=row('pot_hp1',.1,1,1,1);
    h+='<div class="rmp-h">Possible drops</div>'+rows+'<p class="rmp-n">'+(f.b?'Bosses always drop their loot.':f.elite?'Elite: better chances and double amounts.':'Chances are per victory.')+'</p>';
    return h;
  }
  function draw(){
    var el=document.querySelector('#rcp-mon .rcp-pane');if(!el)return;
    var f=safe(function(){return fight},null);
    if(f===shown&&drawn)return;
    shown=f;drawn=true;
    el.innerHTML=f?view(f):'<p class="rcp-soon">No monster right now. Start a fight to see its details here.</p>';
  }
  var tag=document.createElement('style');
  tag.textContent='.rmp-top{display:flex;gap:10px;align-items:center;margin-bottom:8px}.rmp-art{flex:0 0 84px;width:84px;height:84px;display:flex;align-items:center;justify-content:center;background:#0b1522;border:1px solid #8a704966;border-radius:10px;overflow:hidden}.rmp-art svg{width:80px;height:80px}.rmp-id{display:flex;flex-direction:column;gap:2px;min-width:0}.rmp-id b{color:#fff7df;font:700 13px Georgia,serif;overflow-wrap:anywhere}.rmp-id small{color:#9fb6cc}.rmp-tag{align-self:flex-start;padding:1px 6px;border-radius:6px;background:#5a2a2a;color:#ffd1d1;font-size:10px;font-weight:700}.rmp-st{display:grid;grid-template-columns:1fr 1fr;gap:4px;margin-bottom:8px}.rmp-st div{display:flex;justify-content:space-between;padding:3px 7px;background:#132238;border:1px solid #8a704944;border-radius:7px;font-size:11px}.rmp-st span{color:#9fb6cc}.rmp-st b{color:#f8d99b}.rmp-h{margin:6px 0 4px;color:#f8d99b;font-weight:700;font-size:11px;border-bottom:1px solid #8a704966;padding-bottom:3px}.rmp-d{display:flex;align-items:center;gap:6px;padding:3px 0;border-top:1px solid #8a704922;font-size:11px}.rmp-di{flex:0 0 26px;width:26px;height:26px;display:flex;align-items:center;justify-content:center}.rmp-di svg{width:24px;height:24px}.rmp-dn{flex:1;min-width:0;overflow-wrap:anywhere;color:#cfe3f5}.rmp-dc{color:#86e59a;font-weight:700}.rmp-dq{color:#9fb6cc;min-width:34px;text-align:right}.rmp-n{margin:8px 0 0;color:#9fb6cc;font-size:10px}';
  document.head.appendChild(tag);
  function start(){setInterval(function(){try{draw()}catch(e){console.error('monster panel',e)}},300)}
  if(document.readyState==='complete')start();else window.addEventListener('load',start);
})();
</script>
'''

def main():
    if len(sys.argv) < 2: sys.exit(__doc__)
    p = Path(sys.argv[1])
    if not p.is_file(): sys.exit(f"File not found: {p}")
    with open(p, encoding="utf-8", newline="") as f: s = f.read()
    if 'id="rpg-monster-panel-v1"' in s: print("OK: already applied; nothing changed."); return
    if "/*rcp-v2:" not in s: sys.exit("REFUSED: run step 6 first. Nothing changed.")
    nl = "\r\n" if "\r\n" in s else "\n"
    s2 = s + ("" if s.endswith("\n") else nl) + BLOCK.replace("\n", nl)
    shutil.copy2(p, p.with_name(p.name + ".bak-step8"))
    with open(p, "w", encoding="utf-8", newline="") as f: f.write(s2)
    print('OK: patched -> now run add_new_blocks.py then sync_src.py')

if __name__ == "__main__": main()
