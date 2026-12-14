#!/usr/bin/env python3
"""Step 14:
  1) Hovering gear (slot picker, Character gear, Adventurer slots, Backpack) shows a comparison box
     and green/red differences on the stat numbers.
  2) Backpack: category tabs; gear shown as square icons, no equipping; a tap lists it in the Shop.
     The equipped copy can never be sold.
  3) Shop traders often ask for spare gear you actually own (weapons first).

  python tools/patches/gear_step14.py "Project X.html"
  python tools/sync_src.py "Project X.html"

Undo: restore "Project X.html.bak-step14"."""
import shutil, sys
from pathlib import Path

CMP = r"""  /*s14: gear comparison on hover*/
  (function(){
    var STATS=[['Max HP',function(){return maxHp()},0,''],['Max Shield',function(){return maxSh()},0,''],
      ['Attack Power',function(){return atkPow()},1,''],['Attack Speed',function(){return 1/wInt()},2,'/s'],
      ['Crit Chance',function(){return critCh()},1,'%'],['Defense',function(){return defn()},1,'']];
    var SEL='.rx-pop .rx-opt[data-id],.rx-pop .rx-un,#req-modal .req-opt[data-eq],#rcp-char .rch-g>[data-slot],#pane .req-slot[data-slot],#pane .sq[data-gear]';
    var tip=document.createElement('div');tip.id='cmp-tip';document.body.appendChild(tip);
    var on=null;
    /* gear without art used to draw an empty square: show the slot symbol instead */
    safe(function(){var draw_=iIcon;iIcon=function(it){var h=draw_.apply(this,arguments);
      return h.indexOf('>undefined<')<0?h:h.replace('>undefined<','><text x="32" y="45" font-size="36" text-anchor="middle" stroke="none">'+(ICON[it&&it.c]||'?')+'</text><')}});
    function desc(it){var t=[it.atk?'ATK +'+it.atk:'',it.def?'DEF +'+it.def:'',it.hp?'HP +'+it.hp:'',it.sh?'SH +'+it.sh:'',it.cr?'CRIT +'+it.cr+'%':''].filter(Boolean).join(' \u00B7 ');
      return t||safe(function(){return stat(it)},'')}
    function item_(id){return id?safe(function(){return IT.find(function(x){return x.id===id})},null):null}
    function read(){return STATS.map(function(s){return safe(function(){return +s[1]()},0)})}
    /* try the item in the slot, read the game's own formulas, put the old item back */
    function withGear(slot,id){
      var eq=S.eq,had=Object.prototype.hasOwnProperty.call(eq,slot),old=eq[slot];
      try{if(id)eq[slot]=id;else delete eq[slot];return read()}
      finally{if(had)eq[slot]=old;else delete eq[slot]}
    }
    function what(t){
      var pop=t.closest('.rx-pop'),id,slot,it;
      if(t.matches('.rx-un'))return {slot:pop.getAttribute('data-for'),id:null};
      id=t.getAttribute('data-id')||t.getAttribute('data-eq')||(t.hasAttribute('data-gear')?t.getAttribute('data-i'):null);
      if(!id){slot=t.getAttribute('data-slot');id=slot&&S.eq?S.eq[slot]:null}
      it=item_(id);return it?{slot:it.c,id:it.id}:null;
    }
    function delta(d,dec,unit){
      var v=+d.toFixed(dec);if(!v)return '';
      return '<em class="cmp-d '+(v>0?'up':'dn')+'">'+(v>0?'\u25B2+':'\u25BC')+v+unit+'</em>';
    }
    function clearMarks(){[].forEach.call(document.querySelectorAll('.rch-st .cmp-d,.req-stats .cmp-d'),function(x){x.remove()})}
    function hide(){on=null;tip.style.display='none';clearMarks()}
    function show(t){
      var w=safe(function(){return S&&S.eq?what(t):null},null);if(!w){hide();return}
      on=t;if(t.title)t.removeAttribute('title');
      var it=item_(w.id),cur=item_(S.eq[w.slot]),a=read(),b=withGear(w.slot,w.id);
      var same=(w.id||null)===(S.eq[w.slot]||null);
      var rows=STATS.map(function(s,i){
        if(!a[i]&&!b[i])return '';
        var d=delta(b[i]-a[i],s[2],s[3]);
        return '<div class="cmp-r'+(d?'':' same')+'"><span>'+s[0]+'</span><i>'+a[i].toFixed(s[2])+s[3]+(d?' \u2192 '+b[i].toFixed(s[2])+s[3]:'')+'</i>'+d+'</div>';
      }).join('');
      tip.innerHTML='<b>'+esc(it?it.n:'Empty slot')+'</b>'+
        (it?'<small>'+esc(desc(it))+'</small>':'')+
        '<small>'+(same?'Currently equipped':'Compared with: '+esc(cur?cur.n:'empty slot'))+'</small>'+
        (it&&!canEquip(it)?'<small class="bad">Your class cannot equip this</small>':'')+rows;
      tip.style.display='block';
      var box=(t.closest('.rx-pop,.rcp-win')||t).getBoundingClientRect(),r=t.getBoundingClientRect();
      var tw=tip.offsetWidth,th=tip.offsetHeight,vw=document.documentElement.clientWidth;
      var x=box.right+8+tw<=vw?box.right+8:box.left-tw-8;
      tip.style.left=Math.max(8,x)+'px';
      tip.style.top=Math.max(8,Math.min(r.top,window.innerHeight-th-8))+'px';
      clearMarks();
      [].forEach.call(document.querySelectorAll('.rch-st .rch-r,.req-stats .req-srow'),function(row){
        var label=row.firstElementChild,val=row.lastElementChild;if(!label||!val)return;
        STATS.forEach(function(s,i){if(label.textContent.trim()===s[0])val.insertAdjacentHTML('afterbegin',delta(b[i]-a[i],s[2],s[3]))});
      });
    }
    document.addEventListener('pointerover',function(e){
      if(e.pointerType==='touch'||!e.target.closest)return;
      var t=e.target.closest(SEL);
      if(t){if(t!==on)show(t)}else if(on)hide();
    });
    document.addEventListener('click',function(){setTimeout(hide,0)},true);
    window.addEventListener('scroll',function(){if(on)hide()},true);
    setInterval(function(){if(on&&!on.isConnected)hide()},200);
    var st=document.createElement('style');
    st.textContent='#cmp-tip{display:none;position:fixed;z-index:120;width:232px;box-sizing:border-box;padding:9px;border:1px solid #d4af5f;border-radius:10px;background:#0f1720;color:#f3e8ce;box-shadow:0 8px 24px #000a;pointer-events:none;font-size:11px}'+
      '#cmp-tip b{display:block;font-size:13px}#cmp-tip small{display:block;color:#9fb3c8;margin:2px 0}#cmp-tip small.bad{color:#ff8a7a}'+
      '#cmp-tip .cmp-r{display:flex;gap:6px;align-items:baseline;padding:2px 0;border-top:1px solid #ffffff14}#cmp-tip .cmp-r span{flex:1}#cmp-tip .cmp-r i{font-style:normal}#cmp-tip .same{opacity:.55}'+
      '.cmp-d{font-style:normal;font-weight:800;font-size:10px;margin-right:4px;white-space:nowrap}.cmp-d.up{color:#6dff8f}.cmp-d.dn{color:#ff7468}'+'.rch-st .rch-r{gap:4px;white-space:nowrap}.rch-st .rch-r span{flex:1;min-width:0;overflow:hidden;text-overflow:ellipsis}.rch-st .cmp-d{font-size:9px;margin-right:2px}';
    document.head.appendChild(st);
  })();

"""

