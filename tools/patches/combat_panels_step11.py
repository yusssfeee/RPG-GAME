#!/usr/bin/env python3
"""Combat side panels, step 11 (replaces the gear picker added in step 10):
  * The gear list is now a floating window that opens over the slot (nothing is pushed or resized,
    and the panel's edges no longer clip it).
  * Character panel (Gear tab): lists ONLY gear the current class can wear.
  * Adventurer screen: lists ALL owned gear for the slot (class-restricted ones stay visible, greyed out).
  * Close by: clicking the slot again, clicking outside, the X button, or Esc.
Height-resize borders from step 10 are unchanged. Changes no game rules.

  python tools/patches/combat_panels_step11.py "Project X.html"
  python tools/sync_src.py "Project X.html"          (NOT add_new_blocks: no new block is added)

Undo: restore "Project X.html.bak-step11"."""
import shutil, sys
from pathlib import Path

BLOCK = r'''<script id="rpg-panel-extras-v1">
/*rpx-v2: floating gear picker (Adventurer screen = all gear, Character panel = class gear only) and draggable window heights.*/
(function(){
  if(window.__RPX_V1)return;window.__RPX_V1=1;
  var ORDER=[null,'head',null,'amulet','a','offhand','gloves','legs','w','ring','boots','p'];
  var LABEL={head:'Head',amulet:'Amulet',offhand:'Offhand',gloves:'Gloves',a:'Body',w:'Weapon',legs:'Legs',ring:'Ring',boots:'Boots',p:'Tool'};
  var ICON={head:'\uD83E\uDE96',amulet:'\uD83D\uDCFF',offhand:'\uD83D\uDEE1\uFE0F',gloves:'\uD83E\uDDE4',a:'\uD83E\uDDBA',w:'\u2694\uFE0F',legs:'\uD83D\uDC56',ring:'\uD83D\uDC8D',boots:'\uD83E\uDD7E',p:'\u26CF\uFE0F'};
  /* same class/weapon rules as the Adventurer screen (093-rpg-item-tooltip-fix-v2) */
  var CW={
    warrior:['sword','axe','great','hammer','spear','katana','club','shield'],
    tank:['sword','hammer','great','club','shield'],
    archer:['bow','dagger','spear'],
    mage:['staff','wand','orb'],
    rogue:['dagger','katana','rapier','sword'],
    healer:['staff','club','hammer','shield']
  };
  var GRID={adv:'#pane .req-grid',chr:'#rcp-char .rch-g'};
  var cur=null,pop=null,closeT=0;
  function safe(f,d){try{return f()}catch(e){return d}}
  function esc(s){return String(s==null?'':s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
  function say_(m){if(typeof say==='function')safe(function(){say(m)})}

  /* ---------- gear picker ---------- */
  function canEquip(it){
    if(!it)return false;
    var cls=safe(function(){return S.cls},'')||'warrior';
    if(it.cls&&it.cls!==cls)return false;
    if(it.c==='w'||it.c==='offhand'){var al=CW[cls];if(al&&it.a&&al.indexOf(it.a)<0)return false}
    return true;
  }
  function inner(name,slot){
    var eq=safe(function(){return S.eq&&S.eq[slot]},null);
    var list=safe(function(){return IT.filter(function(i){return i.c===slot&&((S.items&&S.items[i.id]>0)||eq===i.id)})},[]);
    var only=name==='chr';                       /* panel: class gear only; Adventurer: everything */
    if(only)list=list.filter(function(i){return canEquip(i)||i.id===eq});
    var cn=safe(function(){return CLS[S.cls].n},safe(function(){return S.cls},''));
    var h='<div class="rx-h"><b>'+(ICON[slot]||'')+' '+esc(LABEL[slot]||slot)+' slot</b><button type="button" class="rx-x" aria-label="Close">\u2715</button></div>';
    if(only&&cn)h+='<div class="rx-sub">Showing gear a '+esc(cn)+' can wear</div>';
    if(eq&&['w','a','p'].indexOf(slot)<0)h+='<button type="button" class="rx-un">Unequip current</button>';
    if(!list.length){
      h+='<p class="rx-none">'+(only?'You own no gear for this slot that your class can wear.':'No owned gear for this slot yet. Craft gear in Blacksmith or loot it from monsters!')+'</p>';
    }else{
      h+='<div class="rx-list">'+list.map(function(it){
        var isEq=eq===it.id,ok=canEquip(it);
        var tx=[it.atk?'ATK +'+it.atk:'',it.def?'DEF +'+it.def:'',it.hp?'HP +'+it.hp:'',it.sh?'SH +'+it.sh:'',it.cr?'CRIT +'+it.cr+'%':''].filter(Boolean).join(' \u00B7 ');
        var ico=safe(function(){return iIcon(it)},'');
        var tag=isEq?'Equipped':(ok?'Equip':'Class restricted');
        var col=isEq?'#7ef29d':(ok?'#ffe49c':'#ff8a7a');
        return '<div class="rx-opt'+(isEq?' act':'')+(ok?'':' locked')+'" data-id="'+esc(it.id)+'" data-ok="'+(ok?1:0)+'">'+
          (ico?'<span class="rx-ic">'+ico+'</span>':'')+
          '<div class="rx-t"><b>'+esc(it.n)+'</b><i>'+esc(tx)+'</i></div><span class="rx-tag" style="color:'+col+'">'+tag+'</span></div>';
      }).join('')+'</div>';
    }
    return h;
  }
  function kids(name){var g=document.querySelector(GRID[name]);return g?[].slice.call(g.children):[]}
  function tagCells(){
    var c=kids('chr');
    if(c.length===ORDER.length)c.forEach(function(el,i){if(ORDER[i])el.setAttribute('data-slot',ORDER[i])});
  }
  function anchor(c){
    var g=document.querySelector(GRID[c.name]);if(!g)return null;
    return [].filter.call(g.children,function(x){return x.getAttribute('data-slot')===c.slot})[0]||null;
  }
  function usable(c,a){
    if(!a)return false;
    var r=a.getBoundingClientRect();if(r.width<2||r.height<2)return false;
    if(c.name==='chr'){
      var w=document.getElementById('rcp-char');if(!w||!w.classList.contains('open'))return false;
      var root=w.parentNode&&w.parentNode.parentNode;if(root&&root.style.display==='none')return false;
      var pn=w.querySelector('.rcp-panes');
      if(pn){var p=pn.getBoundingClientRect();if(r.bottom<p.top+4||r.top>p.bottom-4)return false}
    }
    return true;
  }
  function place(){
    if(!cur||!pop)return;
    var a=anchor(cur);
    if(!usable(cur,a)){closePop(true);return}
    var r=a.getBoundingClientRect(),vw=document.documentElement.clientWidth,vh=window.innerHeight;
    var w=cur.name==='chr'?250:330;
    pop.style.width=w+'px';
    pop.style.left=Math.round(Math.max(8,Math.min(r.left+r.width/2-w/2,vw-w-8)))+'px';
    var below=vh-r.bottom-14,above=r.top-14,up=below<220&&above>below;
    pop.classList.toggle('up',up);
    pop.style.maxHeight=Math.round(Math.max(120,Math.min(380,up?above:below)))+'px';
    if(up){pop.style.top='auto';pop.style.bottom=Math.round(vh-r.top+6)+'px'}
    else{pop.style.bottom='auto';pop.style.top=Math.round(r.bottom+6)+'px'}
  }
  function paintSel(){
    ['adv','chr'].forEach(function(n){kids(n).forEach(function(c){
      c.classList.toggle('rx-sel',!!cur&&cur.name===n&&c.getAttribute('data-slot')===cur.slot)})});
  }
  function closePop(now){
    var p=pop;cur=null;pop=null;paintSel();
    if(!p)return;
    p.classList.remove('open');
    if(now){if(p.parentNode)p.parentNode.removeChild(p)}
    else setTimeout(function(){if(p.parentNode)p.parentNode.removeChild(p)},260);
  }
  function openPop(name,slot){
    if(pop)closePop(true);
    cur={name:name,slot:slot};
    var el=document.createElement('div');
    el.className='rx-pop'+(name==='chr'?' sm':'');
    el.setAttribute('data-ctx',name);el.setAttribute('data-for',slot);
    el.innerHTML=inner(name,slot);
    document.body.appendChild(el);pop=el;
    place();paintSel();
    void el.offsetHeight;el.classList.add('open');
  }
  function toggle(name,slot){
    if(cur&&cur.name===name&&cur.slot===slot)closePop();else openPop(name,slot);
  }
  function pick(row){
    var slot=pop.getAttribute('data-for');
    if(row.getAttribute('data-ok')!=='1'){say_('Your class cannot equip that item.');return}
    var id=row.getAttribute('data-id');
    if(!safe(function(){if(!S.eq)S.eq={};S.eq[slot]=id;return true},false))return;
    var it=safe(function(){return IT.find(function(x){return x.id===id})},null);
    say_('Equipped '+(it?it.n:id)+'.');
    safe(function(){save()});closePop();safe(function(){render()});
  }
  function unequip(){
    var slot=pop.getAttribute('data-for');
    safe(function(){delete S.eq[slot]});
    safe(function(){save()});closePop();safe(function(){render()});
  }
  document.addEventListener('click',function(e){
    var t=e.target;if(!t||!t.closest)return;
    if(t.closest('.rx-x')){e.stopPropagation();closePop();return}
    if(t.closest('.rx-un')){e.stopPropagation();unequip();return}
    var op=t.closest('.rx-opt');if(op){e.stopPropagation();pick(op);return}
    if(t.closest('.rx-pop')){e.stopPropagation();return}
    var a=t.closest('#pane .req-slot[data-slot]');
    if(a){e.stopPropagation();e.preventDefault();toggle('adv',a.getAttribute('data-slot'));return}
    var c=t.closest('#rcp-char .rch-g > [data-slot]');
    if(c){e.stopPropagation();e.preventDefault();toggle('chr',c.getAttribute('data-slot'));return}
    if(cur)closePop();                      /* click anywhere else closes it, and still reaches its target */
  },true);
  document.addEventListener('keydown',function(e){if(e.key==='Escape'&&cur)closePop()});
  window.addEventListener('resize',place);
  window.addEventListener('scroll',place,true);

  /* ---------- draggable window heights ---------- */
  var HKEY='rpg-combat-panels-h-v1',MINH=110,HS={};
  try{HS=JSON.parse(localStorage.getItem(HKEY)||'{}')||{}}catch(e){HS={}}
  function saveH(){try{localStorage.setItem(HKEY,JSON.stringify(HS))}catch(e){}}
  function applyH(w,k){
    if(HS[k]>=MINH){w.classList.add('rcp-fx');w.style.setProperty('--fh',HS[k]+'px')}
    else{w.classList.remove('rcp-fx');w.style.removeProperty('--fh')}
  }
  function wire(g,w,k){
    g.addEventListener('pointerdown',function(e){
      if(e.button!==undefined&&e.button!==0)return;
      e.preventDefault();
      var ws=w.parentNode,root=ws.parentNode;
      var others=[].filter.call(ws.children,function(x){return x!==w&&x.classList.contains('open')});
      var h0=w.getBoundingClientRect().height,y0=e.clientY,max=ws.clientHeight-(others.length?8+MINH:0);
      root.classList.add('rx-dragging');g.classList.add('drag');
      try{g.setPointerCapture(e.pointerId)}catch(_){}
      function mv(ev){HS[k]=Math.round(Math.max(MINH,Math.min(max,h0+ev.clientY-y0)));applyH(w,k);place()}
      function up(){
        g.removeEventListener('pointermove',mv);g.removeEventListener('pointerup',up);g.removeEventListener('pointercancel',up);
        root.classList.remove('rx-dragging');g.classList.remove('drag');saveH();
      }
      g.addEventListener('pointermove',mv);g.addEventListener('pointerup',up);g.addEventListener('pointercancel',up);
    });
    g.addEventListener('dblclick',function(){delete HS[k];applyH(w,k);saveH()});
  }
  function grips(){
    ['blog','loot','char','mon'].forEach(function(k){
      var w=document.getElementById('rcp-'+k);if(!w)return;
      var body=w.querySelector('.rcp-body');if(!body)return;
      if(!body.querySelector('.rx-grip')){
        var g=document.createElement('div');g.className='rx-grip';
        g.title='Drag to change height (double-click to reset)';
        body.appendChild(g);wire(g,w,k);applyH(w,k);
      }
    });
  }

  var css=[
    '.rx-pop{position:fixed;z-index:95;display:flex;flex-direction:column;box-sizing:border-box;padding:8px;border:1px solid #d4af5f;border-radius:11px;background:#0f1720;color:#f3e8ce;box-shadow:0 10px 28px rgba(0,0,0,.65);font:12px/1.35 system-ui,"Segoe UI",Arial,sans-serif;text-align:left;opacity:0;pointer-events:none;clip-path:inset(0 0 100% 0);transition:clip-path .22s ease,opacity .18s ease}',
    '.rx-pop.up{clip-path:inset(100% 0 0 0)}',
    '.rx-pop.open{opacity:1;pointer-events:auto;clip-path:inset(-30px -30px -30px -30px)}',
    '.rx-h{display:flex;justify-content:space-between;align-items:center;margin-bottom:6px;font-size:13px;flex:0 0 auto}',
    '.rx-sub{margin:-2px 0 6px;font-size:10px;color:#9fb3c8;flex:0 0 auto}',
    '.rx-x{background:#263442;color:#fff;border:0;border-radius:6px;padding:2px 8px;cursor:pointer}',
    '.rx-un{flex:0 0 auto;width:100%;padding:6px;border-radius:7px;border:1px solid #c76;background:#3a1d1d;color:#ffd0d0;font-weight:700;cursor:pointer;margin-bottom:6px}',
    '.rx-none{margin:4px 0;color:#9fb3c8;font-size:12px}',
    '.rx-list{flex:1 1 auto;min-height:0;overflow-y:auto;padding-right:2px}',
    '.rx-opt{display:flex;align-items:center;justify-content:space-between;gap:8px;padding:8px;border-radius:9px;background:rgba(255,255,255,.04);border:1px solid rgba(255,255,255,.1);margin-top:6px;cursor:pointer}',
    '.rx-opt:first-child{margin-top:0}.rx-opt:hover{border-color:#d4af5f}',
    '.rx-opt.act{border-color:#4caf50;background:rgba(76,175,80,.12)}.rx-opt.locked{opacity:.45;cursor:not-allowed}',
    '.rx-ic{width:26px;height:26px;display:inline-flex;align-items:center;justify-content:center;font-size:18px;flex:0 0 auto}',
    '.rx-ic svg,.rx-ic img{width:24px;height:24px}',
    '.rx-t{flex:1;min-width:0}.rx-t b{display:block;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}',
    '.rx-t i{display:block;font-style:normal;font-size:11px;color:#9fb3c8}',
    '.rx-tag{font-size:11px;font-weight:700;white-space:nowrap}',
    '.rx-pop.sm{padding:6px}.rx-pop.sm .rx-opt{padding:6px;font-size:11px}.rx-pop.sm .rx-h{font-size:12px}.rx-pop.sm .rx-t i{font-size:10px}',
    '.rx-sel{border-color:#d4af5f!important;background:rgba(212,175,95,.12)!important}',
    '.rcp-body{position:relative}',
    '.rx-grip{position:absolute;left:14px;right:14px;bottom:-2px;height:12px;cursor:ns-resize;touch-action:none;z-index:4;display:flex;align-items:center;justify-content:center}',
    '.rx-grip:before{content:"";width:46px;height:4px;border-radius:3px;background:#d7b169;opacity:.35;transition:opacity .15s}',
    '.rx-grip:hover:before,.rx-grip.drag:before{opacity:1}',
    '.rcp .rcp-win.open.rcp-fx{flex:0 1 var(--fh)}',
    '.rx-dragging{user-select:none}.rx-dragging .rcp-win,.rx-dragging .rcp-body{transition:none!important}',
    '@media (prefers-reduced-motion:reduce){.rx-pop{transition:none}}'
  ].join('\n');
  var tag=document.createElement('style');tag.id='rpx-v1-css';tag.textContent=css;document.head.appendChild(tag);

  function tick(){try{tagCells();paintSel();grips();place()}catch(e){console.error('panel extras',e)}}
  window.RPX={get cur(){return cur},open:openPop,close:closePop,HS:HS};
  if(document.readyState==='complete')setInterval(tick,250);
  else window.addEventListener('load',function(){setInterval(tick,250)});
})();
</script>'''

START = '<script id="rpg-panel-extras-v1">'

def main():
    if len(sys.argv) < 2: sys.exit(__doc__)
    p = Path(sys.argv[1])
    if not p.is_file(): sys.exit(f"File not found: {p}")
    with open(p, encoding="utf-8", newline="") as f: s = f.read()
    if '/*rpx-v2:' in s: print("OK: already applied; nothing changed."); return
    if '/*rpx-v1:' not in s: sys.exit("REFUSED: run step 10 first. Nothing changed.")
    if s.count(START) != 1: sys.exit(f"REFUSED: expected one step-10 block, found {s.count(START)}. Nothing changed.")
    a = s.index(START); b = s.index('</script>', a) + len('</script>')
    nl = "\r\n" if "\r\n" in s else "\n"
    s2 = s[:a] + BLOCK.replace("\n", nl) + s[b:]
    shutil.copy2(p, p.with_name(p.name + ".bak-step11"))
    with open(p, "w", encoding="utf-8", newline="") as f: f.write(s2)
    print('OK: patched -> now run: python tools/sync_src.py "Project X.html"')

if __name__ == "__main__": main()
