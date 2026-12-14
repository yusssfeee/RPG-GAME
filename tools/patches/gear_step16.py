#!/usr/bin/env python3
"""Step 16 (needs step 15):
  1) Item card redesign: every stat has its own drawn icon (heart = HP, axe = physical damage, magic bolt,
     lightning = speed, crosshair = crit chance, burst = crit damage, shield, ...). Stats sit in an even
     two-column grid. A row of three equal boxes says WHERE the item equips (slot), WHICH classes can use it
     and the required level; a red note appears when your class cannot equip it.
  2) The comparison box rows get the same icons.
  3) Backpack Sort is a dropdown: Pickup order, Newest first, A-Z, Z-A, Type, Rarity, Quantity, Value.

  python tools/patches/gear_step16.py "Project X.html"
  python tools/sync_src.py "Project X.html"

Undo: restore "Project X.html.bak-step16"."""
import shutil, sys
from pathlib import Path

ICONS = r"""/*s16: stat and slot icons, drawn here (no external art)*/
if(!window.__statIcon){(function(){
 var P=function(d){return '<svg viewBox="0 0 24 24" aria-hidden="true">'+d+'</svg>'};
 var AXE=P('<path d="M6 21.5L14.5 9"/><path d="M9 7.5l4.5-4c3.2.2 6.2 2.2 7 5.5l-4.8 3.5z"/>');
 var BOLT=P('<path d="M13.5 2.5L5.5 13.5h6l-1 8 8-11.5h-6z"/>');
 var HEART=P('<path d="M12 20.5C6.5 16.5 3 13 3 9.2 3 6.7 4.9 5 7.2 5c1.9 0 3.7 1 4.8 2.8C13.1 6 14.9 5 16.8 5 19.1 5 21 6.7 21 9.2c0 3.8-3.5 7.3-9 11.3z"/>');
 var MAGIC=P('<circle cx="16.5" cy="7.5" r="4"/><path d="M13.7 10.3L4 20M10.5 6.5L4.5 8.5M17.5 13.5l-2 6"/>');
 var CROSS=P('<circle cx="12" cy="12" r="6.5"/><path d="M12 2.5v5M12 16.5v5M2.5 12h5M16.5 12h5"/><circle cx="12" cy="12" r="1.2" fill="currentColor"/>');
 var BURST=P('<path d="M12 2l2.4 5.2 5.6-1-3 4.8 4.6 3.2-5.5.5-1.6 5.3L12 16.5 9.5 20l-1.6-5.3L2.4 14.2 7 11 4 6.2l5.6 1z"/>');
 var SHIELD=P('<path d="M12 3l7.5 2.8v6c0 4.7-3.1 7.8-7.5 9.2-4.4-1.4-7.5-4.5-7.5-9.2v-6z"/>');
 var BARRIER=P('<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="4.8" stroke-dasharray="2.2 2.2"/>');
 var PICK=P('<path d="M6 21l8.5-9"/><path d="M3 11C6.5 5 14.5 4 21 8.5c-4.5-1.5-8-.5-9.5 2.5z"/>');
 var SPARK=P('<path d="M11 3l1.9 5.1L18 10l-5.1 1.9L11 17l-1.9-5.1L4 10l5.1-1.9z"/><path d="M19 15.5v5M16.5 18h5"/>');
 var CLASS=P('<circle cx="12" cy="8" r="3.5"/><path d="M5 21c.5-4.5 3.5-7 7-7s6.5 2.5 7 7"/>');
 var LEVEL=P('<path d="M6 11l6-6 6 6M6 18l6-6 6 6"/>');
 var SWORD=P('<path d="M20.5 3.5L9.5 14.5"/><path d="M7.5 12.5l4 4"/><path d="M9.5 14.5L5 19"/><circle cx="4" cy="20" r="1.2"/>');
 var BODY=P('<path d="M7.5 3.5L3 6.5l2.2 4 2.3-1V21h9V9.5l2.3 1L21 6.5l-4.5-3c-.8 1.7-2.3 2.7-4.5 2.7S8.3 5.2 7.5 3.5z"/><path d="M7.5 15h9"/>');
 var HELM=P('<path d="M5 20v-8a7 7 0 0 1 14 0v8h-4.5v-4h-5v4z"/><path d="M9 12h6"/>');
 var GLOVE=P('<path d="M7 21v-6l-2.5-3.5 1.7-1.2L8 12V5.5a1.5 1.5 0 0 1 3 0V10V4a1.5 1.5 0 0 1 3 0v6V5.5a1.5 1.5 0 0 1 3 0V14l2-2 1.5 1.3L17 21z"/>');
 var BOOT=P('<path d="M8 3h6v7.5l6 3V20H5v-7z"/>');
 var LEGS=P('<path d="M7 3h10l1.5 18h-5L12 12l-1.5 9h-5z"/>');
 var RING=P('<circle cx="12" cy="15" r="6"/><path d="M9.5 6.5L11 3h2l1.5 3.5L12 9z"/>');
 var AMULET=P('<path d="M5 3c0 7 4 9 7 9s7-2 7-9"/><path d="M12 12l3 4-3 5-3-5z"/>');
 var OFFH=P('<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="3.5"/>');
 var COIN=P('<circle cx="12" cy="12" r="9"/><path d="M12 6.5v11"/><path d="M14.8 9.5c0-1.6-5.6-1.6-5.6 0 0 2.5 5.6 1.2 5.6 3.6 0 1.7-5.6 1.7-5.6 0"/>');
 var BOX=P('<rect x="5" y="5" width="14" height="14" rx="3"/>');
 var ST={'physical damage':AXE,'attack power':AXE,'magic damage':MAGIC,'attack speed':BOLT,'critical chance':CROSS,'crit chance':CROSS,'critical damage':BURST,'defense':SHIELD,'shield':BARRIER,'max shield':BARRIER,'max hp':HEART,'mining power':PICK,'special trait':SPARK,'class':CLASS,'level':LEVEL,'coin':COIN};
 var SL={w:SWORD,a:BODY,p:PICK,h:HELM,head:HELM,g:GLOVE,gloves:GLOVE,b:BOOT,boots:BOOT,legs:LEGS,ring:RING,amulet:AMULET,offhand:OFFH};
 var LB={w:'Weapon slot',a:'Body slot',p:'Tool slot',h:'Head slot',head:'Head slot',g:'Gloves slot',gloves:'Gloves slot',b:'Boots slot',boots:'Boots slot',legs:'Legs slot',ring:'Ring slot',amulet:'Amulet slot',offhand:'Off-hand slot'};
 window.__statIcon=function(n){return ST[String(n||'').toLowerCase()]||BOX};
 window.__slotIcon=function(c){return SL[c]||BOX};
 window.__slotLabel=function(c){return LB[c]||(String(c)+' slot')};
})()}
const chip=(label,value,color)=>'<div class="st'+(label==='Special trait'?' wide':'')+'" style="--c:'+color+'"><i class="ic">'+window.__statIcon(label)+'</i><div class="tx"><em>'+esc(label)+'</em><b>'+esc(value)+'</b></div></div>';"""