PACK = r"""VIEWS.pack=()=>{
  /*s14-bag*/
  const tab=window.__bagTab||'all';
  const ids=[...ORES.map(o=>o.id),...Object.keys(MATS),...FISH.map(f=>f.id),...POTS.map(p=>p.id),...FERTS.filter(f=>f.r).map(f=>f.id),...TRADE.map(t=>t.id)].filter((id,i,a)=>a.indexOf(id)===i&&inv(id)>0);
  const kind=id=>POTS.some(p=>p.id===id)||FISH.some(f=>f.id===id)||(MATS[id]&&MATS[id].heal)?'use':ORES.some(o=>o.id===id)||MATS[id]?'mat':'other';
  const gear=IT.filter(i=>cnt(i.id)>0);
  const cells=(tab==='all'||tab==='gear'?gear.map(i=>'<button class="sq" data-a="info" data-gear="1" data-i="'+i.id+'" aria-label="'+i.n+'" style="border-color:'+rar(i.id)[1]+'">'+iIcon(i)+'<span class="cnt">'+(S.eq[i.c]===i.id?'E'+(cnt(i.id)>1?' '+cnt(i.id):''):cnt(i.id))+'</span></button>'):[])
    .concat(ids.filter(id=>tab==='all'||tab===kind(id)).map(id=>'<button class="sq" data-a="info" data-i="'+id+'" style="border-color:'+rar(id)[1]+'66">'+gIcon(id)+'<span class="cnt">'+inv(id)+'</span></button>'));
  while(cells.length<30)cells.push('<div class="sq empty"></div>');
  const tabs=[['all','All'],['use','Consumables'],['mat','Materials'],['gear','Equipment'],['other','Others']].map(t=>'<button type="button" class="btn'+(t[0]===tab?'':' alt')+'" data-bag="'+t[0]+'">'+t[1]+'</button>').join('');
  return '<div class="hero" style="padding:8px"><div class="info"><div><b>Coins</b> '+S.coins+' · '+(ids.length+gear.length)+' item types</div><div class="bar2 hp"><i id="php"></i></div><div id="pht"></div></div></div>'
   +'<div class="ttl">Backpack</div><div style="display:flex;flex-wrap:wrap;gap:6px;margin-bottom:8px">'+tabs+'</div><div class="inv">'+cells.join('')+'</div><p class="h">Tap an item to list it in your Shop. Equip gear from the Adventurer screen. '+buffText()+'</p>';
};
$('pane').addEventListener('click',e=>{const b=e.target.closest('[data-bag]');if(b){window.__bagTab=b.dataset.bag;render()}});
"""

