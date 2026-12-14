#!/usr/bin/env python3
"""Step 15:
  1) One info card at a time. Three tooltip systems (089, 093, 081) listened to the same items and
     drew over each other. Only the colour-chip card of 081 stays; 089/093 are switched off.
     The old card now also works on bag gear (no stat differences there) and shows the real owned count.
  2) Comparison box (slot picker, Character gear, Adventurer slots): shows only the change
     ("Attack Power +1"), never "20 -> 21". Larger, readable font. Hides the item card while open.
  3) Backpack keeps pickup order: a new item takes the next slot, more of an owned item stays in its slot.
     A Sort button cycles: Pickup order / A-Z / Type (weapons first).

  python tools/patches/gear_step15.py "Project X.html"
  python tools/sync_src.py "Project X.html"

Undo: restore "Project X.html.bak-step15"."""
import shutil, sys
from pathlib import Path

PACK = r"""VIEWS.pack=()=>{
  /*s15-bag*/
  bagSync();
  const tab=window.__bagTab||'all',sort=S.bagSort||'time';
  const kind=id=>POTS.some(p=>p.id===id)||FISH.some(f=>f.id===id)||(MATS[id]&&MATS[id].heal)?'use':ORES.some(o=>o.id===id)||MATS[id]?'mat':'other';
  let list=S.bagOrder.map(k=>{
    const g=k.charAt(0)==='g',id=k.slice(2),it=g?IT.find(i=>i.id===id):null;if(g&&!it)return null;
    return {g:g,id:id,it:it,n:g?it.n:nm(id),t:g?({w:0,a:1,p:2}[it.c]!==undefined?{w:0,a:1,p:2}[it.c]:3):10+({use:0,mat:1,other:2}[kind(id)])};
  }).filter(Boolean).filter(e=>tab==='all'||(tab==='gear'?e.g:!e.g&&kind(e.id)===tab));
  if(sort==='alpha')list.sort((a,b)=>String(a.n).localeCompare(String(b.n)));
  else if(sort==='type')list.sort((a,b)=>a.t-b.t);
  const cells=list.map(e=>e.g
    ?'<button class="sq" data-a="info" data-gear="1" data-i="'+e.id+'" aria-label="'+e.it.n+'" style="border-color:'+rar(e.id)[1]+'">'+iIcon(e.it)+'<span class="cnt">'+(S.eq[e.it.c]===e.id?'E'+(cnt(e.id)>1?' '+cnt(e.id):''):cnt(e.id))+'</span></button>'
    :'<button class="sq" data-a="info" data-i="'+e.id+'" style="border-color:'+rar(e.id)[1]+'66">'+gIcon(e.id)+'<span class="cnt">'+inv(e.id)+'</span></button>');
  while(cells.length<30)cells.push('<div class="sq empty"></div>');
  const tabs=[['all','All'],['use','Consumables'],['mat','Materials'],['gear','Equipment'],['other','Others']].map(t=>'<button type="button" class="btn'+(t[0]===tab?'':' alt')+'" data-bag="'+t[0]+'">'+t[1]+'</button>').join('');
  const sl=(BAG_SORTS.find(x=>x[0]===sort)||BAG_SORTS[0])[1];
  const sortBtn='<button type="button" class="btn alt" data-bagsort="1">Sort: '+sl+'</button>';
  return '<div class="hero" style="padding:8px"><div class="info"><div><b>Coins</b> '+S.coins+' · '+S.bagOrder.length+' item types</div><div class="bar2 hp"><i id="php"></i></div><div id="pht"></div></div></div>'
   +'<div class="ttl">Backpack</div><div style="display:flex;flex-wrap:wrap;gap:6px;margin-bottom:8px">'+tabs+sortBtn+'</div><div class="inv">'+cells.join('')+'</div><p class="h">Tap an item to list it in your Shop. Equip gear from the Adventurer screen. New items take the next free slot; Sort only changes how they are shown. '+buffText()+'</p>';
};
$('pane').addEventListener('click',e=>{const b=e.target.closest('[data-bag]');if(b){window.__bagTab=b.dataset.bag;render()}});
$('pane').addEventListener('click',e=>{
  const b=e.target.closest('[data-bagsort]');if(!b)return;
  const i=BAG_SORTS.findIndex(x=>x[0]===(S.bagSort||'time'));
  S.bagSort=BAG_SORTS[(i+1)%BAG_SORTS.length][0];
  try{if(typeof save==='function')save()}catch(_){}
  render();
});"""