SHOW_NEW = r"""const E=d.equip,ico=function(n){return window.__statIcon?window.__statIcon(n):''};
const eqHtml=E?'<div class="eqrow"><div class="eq"><i class="ic">'+(window.__slotIcon?window.__slotIcon(E.slot):'')+'</i><div class="tx"><small>Equips in</small><b>'+esc(window.__slotLabel?window.__slotLabel(E.slot):E.slot)+'</b></div></div>'
  +'<div class="eq'+(E.bad?' bad':'')+'"><i class="ic">'+ico('class')+'</i><div class="tx"><small>Classes</small><b>'+esc(E.classes)+'</b></div></div>'
  +'<div class="eq"><i class="ic">'+ico('level')+'</i><div class="tx"><small>Required level</small><b>'+E.lvl+'</b></div></div></div>'
  +(E.bad?'<div class="note bad">Your class cannot equip this</div>':E.worn?'<div class="note ok">Currently equipped</div>':''):'';
tip.innerHTML='<div class="head"><span class="ico">'+d.ico+'</span><div class="hn"><b style="color:'+esc(c)+'">'+esc(d.name)+'</b><small>Owned \u00D7'+d.qty+'</small></div><span class="rar" style="color:'+esc(c)+';border-color:'+esc(c)+'88">'+(d.rarity?esc(d.rarity[0]):'Item')+'</span></div><div class="desc">'+esc(d.desc)+'</div>'+eqHtml+(d.chips.length?'<div class="stats">'+d.chips.join('')+'</div>':'')+'<div class="foot"><i class="ic">'+ico('coin')+'</i><span>'+(d.price?'Sells for '+d.price+' coins each':'No direct sell value')+'</span></div>';"""

