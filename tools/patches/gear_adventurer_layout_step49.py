#!/usr/bin/env python3
r"""Step 49 (run after step 48): Gear panel (Character window > Gear) drawn like the Adventurer equipment figure.
 - Same layout as the Adventurer screen: banner (class + Combat Lv), left column Weapon/Body/Gloves/Legs/Tool,
   the hero figure in the middle, right column Head/Amulet/Offhand/Ring/Boots. Smaller so it fits without scrolling.
 - No equipment bag, no stats row (the Stats tab/panel already exists).
 - The slots keep their data-slot attribute and stay direct children of .rch-g, so the existing floating picker
   (click a slot -> choose a piece, Unequip) and the selected-slot highlight work unchanged.
 - Only script rch-v1 (126) and a one-line export of bodySvg in rpx-v2 (127) are touched.
Usage (repo root): python tools/patches/gear_adventurer_layout_step49.py "Project X.html"
Then: python tools/sync_src.py "Project X.html"   and   python tools/sync_src.py "Project X.html" --check
Refuses unless each anchor occurs exactly once; makes .bak-gearfig; idempotent. Undo: restore that backup."""
import shutil, sys
from pathlib import Path

TAG = "/*rch-advfig-v1*/"

NEW_GEAR = r"""/*rch-advfig-v1*/
  var LCOL=['w','a','gloves','legs','p'],RCOL=['head','amulet','offhand','ring','boots'];
  function slot2(k,col,row){
    var m=META[k],id=safe(function(){return S.eq&&S.eq[k]},null);
    var it=id?safe(function(){return IT.find(function(x){return x.id===id})},null):null;
    var rc=it?safe(function(){var r=rar(it.id);return r&&r[1]?r[1]:''},''):'';
    var ico=it?safe(function(){return iIcon(it)},m[1]):'<span class="rch-ph">'+safe(function(){return window.__slotIcon(k)},m[1])+'</span>';
    var tip=it?it.n+' \u00B7 '+safe(function(){return stat(it)},''):m[0]+' (empty)';
    return '<div class="rch-x'+(it?'':' e')+'" data-slot="'+k+'" title="'+esc(tip)+'" style="grid-column:'+col+';grid-row:'+row+(rc?';--rc:'+esc(rc):'')+'"><span class="rch-i">'+ico+'</span><small>'+esc(it?it.n:m[0])+'</small></div>';
  }
  function gear2(){
    var cn=safe(function(){return CLS[S.cls].n},safe(function(){return S.cls},'Adventurer'));
    var lv=safe(function(){return L('combat')},1);
    var fig=safe(function(){return window.__advBodySvg?window.__advBodySvg():''},'');
    var cells=LCOL.map(function(k,i){return slot2(k,1,i+1)}).join('')
      +'<div class="rch-fig" style="grid-column:2;grid-row:1/6">'+fig+'</div>'
      +RCOL.map(function(k,i){return slot2(k,3,i+1)}).join('');
    return '<div class="rch-ban"><b>'+esc(cn)+'</b><span>Combat Lv '+esc(lv)+'</span></div><div class="rch-g">'+cells+'</div>';
  }
  (function(){var t=document.createElement('style');t.textContent='#rcp-char .rch-ban{display:flex;justify-content:space-between;align-items:center;margin-bottom:6px;padding:4px 8px;border:1px solid #d4af5f66;border-radius:8px;background:#d4af5f14;color:#ffe49c}#rcp-char .rch-ban b{font-size:12px;text-transform:uppercase;letter-spacing:.5px}#rcp-char .rch-ban span{font-size:10px;color:#cfd9e4}#rcp-char .rch-g{display:grid;grid-template-columns:48px minmax(0,1fr) 48px;grid-template-rows:repeat(5,48px);gap:4px 6px}#rcp-char .rch-x{width:48px;height:48px;box-sizing:border-box;padding:2px;border-radius:9px;border:2px solid var(--rc,#3c5166);background:#0d1620;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:1px;cursor:pointer;min-width:0}#rcp-char .rch-x.e{border-style:dashed;opacity:.7}#rcp-char .rch-x:hover{border-color:#d4af5f;background:#1a2431;opacity:1}#rcp-char .rch-x .rch-i{width:26px;height:26px}#rcp-char .rch-x .rch-i svg,#rcp-char .rch-x .rch-i img{width:24px;height:24px}#rcp-char .rch-ph{display:inline-flex;color:#6f8399}#rcp-char .rch-ph svg{width:20px;height:20px;fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}#rcp-char .rch-x small{max-width:42px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;font-size:8px;color:#9fb3c8;font-weight:600}#rcp-char .rch-fig{display:flex;align-items:center;justify-content:center;min-width:0;min-height:0;overflow:hidden}#rcp-char .rch-fig .adv-fig{width:100%;height:100%;max-height:none;object-fit:contain}';document.head.appendChild(t)})();
  var VIEWS_={gear:gear2,stats:stats,klass:klass};"""

EDITS = [
    ("rch-gear", "var VIEWS_={gear:gear,stats:stats,klass:klass};", NEW_GEAR),
    ("export-body", "function bodySvg(){",
     "window.__advBodySvg=function(){return bodySvg()};function bodySvg(){"),
]

def main():
    if len(sys.argv) < 2:
        print('Usage: python tools/patches/gear_adventurer_layout_step49.py "Project X.html"'); sys.exit(1)
    p = Path(sys.argv[1])
    with open(p, encoding="utf-8", newline="") as f:
        s = f.read()
    if TAG in s:
        print("OK: already applied; nothing changed."); return
    for name, old, new in EDITS:
        if s.count(old) != 1:
            print(f"REFUSED: {name} anchor expected once, found {s.count(old)}. Nothing changed."); sys.exit(1)
    for name, old, new in EDITS:
        s = s.replace(old, new, 1)
    shutil.copy2(p, p.with_name(p.name + ".bak-gearfig"))
    with open(p, "w", encoding="utf-8", newline="") as f:
        f.write(s)
    print("OK: patched. Backup: " + p.name + ".bak-gearfig")

if __name__ == "__main__":
    main()
