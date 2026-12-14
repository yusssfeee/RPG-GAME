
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
  function isOpen(k){var x=document.getElementById('rcp-'+k);return !!x&&x.classList.contains('open')}
  function keyOf(x){return x.id.slice(4)}
  function applyH(w,k){
    var by=HS['by_'+k];/* a height frozen by dragging the window below applies only while that one is open */
    if(HS[k]>=MINH&&(!by||isOpen(by))){w.classList.add('rcp-fx');w.style.setProperty('--fh',HS[k]+'px')}
    else{w.classList.remove('rcp-fx');w.style.removeProperty('--fh')}
  }
  function wire(g,w,k){
    g.addEventListener('pointerdown',function(e){
      if(e.button!==undefined&&e.button!==0)return;
      e.preventDefault();
      var ws=w.parentNode,root=ws.parentNode;
      var shown=[].filter.call(ws.children,function(x){return x.classList.contains('open')}),i=shown.indexOf(w);
      var above=shown.slice(0,i),below=shown.slice(i+1);
      var ah=above.map(function(a){return Math.round(a.getBoundingClientRect().height)});
      var r0=w.getBoundingClientRect(),h0=r0.height,y0=e.clientY,off=r0.top-ws.getBoundingClientRect().top;
      var max=ws.clientHeight-off-(below.length?8+MINH:0),frozen=false;
      /* pin the windows above, so this window's top edge does not slide while its bottom is dragged */
      function freeze(){
        if(frozen)return;frozen=true;delete HS['by_'+k];
        above.forEach(function(a,n){var ka=keyOf(a);if(!a.classList.contains('rcp-fx'))HS['by_'+ka]=k;HS[ka]=ah[n];applyH(a,ka)});
      }
      root.classList.add('rx-dragging');g.classList.add('drag');
      try{g.setPointerCapture(e.pointerId)}catch(_){}
      function mv(ev){
        if(!frozen&&Math.abs(ev.clientY-y0)<2)return;
        freeze();
        HS[k]=Math.round(Math.max(MINH,Math.min(max,h0+ev.clientY-y0)));applyH(w,k);
        below.forEach(function(b){var kb=keyOf(b),room=Math.floor(ws.clientHeight-off-HS[k]-8);
          if(b.classList.contains('rcp-fx')&&HS[kb]>room){HS[kb]=Math.max(MINH,room);applyH(b,kb)}});
        place();
      }
      function up(){
        g.removeEventListener('pointermove',mv);g.removeEventListener('pointerup',up);g.removeEventListener('pointercancel',up);
        root.classList.remove('rx-dragging');g.classList.remove('drag');saveH();
      }
      g.addEventListener('pointermove',mv);g.addEventListener('pointerup',up);g.addEventListener('pointercancel',up);
    });
    g.addEventListener('dblclick',function(){
      delete HS[k];delete HS['by_'+k];applyH(w,k);
      Object.keys(HS).forEach(function(n){if(n.indexOf('by_')===0&&HS[n]===k){var a=n.slice(3);delete HS[a];delete HS[n];
        var x=document.getElementById('rcp-'+a);if(x)applyH(x,a)}});
      saveH();
    });
  }
  function grips(){
    ['blog','loot','char','mon'].forEach(function(k){
      var w=document.getElementById('rcp-'+k);if(!w)return;
      var body=w.querySelector('.rcp-body');if(!body)return;
      if(!body.querySelector('.rx-grip')){
        var g=document.createElement('div');g.className='rx-grip';
        g.title='Drag to change height (double-click to reset)';
        body.appendChild(g);wire(g,w,k);
      }
      applyH(w,k);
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
  /*s13: log buttons and coin gain counter*/
  (function(){
    var st=document.createElement('style');st.id='s13-css';
    st.textContent='#rcp-blog .rcp-body,#rcp-loot .rcp-body{padding-bottom:12px}'+
      '#rcp-blog .rcp-panes,#rcp-loot .rcp-panes{padding-bottom:0}'+
      '#rcp-blog .rce-x,#rcp-loot .rcl-reset{position:sticky;bottom:0;z-index:2;box-shadow:0 -8px 0 0 #0b131d}'+
      '#rsk-coin small em{font-style:normal;margin-left:8px;font-size:12px;letter-spacing:0;color:#7dffa0}';
    document.head.appendChild(st);
    var obj=null,prev=0,sum=0,until=0;
    setInterval(function(){
      var lbl=document.querySelector('#rsk-coin small');if(!lbl)return;
      var s=safe(function(){return S},null),intro=document.getElementById('intro');
      var el=lbl.querySelector('em'),now=Date.now();
      /* title screen or a different save: take a new starting value, show nothing */
      if(!s||s!==obj||(intro&&!intro.hidden)){obj=s;prev=s?Math.floor(s.coins||0):0;sum=0;if(el)el.remove();return}
      var c=Math.floor(s.coins||0);
      if(c>prev){sum=(now<until?sum:0)+(c-prev);until=now+4000;
        if(!el){el=document.createElement('em');lbl.appendChild(el)}
        el.textContent='+'+sum.toLocaleString('en-US')}
      else if(el&&now>=until)el.remove();
      prev=c;
    },200);
  })();

  /*s14: gear comparison on hover*/
  (function(){
    var STATS=[['Max HP',function(){return maxHp()},0,''],['Max Shield',function(){return maxSh()},0,''],
      ['Attack Power',function(){return atkPow()},1,''],['Attack Speed',function(){return 1/wInt()},2,'/s'],
      ['Crit Chance',function(){return critCh()},1,'%'],['Defense',function(){return defn()},1,'']];
    var SEL='.rx-pop .rx-opt[data-id],.rx-pop .rx-un,#req-modal .req-opt[data-eq],#rcp-char .rch-g>[data-slot],#pane .req-slot[data-slot]';
    var tip=document.createElement('div');tip.id='cmp-tip';document.body.appendChild(tip);
    var on=null;
    /* gear without art used to draw an empty square: show the slot symbol instead */
    safe(function(){var draw_=iIcon;iIcon=function(it){var h=draw_.apply(this,arguments);
      return h.indexOf('>undefined<')<0?h:h.replace('>undefined<','><text x="32" y="45" font-size="36" text-anchor="middle" stroke="none">'+(ICON[it&&it.c]||'?')+'</text><')}});
    function desc(it){var t=[it.atk?'ATK +'+it.atk:'',it.sp?'SPD '+(1/it.sp).toFixed(1)+'/s':'',it.def?'DEF +'+it.def:'',it.hp?'HP +'+it.hp:'',it.sh?'SH +'+it.sh:'',it.cr?'CRIT +'+it.cr+'%':''].filter(Boolean).join(' \u00B7 ');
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
    function hide(){on=null;tip.style.display='none';document.body.classList.remove('cmp-on');clearMarks()}
    function show(t){
      var w=safe(function(){return S&&S.eq?what(t):null},null);if(!w){hide();return}
      on=t;if(t.title)t.removeAttribute('title');
      var it=item_(w.id),cur=item_(S.eq[w.slot]),a=read(),b=withGear(w.slot,w.id);
      var same=(w.id||null)===(S.eq[w.slot]||null);
      var rows=STATS.map(function(s,i){
        var d=delta(b[i]-a[i],s[2],s[3]);
        return d?'<div class="cmp-r"><span><i class="ic">'+(window.__statIcon?window.__statIcon(s[0]):'')+'</i>'+s[0]+'</span>'+d+'</div>':'';
      }).join('');
      var card=it&&window.__rpgCardHtml?window.__rpgCardHtml(it.id,{noFoot:true}):'';
      tip.innerHTML=card?card+(same?'':'<div class="cmpsec"><small>Compared with: '+esc(cur?cur.n:'empty slot')+'</small>'+(rows||'<small class="nochg">No change to your stats</small>')+'</div>'):
        '<b>'+esc(it?it.n:'Empty slot')+'</b>'+(it?'<small class="own">'+esc(desc(it))+'</small>':'')+
        (same?'<small>Currently equipped</small>':'<small>Compared with: '+esc(cur?cur.n:'empty slot')+'</small>'+(rows||'<small class="nochg">No change to your stats</small>'))+
        (it&&!canEquip(it)?'<small class="bad">Your class cannot equip this</small>':'');
      tip.style.display='block';document.body.classList.add('cmp-on');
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
    var st2=document.createElement('style');
    st2.textContent='#cmp-tip{width:268px;font-size:13px;padding:11px}#cmp-tip b{font-size:15px}#cmp-tip small{font-size:12px;margin:3px 0}#cmp-tip small.own{color:#ffd9a0;font-size:13px}'+
      '#cmp-tip .cmp-r{padding:4px 0;font-size:13px}#cmp-tip .cmp-d{font-size:14px;margin:0}.cmp-d{font-size:12px}.rch-st .cmp-d{font-size:11px}'+
      'body.cmp-on #rpg-item-tooltip,body.cmp-on #rpg-item-tooltip-v2{display:none!important}'+
      '#rpg-item-tooltip-v2{width:min(320px,calc(100vw - 24px))}#rpg-item-tooltip-v2 b{font-size:15px}#rpg-item-tooltip-v2 small{font-size:12px}#rpg-item-tooltip-v2 .desc{font-size:13.5px}'+
      '#rpg-item-tooltip-v2 .stats span{font-size:12.5px;padding:5px 8px}#rpg-item-tooltip-v2 .foot{font-size:12px}';
    document.head.appendChild(st2);
    var st3=document.createElement('style');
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
    var st4=document.createElement('style');
    var K='html body :is(#rpg-item-tooltip-v2,#cmp-tip)';
    st4.textContent='html body #rpg-item-tooltip-v2,html body #cmp-tip{width:min(350px,calc(100vw - 24px));box-sizing:border-box;padding:12px}'+
      K+' .head{display:flex;align-items:center;gap:10px}'+K+' .hn{flex:1;min-width:0}'+
      K+' .hn b{display:block;font-size:16px;line-height:1.2}'+K+' .hn small{display:block;font-size:12px;color:#9fb3c8;margin-top:2px}'+
      K+' .rar{align-self:flex-start;font-size:12px;font-weight:700;border:1px solid;border-radius:6px;padding:2px 8px;white-space:nowrap}'+
      K+' .desc{font-size:14px;margin-top:9px;color:#f3e8ce}'+
      K+' .eqrow{display:grid;grid-template-columns:1.2fr 1fr .8fr;gap:6px;margin-top:10px}'+
      K+' .eq{display:flex;align-items:center;gap:6px;padding:7px;border:1px solid #ffffff22;border-radius:8px;background:#ffffff0a;color:#d4af5f;min-width:0;overflow:hidden}'+
      K+' .eq.bad{border-color:#ff7468aa;color:#ff8a7a}'+K+' .eq .ic svg{width:18px;height:18px}'+K+' .eq .tx{min-width:0}'+
      K+' .eq small{display:block;font-size:11px;color:#9fb3c8;white-space:nowrap;margin:0}'+
      K+' .eq b{display:block;font-size:13px;line-height:1.2;color:#f3e8ce;overflow-wrap:anywhere}'+
      K+' .note{margin-top:7px;font-size:12.5px;font-weight:700}'+K+' .note.bad{color:#ff8a7a}'+K+' .note.ok{color:#72d6a0}'+
      K+' .stats{display:grid;grid-template-columns:1fr 1fr;gap:6px;margin-top:9px}'+
      K+' .st{display:flex;align-items:center;gap:8px;padding:7px 9px;border:1px solid color-mix(in srgb,var(--c) 45%,transparent);border-radius:8px;background:#ffffff0a;color:var(--c);min-width:0}'+
      K+' .st.wide{grid-column:1/-1}'+K+' .st .tx{min-width:0}'+
      K+' .st em{display:block;font-style:normal;font-size:11.5px;color:#aebccb}'+K+' .st b{display:block;font-size:15px;line-height:1.2;color:var(--c)}'+
      K+' .foot{display:flex;align-items:center;gap:8px;margin-top:10px;padding-top:8px;border-top:1px solid #ffffff18;color:#d7bd82}'+
      K+' .foot span{font-size:12.5px}'+K+' .foot .ic svg{width:18px;height:18px}'+
      'html body #cmp-tip .cmpsec{margin-top:9px;padding-top:7px;border-top:1px solid #ffffff18}'+
      'html body #cmp-tip .cmpsec small{display:block;font-size:12px;color:#9fb3c8;margin:0 0 3px}'+
      'html body #cmp-tip .cmp-r{font-size:13.5px}';
    document.head.appendChild(st4);
  })();

  window.RPX={get cur(){return cur},open:openPop,close:closePop,HS:HS};
  if(document.readyState==='complete')setInterval(tick,250);
  else window.addEventListener('load',function(){setInterval(tick,250)});
})();