CSS16 = r"""    var st3=document.createElement('style');
    st3.textContent='.ic{display:inline-flex;flex:none}.ic svg{width:20px;height:20px;fill:none;stroke:currentColor;stroke-width:1.9;stroke-linecap:round;stroke-linejoin:round}'+
      '#rpg-item-tooltip-v2 .head{gap:10px}#rpg-item-tooltip-v2 .hn{flex:1;min-width:0}#rpg-item-tooltip-v2 .rar{align-self:flex-start;font-size:11px;font-weight:700;border:1px solid;border-radius:6px;padding:2px 7px;white-space:nowrap}'+
      '#rpg-item-tooltip-v2 .eqrow{display:grid;grid-template-columns:repeat(3,1fr);gap:6px;margin-top:9px}'+
      '#rpg-item-tooltip-v2 .eq{display:flex;align-items:center;gap:6px;padding:6px 7px;border:1px solid #ffffff1c;border-radius:8px;background:#ffffff08;min-width:0;color:#d4af5f}'+
      '#rpg-item-tooltip-v2 .eq.bad{border-color:#ff7468aa;color:#ff8a7a}#rpg-item-tooltip-v2 .eq .tx{min-width:0}'+
      '#rpg-item-tooltip-v2 .eq small{font-size:10px;color:#9fb3c8}#rpg-item-tooltip-v2 .eq b{display:block;font-size:12.5px;line-height:1.2;color:#f3e8ce}'+
      '#rpg-item-tooltip-v2 .note{margin-top:6px;font-size:12px;font-weight:700}#rpg-item-tooltip-v2 .note.bad{color:#ff8a7a}#rpg-item-tooltip-v2 .note.ok{color:#72d6a0}'+
      '#rpg-item-tooltip-v2 .stats{display:grid;grid-template-columns:1fr 1fr;gap:6px;margin-top:8px}'+
      '#rpg-item-tooltip-v2 .st{display:flex;align-items:center;gap:8px;padding:6px 8px;border:1px solid color-mix(in srgb,var(--c) 45%,transparent);border-radius:8px;background:#ffffff08;color:var(--c);min-width:0}'+
      '#rpg-item-tooltip-v2 .st.wide{grid-column:1/-1}#rpg-item-tooltip-v2 .st .tx{min-width:0}'+
      '#rpg-item-tooltip-v2 .st em{display:block;font-style:normal;font-size:10.5px;color:#aebccb}#rpg-item-tooltip-v2 .st b{display:block;font-size:14px;color:var(--c);line-height:1.2}'+
      '#rpg-item-tooltip-v2 .foot{display:flex;align-items:center;gap:7px;color:#d7bd82}#rpg-item-tooltip-v2 .foot .ic svg{width:17px;height:17px}'+
      '#cmp-tip .cmp-r span{display:flex;align-items:center;gap:6px}#cmp-tip .cmp-r .ic svg{width:16px;height:16px}'+
      '.bagsort{display:inline-flex;align-items:center;gap:6px;font-size:13px;color:#cfd9e4}.bagsort select{background:#101c2a;color:#f3e8ce;border:1px solid #d4af5f88;border-radius:8px;padding:6px 8px;font-size:13px;cursor:pointer}.bagsort option{background:#101c2a;color:#f3e8ce}';
    document.head.appendChild(st3);
"""

SORT_SEL = r"""  const sortBtn='<label class="bagsort"><span>Sort</span><select data-bagsel="1">'+BAG_SORTS.map(x=>'<option value="'+x[0]+'"'+(x[0]===sort?' selected':'')+'>'+x[1]+'</option>').join('')+'</select></label>';"""

SORT_BRANCH = r"""  const qtyOf=e=>e.g?cnt(e.id):inv(e.id),valOf=e=>e.g?(e.it.v||0):(VAL[e.id]||0);
  if(sort==='alpha')list.sort((a,b)=>String(a.n).localeCompare(String(b.n)));
  else if(sort==='zeta')list.sort((a,b)=>String(b.n).localeCompare(String(a.n)));
  else if(sort==='type')list.sort((a,b)=>a.t-b.t);
  else if(sort==='rarity')list.sort((a,b)=>rar(b.id)[2]-rar(a.id)[2]);
  else if(sort==='qty')list.sort((a,b)=>qtyOf(b)-qtyOf(a));
  else if(sort==='value')list.sort((a,b)=>valOf(b)-valOf(a));
  else if(sort==='new')list.reverse();"""

SORT_HANDLER = r"""$('pane').addEventListener('change',e=>{
  const s=e.target&&e.target.closest?e.target.closest('[data-bagsel]'):null;if(!s)return;
  S.bagSort=s.value;
  try{if(typeof save==='function')save()}catch(_){}
  render();
});"""