TRADERS_OLD = "if(typeof IT!=='undefined')IT.slice(0,6).forEach(g=>pool.push({id:g.id,n:g.n,q:1,gear:true}));"
TRADERS_NEW = TRADERS_OLD + """
      /*s14: often one trader asks for spare gear you own, weapons first*/
      let mine=typeof IT!=='undefined'?IT.filter(g=>g.v&&ownedCount(g.id)>0):[];
      if(mine.some(g=>g.c==='w'))mine=mine.filter(g=>g.c==='w');
      const want=mine.length&&Math.random()<0.7?mine[Math.floor(Math.random()*mine.length)]:null;"""

def main():
    if len(sys.argv) < 2: sys.exit(__doc__)
    p = Path(sys.argv[1])
    if not p.is_file(): sys.exit(f"File not found: {p}")
    with open(p, encoding="utf-8", newline="") as f: s = f.read()
    if '/*s14-bag*/' in s: print("OK: already applied; nothing changed."); return
    nl = "\r\n" if "\r\n" in s else "\n"
    def once(old):
        if s.count(old) != 1: sys.exit(f"REFUSED: expected once, found {s.count(old)}: {old[:60]!r}. Nothing changed.")
    # backpack view: replace from its header to the next click handler
    start = "VIEWS.pack=()=>{" + nl + "  const gear=IT.filter(i=>cnt(i.id)>0)"
    once(start)
    a = s.index(start)
    b = s.index("$('pane').addEventListener('click',e=>{" + nl + "  const b=e.target.closest('[data-v4]')", a)
    s = s[:a] + PACK.replace("\n", nl) + s[b:]
    edits = [
      ("  window.RPX={get cur(){return cur}", CMP + "  window.RPX={get cur(){return cur}"),
      ("    return invQ+itQ;\n", "    const g=typeof IT!=='undefined'?IT.find(x=>x.id===id):null;\n    const worn=g&&S.eq&&S.eq[g.c]===id?1:0;/*s14: never sell the equipped copy*/\n    return Math.max(0,invQ+itQ-worn);\n"),
      (TRADERS_OLD, TRADERS_NEW),
      ("      S.shopTraders=picked;\n",
       "      if(want&&picked.length&&!picked.some(t=>t.id===want.id))picked[0]={trader:names[Math.floor(Math.random()*names.length)],id:want.id,n:want.n,q:1,gear:true,\n        offer:Math.max(2,Math.round(unitPrice(want.id)*(1.3+Math.random()*0.4))),haggles:0,exp:now+180000};\n      S.shopTraders=picked;\n"),
    ]
    # both item tooltips (088 and 093) skip gear: the comparison box covers it
    skip = "const id=anchor.dataset.i;if(!id)return;"
    if s.count(skip) != 2: sys.exit(f"REFUSED: expected twice, found {s.count(skip)}: {skip!r}. Nothing changed.")
    s = s.replace(skip, "const id=anchor.dataset.i;if(!id||anchor.dataset.gear)return;")
    old = "const target=e=>e.target.closest?.('#pane .sq[data-a=\"info\"],"
    once(old)
    s = s.replace(old, "const target=e=>e.target.closest?.('#pane .sq[data-a=\"info\"]:not([data-gear]),")
    for old, new in edits:
        o = old.replace("\n", nl)
        once(o)
        s = s.replace(o, new.replace("\n", nl))
    shutil.copy2(p, p.with_name(p.name + ".bak-step14"))
    with open(p, "w", encoding="utf-8", newline="") as f: f.write(s)
    print('OK: patched -> now run: python tools/sync_src.py "Project X.html"')

if __name__ == "__main__": main()