# helpers sit just before VIEWS.pack, same scope (they need ORES, MATS, inv, cnt ...)
BAGSYNC = r"""/*s15-bagsync: remember the order things entered the bag (stored in S.bagOrder, saved with the game)*/
const BAG_SORTS=[['time','Pickup order'],['alpha','A\u2013Z'],['type','Type']];
function bagIds(){return [...ORES.map(o=>o.id),...Object.keys(MATS),...FISH.map(f=>f.id),...POTS.map(p=>p.id),...FERTS.filter(f=>f.r).map(f=>f.id),...TRADE.map(t=>t.id)].filter((id,i,a)=>a.indexOf(id)===i&&inv(id)>0)}
function bagSync(){
  try{
    if(!S||typeof S!=='object')return;
    const have=[];IT.forEach(i=>{if(cnt(i.id)>0)have.push('g:'+i.id)});bagIds().forEach(id=>have.push('i:'+id));
    const set=new Set(have),old=Array.isArray(S.bagOrder)?S.bagOrder:[],seen=new Set(),keep=[];
    old.forEach(k=>{if(set.has(k)&&!seen.has(k)){seen.add(k);keep.push(k)}});
    const add=have.filter(k=>!seen.has(k));
    if(!Array.isArray(S.bagOrder)||keep.length!==old.length||add.length)S.bagOrder=keep.concat(add);
  }catch(e){}
}
if(!window.__bagWatch)window.__bagWatch=setInterval(bagSync,300);
"""

CMP_ROWS_NEW = r"""      var rows=STATS.map(function(s,i){
        var d=delta(b[i]-a[i],s[2],s[3]);
        return d?'<div class="cmp-r"><span>'+s[0]+'</span>'+d+'</div>':'';
      }).join('');
      tip.innerHTML='<b>'+esc(it?it.n:'Empty slot')+'</b>'+
        (it?'<small class="own">'+esc(desc(it))+'</small>':'')+
        (same?'<small>Currently equipped</small>':'<small>Compared with: '+esc(cur?cur.n:'empty slot')+'</small>'+(rows||'<small class="nochg">No change to your stats</small>'))+
        (it&&!canEquip(it)?'<small class="bad">Your class cannot equip this</small>':'');
      tip.style.display='block';document.body.classList.add('cmp-on');"""

CSS15 = r"""    var st2=document.createElement('style');
    st2.textContent='#cmp-tip{width:268px;font-size:13px;padding:11px}#cmp-tip b{font-size:15px}#cmp-tip small{font-size:12px;margin:3px 0}#cmp-tip small.own{color:#ffd9a0;font-size:13px}'+
      '#cmp-tip .cmp-r{padding:4px 0;font-size:13px}#cmp-tip .cmp-d{font-size:14px;margin:0}.cmp-d{font-size:12px}.rch-st .cmp-d{font-size:11px}'+
      'body.cmp-on #rpg-item-tooltip,body.cmp-on #rpg-item-tooltip-v2{display:none!important}'+
      '#rpg-item-tooltip-v2{width:min(320px,calc(100vw - 24px))}#rpg-item-tooltip-v2 b{font-size:15px}#rpg-item-tooltip-v2 small{font-size:12px}#rpg-item-tooltip-v2 .desc{font-size:13.5px}'+
      '#rpg-item-tooltip-v2 .stats span{font-size:12.5px;padding:5px 8px}#rpg-item-tooltip-v2 .foot{font-size:12px}';
    document.head.appendChild(st2);
"""

