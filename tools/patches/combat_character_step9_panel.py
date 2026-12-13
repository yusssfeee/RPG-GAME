#!/usr/bin/env python3
"""Combat side panels, step 9 (phase 3): Character window = Gear / Stats / Class tabs.
Same slots, same stat formulas as the Adventurer screen (Equipment & Stats). Read-only; changes no game rules.

  python tools/patches/combat_character_step9_panel.py "Project X.html"
  python tools/add_new_blocks.py "Project X.html"
  python tools/sync_src.py "Project X.html"

Undo: restore "Project X.html.bak-step9"."""
import shutil, sys
from pathlib import Path

BLOCK = r'''<script id="rpg-character-panel-v1">
/*rch-v1: Character window content (Gear / Stats / Class).*/
(function(){
  if(window.__RCH_V1)return;window.__RCH_V1=1;
  /* same slot layout and labels as the Adventurer screen */
  var ORDER=[null,'head',null,'amulet','a','offhand','gloves','legs','w','ring','boots','p'];
  var META={head:['Head','\uD83E\uDE96'],amulet:['Amulet','\uD83D\uDCFF'],offhand:['Offhand','\uD83D\uDEE1\uFE0F'],gloves:['Gloves','\uD83E\uDDE4'],a:['Body','\uD83E\uDDBA'],w:['Weapon','\u2694\uFE0F'],legs:['Legs','\uD83D\uDC56'],ring:['Ring','\uD83D\uDC8D'],boots:['Boots','\uD83E\uDD7E'],p:['Tool','\u26CF\uFE0F']};
  var last={};
  function esc(s){return String(s==null?'':s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
  function safe(f,d){try{return f()}catch(e){return d}}
  function num(f,d){return safe(f,d)}

  function gear(){
    var cells=ORDER.map(function(k){
      if(!k)return '<div></div>';
      var m=META[k],id=safe(function(){return S.eq&&S.eq[k]},null);
      var it=id?safe(function(){return IT.find(function(x){return x.id===id})},null):null;
      var ico=m[1];if(it)ico=safe(function(){return iIcon(it)},m[1]);
      var col=it?safe(function(){var r=rar(it.id);return r&&r[1]?r[1]:''},''):'';
      var tip=it?it.n+' \u00B7 '+safe(function(){return stat(it)},''):m[0]+' (empty)';
      return '<div class="rch-s'+(it?'':' e')+'" title="'+esc(tip)+'"'+(col?' style="border-color:'+esc(col)+'"':'')+'><span class="rch-i">'+ico+'</span><small>'+esc(it?it.n:m[0])+'</small></div>';
    }).join('');
    return '<div class="rch-g">'+cells+'</div>';
  }
  function stats(){
    var cn=safe(function(){return CLS[S.cls].n},safe(function(){return S.cls},'Adventurer'));
    var rows=[
      ['Class',cn],
      ['Combat Level',num(function(){return L('combat')},1)],
      ['Max HP',num(function(){return maxHp()},0)],
      ['Max Shield',num(function(){return maxSh()},0)],
      ['Attack Power',num(function(){return atkPow().toFixed(1)},'-')],
      ['Attack Speed',num(function(){return (1/wInt()).toFixed(1)+'/s'},'-')],
      ['Crit Chance',num(function(){return critCh().toFixed(1)+'%'},'-')],
      ['Defense',num(function(){return defn().toFixed(1)},'-')]
    ];
    return rows.map(function(r){return '<div class="rch-r"><span>'+esc(r[0])+'</span><b>'+esc(r[1])+'</b></div>'}).join('');
  }
  function klass(){
    var k=safe(function(){return S.cls},''),cn=safe(function(){return CLS[k].n},k||'Adventurer');
    var abil=safe(function(){return CAB.lines(k)||[]},[]);
    var bon=safe(function(){return (window.V4&&V4.bonusLines?V4.bonusLines(k):[])||[]},[]).filter(function(x){return abil.indexOf(x)<0});
    var h='<div class="rch-cn">'+esc(cn)+'</div>';
    if(bon.length)h+='<div class="rch-h">Bonuses</div>'+bon.map(function(x){return '<div class="rch-l">'+esc(x)+'</div>'}).join('');
    h+='<div class="rch-h">Combat abilities</div>'+
      '<div class="rch-a"><b>Power Strike</b><span>30 energy</span></div>'+
      '<div class="rch-a"><b>Guard</b><span>20 energy</span></div>'+
      '<div class="rch-a"><b>Focus</b><span>40 energy</span></div>'+
      abil.map(function(x){return '<div class="rch-a cls"><b>'+esc(x)+'</b></div>'}).join('')+
      '<div class="rch-a free">Empty ability slot</div><div class="rch-a free">Empty ability slot</div>';
    return h;
  }
  var VIEWS_={gear:gear,stats:stats,klass:klass};
  var MAP=[['gear','gear'],['stats','stats'],['class','klass']];
  function draw(){
    MAP.forEach(function(m){
      var el=document.querySelector('#rcp-char .rcp-pane[data-t="'+m[0]+'"]');if(!el)return;
      var h=safe(VIEWS_[m[1]],'');
      if(last[m[0]]===h)return;last[m[0]]=h;el.innerHTML=h;
    });
  }
  var tag=document.createElement('style');
  tag.textContent='.rch-g{display:grid;grid-template-columns:repeat(3,1fr);gap:6px}.rch-s{min-width:0;height:64px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2px;padding:3px;background:#132238;border:1px solid #8a704966;border-radius:9px;box-sizing:border-box}.rch-s.e{opacity:.55}.rch-i{width:30px;height:30px;display:flex;align-items:center;justify-content:center;font-size:20px}.rch-i svg,.rch-i img{width:28px;height:28px}.rch-s small{max-width:100%;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;font-size:9px;color:#b7cde0;font-weight:600}.rch-r{display:flex;justify-content:space-between;gap:6px;padding:5px 0;border-bottom:1px solid #8a704933;font-size:11px}.rch-r:last-child{border-bottom:0}.rch-r span{color:#9fb6cc}.rch-r b{color:#f8d99b;text-align:right}.rch-cn{font:700 14px Georgia,serif;color:#fff7df;margin-bottom:4px}.rch-h{margin:8px 0 4px;color:#f8d99b;font-weight:700;font-size:11px;border-bottom:1px solid #8a704966;padding-bottom:3px}.rch-l{font-size:11px;color:#cfe3f5;padding:2px 0}.rch-a{display:flex;justify-content:space-between;gap:6px;align-items:center;padding:5px 7px;margin-top:4px;background:#132238;border:1px solid #8a704944;border-radius:7px;font-size:11px;color:#cfe3f5}.rch-a span{color:#9fb6cc}.rch-a.cls{border-color:#d7b16988}.rch-a.free{justify-content:center;border-style:dashed;color:#6f879d;background:transparent}';
  document.head.appendChild(tag);
  function start(){setInterval(function(){try{draw()}catch(e){console.error('character panel',e)}},400)}
  if(document.readyState==='complete')start();else window.addEventListener('load',start);
})();
</script>
'''

def main():
    if len(sys.argv) < 2: sys.exit(__doc__)
    p = Path(sys.argv[1])
    if not p.is_file(): sys.exit(f"File not found: {p}")
    with open(p, encoding="utf-8", newline="") as f: s = f.read()
    if 'id="rpg-character-panel-v1"' in s: print("OK: already applied; nothing changed."); return
    if "/*rcp-v2:" not in s: sys.exit("REFUSED: run step 6 first. Nothing changed.")
    nl = "\r\n" if "\r\n" in s else "\n"
    s2 = s + ("" if s.endswith("\n") else nl) + BLOCK.replace("\n", nl)
    shutil.copy2(p, p.with_name(p.name + ".bak-step9"))
    with open(p, "w", encoding="utf-8", newline="") as f: f.write(s2)
    print('OK: patched -> now run add_new_blocks.py then sync_src.py')

if __name__ == "__main__": main()