def main():
    if len(sys.argv) < 2: sys.exit(__doc__)
    p = Path(sys.argv[1])
    if not p.is_file(): sys.exit(f"File not found: {p}")
    with open(p, encoding="utf-8", newline="") as f: s = f.read()
    if '/*s16:' in s: print("OK: already applied; nothing changed."); return
    if '/*s15-bag*/' not in s: sys.exit("REFUSED: step15 is not applied. Nothing changed.")
    nl = "\r\n" if "\r\n" in s else "\n"
    def fx(t): return t.replace("\n", nl)
    def once(old):
        if s.count(old) != 1: sys.exit(f"REFUSED: expected once, found {s.count(old)}: {old[:80]!r}. Nothing changed.")

    # --- 081: item card ---------------------------------------------------------------
    chip_old = """const chip=(label,value,color)=>'<span style="color:'+color+';border-color:'+color+'55"><b>'+esc(label)+'</b> '+esc(value)+'</span>';"""
    once(chip_old); s = s.replace(chip_old, fx(ICONS))

    old = "const name=it?.n||nm(id);let chips=[],desc='',price=0,ico='';"
    once(old); s = s.replace(old, "const name=it?.n||nm(id);let chips=[],desc='',price=0,ico='',equip=null;")

    old = fx("""   chips.push(chip('Class',allowed,colors.muted));
   chips.push(chip('Required level',it.l||0,colors.muted));
   if(S.eq&&S.eq[it.c]===it.id)chips.push(chip('Status','Equipped',colors.def));""")
    once(old)
    s = s.replace(old, "   equip={slot:it.c,classes:allowed,lvl:it.l||0,worn:!!(S.eq&&S.eq[it.c]===it.id),bad:!!(it.allowed&&S.cls&&!it.allowed.includes(S.cls))};")

    old = "return {name,rarity,qty,chips,desc,price,ico};"
    once(old); s = s.replace(old, "return {name,rarity,qty,chips,desc,price,ico,equip};")

    a0 = """tip.innerHTML='<div class="head"><span class="ico">'+d.ico+'</span>"""
    a1 = """'No direct sell value')+'</div>';"""
    once(a0)
    a = s.index(a0); b = s.index(a1, a) + len(a1)
    if b - a > 900: sys.exit("REFUSED: item-card block looks different from expected. Nothing changed.")
    s = s[:a] + fx(SHOW_NEW) + s[b:]

    # --- 127: icons in the comparison rows + styles -----------------------------------
    old = """return d?'<div class="cmp-r"><span>'+s[0]+'</span>'+d+'</div>':'';"""
    once(old)
    s = s.replace(old, """return d?'<div class="cmp-r"><span><i class="ic">'+(window.__statIcon?window.__statIcon(s[0]):'')+'</i>'+s[0]+'</span>'+d+'</div>':'';""")
    old = fx("    document.head.appendChild(st2);\n")
    once(old); s = s.replace(old, old + fx(CSS16))

    # --- 016/00: Sort dropdown ---------------------------------------------------------
    old = r"""const BAG_SORTS=[['time','Pickup order'],['alpha','A\u2013Z'],['type','Type']];"""
    once(old)
    s = s.replace(old, r"""const BAG_SORTS=[['time','Pickup order'],['new','Newest first'],['alpha','A\u2013Z'],['zeta','Z\u2013A'],['type','Type'],['rarity','Rarity'],['qty','Quantity'],['value','Value']];""")

    old = fx("""  if(sort==='alpha')list.sort((a,b)=>String(a.n).localeCompare(String(b.n)));
  else if(sort==='type')list.sort((a,b)=>a.t-b.t);""")
    once(old); s = s.replace(old, fx(SORT_BRANCH))

    old = fx("""  const sl=(BAG_SORTS.find(x=>x[0]===sort)||BAG_SORTS[0])[1];
  const sortBtn='<button type="button" class="btn alt" data-bagsort="1">Sort: '+sl+'</button>';""")
    once(old); s = s.replace(old, fx(SORT_SEL))

    old = fx("""$('pane').addEventListener('click',e=>{
  const b=e.target.closest('[data-bagsort]');if(!b)return;
  const i=BAG_SORTS.findIndex(x=>x[0]===(S.bagSort||'time'));
  S.bagSort=BAG_SORTS[(i+1)%BAG_SORTS.length][0];
  try{if(typeof save==='function')save()}catch(_){}
  render();
});""")
    once(old); s = s.replace(old, fx(SORT_HANDLER))

    shutil.copy2(p, p.with_name(p.name + ".bak-step16"))
    with open(p, "w", encoding="utf-8", newline="") as f: f.write(s)
    print('OK: patched -> now run: python tools/sync_src.py "Project X.html"')

if __name__ == "__main__": main()
