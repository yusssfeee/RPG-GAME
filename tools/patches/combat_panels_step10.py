#!/usr/bin/env python3
"""Combat side panels, step 10:
  1) Gear can be changed from the Character panel (Gear tab) AND from the Adventurer screen,
     both with a slide-down list (opens under the slot, slides shut again) instead of a pop-up modal.
  2) Side windows now stretch down to the bottom of the screen, and the bottom border of each
     window can be dragged to change its height only (double-click the border to reset).
Changes no game rules: equipping uses the same rules as the old Adventurer pop-up
(owned items only, class restrictions, no Unequip for Weapon / Body / Tool).

  python tools/patches/combat_panels_step10.py "Project X.html"
  python tools/add_new_blocks.py "Project X.html"
  python tools/sync_src.py "Project X.html"

Undo: restore "Project X.html.bak-step10"."""
import shutil, sys
from pathlib import Path

OLD_H = "var H=Math.max(260,Math.min(560,window.innerHeight-top-14));"
NEW_H = "var H=Math.max(260,window.innerHeight-top-12);/*rpx-v1: full height*/"

BLOCK = r'''<script id="rpg-panel-extras-v1">
/*rpx-v1: slide-down gear picker (Adventurer screen + Character panel) and draggable window heights.*/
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
  var CTX={adv:'#pane .req-grid',chr:'#rcp-char .rch-g'};
  var open={adv:null,chr:null};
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
  function inner(slot){
    var eq=safe(function(){return S.eq&&S.eq[slot]},null);
    var list=safe(function(){return IT.filter(function(i){return i.c===slot&&((S.items&&S.items[i.id]>0)||eq===i.id)})},[]);
    var h='<div class="rx-h"><b>'+(ICON[slot]||'')+' '+esc(LABEL[slot]||slot)+' slot</b><button type="button" class="rx-x" aria-label="Close">\u2715</button></div>';
    if(eq&&['w','a','p'].indexOf(slot)<0)h+='<button type="button" class="rx-un">Unequip current</button>';
    if(!list.length){
      h+='<p class="rx-none">No owned gear for this slot yet. Craft gear in Blacksmith or loot it from monsters!</p>';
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
  function kids(grid){return [].filter.call(grid.children,function(c){return !c.classList.contains('rx-dd')})}
  function ddsOf(grid){return [].filter.call(grid.children,function(c){return c.classList.contains('rx-dd')})}
  function collapse(dd){
    if(dd.__closing)return;dd.__closing=1;dd.classList.remove('open');
    setTimeout(function(){if(dd.parentNode)dd.parentNode.removeChild(dd)},280);
  }
  /* bring the DOM in line with open[name]; animate=true only for a fresh click */
  function sync(name,animate){
    var grid=document.querySelector(CTX[name]);
    if(!grid){if(name==='adv')open.adv=null;return}
    var cs=kids(grid),slot=open[name];
    if(name==='chr'&&cs.length===ORDER.length)cs.forEach(function(c,i){if(ORDER[i])c.setAttribute('data-slot',ORDER[i])});
    cs.forEach(function(c){c.classList.toggle('rx-sel',!!slot&&c.getAttribute('data-slot')===slot)});
    var dds=ddsOf(grid),live=dds.filter(function(d){return !d.__closing})[0]||null;
    if(!slot){if(live)collapse(live);return}
    if(live&&live.getAttribute('data-for')===slot)return;
    dds.forEach(function(d){if(d.parentNode)d.parentNode.removeChild(d)});
    var idx=-1;cs.forEach(function(c,i){if(c.getAttribute('data-slot')===slot)idx=i});
    if(idx<0)return;
    var el=document.createElement('div');
    el.className='rx-dd'+(name==='chr'?' sm':'')+(animate?'':' rx-na');
    el.setAttribute('data-for',slot);
    el.innerHTML='<div class="rx-in">'+inner(slot)+'</div>';
    cs[Math.min(cs.length-1,Math.floor(idx/3)*3+2)].after(el);
    if(animate){void el.offsetHeight;el.classList.add('open');
      setTimeout(function(){if(el.scrollIntoView)safe(function(){el.scrollIntoView({block:'nearest',behavior:'smooth'})})},60)}
    else el.classList.add('open');
  }
  function toggle(name,slot){open[name]=(open[name]===slot)?null:slot;sync(name,true)}
  function closeCtx(name){open[name]=null;sync(name,true)}
  function pick(row){
    var dd=row.closest('.rx-dd'),slot=dd.getAttribute('data-for');
    var name=dd.parentNode.matches(CTX.adv)?'adv':'chr';
    if(row.getAttribute('data-ok')!=='1'){say_('Your class cannot equip that item.');return}
    var id=row.getAttribute('data-id');
    if(!safe(function(){if(!S.eq)S.eq={};S.eq[slot]=id;return true},false))return;
    var it=safe(function(){return IT.find(function(x){return x.id===id})},null);
    say_('Equipped '+(it?it.n:id)+'.');
    safe(function(){save()});closeCtx(name);safe(function(){render()});
  }
  function unequip(btn){
    var dd=btn.closest('.rx-dd'),slot=dd.getAttribute('data-for');
    var name=dd.parentNode.matches(CTX.adv)?'adv':'chr';
    safe(function(){delete S.eq[slot]});
    safe(function(){save()});closeCtx(name);safe(function(){render()});
  }
  document.addEventListener('click',function(e){
    var t=e.target;if(!t||!t.closest)return;
    var x=t.closest('.rx-x');if(x){e.stopPropagation();var d=x.closest('.rx-dd');closeCtx(d.parentNode.matches(CTX.adv)?'adv':'chr');return}
    var un=t.closest('.rx-un');if(un){e.stopPropagation();unequip(un);return}
    var op=t.closest('.rx-opt');if(op){e.stopPropagation();pick(op);return}
    if(t.closest('.rx-dd')){e.stopPropagation();return}
    var a=t.closest('#pane .req-slot[data-slot]');
    if(a){e.stopPropagation();e.preventDefault();toggle('adv',a.getAttribute('data-slot'));return}
    var c=t.closest('#rcp-char .rch-g > [data-slot]');
    if(c){e.stopPropagation();e.preventDefault();toggle('chr',c.getAttribute('data-slot'))}
  },true);
  document.addEventListener('keydown',function(e){if(e.key==='Escape'){if(open.adv)closeCtx('adv');if(open.chr)closeCtx('chr')}});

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
      function mv(ev){HS[k]=Math.round(Math.max(MINH,Math.min(max,h0+ev.clientY-y0)));applyH(w,k)}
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
    '.rx-dd{grid-column:1/-1;overflow:hidden;max-height:0;opacity:0;transition:max-height .26s ease,opacity .2s ease}',
    '.rx-dd.open{max-height:340px;opacity:1}.rx-dd.rx-na{transition:none}',
    '.rx-in{margin:2px 0;padding:8px;border:1px solid #d4af5f;border-radius:11px;background:#0f1720;color:#f3e8ce;text-align:left}',
    '.rx-h{display:flex;justify-content:space-between;align-items:center;margin-bottom:6px;font-size:13px}',
    '.rx-x{background:#263442;color:#fff;border:0;border-radius:6px;padding:2px 8px;cursor:pointer}',
    '.rx-un{width:100%;padding:6px;border-radius:7px;border:1px solid #c76;background:#3a1d1d;color:#ffd0d0;font-weight:700;cursor:pointer;margin-bottom:6px}',
    '.rx-none{margin:4px 0;color:#9fb3c8;font-size:12px}',
    '.rx-list{max-height:210px;overflow-y:auto;padding-right:2px}',
    '.rx-opt{display:flex;align-items:center;justify-content:space-between;gap:8px;padding:8px;border-radius:9px;background:rgba(255,255,255,.04);border:1px solid rgba(255,255,255,.1);margin-top:6px;cursor:pointer}',
    '.rx-opt:first-child{margin-top:0}.rx-opt:hover{border-color:#d4af5f}',
    '.rx-opt.act{border-color:#4caf50;background:rgba(76,175,80,.12)}.rx-opt.locked{opacity:.45;cursor:not-allowed}',
    '.rx-ic{width:26px;height:26px;display:inline-flex;align-items:center;justify-content:center;font-size:18px;flex:0 0 auto}',
    '.rx-ic svg,.rx-ic img{width:24px;height:24px}',
    '.rx-t{flex:1;min-width:0}.rx-t b{display:block;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}',
    '.rx-t i{display:block;font-style:normal;font-size:11px;color:#9fb3c8}',
    '.rx-tag{font-size:11px;font-weight:700;white-space:nowrap}',
    '.rx-dd.sm .rx-in{padding:6px}.rx-dd.sm .rx-opt{padding:6px;font-size:11px}.rx-dd.sm .rx-h{font-size:12px}.rx-dd.sm .rx-t i{font-size:10px}',
    '.rx-sel{border-color:#d4af5f!important;background:rgba(212,175,95,.12)!important}',
    '.rcp-body{position:relative}',
    '.rx-grip{position:absolute;left:14px;right:14px;bottom:-2px;height:12px;cursor:ns-resize;touch-action:none;z-index:4;display:flex;align-items:center;justify-content:center}',
    '.rx-grip:before{content:"";width:46px;height:4px;border-radius:3px;background:#d7b169;opacity:.35;transition:opacity .15s}',
    '.rx-grip:hover:before,.rx-grip.drag:before{opacity:1}',
    '.rcp .rcp-win.open.rcp-fx{flex:0 1 var(--fh)}',
    '.rx-dragging{user-select:none}.rx-dragging .rcp-win,.rx-dragging .rcp-body{transition:none!important}',
    '@media (prefers-reduced-motion:reduce){.rx-dd{transition:none}}'
  ].join('\n');
  var tag=document.createElement('style');tag.id='rpx-v1-css';tag.textContent=css;document.head.appendChild(tag);

  function tick(){try{sync('adv',false);sync('chr',false);grips()}catch(e){console.error('panel extras',e)}}
  window.RPX={open:open,sync:sync,HS:HS};
  if(document.readyState==='complete')setInterval(tick,250);
  else window.addEventListener('load',function(){setInterval(tick,250)});
})();
</script>
'''

def main():
    if len(sys.argv) < 2: sys.exit(__doc__)
    p = Path(sys.argv[1])
    if not p.is_file(): sys.exit(f"File not found: {p}")
    with open(p, encoding="utf-8", newline="") as f: s = f.read()
    if 'id="rpg-panel-extras-v1"' in s: print("OK: already applied; nothing changed."); return
    if 'id="rpg-character-panel-v1"' not in s: sys.exit("REFUSED: run step 9 first. Nothing changed.")
    n = s.count(OLD_H)
    if n != 1: sys.exit(f"REFUSED: expected the panel-height line exactly once, found {n}. Nothing changed.")
    nl = "\r\n" if "\r\n" in s else "\n"
    s2 = s.replace(OLD_H, NEW_H)
    s2 += ("" if s2.endswith("\n") else nl) + BLOCK.replace("\n", nl)
    shutil.copy2(p, p.with_name(p.name + ".bak-step10"))
    with open(p, "w", encoding="utf-8", newline="") as f: f.write(s2)
    print('OK: patched -> now run add_new_blocks.py (it also syncs src/)')

if __name__ == "__main__": main()