def main():
    if len(sys.argv) < 2: sys.exit(__doc__)
    p = Path(sys.argv[1])
    if not p.is_file(): sys.exit(f"File not found: {p}")
    with open(p, encoding="utf-8", newline="") as f: s = f.read()
    if '/*s15-bag*/' in s: print("OK: already applied; nothing changed."); return
    if '/*s14-bag*/' not in s: sys.exit("REFUSED: step14 is not applied. Nothing changed.")
    nl = "\r\n" if "\r\n" in s else "\n"
    def fx(t): return t.replace("\n", nl)
    def once(old):
        if s.count(old) != 1: sys.exit(f"REFUSED: expected once, found {s.count(old)}: {old[:70]!r}. Nothing changed.")

    # 1) backpack view: from its s14 header to the bag-tab click handler
    start = fx("VIEWS.pack=()=>{\n  /*s14-bag*/")
    endm = "$('pane').addEventListener('click',e=>{const b=e.target.closest('[data-bag]');if(b){window.__bagTab=b.dataset.bag;render()}});"
    once(start); once(endm)
    a = s.index(start); b = s.index(endm) + len(endm)
    s = s[:a] + fx(BAGSYNC) + fx(PACK) + s[b:]

    # 2) comparison box: delta-only rows, bigger text, hides the item card while open
    r0 = fx("      var rows=STATS.map(function(s,i){"); r1 = "      tip.style.display='block';"
    once(r0)
    a = s.index(r0); b = s.index(r1, a) + len(r1)
    if b - a > 2500: sys.exit("REFUSED: comparison block looks different from step14. Nothing changed.")
    s = s[:a] + fx(CMP_ROWS_NEW) + s[b:]

    edits = [
      # item card for bag gear again (081 owns the card); real owned count for gear
      ("const target=e=>e.target.closest?.('#pane .sq[data-a=\"info\"]:not([data-gear]),#pane .rec[data-a=\"equip\"],#pane .slot[data-a=\"info\"]');",
       "const target=e=>e.target.closest?.('#pane .sq[data-a=\"info\"],#pane .rec[data-a=\"equip\"],#pane .slot[data-a=\"info\"]');"),
      # comparison box no longer owns bag gear
      (",#pane .req-slot[data-slot],#pane .sq[data-gear]';", ",#pane .req-slot[data-slot]';"),
      ("function hide(){on=null;tip.style.display='none';clearMarks()}",
       "function hide(){on=null;tip.style.display='none';document.body.classList.remove('cmp-on');clearMarks()}"),
      ("var t=[it.atk?'ATK +'+it.atk:'',",
       "var t=[it.atk?'ATK +'+it.atk:'',it.sp?'SPD '+(1/it.sp).toFixed(1)+'/s':'',"),
      (fx("    document.head.appendChild(st);\n  })();"), fx("    document.head.appendChild(st);\n" + CSS15 + "  })();")),
    ]
    for old, new in edits:
        once(old); s = s.replace(old, new)

    # owned count: 081 reads inv(id), which is 0 for gear
    q = "rarity=rar(id),qty=inv(id);"
    if s.count(q) < 1: sys.exit("REFUSED: owned-count line not found. Nothing changed.")
    s = s.replace(q, "rarity=rar(id),qty=IT.some(x=>x.id===id)?cnt(id):inv(id);")

    # 089 and 093 draw their own cards over 081's: switch them off
    skip = "const id=anchor.dataset.i;if(!id||anchor.dataset.gear)return;"
    if s.count(skip) != 2: sys.exit(f"REFUSED: expected twice, found {s.count(skip)}: {skip!r}. Nothing changed.")
    s = s.replace(skip, "const id=anchor.dataset.i;return;/*s15: the item card lives in 081*/")

    shutil.copy2(p, p.with_name(p.name + ".bak-step15"))
    with open(p, "w", encoding="utf-8", newline="") as f: f.write(s)
    print('OK: patched -> now run: python tools/sync_src.py "Project X.html"')

if __name__ == "__main__": main()
