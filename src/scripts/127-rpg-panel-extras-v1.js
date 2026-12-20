
/*rpx-v2: floating gear picker (Adventurer screen = all gear, Character panel = class gear only) and draggable window heights.*/
(function(){
  if(window.__RPX_V1)return;window.__RPX_V1=1;
  var ORDER=[null,'head',null,'amulet','a','offhand','gloves','legs','w','ring','boots','p'];
  var LABEL={head:'Head',amulet:'Amulet',offhand:'Offhand',gloves:'Gloves',a:'Body',w:'Weapon',legs:'Legs',ring:'Ring',boots:'Boots',p:'Tool',x:'Axe'};
  var ICON={head:'\uD83E\uDE96',amulet:'\uD83D\uDCFF',offhand:'\uD83D\uDEE1\uFE0F',gloves:'\uD83E\uDDE4',a:'\uD83E\uDDBA',w:'\u2694\uFE0F',legs:'\uD83D\uDC56',ring:'\uD83D\uDC8D',boots:'\uD83E\uDD7E',p:'\u26CF\uFE0F',x:'\uD83E\uDE93'};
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
    if(eq&&['w','a','p','x'].indexOf(slot)<0)h+='<button type="button" class="rx-un">Unequip current</button>';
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
      var card=it&&window.__rpgCardHtml?window.__rpgCardHtml(it.id,{noFoot:true,fb:desc(it)}):'';
      tip.innerHTML=card?window.__rpgMerge(card,same?'':rows):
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
      K+' .eqrow{display:grid;grid-template-columns:minmax(0,1.25fr) minmax(0,1fr) minmax(0,.75fr);gap:6px;margin-top:10px}'+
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

    /*s20: Adventurer screen - body figure, equipment slots around it, equipment bag with details*/
    var ASL={w:'Weapon',a:'Body',p:'Tool',x:'Axe',head:'Head',amulet:'Amulet',offhand:'Off-hand',gloves:'Gloves',legs:'Legs',ring:'Ring',boots:'Boots'};
    var ALEFT=['w','a','gloves','legs','p'],ARIGHT=['head','amulet','offhand','ring','boots'],AKEEP={w:1,a:1,p:1,x:1};
    var ACC={warrior:'#e0724f',tank:'#5b8def',archer:'#5fbf7a',mage:'#a77bf0',rogue:'#e0b341',healer:'#f0d878'};
    var ASORT=[['time','Pickup order'],['new','Newest first'],['alpha','A\u2013Z'],['zeta','Z\u2013A'],['slot','Slot'],['rarity','Rarity'],['value','Value']];
    var AORDER=['w','a','p','head','amulet','offhand','gloves','legs','ring','boots'];
    var ast={tab:'all',id:null,scroll:0};
    function gearOf(id){return safe(function(){return IT.find(function(i){return i.id===id})},null)}
    function eqId(k){var id=S.eq&&S.eq[k];if(id)return id;if(AKEEP[k]){var d=safe(function(){return item(k)},null);return d?d.id:null}return null}
    function rcol(id){return safe(function(){return rar(id)[1]},'#9fb3c8')}
    function rval(id){return safe(function(){return rar(id)[2]},0)}
    function ownedGear(){
      var ids=IT.filter(function(i){return cnt(i.id)>0}).map(function(i){return i.id});
      var ord=(Array.isArray(S.bagOrder)?S.bagOrder:[]).filter(function(k){return k.charAt(0)==='g'}).map(function(k){return k.slice(2)}).filter(function(id){return ids.indexOf(id)>=0});
      ids.forEach(function(id){if(ord.indexOf(id)<0)ord.push(id)});
      var how=S.gearSort||'time',nm_=function(id){return String(gearOf(id).n)};
      if(how==='new')ord.reverse();
      else if(how==='alpha')ord.sort(function(a,b){return nm_(a).localeCompare(nm_(b))});
      else if(how==='zeta')ord.sort(function(a,b){return nm_(b).localeCompare(nm_(a))});
      else if(how==='slot'){var so=function(id){var c=gearOf(id).c;return AORDER.indexOf(c==='x'?'p':c)*2+(c==='x'?1:0)};ord.sort(function(a,b){return so(a)-so(b)})}
      else if(how==='rarity')ord.sort(function(a,b){return rval(b)-rval(a)});
      else if(how==='value')ord.sort(function(a,b){return (gearOf(b).v||0)-(gearOf(a).v||0)});var w22=function(id){return eqId(gearOf(id).c)===id?0:1};if(how==='slot')ord.sort(function(a,b){return so(a)-so(b)||w22(a)-w22(b)});else ord=ord.filter(function(id){return w22(id)===0}).concat(ord.filter(function(id){return w22(id)===1}));
      return ord;
    }
    window.__advBodySvg=function(){return bodySvg()};function bodySvg(){
      var acc=ACC[S.cls]||'#d4af5f',art=window.RPG_BODY_ART&&window.RPG_BODY_ART[S.cls];
      if(art)return '<img class="adv-fig" src="'+esc(art)+'" alt="">';
      var ov=function(k,shape){var id=eqId(k);return id?shape.replace(/@C/g,rcol(id)):''};
      return '<svg class="adv-fig" viewBox="0 0 220 410" role="img" aria-label="Your adventurer">'
       +'<defs><radialGradient id="advAura" cx="50%" cy="46%" r="55%"><stop offset="0" stop-color="'+acc+'" stop-opacity=".36"/><stop offset="1" stop-color="'+acc+'" stop-opacity="0"/></radialGradient>'
       +'<linearGradient id="advSk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#425569"/><stop offset="1" stop-color="#1b2632"/></linearGradient></defs>'
       +'<ellipse cx="110" cy="200" rx="108" ry="196" fill="url(#advAura)"/><ellipse cx="110" cy="394" rx="64" ry="9" fill="#000" opacity=".45"/>'
       +'<g fill="url(#advSk)" stroke="'+acc+'" stroke-opacity=".55" stroke-width="2" stroke-linejoin="round">'
       +'<path d="M80 222h28l-2 140H82z"/><path d="M112 222h28l-2 140h-24z"/><path d="M72 112q38-12 76 0l-6 114H78z"/>'
       +'<path d="M72 114l-20 10-12 90 18 4 18-76z"/><path d="M148 114l20 10 12 90-18 4-18-76z"/>'
       +'<rect x="99" y="96" width="22" height="20" rx="6"/><circle cx="110" cy="72" r="26"/><circle cx="49" cy="224" r="10"/><circle cx="171" cy="224" r="10"/></g>'
       +'<path d="M97 72q13 7 26 0" fill="none" stroke="'+acc+'" stroke-opacity=".55" stroke-width="2.5" stroke-linecap="round"/>'
       +ov('legs','<g fill="@C" fill-opacity=".72" stroke="@C" stroke-width="2"><path d="M80 226h28l-2 120H82z"/><path d="M112 226h28l-2 120h-24z"/></g>')
       +ov('boots','<g fill="@C" fill-opacity=".8" stroke="@C" stroke-width="2"><path d="M76 346h34l4 36H66z"/><path d="M110 346h34l10 36h-48z"/></g>')
       +ov('a','<g fill="@C" fill-opacity=".74" stroke="@C" stroke-width="2"><path d="M68 114q42-14 84 0l-6 114H74z"/><circle cx="70" cy="120" r="12"/><circle cx="150" cy="120" r="12"/></g><path d="M110 122v100" stroke="#0b121b" stroke-opacity=".35" stroke-width="2"/>')
       +ov('gloves','<g fill="@C" fill-opacity=".85" stroke="@C" stroke-width="2"><circle cx="49" cy="224" r="13"/><circle cx="171" cy="224" r="13"/><path d="M38 198l22 4M182 198l-22 4" fill="none" stroke-width="4"/></g>')
       +ov('head','<path d="M83 76q0-40 27-40t27 40v6H83z" fill="@C" fill-opacity=".82" stroke="@C" stroke-width="2"/><path d="M96 76h28" stroke="#0b121b" stroke-width="4" stroke-linecap="round"/>')
       +ov('amulet','<path d="M96 122l14 24 14-24" fill="none" stroke="@C" stroke-width="3"/><circle cx="110" cy="148" r="6" fill="@C"/>')
       +ov('offhand','<circle cx="186" cy="190" r="20" fill="@C" fill-opacity=".82" stroke="#0b121b" stroke-width="2"/><circle cx="186" cy="190" r="7" fill="none" stroke="#0b121b" stroke-opacity=".5" stroke-width="2"/>')
       +ov('ring','<circle cx="42" cy="228" r="4.5" fill="none" stroke="@C" stroke-width="3"/>')
       +ov('w','<path d="M49 214L30 70" stroke="@C" stroke-width="5" stroke-linecap="round"/><path d="M38 202l22-6" stroke="#d4af5f" stroke-width="5" stroke-linecap="round"/>')
       +ov('p','<path d="M171 226L192 148" stroke="#8a6a3f" stroke-width="4" stroke-linecap="round"/><path d="M178 154q14-20 32-6" fill="none" stroke="@C" stroke-width="4" stroke-linecap="round"/>')
       +'</svg>';
    }
    function slotCell(k){
      var id=eqId(k),it=id?gearOf(id):null,col=it?rcol(it.id):'#3c5166';
      var ico=it?safe(function(){return iIcon(it)},''):'<span class="adv-ph">'+window.__slotIcon(k)+'</span>';
      return '<button type="button" class="req-slot adv-slot'+(it?'':' empty')+(ast.tab===(k==='x'?'p':k)?' sel':'')+'" '+(k==='x'?'':'data-slot="'+k+'" ')+'data-aslot="'+k+'" style="--rc:'+col+'"><span class="ico">'+ico+'</span><small>'+ASL[k]+'</small></button>';
    }
    function advCmp(it){
      if(eqId(it.c)===it.id)return '';
      var cur=gearOf(eqId(it.c)),a=read(),b=withGear(it.c,it.id);
      var rows=STATS.map(function(s,i){var d=delta(b[i]-a[i],s[2],s[3]);return d?'<div class="cmp-r"><span><i class="ic">'+window.__statIcon(s[0])+'</i>'+s[0]+'</span>'+d+'</div>':''}).join('');
      return '<div class="cmpsec"><small>Compared with: '+esc(cur?cur.n:'empty slot')+'</small>'+(rows||'<small class="nochg">No change to your stats</small>')+'</div>';
    }
    function detailHtml(){
      var it=ast.id?gearOf(ast.id):null;
      if(!it)return '<p class="adv-empty">Pick a piece of gear from the bag, or tap a slot on the character, to see its details.</p>';
      var worn=eqId(it.c)===it.id,ok=canEquip(it),b='';
      if(worn){b+='<button type="button" class="btn alt" disabled>Equipped</button>';if(!AKEEP[it.c])b+='<button type="button" class="btn alt" data-adv="unequip">Unequip</button>'}
      else b+=ok?'<button type="button" class="btn" data-adv="equip">Equip</button>':'<button type="button" class="btn alt" disabled>Class cannot equip</button>';
      if(cnt(it.id)-(worn?1:0)>0)b+='<button type="button" class="btn alt" data-adv="sell">List in Shop</button>';
      return window.__rpgCardHtml(it.id,{cmp:true})+'<div class="gbtns">'+b+'</div>';
    }
    window.__rpgAdvScreen=function(pane){
      if(typeof window.__bagSync==='function')safe(window.__bagSync);
      var ids=ownedGear();
      if(ast.id&&ids.indexOf(ast.id)<0&&eqId(gearOf(ast.id)&&gearOf(ast.id).c)!==ast.id)ast.id=null;
      if(!ast.id)ast.id=eqId('w');
      var shown=ast.tab==='all'?ids:ids.filter(function(id){var c=gearOf(id).c;return c===ast.tab||(ast.tab==='p'&&c==='x')});
      var cells=shown.map(function(id){
        var it=gearOf(id),worn=eqId(it.c)===id,n=cnt(id);
        return '<button type="button" class="sq gq'+(ast.id===id?' on':'')+'" data-a="info" data-gear="1" data-i="'+id+'" aria-label="'+esc(it.n)+'" style="border-color:'+rcol(id)+'">'+safe(function(){return iIcon(it)},'')+'<span class="cnt">'+(worn?'E'+(n>1?' '+n:''):n)+'</span>'+(window.__reqMarks?window.__reqMarks(id):'')+'</button>';
      });
      while(cells.length<35||cells.length%7)cells.push('<div class="sq empty"></div>');
      var tabs='<button type="button" class="gtab'+(ast.tab==='all'?' on':'')+'" data-advtab="all">All</button>'+AORDER.map(function(k){return '<button type="button" class="gtab'+(ast.tab===k?' on':'')+'" data-advtab="'+k+'" title="'+ASL[k]+'"><i class="ic">'+window.__slotIcon(k)+'</i></button>'}).join('');
      var cn=safe(function(){return CLS[S.cls].n},S.cls||'Adventurer');
      var sts=[['Attack Power',safe(function(){return atkPow().toFixed(1)},'-')],['Attack Speed',safe(function(){return (1/wInt()).toFixed(1)+'/s'},'-')],['Crit Chance',safe(function(){return critCh().toFixed(1)+'%'},'-')],['Defense',safe(function(){return defn().toFixed(1)},'-')],['Max HP',safe(function(){return maxHp()},'-')],['Max Shield',safe(function(){return maxSh()},'-')]]
        .map(function(r){return '<div class="adv-st"><i class="ic">'+window.__statIcon(r[0])+'</i><span>'+r[0]+'</span><b>'+r[1]+'</b></div>'}).join('');
      pane.innerHTML='<div class="adv2">'
       +'<div class="panel adv-left"><div class="adv-ban"><b>'+esc(cn)+'</b><span>Combat Lv '+safe(function(){return L('combat')},1)+'</span></div>'
       +'<div class="adv-stage"><div class="adv-col">'+ALEFT.map(slotCell).join('')+'</div><div class="adv-body">'+bodySvg()+slotCell('x')+'</div><div class="adv-col">'+ARIGHT.map(slotCell).join('')+'</div></div>'
       +'<div class="adv-sts">'+sts+'</div></div>'
       +'<div class="panel adv-right"><div class="adv-bh"><h3>Equipment bag</h3><label class="bagsort"><span>Sort</span><select data-advsort="1">'+ASORT.map(function(x){return '<option value="'+x[0]+'"'+(x[0]===(S.gearSort||'time')?' selected':'')+'>'+x[1]+'</option>'}).join('')+'</select></label></div>'
       +'<div class="gtabs">'+tabs+'</div><div class="ggrid">'+cells.join('')+'</div>'
       +'<div class="gdetail">'+detailHtml()+'</div></div></div>';
      var g=pane.querySelector('.ggrid');if(g)g.scrollTop=ast.scroll||0;
    };
    function advAct(kind){
      var it=ast.id?gearOf(ast.id):null;if(!it)return;
      if(kind==='equip'){
        if(!canEquip(it)){safe(function(){say('Your class cannot equip that item.')});return}
        S.eq=S.eq||{};S.eq[it.c]=it.id;safe(function(){say('Equipped '+it.n+'.')});safe(function(){SFX.forge()});
      }else if(kind==='unequip'){if(AKEEP[it.c])return;delete S.eq[it.c];safe(function(){say('Unequipped '+it.n+'.')})}
      else if(kind==='sell'){if(typeof window.__openSellModal==='function')window.__openSellModal(it.id);return}
      safe(function(){save()});render();
    }
    document.addEventListener('click',function(e){
      var t=e.target;if(!t||!t.closest||typeof S==='undefined'||S.tab!=='adv'||!document.querySelector('#pane .adv2'))return;
      var gr=document.querySelector('#pane .ggrid');if(gr)ast.scroll=gr.scrollTop;
      var g=t.closest('#pane .gq');if(g){e.stopImmediatePropagation();e.preventDefault();var nid=g.getAttribute('data-i'),now=Date.now(),lc=window.__x22;if(lc&&lc.id===nid&&now-lc.t<500){window.__x22=null;var it22=gearOf(nid);if(it22&&eqId(it22.c)!==nid){ast.id=nid;advAct('equip');return}}window.__x22={id:nid,t:now};ast.id=nid;render();return}
      var sl=t.closest('#pane [data-aslot]');if(sl){e.stopImmediatePropagation();e.preventDefault();var k=sl.getAttribute('data-aslot');/*rsk-axe-fix-v70*/var tk=(k==='x'?'p':k);ast.tab=ast.tab===tk?'all':tk;ast.id=eqId(k)||ast.id;ast.scroll=0;render();return}
      var tb=t.closest('#pane [data-advtab]');if(tb){e.stopImmediatePropagation();ast.tab=tb.getAttribute('data-advtab');ast.scroll=0;render();return}
      var bt=t.closest('#pane [data-adv]');if(bt){e.stopImmediatePropagation();e.preventDefault();advAct(bt.getAttribute('data-adv'))}
    },true);
    document.addEventListener('change',function(e){
      var s=e.target&&e.target.closest?e.target.closest('[data-advsort]'):null;if(!s||typeof S==='undefined')return;
      S.gearSort=s.value;safe(function(){save()});render();
    },true);
    var st5=document.createElement('style');
    st5.textContent=st4.textContent.split(':is(#rpg-item-tooltip-v2,#cmp-tip)').join('#pane .gdetail')+
      '.adv2{display:grid;grid-template-columns:minmax(0,420px) minmax(0,1fr);gap:14px;align-items:start}@media(max-width:860px){.adv2{grid-template-columns:1fr}}'+
      '.adv2 .panel{background:linear-gradient(#101b27,#0b121b);border:1px solid #3c5166;border-radius:14px;padding:12px}'+
      '.adv-ban{display:flex;justify-content:space-between;align-items:center;margin-bottom:8px;padding:6px 10px;border:1px solid #d4af5f66;border-radius:9px;background:#d4af5f14;color:#ffe49c;letter-spacing:.5px}.adv-ban b{font-size:16px;text-transform:uppercase}.adv-ban span{font-size:12px;color:#cfd9e4}'+
      '.adv-stage{display:grid;grid-template-columns:76px minmax(0,1fr) 76px;gap:8px;align-items:stretch}.adv-col{display:flex;flex-direction:column;gap:8px}.adv-body{display:flex;align-items:center;justify-content:center;min-width:0}.adv-fig{width:100%;height:auto;max-height:412px}'+
      '.adv-slot{width:76px;height:76px;padding:4px;border-radius:10px;border:2px solid var(--rc,#3c5166);background:#0d1620;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2px;cursor:pointer;color:#cfd9e4}'+
      '.adv-slot.empty{border-style:dashed;opacity:.7}.adv-slot:hover,.adv-slot.sel{border-color:#d4af5f;background:#1a2431;opacity:1}.adv-slot .ico{width:38px;height:38px;display:flex;align-items:center;justify-content:center}.adv-slot .ico svg,.adv-slot .ico img{width:36px;height:36px}'+
      '.adv-slot small{font-size:10.5px;color:#9fb3c8;max-width:68px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}.adv-ph{display:inline-flex;color:#6f8399}.adv-ph svg{width:26px;height:26px;fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}'+
      '.adv-sts{display:grid;grid-template-columns:1fr 1fr;gap:4px 14px;margin-top:10px;padding-top:10px;border-top:1px solid #ffffff18}.adv-st{display:flex;align-items:center;gap:7px;font-size:13px;padding:3px 0;border-bottom:1px solid #ffffff0d}.adv-st .ic{color:#d4af5f}.adv-st .ic svg{width:17px;height:17px}.adv-st span{flex:1;color:#aebccb}.adv-st b{color:#f3e8ce}'+
      '.adv-bh{display:flex;align-items:center;justify-content:space-between;gap:8px;margin-bottom:8px}.adv-bh h3{margin:0;font-size:16px;color:#ffe49c}'+
      '.gtabs{display:flex;flex-wrap:nowrap;gap:4px;margin-bottom:8px}.gtab{flex:1 1 0;min-width:0;height:32px;padding:0 4px;border-radius:8px;border:1px solid #3c5166;background:#0d1620;color:#cfd9e4;font-size:12.5px;font-weight:700;cursor:pointer;display:inline-flex;align-items:center;justify-content:center}.gtab .ic svg{width:18px;height:18px}.gtab.on{border-color:#d4af5f;background:#d4af5f22;color:#ffe49c}.gtab[data-advtab="all"]{flex:0 0 40px}'+
      '.gdetail .ic{line-height:0}.gdetail .foot,.gdetail .cmp-r span{line-height:1.2}.gdetail .foot span{position:relative;top:0}'+
      '.ggrid{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:6px;max-height:300px;overflow:auto;padding:2px}.ggrid .sq{aspect-ratio:1;width:100%}.ggrid .sq.on{outline:2px solid #ffe49c;outline-offset:1px}'+
      '.gdetail{margin-top:10px;padding:10px;border:1px solid #ffffff1c;border-radius:12px;background:#0b121b}.gdetail .cmp-r{display:flex;gap:6px;align-items:center;padding:4px 0;border-top:1px solid #ffffff14;font-size:13.5px}.gdetail .cmp-r span{flex:1;display:flex;gap:6px;align-items:center}.gdetail .cmp-r .ic svg{width:16px;height:16px}'+
      '.gdetail .cmpsec{margin-top:9px;padding-top:7px;border-top:1px solid #ffffff18}.gdetail .cmpsec small{display:block;font-size:12px;color:#9fb3c8;margin:0 0 3px}.gbtns{display:flex;flex-wrap:wrap;gap:8px;margin-top:12px}.adv-empty{margin:0;color:#9fb3c8;font-size:13px}';
    document.head.appendChild(st5);
    /*s18*/
    (function(){
      var S=function(p){return '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">'+p+'</svg>'};
      var I={
        dmg:S('<path d="M19 5l-9 9"/><path d="M19 5h-4M19 5v4"/><path d="M8 12l4 4"/><path d="M10 14l-5 5"/>'),
        magic:S('<circle cx="12" cy="12" r="4"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3M5 5l2 2M17 17l2 2M19 5l-2 2M7 17l-2 2"/>'),
        armor:S('<path d="M12 2.5l8 4.5v10l-8 4.5-8-4.5V7z"/><path d="M12 8v8M8.5 12h7"/>'),
        hp:S('<path d="M12 20s-7-4.5-7-10a4 4 0 0 1 7-2.5A4 4 0 0 1 19 10c0 5.5-7 10-7 10z"/>'),
        speed:S('<path d="M5 6l6 6-6 6"/><path d="M12 6l6 6-6 6"/>'),
        crit:S('<circle cx="12" cy="12" r="7"/><path d="M12 2v6M12 16v6M2 12h6M16 12h6"/>'),
        haste:S('<path d="M20 12a8 8 0 1 1-3-6.2"/><path d="M20 4v4h-4"/><path d="M12 8v4l3 2"/>'),
        pen:S('<path d="M3 12h14"/><path d="M13 7l5 5-5 5"/><path d="M20 6v12"/>'),
        mana:S('<path d="M12 3s6 6.5 6 11a6 6 0 0 1-12 0c0-4.5 6-11 6-11z"/>')
      };
      function pick(n){
        n=String(n||'').toLowerCase();
        if(/crit/.test(n))return I.crit;
        if(/haste|cooldown/.test(n))return I.haste;
        if(/penetr|leth|pierce/.test(n))return I.pen;
        if(/magic|spell|arcane|\bap\b|^ap/.test(n))return I.magic;
        if(/speed|move|agil/.test(n))return I.speed;
        if(/armou?r|defen|resist|shield/.test(n))return I.armor;
        if(/health|\bhp\b|^hp|life|vital/.test(n))return I.hp;
        if(/mana|energy|^mp\b/.test(n))return I.mana;
        if(/damage|attack|\batk\b|phys|power|strength|^str/.test(n))return I.dmg;
        return null;
      }
      function wrap(){
        var o=window.__statIcon;
        if(o&&o.__s18)return;
        var f=function(n){var r=pick(n);return r||(o?o(n):'')};
        f.__s18=1;
        window.__statIcon=f;
      }
      wrap();
      window.addEventListener('DOMContentLoaded',wrap);
      window.addEventListener('load',wrap);
      setTimeout(wrap,800);
      var st5=document.createElement('style');
      var K='html body:not(.s18x) :is(#rpg-item-tooltip-v2,#cmp-tip)';
      st5.textContent=
        K+' .stats{display:flex;flex-direction:column;gap:3px;margin-top:10px;padding-top:8px;border-top:1px solid #ffffff18}'+
        K+' .st{display:flex;align-items:center;gap:8px;padding:1px 0;border:0;background:none;border-radius:0}'+
        K+' .st .ic svg{width:18px;height:18px}'+
        K+' .st .tx{display:flex;flex-direction:row;align-items:baseline;gap:6px;flex-wrap:wrap}'+
        K+' .st b{order:-1;font-size:15px;font-weight:700;color:var(--c)}'+
        K+' .st em{font-size:14px;color:#e8dfca}';
      document.head.appendChild(st5);
    })();
    /*s19*/
    (function(){
      var key=function(t){
        t=String(t||'').toLowerCase();
        if(/speed/.test(t))return 'spd';
        if(/crit/.test(t))return /dmg|damage|mult/.test(t)?'cdmg':'crit';
        if(/shield|\bsh\b/.test(t))return 'sh';
        if(/health|\bhp\b/.test(t))return 'hp';
        if(/def|armou?r/.test(t))return 'def';
        if(/attack|damage|power|\batk\b|phys/.test(t))return 'atk';
        return t;
      };
      window.__rpgMerge=function(card,rows){
        if(!rows)return card;
        var a=document.createElement('div'),b=document.createElement('div');
        a.innerHTML=card;b.innerHTML=rows;
        var chips={};
        [].forEach.call(a.querySelectorAll('.st'),function(c){
          var e=c.querySelector('em');var k=key(e?e.textContent:c.textContent);
          if(!chips[k])chips[k]=c;
        });
        [].forEach.call(b.querySelectorAll('.cmp-r'),function(r){
          var txt=r.textContent.replace(/\s+/g,' ').trim();
          var m=/^(.*?)\s*([\u25B2\u25BC\u25B3\u25BD\u2191\u2193][\s\S]*)$/.exec(txt);
          var up;
          if(m){up=/[\u25B2\u25B3\u2191]/.test(m[2].charAt(0));}
          else{m=/^(.*?)\s*([+\-\u2212]\s*[\d.][\s\S]*)$/.exec(txt);if(!m)return;up=m[2].charAt(0)==='+';}
          var k=key(m[1]),c=chips[k];
          if(!c){
            var box=a.querySelector('.stats');
            if(!box){box=document.createElement('div');box.className='stats';a.appendChild(box);}
            c=document.createElement('div');c.className='st';c.style.setProperty('--c','#9fb3c8');
            var ic=document.createElement('i');ic.className='ic';ic.innerHTML=window.__statIcon?window.__statIcon(m[1]):'';
            var tx=document.createElement('div');tx.className='tx';
            var em=document.createElement('em');em.textContent=m[1];
            var bb=document.createElement('b');bb.textContent='0';
            tx.appendChild(em);tx.appendChild(bb);c.appendChild(ic);c.appendChild(tx);
            box.appendChild(c);chips[k]=c;
          }
          var s=document.createElement('span');s.className='dlt '+(up?'up':'dn');s.textContent=m[2];
          c.appendChild(s);
        });
        return a.innerHTML;
      };
      var st6=document.createElement('style');
      var K='html body:not(.s18x) :is(#rpg-item-tooltip-v2,#cmp-tip)';
      st6.textContent=
        K+' .eqrow{grid-template-columns:1.1fr 1fr 1fr}'+
        K+' .st .dlt{margin-left:auto;padding-left:10px;font-size:14px;font-weight:700;white-space:nowrap}'+
        K+' .st .dlt.up{color:#5fe08a}'+K+' .st .dlt.dn{color:#ff7a6a}';
      document.head.appendChild(st6);
    })();
    /*s21*/
    window.__gearDesc=function(id){
      var it=gearOf(id);if(!it)return '';
      try{if(typeof desc==='function'){var t=desc(it);if(t)return t}}catch(e){}
      var P=[['ATK',['atk','attack','dmg','damage']],['DEF',['def','defense','armor']],['HP',['hp','health']],['SH',['sh','shield']],['CRIT',['crit']]],o=[];
      P.forEach(function(p){for(var i=0;i<p[1].length;i++){var v=it[p[1][i]];if(typeof v==='number'&&v){o.push(p[0]+' +'+(p[0]==='CRIT'&&v<1?Math.round(v*100):v)+(p[0]==='CRIT'?'%':''));break}}});
      return o.join(' \u00B7 ');
    };
    window.__gearCmpRows=function(id){
      var it=gearOf(id);if(!it||eqId(it.c)===id)return '';
      var a=read(),b=withGear(it.c,id);
      return STATS.map(function(s,i){var d=delta(b[i]-a[i],s[2],s[3]);return d?'<div class="cmp-r"><span>'+s[0]+'</span>'+d+'</div>':''}).join('');
    };
    (function(){
      var m0=window.__rpgMerge;
      if(!m0||m0.__s21)return;
      var f=function(card,rows){
        var h=m0(card,rows),a=document.createElement('div');a.innerHTML=h;
        var st=a.querySelector('.stats'),mo=a.querySelector('.more');
        if(st&&mo&&(st.compareDocumentPosition(mo)&2)){a.insertBefore(st,mo);return a.innerHTML}
        return h;
      };
      f.__s21=1;window.__rpgMerge=f;
    })();
    document.addEventListener('dblclick',function(e){
      var t=e.target;if(!t||!t.closest||typeof S==='undefined'||S.tab!=='adv'||!document.querySelector('#pane .adv2'))return;
      var g=t.closest('#pane .gq');if(!g)return;
      var id=g.getAttribute('data-i');if(!id)return;
      var it=gearOf(id);if(!it||eqId(it.c)===id)return;
      e.preventDefault();ast.id=id;advAct('equip');
    },true);
    (function(){
      var T=':is(#rpg-item-tooltip-v2,#cmp-tip)',G=':is(#pane .gdetail)';
      [].slice.call(document.head.querySelectorAll('style')).forEach(function(s){
        var x=s.textContent||'';
        if(x.indexOf('html body:not(.s18x) '+T)<0||x.indexOf('.gdetail')>=0)return;
        var c=document.createElement('style');c.textContent=x.split(T).join(G);document.head.appendChild(c);
      });
      var K='html body:not(.s18x) :is(#rpg-item-tooltip-v2,#cmp-tip,#pane .gdetail)';
      var st7=document.createElement('style');
      st7.textContent=
        K+' .head{align-items:flex-start}'+
        K+' .hr{display:flex;flex-direction:column;align-items:flex-end;gap:5px;flex:0 0 auto}'+
        K+' .bd{display:flex;gap:5px;align-items:center;flex-wrap:wrap;justify-content:flex-end}'+
        K+' .cls{font-size:12px;font-weight:700;border:1px solid #ffffff44;border-radius:6px;padding:2px 8px;color:#d7e3ef;white-space:nowrap}'+
        K+' .cls.bad{color:#ff8a7a;border-color:#ff7468aa}'+
        K+' .pr{display:flex;align-items:center;gap:5px;color:#d7bd82;font-size:12.5px;white-space:nowrap}'+K+' .pr .ic svg{width:15px;height:15px}'+
        K+' .more{margin-top:9px;padding-top:7px;border-top:1px solid #ffffff18}'+
        K+' .more .desc{margin:0;font-size:12.5px;color:#cdbf9f}'+
        K+' .mini{display:flex;flex-wrap:wrap;gap:6px;margin-top:7px}'+
        K+' .mi{display:inline-flex;align-items:center;gap:5px;padding:2px 8px;border:1px solid #ffffff22;border-radius:999px;font-size:12px;color:#d4af5f;background:#ffffff08}'+
        K+' .mi .ic{line-height:0}'+K+' .mi .ic svg{width:14px;height:14px}'+
        K+' .more .note{margin-top:7px}'+
        '#pane .gtabs{gap:5px;margin-bottom:10px}'+
        '#pane .gtab{height:36px;border-radius:9px}'+
        '#pane .gtab .ic{display:inline-flex;align-items:center;justify-content:center;width:22px;height:22px;line-height:0}'+
        '#pane .gtab .ic svg{width:20px;height:20px}'+
        '#pane .gtab[data-advtab="all"]{flex:0 0 46px}'+
        '#pane .ggrid{gap:8px;padding:4px;max-height:330px}'+
        '#pane .ggrid .sq{border-radius:10px}';
      document.head.appendChild(st7);
    })();
    /*s22*/
    (function(){
      var st8=document.createElement('style');
      st8.textContent=
        '#pane .adv2{width:min(1380px,calc(100vw - 470px));max-width:none;position:relative;left:50%;transform:translateX(-50%);grid-template-columns:minmax(0,430px) minmax(0,1fr)}'+
        '#pane .adv-right{display:grid;grid-template-columns:minmax(0,1fr) 340px;grid-template-areas:"bh dt" "tabs dt" "grid dt";column-gap:14px;align-items:start}'+
        '#pane .adv-right .adv-bh{grid-area:bh}#pane .adv-right .gtabs{grid-area:tabs}#pane .adv-right .ggrid{grid-area:grid}'+
        '#pane .adv-right .gdetail{grid-area:dt;margin:0;position:sticky;top:12px;align-self:start}'+
        '#pane .ggrid{grid-template-columns:repeat(7,minmax(0,1fr));max-height:min(520px,calc(100vh - 320px))}'+
        '#pane .gdetail .gbtns .btn{flex:1 1 auto}'+
        '@media(max-width:1250px){#pane .adv2{width:auto;left:0;transform:none;grid-template-columns:minmax(0,420px) minmax(0,1fr)}'+
          '#pane .adv-right{display:block}#pane .adv-right .gdetail{margin-top:10px;position:static}#pane .ggrid{grid-template-columns:repeat(6,minmax(0,1fr));max-height:300px}}'+
        '@media(max-width:860px){#pane .adv2{grid-template-columns:1fr}}';
      document.head.appendChild(st8);
    })();
    (function(){
      var map=null,q=[],tm=0;
      function build(){map={};IT.forEach(function(i){try{var c=rcol(i.id);if(i.n&&c)map[String(i.n).trim()]=c}catch(e){}})}
      function paint(root){
        if(!root||root.nodeType!==1||!root.querySelectorAll)return;
        if(!map)build();
        var els=[root].concat([].slice.call(root.querySelectorAll('*')));
        for(var i=0;i<els.length;i++){
          var e=els[i];
          if(e.children.length)continue;
          var t=e.textContent;if(!t||t.length>40)continue;
          var c=map[t.trim()];
          if(c&&e.__rc!==c){e.style.color=c;e.__rc=c}
        }
      }
      function run(){
        tm=0;var a=q;q=[];
        try{a.forEach(paint)}catch(e){}
      }
      try{
        new MutationObserver(function(ms){
          ms.forEach(function(m){[].forEach.call(m.addedNodes,function(n){
            if(n.nodeType===1)q.push(n);else if(n.nodeType===3&&n.parentNode&&n.parentNode.nodeType===1)q.push(n.parentNode);
          })});
          if(q.length&&!tm)tm=setTimeout(run,80);
        }).observe(document.body,{childList:true,subtree:true});
        q.push(document.body);tm=setTimeout(run,300);
      }catch(e){}
    })();
    /*s23*/
    window.__reqMarks=function(id){
      try{
        var r=window.__rpgGearReq&&window.__rpgGearReq(id);if(!r)return '';
        var cn=safe(function(){return CLS[S.cls].n},''),cl=String(r.classes||'');
        var badC=r.bad||(cl&&!/all/i.test(cl)&&cn&&cl.toLowerCase().indexOf(cn.toLowerCase())<0);
        var lv=safe(function(){return L('combat')},0),badL=lv>0&&r.lvl>lv;
        return (badC?'<span class="rq rq-c" title="Your class cannot equip this">\u00D7</span>':'')
          +(badL?'<span class="rq rq-l" title="Requires level '+r.lvl+'">Lv '+r.lvl+'</span>':'');
      }catch(e){return ''}
    };
    (function(){
      var st9=document.createElement('style');
      st9.textContent=
        '#pane .ggrid .sq{position:relative}'+
        '#pane .gq .rq{position:absolute;z-index:2;line-height:1;font-weight:800;border-radius:999px;color:#fff;box-shadow:0 0 0 1px #0008}'+
        '#pane .gq .rq-c{top:3px;right:3px;width:16px;height:16px;display:flex;align-items:center;justify-content:center;font-size:13px;background:#c0392be6}'+
        '#pane .gq .rq-l{top:3px;left:3px;padding:2px 5px;font-size:10px;background:#b9770ee6}';
      document.head.appendChild(st9);
    })();
    /*s24*/
    (function(){
      /*rsk-slimebg-v1*/var BGS={'Slime Cave':'RPG_Pixel_Art_Assets/backgrounds/slime_cave_bg.webp'};
      var AX=.508,AY=.638,IW=1672,IH=941;
      var cur='',bgEl=null,bot=null,saved=[],lastPos='',busy=0;
      var st10=document.createElement('style');
      st10.textContent=[
        '#rpg-bf-bg{position:fixed;left:0;top:0;right:0;bottom:0;z-index:-1;display:none;background-repeat:no-repeat;background-color:#050a14}',
        '#rpg-bf-bg:after{content:"";position:absolute;left:0;top:0;right:0;bottom:0;background:radial-gradient(ellipse at 50% 58%,rgba(0,0,0,0) 52%,rgba(2,6,16,.62) 100%)}',
        'body.rpg-bf #rpg-bf-bg{display:block}',
        'body.rpg-bf #stg{background:transparent!important;border-color:transparent!important;box-shadow:none!important}',
        'body.rpg-bf #stg:before,body.rpg-bf #stg:after{background:none!important}',
        'body.rpg-bf .bf-hide{visibility:hidden!important}',
        'body.rpg-bf #pane{padding-bottom:175px}',
        'body.rpg-bf .rcp-hs{display:none!important}',
        'body.rpg-bf .rcp .rcp-win,body.rpg-bf #rcp-bottom .rcp-win{flex-grow:1;visibility:visible!important;pointer-events:auto}',
        'body.rpg-bf .rcp .rcp-win .rcp-body,body.rpg-bf #rcp-bottom .rcp-body{transform:none!important;opacity:1!important}',
        'body.rpg-bf .rcp-body{background:linear-gradient(rgba(14,28,58,.88),rgba(6,13,28,.9));border:2px solid #d4a94a;border-radius:10px;box-shadow:0 0 0 1px #2a1d06,inset 0 0 0 1px rgba(248,217,155,.28),0 8px 26px rgba(0,0,0,.6)}',
        'body.rpg-bf .rcp-head{margin:0 10px;padding:8px 2px 6px;border-bottom:1px solid rgba(212,169,74,.4);color:#ffe3a0;font:700 14px Georgia,serif;letter-spacing:1.2px;text-transform:uppercase}',
        '#rcp-stats{display:none}',
        'body.rpg-bf #rcp-l #rcp-stats{display:flex;flex:0 0 auto!important;margin-bottom:8px}',
        '#rcp-bottom{position:fixed;z-index:86;display:none;pointer-events:none}',
        'body.rpg-bf #rcp-bottom{display:block}',
        '#rcp-bottom .rcp-win{height:100%;display:block;overflow:hidden;font:12px/1.35 system-ui,"Segoe UI",Arial,sans-serif;color:#e8f3ff}',
        '.bf-st{display:grid;grid-template-columns:1fr 1fr;gap:4px 14px;padding:8px 12px 10px;font-size:12.5px}',
        '.bf-st div{display:flex;justify-content:space-between;gap:8px}.bf-st span{color:#9fb6cc}.bf-st b{color:#fff7df}'
      ].join('\n');
      document.head.appendChild(st10);
      document.addEventListener('click',function(e){
        var b=e.target&&e.target.closest?e.target.closest('[data-a="dgin"]'):null;
        if(b)window.__rpgDgIn=b.getAttribute('data-i');
      },true);

      function dgName(){
        try{
          if(typeof S==='undefined'||S.tab!=='fight'||!S.dg||typeof DG==='undefined')return '';
          var v=S.dg,id=(v&&typeof v==='object')?(v.id||v.d||v.dg||v.k||v.key):v;
          var d=DG.find(function(x){return x.id===id||x.n===id});
          if(d)return d.n;
          d=DG.find(function(x){return x.id===window.__rpgDgIn});
          if(d)return d.n;
          var js=JSON.stringify(v);
          d=DG.find(function(x){return BGS[x.n]&&js.indexOf('"'+x.id+'"')>=0});
          if(d)return d.n;
          var p=document.getElementById('pane');
          if(p&&/Slime Cave/.test(p.textContent))return 'Slime Cave';
        }catch(e){}
        return '';
      }
      function clearBackdrops(){
        var n=document.getElementById('pane');
        while(n&&n!==document.body&&n!==document.documentElement){
          if(!n.__bf){
            var cs=getComputedStyle(n),c=cs.backgroundColor;
            if(cs.backgroundImage!=='none'||(c&&c!=='rgba(0, 0, 0, 0)'&&c!=='transparent')){
              n.__bf=[n.style.getPropertyValue('background'),n.style.getPropertyPriority('background')];
              n.style.setProperty('background','transparent','important');saved.push(n);
            }
          }
          n=n.parentElement;
        }
      }
      function restoreBackdrops(){
        saved.forEach(function(n){
          if(n.__bf&&n.__bf[0])n.style.setProperty('background',n.__bf[0],n.__bf[1]);else n.style.removeProperty('background');
          n.__bf=null;
        });
        saved=[];
      }
      function hideStageArt(){
        var s=document.getElementById('stg');if(!s)return;
        var sr=s.getBoundingClientRect();if(sr.width<50||sr.height<50)return;
        [].forEach.call(s.querySelectorAll('*'),function(e){
          if(e.__bfh)return;e.__bfh=1;
          var r=e.getBoundingClientRect();
          if(r.width<sr.width*.9||r.height<sr.height*.9)return;
          var tag=e.tagName.toLowerCase();
          if(tag==='svg'||tag==='img'){if(!e.textContent.trim()&&!e.querySelector('button'))e.classList.add('bf-hide');return}
          if(e.textContent.trim()||e.querySelector('button,img,canvas'))return;
          if(getComputedStyle(e).backgroundImage!=='none')e.style.setProperty('background-image','none','important');
        });
      }
      function place(){
        var W=innerWidth,H=innerHeight,s=Math.max(W/IW,H/IH)*1.12,w=IW*s,h=IH*s,tx=W/2,ty=H*.55;
        var st=document.getElementById('stg'),pn=document.getElementById('pane'),r;
        if(st&&(r=st.getBoundingClientRect()).width>50){tx=r.left+r.width/2;ty=r.top+(window.scrollY||0)+r.height*.66}
        else if(pn&&(r=pn.getBoundingClientRect()).width>50){tx=r.left+r.width/2}
        var ox=Math.min(0,Math.max(W-w,tx-AX*w)),oy=Math.min(0,Math.max(H-h,ty-AY*h));
        var k=Math.round(w)+'|'+Math.round(ox)+'|'+Math.round(oy);
        if(k===lastPos)return;lastPos=k;
        bgEl.style.backgroundSize=Math.round(w)+'px '+Math.round(h)+'px';
        bgEl.style.backgroundPosition=Math.round(ox)+'px '+Math.round(oy)+'px';
      }
      /*rsk-aim-v1*/
      var AIM_DX=.0237,AIM_DY=.0146,feet={},mids={},aimObs=null;function midFrac(el){var im=el.querySelector('image,img'),src=im&&(im.getAttribute('href')||im.getAttribute('src'));footFrac(el);return(src&&mids[src]!==undefined)?mids[src]:.5}
      function footFrac(el){
        var im=el.querySelector('image,img'),src=im&&(im.getAttribute('href')||im.getAttribute('src'));
        if(!src||src.indexOf('data:')!==0)return 1;
        if(feet[src]!==undefined)return feet[src];
        feet[src]=1;
        var i=new Image();
        i.onload=function(){
          try{
            var c=document.createElement('canvas'),w=c.width=i.naturalWidth,h=c.height=i.naturalHeight,x=c.getContext('2d');
            x.drawImage(i,0,0);var d=x.getImageData(0,0,w,h).data,y,k,n;
            for(y=h-1;y>0;y--){for(k=0,n=0;k<w;k++)if(d[(y*w+k)*4+3]>60)n++;if(n>w*.04)break}
            var side=Math.max(w,h);var y0,k0,n0;for(y0=0;y0<h-1;y0++){for(k0=0,n0=0;k0<w;k0++)if(d[(y0*w+k0)*4+3]>60)n0++;if(n0>w*.04)break}feet[src]=((side-h)/2+y+1)/side;mids[src]=(((side-h)/2+y0)/side+feet[src])/2;aim();
          }catch(e){}
        };
        i.src=src;return 1;
      }
      /*rsk-hudpos-v1*/function rskBars(){var st=document.getElementById('stg'),el=document.getElementById('eo'),pn=document.getElementById('pane');if(!st||!el||!pn)return;var sty=st.style,on=document.body.classList.contains('rpg-bf')&&innerWidth>=901&&st.querySelector('#ehp');if(!on){if(sty.getPropertyValue('--rsk-mx')){sty.removeProperty('--rsk-mx');sty.removeProperty('--rsk-mt');sty.removeProperty('--rsk-mw')}return}var z=parseFloat(getComputedStyle(pn).zoom)||1,sr=st.getBoundingClientRect(),er=el.getBoundingClientRect();if(!er.width)return;var tf=Math.max(0,Math.min(.7,2*midFrac(el)-footFrac(el))),mx=Math.round((er.left+er.width/2-sr.left)/z)+'px',mt=Math.round((er.top+er.height*tf-sr.top)/z)+'px',mw=Math.round(Math.max(150,Math.min(260,er.width/z*1.25)))+'px';if(sty.getPropertyValue('--rsk-mx')!==mx)sty.setProperty('--rsk-mx',mx);if(sty.getPropertyValue('--rsk-mt')!==mt)sty.setProperty('--rsk-mt',mt);if(sty.getPropertyValue('--rsk-mw')!==mw)sty.setProperty('--rsk-mw',mw)}setInterval(rskBars,200);function aim(){rune();dock();
        var st=document.getElementById('stg'),el=document.getElementById('eo');
        if(!el)return;
        if(!st||!bgEl||!document.body.classList.contains('rpg-bf')||innerWidth<901){el.style.translate='';return}
        var size=parseFloat(bgEl.style.backgroundSize),pos=(bgEl.style.backgroundPosition||'').split(' ');
        var w=size,h=size*IH/IW,cx=parseFloat(pos[0])+AX*w,cy=parseFloat(pos[1])+AY*h;
        if(!isFinite(cx)||!isFinite(cy))return;
        var x=0,y=0,n=el;
        while(n&&n!==st){x+=n.offsetLeft;y+=n.offsetTop;n=n.offsetParent}
        if(!n)return;
        var pz=document.getElementById('pane'),z=pz?(parseFloat(getComputedStyle(pz).zoom)||1):1;var sr=st.getBoundingClientRect(),top=sr.top+(st.clientTop+y)*z,left=sr.left+(st.clientLeft+x)*z;
        var dx=(cx+w*AIM_DX-(left+el.offsetWidth*z/2))/z,dy=(cy+w*AIM_DY-(top+el.offsetHeight*footFrac(el)*z))/z;var dy0=dy;
        var ab=st.querySelector('.v4ab');
        if(ab){var a=ab.getBoundingClientRect(),l=left+dx*z,r=l+el.offsetWidth*z,p=ab.parentElement.getBoundingClientRect();
          if(r>p.left&&l<p.right)dy=Math.min(dy,(a.top-4-(top+el.offsetHeight*footFrac(el)*z))/z)}
        var hp=st.querySelector('#ehp');
        if(hp){var b=hp.parentElement.parentElement.nextElementSibling||hp.parentElement;
          }
        var t=Math.round(dx)+'px '+Math.round(dy)+'px';
        if(el.style.translate!==t)el.style.translate=t;if(hp){var fy=cy+w*AIM_DY+(dy-dy0)*z;rskCircle(cx+w*AIM_DX,fy,w);entrance(el,cx+w*AIM_DX,fy,w)}else rskCircle(0,0,0);
        if(!hp)[].forEach.call(st.querySelectorAll('.tip'),function(q){if(q.style.translate!==t)q.style.translate=t});rskBars();
        if(!aimObs){var pn=document.getElementById('pane');if(pn){aimObs=new MutationObserver(aim);aimObs.observe(pn,{childList:true,subtree:true})}}
      }
      /*rsk-entrance-v2*/
      var lastFoe=null,SUMMON_MS=700,BUB='140,225,255';/*rsk-summon-v3*/
      /*rsk-fx-v1*/
(function(){if(document.getElementById('rsk-fx-css'))return;var s=document.createElement('style');s.id='rsk-fx-css';
s.textContent='.rsk-fx{position:absolute;left:0;top:0;width:100%;height:100%;pointer-events:none;container-type:size;overflow:visible}'
+'.rsk-fr{position:absolute;font-style:normal;font-size:clamp(10px,10cqh,20px);line-height:1;color:rgba(var(--fx),.95);text-shadow:0 0 6px rgba(var(--fx),.9),0 0 14px rgba(var(--fx),.5);font-family:Segoe UI Historic,Noto Sans Runic,Segoe UI Symbol,serif;opacity:0;animation:rskRuneUp 9s ease-in-out infinite}'
+'@keyframes rskRuneUp{0%{opacity:0;transform:translateY(0) scale(.8)}18%{opacity:.9}70%{opacity:.5}100%{opacity:0;transform:translateY(-95cqh) scale(1.1)}}'
+'.rsk-fm{position:absolute;bottom:25%;width:4px;height:4px;border-radius:50%;background:rgba(var(--fx),.95);box-shadow:0 0 6px 2px rgba(var(--fx),.6);opacity:0;animation:rskManaUp 6s ease-in-out infinite}'
+'@keyframes rskManaUp{0%{opacity:0;transform:translate(0,0)}20%{opacity:.9}100%{opacity:0;transform:translate(6px,-70cqh)}}';
document.head.appendChild(s)})();
function rskFxRgb(f){var n=String((f&&(f.name||f.n||(f.foe&&f.foe.name)||f.id))||'').toLowerCase();
 if(/acid/.test(n))return '140,255,90';
 if(/frost|ice|frozen/.test(n))return '170,235,255';
 if(/magma|cinder|ember|dragon|infernal|fire|flame/.test(n))return '255,140,60';
 if(/void|lich|shadow|ghost|banshee|crown|imp/.test(n))return '185,115,255';
 if(/thorn|wolf|bramble|guardian|goblin|forest/.test(n))return '120,230,130';
 return '110,200,255'}
function rskFxHtml(){var R=['\u16A0','\u16A2','\u16A6','\u16B1','\u16B7','\u16C9'],h='<div class="rsk-fx" style="--fx:'+rskFxRgb(lastFoe)+'">',i;
 for(i=0;i<6;i++)h+='<i class="rsk-fr" style="left:'+(14+i*14.5)+'%;bottom:'+(18+(i%3)*8)+'%;animation-delay:-'+(i*1.5).toFixed(1)+'s">'+R[i]+'</i>';
 for(i=0;i<10;i++)h+='<b class="rsk-fm" style="left:'+(10+((i*37)%80))+'%;animation-delay:-'+(i*0.9).toFixed(1)+'s;animation-duration:'+(5+(i%4))+'s"></b>';
 return h+'</div>'}
function rskFxTint(f){var c=rskFxRgb(f),a=document.querySelectorAll('.rsk-fx'),i;for(i=0;i<a.length;i++)a[i].style.setProperty('--fx',c)}
function rskRuneSvg(){
        var sh=['M-3 -6L0 6M3 -6L0 6M-3 0H3','M-4 -6V6M-4 -6L4 0L-4 2','M0 -6V6M-4 -2L0 -6L4 -2','M-4 -6L4 6M4 -6L-4 6','M-4 6V-6L4 6V-6','M-3 -6H3L-3 6H3'],i,P='',t1='',t2='',a;
        for(i=0;i<12;i++)P+='<path d="'+sh[i%6]+'" transform="rotate('+(i*30)+' 100 100) translate(100 24)"/>';
        for(i=0;i<3;i++){a=(-90+i*120)*Math.PI/180;t1+=(100+58*Math.cos(a)).toFixed(1)+','+(100+58*Math.sin(a)).toFixed(1)+' ';
          a=(90+i*120)*Math.PI/180;t2+=(100+58*Math.cos(a)).toFixed(1)+','+(100+58*Math.sin(a)).toFixed(1)+' '}
        return '<svg viewBox="0 0 200 200" preserveAspectRatio="none" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg">'+
          '<defs><radialGradient id="rscg" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#6fd0ff" stop-opacity=".6"/><stop offset=".72" stop-color="#2f84ff" stop-opacity=".4"/><stop offset="1" stop-color="#1f5bff" stop-opacity=".06"/></radialGradient></defs>'+
          '<circle cx="100" cy="100" r="98" fill="url(#rscg)"/>'+
          '<g fill="none" stroke-linecap="round" stroke-linejoin="round">'+
          '<circle class="rsk-rg" cx="100" cy="100" r="96" stroke-width="4" stroke="#6fd0ff"/><circle class="rsk-rg" cx="100" cy="100" r="88" stroke-width="2" stroke="#3d9bff"/>'+
          '<g class="rsk-s1" stroke-width="3.4" stroke="#d6f2ff">'+P+'</g>'+
          '<circle class="rsk-rg" cx="100" cy="100" r="64" stroke-width="2.4" stroke-dasharray="6 6" stroke="#58b8ff"/>'+
          '<g class="rsk-s2" stroke-width="2.8" stroke="#a8e2ff"><polygon points="'+t1+'"/><polygon points="'+t2+'"/></g>'+
          '<circle class="rsk-rg" cx="100" cy="100" r="11" stroke-width="3" stroke="#e8f8ff"/></g></svg>'+rskFxHtml();
      }
      var rscSt=document.createElement('style');
      rscSt.textContent='.rsk-rc{position:absolute;pointer-events:none;z-index:1;animation:rskGlow 2.6s ease-in-out infinite alternate}.rsk-rc:before{content:"";position:absolute;left:-14%;right:-14%;top:-40%;bottom:-40%;border-radius:50%;background:radial-gradient(closest-side,rgba(90,190,255,.4),rgba(40,130,255,.14) 55%,rgba(30,110,255,0));animation:rskHalo 2.6s ease-in-out infinite alternate}.rsk-rc svg{display:block;position:relative}.rsk-s1,.rsk-s2,.rsk-rg{animation:rskRune 2.6s ease-in-out infinite alternate}.rsk-s1{animation-delay:-2.6s}@keyframes rskRune{from{stroke-opacity:.7}to{stroke-opacity:1}}@keyframes rskHalo{from{opacity:.25}to{opacity:.6}}@keyframes rskGlow{from{opacity:.78;filter:drop-shadow(0 0 3px rgba(60,160,255,.45)) brightness(.88)}to{opacity:1;filter:drop-shadow(0 0 8px rgba(110,200,255,.85)) drop-shadow(0 0 18px rgba(50,150,255,.5)) brightness(1.15)}}#rsk-mn{position:absolute;pointer-events:none;z-index:1;mix-blend-mode:screen}#rsk-mn i{position:absolute;display:block;border-radius:50%;opacity:0;background:radial-gradient(circle,#fff 0,rgba(150,215,255,.85) 40%,rgba(150,215,255,0) 100%);animation:rskMana var(--d) ease-in-out var(--dl) infinite}@keyframes rskMana{0%{opacity:0;transform:translate(0,0) scale(.6)}18%{opacity:var(--o)}70%{opacity:calc(var(--o)*.6)}100%{opacity:0;transform:translate(var(--dx),calc(var(--u)*var(--r)*-1)) scale(.3)}}@media (prefers-reduced-motion:reduce){.rsk-rc,.rsk-rc:before,.rsk-s1,.rsk-s2,.rsk-rg{animation:none}#rsk-mn{display:none}}';
      document.head.appendChild(rscSt);
/*rsk-summon-v4*/
      function rskMana(){
        var m=document.getElementById('rsk-mn');
        if(m){if(m.parentNode!==bgEl)bgEl.appendChild(m);return m}
        m=document.createElement('div');m.id='rsk-mn';
        for(var i=0;i<22;i++){
          var d=document.createElement('i'),sz=2+Math.random()*2.6;
          d.style.cssText='left:'+(6+Math.random()*88)+'%;top:'+(35+Math.random()*60)+'%;width:'+sz+'px;height:'+sz+'px;'+
            '--d:'+(3.8+Math.random()*3.6).toFixed(2)+'s;--dl:-'+(Math.random()*6).toFixed(2)+'s;--dx:'+((Math.random()-.5)*28).toFixed(1)+'px;--r:'+(.05+Math.random()*.08).toFixed(3)+';--o:'+(.28+Math.random()*.27).toFixed(2);
          m.appendChild(d);
        }
        bgEl.appendChild(m);return m;
      }
      function rskCircle(cx,cy,w){
        var c=document.getElementById('rsk-rc'),m=document.getElementById('rsk-mn');
        if(!w||!bgEl){if(c)c.style.display='none';if(m)m.style.display='none';return}
        if(!c){c=document.createElement('div');c.id='rsk-rc';c.className='rsk-rc';c.innerHTML=rskRuneSvg();bgEl.appendChild(c)}
        else if(c.parentNode!==bgEl)bgEl.appendChild(c);
        m=rskMana();
        var gw=w*.27,gh=gw*.3;
        c.style.display='block';c.style.left=(cx-gw/2)+'px';c.style.top=(cy-gh/2)+'px';c.style.width=gw+'px';c.style.height=gh+'px';
        m.style.display='block';m.style.left=(cx-gw*.55)+'px';m.style.top=(cy-gh*.9)+'px';m.style.width=(gw*1.1)+'px';m.style.height=(gh*1.5)+'px';m.style.setProperty('--u',w+'px');
      }
      function rskSummon(cx,cy,w){
        var gw=w*.27,gh=gw*.3;
        function E(css,kf,opt){var d=document.createElement('div');d.style.cssText='position:absolute;pointer-events:none;z-index:1;mix-blend-mode:screen;'+css;bgEl.appendChild(d);d.animate(kf,opt).onfinish=function(){d.remove()};return d}
        var c=document.getElementById('rsk-rc');
        if(c)c.animate([{transform:'scale(.5)'},{transform:'scale(1.08)',offset:.55},{transform:'scale(1)'}],{duration:700,easing:'ease-out'});
        E('left:'+(cx-gw*.55)+'px;top:'+(cy-gh*.55)+'px;width:'+(gw*1.1)+'px;height:'+(gh*1.1)+'px;border-radius:50%;background:radial-gradient(closest-side,#fff 0,rgba(170,225,255,.95) 30%,rgba(50,140,255,.5) 65%,rgba(50,140,255,0) 100%)',
          [{opacity:0,transform:'scale(.4)'},{opacity:1,transform:'scale(1)',offset:.35},{opacity:0,transform:'scale(1.25)'}],{duration:700,easing:'ease-out',fill:'forwards'});
        var pw=gw*.42,ph=w*.34;
        E('left:'+(cx-pw/2)+'px;top:'+(cy-ph)+'px;width:'+pw+'px;height:'+ph+'px;transform-origin:50% 100%;filter:blur(1.5px);-webkit-mask-image:linear-gradient(to right,transparent,#000 28%,#000 72%,transparent);mask-image:linear-gradient(to right,transparent,#000 28%,#000 72%,transparent);background:linear-gradient(to top,rgba(225,247,255,.95) 0,rgba(110,200,255,.65) 22%,rgba(50,140,255,.28) 62%,rgba(50,140,255,0) 100%)',
          [{opacity:0,transform:'scaleX(.3) scaleY(.04)'},{opacity:1,transform:'scaleX(1) scaleY(1)',offset:.3},{opacity:.85,transform:'scaleX(.9) scaleY(1.04)',offset:.62},{opacity:0,transform:'scaleX(.4) scaleY(1.1)'}],{duration:1100,easing:'ease-out',fill:'forwards'});
        E('left:'+(cx-pw*.17)+'px;top:'+(cy-ph*.9)+'px;width:'+(pw*.34)+'px;height:'+(ph*.9)+'px;transform-origin:50% 100%;filter:blur(1px);background:linear-gradient(to top,rgba(255,255,255,.95),rgba(200,238,255,.5) 40%,rgba(200,238,255,0))',
          [{opacity:0,transform:'scaleY(.05)'},{opacity:1,transform:'scaleY(1)',offset:.3},{opacity:0,transform:'scaleY(1.05)'}],{duration:900,easing:'ease-out',fill:'forwards'});
        [0,180].forEach(function(dl){
          E('left:'+(cx-gw*.25)+'px;top:'+(cy-gh*.25)+'px;width:'+(gw*.5)+'px;height:'+(gh*.5)+'px;border-radius:50%;border:3px solid rgba(140,215,255,.95);box-shadow:0 0 14px rgba(60,160,255,.9),inset 0 0 14px rgba(60,160,255,.6)',
            [{opacity:1,transform:'scale(.4)'},{opacity:0,transform:'scale(2.6)'}],{delay:dl,duration:900,easing:'ease-out',fill:'both'});
        });
        for(var i=0;i<16;i++){
          var sz=4+Math.random()*8,x0=(Math.random()-.5)*gw*.55,dx=(Math.random()-.5)*gw*.25,rise=ph*(.35+Math.random()*.6),dia=i%2;
          E('left:'+(cx+x0-sz/2)+'px;top:'+(cy-sz/2-Math.random()*gh*.3)+'px;width:'+sz+'px;height:'+(dia?sz*1.6:sz)+'px;opacity:0;'+
            (dia?'clip-path:polygon(50% 0,100% 50%,50% 100%,0 50%);background:linear-gradient(#fff,#58b8ff);':'border-radius:50%;background:radial-gradient(circle,#fff 0,rgba(110,200,255,.9) 45%,rgba(110,200,255,0) 100%);box-shadow:0 0 '+(sz*.8)+'px rgba(70,170,255,.8);'),
            [{opacity:0,transform:'translate(0,0) scale(.4)'},{opacity:1,transform:'translate(0,'+(-rise*.35)+'px) scale(1)',offset:.25},{opacity:0,transform:'translate('+dx+'px,'+(-rise)+'px) scale(.6)'}],
            {delay:150+Math.random()*500,duration:700+Math.random()*500,easing:'ease-out',fill:'both'});
        }
      }
      function bubbles(cx,cy,w){
        for(var i=0;i<12;i++){
          var b=document.createElement('div'),sz=5+Math.random()*9,
              x0=(Math.random()-.5)*w*.09,dx=(Math.random()-.5)*w*.05,rise=w*(.06+Math.random()*.07);
          b.style.cssText='position:absolute;pointer-events:none;border-radius:50%;z-index:2;mix-blend-mode:screen;'+
            'left:'+(cx+x0-sz/2)+'px;top:'+(cy-sz/2)+'px;width:'+sz+'px;height:'+sz+'px;opacity:0;'+
            'background:radial-gradient(circle at 35% 30%,#fff 0,rgba('+BUB+',.9) 35%,rgba('+BUB+',.25) 70%,rgba('+BUB+',0) 100%);'+
            'box-shadow:0 0 '+(sz*.8)+'px rgba('+BUB+',.7)';
          bgEl.appendChild(b);
          (function(b,dx,rise){
            b.animate([{opacity:0,transform:'translate(0,0) scale(.4)'},
              {opacity:1,transform:'translate(0,'+(-rise*.4)+'px) scale(1)',offset:.25},
              {opacity:0,transform:'translate('+dx+'px,'+(-rise)+'px) scale(.7)'}],
              {delay:150+Math.random()*450,duration:600+Math.random()*400,easing:'ease-out',fill:'both'}).onfinish=function(){b.remove()};
          })(b,dx,rise);
        }
      }
      function entrance(el,cx,cy,w){
        if(typeof fight==='undefined'||!fight||fight===lastFoe)return;
        lastFoe=fight;try{rskFxTint(fight)}catch(e){}
        if(!el.animate||(window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches))return;
        window.__rskSumm=performance.now()+SUMMON_MS;
        rskSummon(cx,cy,w);
        el.animate([{opacity:0,scale:'.55',filter:'brightness(4)'},{opacity:1,scale:'1.06',filter:'brightness(2)',offset:.65},
          {opacity:1,scale:'1',filter:'brightness(1)'}],{delay:300,duration:400,easing:'ease-out',fill:'backwards'});
        /*rsk-summon-v2*/
      }
      /*rsk-hud-v2*/
      /*rsk-fix-v1*/
      var RUNE='<svg class="rsk-rune" viewBox="0 0 120 170" width="104" height="147" xmlns="http://www.w3.org/2000/svg">'+
        '<defs><linearGradient id="rskst" x1="0" x2="1"><stop offset="0" stop-color="#5d667c"/><stop offset=".5" stop-color="#8c96ad"/><stop offset="1" stop-color="#4c546a"/></linearGradient>'+
        '<radialGradient id="rskrg" cx="50%" cy="45%" r="60%"><stop offset="0" stop-color="#bff3ff" stop-opacity=".65"/><stop offset="1" stop-color="#3a9bff" stop-opacity="0"/></radialGradient></defs>'+
        '<ellipse cx="60" cy="168" rx="54" ry="6" fill="rgba(5,14,30,.55)"/>'+
        '<rect x="20" y="150" width="80" height="20" rx="3" fill="#464d62" stroke="#2b3142" stroke-width="2"/>'+
        '<path d="M33 150 L40 100 H80 L87 150 Z" fill="url(#rskst)" stroke="#2b3142" stroke-width="2"/>'+
        '<rect x="24" y="12" width="72" height="92" rx="16" fill="url(#rskst)" stroke="#2b3142" stroke-width="3"/>'+
        '<ellipse class="rsk-gl" cx="60" cy="58" rx="44" ry="52" fill="url(#rskrg)"/>'+
        '<g class="rsk-gl" stroke="#9eeeff" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round" fill="none">'+
        '<path d="M60 27 V89"/><path d="M60 41 L44 55"/><path d="M60 41 L76 55"/><path d="M44 71 L60 83 L76 71"/><path d="M46 29 H74"/></g></svg>';
      var FOUNT='<svg class="rsk-fount" viewBox="0 0 140 170" width="128" height="155" xmlns="http://www.w3.org/2000/svg">'+
        '<defs><linearGradient id="rskfs" x1="0" x2="1"><stop offset="0" stop-color="#6b7388"/><stop offset=".5" stop-color="#a3adc4"/><stop offset="1" stop-color="#586079"/></linearGradient>'+
        '<radialGradient id="rskfg" cx="50%" cy="50%" r="55%"><stop offset="0" stop-color="#b6ffd8" stop-opacity=".6"/><stop offset="1" stop-color="#3fd6a0" stop-opacity="0"/></radialGradient></defs>'+
        '<ellipse class="rsk-gl" cx="70" cy="86" rx="64" ry="76" fill="url(#rskfg)"/>'+
        '<path d="M8 142 Q8 170 70 170 Q132 170 132 142 Z" fill="url(#rskfs)" stroke="#2b3142" stroke-width="2.5"/>'+
        '<ellipse cx="70" cy="142" rx="62" ry="12" fill="#8892ab" stroke="#2b3142" stroke-width="2.5"/>'+
        '<ellipse class="rsk-wt" cx="70" cy="143" rx="54" ry="8" fill="#5fe0c0" opacity=".85"/>'+
        '<path d="M60 142 L64 98 H76 L80 142 Z" fill="url(#rskfs)" stroke="#2b3142" stroke-width="2.5"/>'+
        '<path d="M38 94 Q38 110 70 110 Q102 110 102 94 Z" fill="url(#rskfs)" stroke="#2b3142" stroke-width="2.5"/>'+
        '<ellipse cx="70" cy="94" rx="32" ry="7" fill="#8892ab" stroke="#2b3142" stroke-width="2.5"/>'+
        '<ellipse class="rsk-wt" cx="70" cy="95" rx="26" ry="4.5" fill="#5fe0c0" opacity=".9"/>'+
        '<g class="rsk-wt" stroke="#c8fff0" stroke-width="4.5" stroke-linecap="round" fill="none">'+
        '<path d="M70 94 V58"/><path d="M70 58 Q50 52 44 92"/><path d="M70 58 Q90 52 96 92"/></g>'+
        '<g stroke="#b6ffd8" stroke-width="2.6" stroke-linecap="round" fill="none">'+
        '<path class="rsk-sp" d="M26 52 h9 M30.5 47.5 v9"/><path class="rsk-sp" d="M110 40 h9 M114.5 35.5 v9"/><path class="rsk-sp" d="M82 20 h9 M86.5 15.5 v9"/></g></svg>';
      var CHEST='<svg class="rsk-chest" viewBox="0 0 140 120" width="124" height="106" xmlns="http://www.w3.org/2000/svg">'+
        '<defs><linearGradient id="rskcw" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#a8702f"/><stop offset="1" stop-color="#6b4220"/></linearGradient>'+
        '<radialGradient id="rskcg" cx="50%" cy="60%" r="60%"><stop offset="0" stop-color="#fff2b0" stop-opacity=".75"/><stop offset="1" stop-color="#ffb940" stop-opacity="0"/></radialGradient></defs>'+
        '<ellipse class="rsk-gl" cx="70" cy="58" rx="68" ry="54" fill="url(#rskcg)"/>'+
        '<ellipse cx="70" cy="119" rx="60" ry="5" fill="rgba(5,14,30,.55)"/>'+
        '<rect x="14" y="58" width="112" height="60" rx="7" fill="url(#rskcw)" stroke="#3a2410" stroke-width="3"/>'+
        '<path d="M14 62 Q14 22 70 22 Q126 22 126 62 Z" fill="url(#rskcw)" stroke="#3a2410" stroke-width="3"/>'+
        '<rect x="30" y="30" width="10" height="88" rx="2" fill="#e8b93e" stroke="#7a5412" stroke-width="2"/>'+
        '<rect x="100" y="30" width="10" height="88" rx="2" fill="#e8b93e" stroke="#7a5412" stroke-width="2"/>'+
        '<rect x="14" y="58" width="112" height="7" fill="#e8b93e" stroke="#7a5412" stroke-width="2"/>'+
        '<rect x="60" y="52" width="20" height="24" rx="4" fill="#ffd45a" stroke="#7a5412" stroke-width="2.5"/>'+
        '<circle cx="70" cy="63" r="3.5" fill="#3a2410"/><rect x="68.5" y="64" width="3" height="8" fill="#3a2410"/>'+
        '<g stroke="#fff2b0" stroke-width="2.6" stroke-linecap="round" fill="none">'+
        '<path class="rsk-sp" d="M20 20 h9 M24.5 15.5 v9"/><path class="rsk-sp" d="M112 24 h9 M116.5 19.5 v9"/><path class="rsk-sp" d="M66 6 h9 M70.5 1.5 v9"/></g></svg>';
      function rune(){
        var st=document.getElementById('stg');
        if(!st)return;
        var a=st.getAttribute('data-a'),art=a==='dgdoor'?RUNE:a==='dgchest'?CHEST:a==='camp'?FOUNT:'';
        if(!art)return;
        var eo=document.getElementById('eo');
        if(!eo||eo.getAttribute('data-rune'))return;
        eo.setAttribute('data-rune','1');eo.innerHTML=art;
        if(a==='camp')[].forEach.call(st.querySelectorAll('.tip'),function(q){q.textContent=q.textContent.replace('campfire','healing fountain')});
      }
      /*rsk-sync-v1*/
      var RAISE=56,tkObs=null,tkPn=null,tkQ=0,tkT=0;
      /*rsk-sync-v2*/
      var tkN=0,tkR=0;
      function tickSoon(){
        if(++tkN>8)return;
        if(!tkR){tkR=1;setTimeout(function(){tkR=0;tkN=0},100)}
        tick();
      }
      function watchPane(){
        var pn=document.getElementById('pane');
        if(!pn||pn===tkPn)return;
        if(tkObs)tkObs.disconnect();
        tkPn=pn;tkObs=new MutationObserver(tickSoon);tkObs.observe(pn,{childList:true});
      }
      watchPane();setInterval(watchPane,1000);
      setTimeout(function(){try{for(var k in BGS){var im=new Image();im.src=BGS[k];if(im.decode)im.decode().catch(function(){})}}catch(e){}},700);

      function dock(){
        var de=document.documentElement,hero=document.querySelector('.v4hero'),bar=document.querySelector('.v4abar'),
            bot=document.getElementById('rcp-bottom'),on=false;
        if(bot&&document.body.classList.contains('rpg-bf')&&innerWidth>=901){
          bot.style.height=Math.round(Math.min(160,innerHeight*.2)+RAISE)+'px';
          if(true){
            var bb=bot.querySelector('.rcp-body'),r=(bb||bot).getBoundingClientRect();
            if(r.width>=560&&r.height>0){
              on=true;
              var set=function(k,v){if(de.style.getPropertyValue(k)!==v)de.style.setProperty(k,v)};
              var pz=parseFloat(getComputedStyle(document.getElementById('pane')||document.body).zoom)||1,av=r.width-19,hw=Math.min(283,Math.round(av*.4)),aw=Math.min(407,Math.round(av-hw)),nb=document.querySelectorAll('.v4abar .v4ab').length||6,bsz=Math.max(38,Math.min(64,Math.floor((aw-(nb-1)*6*pz)/nb))),abw=nb*bsz+(nb-1)*6*pz;set('--rsk-hl',Math.round(r.left/pz)+'px');set('--rsk-hr',Math.round((document.documentElement.clientWidth-r.right+7)/pz)+'px');set('--rsk-al',Math.round((r.right-7-abw)/pz)+'px');set('--rsk-hw',Math.round(hw/pz)+'px');set('--rsk-hh',Math.round(74/pz)+'px');
              set('--rsk-hb',Math.round((document.documentElement.clientHeight-r.top+9)/pz)+'px');
              set('--rsk-bs',Math.round(bsz/pz)+'px');
            }
          }
        }
        if(de.classList.contains('rsk-hud-dock')!==on)de.classList.toggle('rsk-hud-dock',on);
      }
      function statsHtml(){
        var g=function(f){return safe(f,'-')};
        var rows=[['Class',g(function(){return CLS[S.cls].n})],['Lv',g(function(){return L('combat')})],
          ['ATK',g(function(){return atkPow().toFixed(1)})],['DEF',g(function(){return defn().toFixed(1)})],
          ['SPD',g(function(){return (1/wInt()).toFixed(2)+'/s'})],['Crit',g(function(){return critCh().toFixed(1)+'%'})],
          ['HP',g(function(){return maxHp()})],['SHD',g(function(){return maxSh()})]];
        return rows.map(function(r){return '<div><span>'+r[0]+'</span><b>'+r[1]+'</b></div>'}).join('');
      }
      function ensureStats(){
        var w=document.getElementById('rcp-stats');
        if(!w){
          var host=document.querySelector('#rcp-l .rcp-wins');if(!host)return;
          w=document.createElement('div');w.id='rcp-stats';w.className='rcp-win';
          w.innerHTML='<div class="rcp-body"><div class="rcp-head">Stats</div><div class="bf-st"></div></div>';
          host.insertBefore(w,host.firstChild);
        }
        var b=w.querySelector('.bf-st');if(b)b.innerHTML=statsHtml();
      }
      function moveLog(on){
        var blog=document.getElementById('rcp-blog');if(!blog)return;
        if(on){
          if(document.documentElement.clientWidth<901)return;
          if(!bot){bot=document.createElement('div');bot.id='rcp-bottom';document.body.appendChild(bot)}
          if(blog.parentNode!==bot)bot.appendChild(blog);
          var pn=document.getElementById('pane');
          if(pn){var r=pn.getBoundingClientRect();bot.style.left=Math.round(r.left)+'px';bot.style.width=Math.round(r.width)+'px';}
          bot.style.bottom='12px';bot.style.height=Math.round(Math.min(160,innerHeight*.2))+'px';
        }else if(bot&&blog.parentNode===bot){
          var host=document.querySelector('#rcp-l .rcp-wins');
          if(host)host.insertBefore(blog,host.firstChild);
        }
      }
      function enter(name){
        cur=name;lastPos='';
        if(!bgEl){bgEl=document.createElement('div');bgEl.id='rpg-bf-bg';document.body.insertBefore(bgEl,document.body.firstChild)}
        if(bgEl.__n!==name){bgEl.style.backgroundImage='url("'+BGS[name]+'")';bgEl.__n=name}
        document.body.classList.add('rpg-bf');
      }
      function leave(){
        cur='';document.body.classList.remove('rpg-bf');
        moveLog(false);restoreBackdrops();
        [].forEach.call(document.querySelectorAll('.bf-hide'),function(e){e.classList.remove('bf-hide')});
      }
      function tick(){
        if(busy)return;busy=1;
        try{
          var n=dgName();
          if(n&&BGS[n]){
            if(cur!==n)enter(n);
            clearBackdrops();hideStageArt();ensureStats();moveLog(true);place();aim();dock();
          }else if(cur)leave();
        }catch(e){console.error('battle scene',e)}
        busy=0;
      }
      setInterval(tick,400);
      window.addEventListener('resize',function(){lastPos='';tick()});
    })();
  })();

  window.RPX={get cur(){return cur},open:openPop,close:closePop,HS:HS};
  if(document.readyState==='complete')setInterval(tick,250);
  else window.addEventListener('load',function(){setInterval(tick,250)});
})();
