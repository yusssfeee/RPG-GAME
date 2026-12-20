
(()=>{
 'use strict';
 // These game values are classic-script lexical bindings, not window properties.
 if(typeof $!=='function'||typeof IT==='undefined'||typeof VIEWS==='undefined')return;
 const pane=$('pane');if(!pane)return;
 const tip=document.createElement('div');tip.id='rpg-item-tooltip-v2';document.body.appendChild(tip);
 let active=null,holdTimer=null,longShown=false;
 const esc=s=>String(s==null?'':s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
 function details(id){
  const gear=IT.find(x=>x.id===id);
  const ore=ORES.find(x=>x.id===id),fish=FISH.find(x=>x.id===id),pot=POTS.find(x=>x.id===id),
        fert=FERTS.find(x=>x.id===id),trade=TRADE.find(x=>x.id===id);
  const name=gear?.n||ore?.n||fish?.n||pot?.n||fert?.n||trade?.n||nm(id);
  const rarity=rar(id),qty=inv(id),chips=[];
  let description='',price=0,iconHtml='';
  try{iconHtml=gear?iIcon(gear):gIcon(id)}catch(_){}
  if(gear){
   description=stat(gear)+(gear.d?' · '+gear.d:'');
   if(gear.r)description+=' · Recipe: '+need(gear);
   chips.push('Required level: '+gear.l,'Slot: '+String(gear.c||'').toUpperCase());
   if(gear.a)chips.push('Attack +'+gear.a);
   if(gear.dfn)chips.push('Defense +'+gear.dfn);
   if(gear.v)price=earn(gear.v*(gear.c==='w'?1:1));
   if(S.eq&&S.eq[gear.c]===gear.id)chips.push('Currently equipped');
  }else if(ore){description='Mining material';price=earn(VAL[id]||0,catOf(id))}
  else if(fish){description='Fish caught while fishing';price=earn(fish.v||VAL[id]||0,'fish')}
  else if(pot){description=pot.d||'Consumable potion';if(pot.heal)chips.push('Restores '+pot.heal+' HP');if(pot.sh)chips.push('Restores '+pot.sh+' shield');if(pot.buff)chips.push('Combat buff');price=earn(pot.v||VAL[id]||0,'alch')}
  else if(fert){description='Fertilizer used to improve crop growth or harvest';price=earn(fert.v||VAL[id]||0,'farm')}
  else if(trade){description='Trade good · Base market value '+trade.b+' coins';price=earn(trade.b||0,'trade')}
  else if(MATS&&MATS[id]){description=MATS[id].d||'Crafting material';price=earn(VAL[id]||0,catOf(id))}
  else{description=infoText(id);price=earn(VAL[id]||0,catOf(id))}
  if(!chips.length&&gear)chips.push(stat(gear));
  return {name,rarity,qty,description,price,iconHtml,chips};
 }
 function position(anchor){
  const r=anchor.getBoundingClientRect(),w=Math.min(290,innerWidth-24);
  const h=tip.offsetHeight||130;
  let x=Math.max(12,Math.min(innerWidth-w-12,r.left+r.width/2-w/2));
  let y=r.top-h-9;if(y<8)y=Math.min(innerHeight-h-8,r.bottom+9);
  tip.style.left=x+'px';tip.style.top=Math.max(8,y)+'px';
 }
 function show(anchor){
  if(!anchor||!anchor.isConnected)return;
  const id=anchor.dataset.i;return;/*s15: the item card lives in 081*/
  active=anchor;
  const d=details(id),color=d.rarity&&d.rarity[1]?d.rarity[1]:'#c6a56a';
  tip.style.setProperty('--tip-rarity',color);
  tip.innerHTML='<div class="head"><span class="ico">'+d.iconHtml+'</span><div><b style="color:'+esc(color)+'">'+esc(d.name)+'</b><small>'+(d.rarity?esc(d.rarity[0]):'Item')+' · Owned ×'+d.qty+'</small></div></div>'
   +'<div class="desc">'+esc(d.description)+'</div>'
   +(d.chips.length?'<div class="stats">'+d.chips.map(x=>'<span>'+esc(x)+'</span>').join('')+'</div>':'')
   +'<div class="foot">'+(d.price?'Estimated sell value: '+d.price+' coins each':'No direct sell value')+'</div>';
  tip.classList.add('show');position(anchor);
 }
 function hide(){clearTimeout(holdTimer);holdTimer=null;tip.classList.remove('show');active=null;longShown=false}
 function target(e){return e.target.closest&&e.target.closest('#pane .sq[data-a="info"],#pane .rec[data-a="equip"],#pane .slot[data-a="info"]')}
 pane.addEventListener('pointerover',e=>{
  if(e.pointerType==='touch')return;
  const b=target(e);if(b&&!b.contains(e.relatedTarget))show(b);
 });
 pane.addEventListener('pointerout',e=>{
  if(e.pointerType==='touch')return;
  const b=target(e);if(b&&active===b&&!b.contains(e.relatedTarget))hide();
 });
 pane.addEventListener('pointerdown',e=>{
  const b=target(e);if(!b||e.pointerType==='mouse')return;
  clearTimeout(holdTimer);longShown=false;active=b;
  holdTimer=setTimeout(()=>{show(b);longShown=true},420);
 });
 const cancel=()=>{clearTimeout(holdTimer);holdTimer=null};
 pane.addEventListener('pointerup',cancel);
 pane.addEventListener('pointercancel',cancel);
 pane.addEventListener('pointerleave',cancel);
 pane.addEventListener('click',e=>{
  const b=target(e);
  if(longShown&&b){e.preventDefault();e.stopImmediatePropagation();hide();return}
  if(!b&&active)hide();
 },true);
 document.addEventListener('pointerdown',e=>{if(!e.target.closest('#rpg-item-tooltip-v2,#pane .sq[data-a="info"],#pane .rec[data-a="equip"],#pane .slot[data-a="info"]'))hide()});
 window.addEventListener('scroll',()=>{if(active&&tip.classList.contains('show'))position(active)},{passive:true});
 window.addEventListener('resize',()=>{if(active&&tip.classList.contains('show'))position(active)});
 // Keep the old tap-to-read message, but show the richer tooltip on hover/press-and-hold.
 window.__rpgItemDetails=details;
})();

;(function(){
  const st=document.createElement('style');
  st.textContent=`
    #rpg-sk-side{position:fixed;left:10px;top:50%;transform:translateY(-50%);z-index:45;display:flex;flex-direction:column;gap:6px;padding:8px;border-radius:14px;background:rgba(13,20,28,.9);border:1px solid rgba(212,175,95,.42);box-shadow:0 6px 20px rgba(0,0,0,.5);backdrop-filter:blur(5px);height:88vh;max-height:88vh;overflow:visible;overflow-x:visible;scrollbar-width:none;justify-content:center;gap:2px}
    #rpg-sk-side::-webkit-scrollbar{display:none}
    #rpg-sk-side.hidden{display:none}
    .rsk-it{appearance:none;-webkit-appearance:none;position:relative;display:flex;align-items:center;justify-content:center;padding:2px;border:0;border-radius:50%;background:transparent;color:inherit;font:inherit;cursor:pointer;isolation:isolate}.rsk-it:hover .rsk-ic-core,.rsk-it:focus-visible .rsk-ic-core{filter:brightness(1.2);outline:2px solid #d4af5f;outline-offset:2px}.rsk-it.on .rsk-ic-core{box-shadow:0 0 0 2px #e6c36a,0 0 12px #e6c36a55}
    .rsk-ic{position:relative;width:var(--rsk-size,64px);height:var(--rsk-size,64px);flex:0 0 var(--rsk-size,64px);display:flex;align-items:center;justify-content:center;border-radius:50%;padding:4px;box-sizing:border-box;background:conic-gradient(from -90deg,#65d7a0 var(--rsk-pct,0%),rgba(255,255,255,.16) 0);transition:filter .16s ease;box-shadow:0 3px 10px #0006}
    .rsk-it:hover .rsk-ic-core,.rsk-it:focus-visible .rsk-ic-core{filter:brightness(1.2);outline:2px solid #d4af5f;outline-offset:2px}
    .rsk-it.on .rsk-ic-core{box-shadow:0 0 0 2px #e6c36a,0 0 12px #e6c36a55}
    .rsk-ic-core{width:100%;height:100%;border-radius:50%;display:flex;align-items:center;justify-content:center;background:#17212b;overflow:hidden;border:1px solid #526579}
    .rsk-ic svg,.rsk-ic img{width:44px;height:44px;display:block}
    .rsk-info{display:flex;flex-direction:column;min-width:86px;line-height:1.15}
    .rsk-top{display:flex;justify-content:space-between;align-items:baseline;gap:6px;font-size:12px;color:#f7ebd0;font-weight:700}
    .rsk-top small{font-size:11px;color:#b7cde0;font-weight:600;font-variant-numeric:tabular-nums}
    .rsk-bar{height:4px;border-radius:3px;background:rgba(255,255,255,.14);overflow:hidden;margin-top:3px}
    .rsk-bar i{display:block;height:100%;background:linear-gradient(90deg,#4fc3f7,#81c784);transition:width .24s ease}
    /* Sidebar skill hover badge mirrors the compact Fishing skill icon treatment. */
    .rsk-it:hover .rsk-ic-core,.rsk-it:focus-visible .rsk-ic-core{filter:brightness(1.2);outline:2px solid #d4af5f;outline-offset:2px}
    .rsk-it.on .rsk-ic-core{box-shadow:0 0 0 2px #e6c36a,0 0 12px #e6c36a55}
    .rsk-ic-core{transition:filter .13s ease,transform .13s ease}
    .rsk-hover{position:absolute;inset:0;z-index:20;width:100%;height:100%;box-sizing:border-box;border-radius:50%;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:1px;padding:1px;background:rgba(12,22,33,.80);backdrop-filter:blur(4px);-webkit-backdrop-filter:blur(4px);border:2px solid #d4af5f;box-shadow:inset 0 0 0 1px rgba(255,255,255,.10);color:#fff2d2;opacity:0;visibility:hidden;transform:scale(.94);transition:opacity .13s ease,transform .13s ease,visibility .13s;pointer-events:none;overflow:hidden}
    .rsk-ic:hover .rsk-ic-core,.rsk-ic:focus-within .rsk-it:hover .rsk-ic-core,.rsk-it:focus-visible .rsk-ic-core{filter:brightness(1.2);outline:2px solid #d4af5f;outline-offset:2px}
    .rsk-it.on .rsk-ic-core{box-shadow:0 0 0 2px #e6c36a,0 0 12px #e6c36a55}
    .rsk-ic-core{filter:none;transform:none}
    .rsk-ic:hover .rsk-hover,.rsk-ic:focus-within .rsk-hover{opacity:1;visibility:visible;transform:scale(1)}
    .rsk-hover b{font-size:13px;line-height:1.05;font-weight:900;white-space:nowrap}
    .rsk-hover small{font-size:9px;line-height:1.1;color:#c9d9e8;font-variant-numeric:tabular-nums;white-space:nowrap}
    .rsk-hover .rsk-hover-bar{width:76%;height:4px;border-radius:5px;background:rgba(255,255,255,.18);overflow:hidden}
    .rsk-hover .rsk-hover-bar i{display:block;height:100%;background:linear-gradient(90deg,#4fc3f7,#81c784)}
    .rsk-gain{position:absolute;right:6px;top:-6px;font-size:11px;font-weight:800;color:#7ef29d;text-shadow:0 1px 3px #000;pointer-events:none;animation:rskPop 1.3s ease-out forwards}
    @keyframes rskPop{0%{opacity:0;transform:translateY(4px)}18%{opacity:1;transform:translateY(0)}80%{opacity:1;transform:translateY(-4px)}100%{opacity:0;transform:translateY(-8px)}}
    @media(max-width:900px){#rpg-sk-side{left:5px;padding:5px;gap:5px}.rsk-ic{width:var(--rsk-size,56px);height:var(--rsk-size,56px);flex-basis:var(--rsk-size,56px);padding:3px}.rsk-ic svg,.rsk-ic img{width:36px;height:36px}.rsk-hover{width:100%;height:100%;padding:2px}.rsk-hover b{font-size:11px}.rsk-hover small{font-size:8px}.rsk-hover .rsk-hover-bar{height:3px}}@media(max-width:520px){#rpg-sk-side{left:2px;padding:3px;gap:3px}.rsk-ic{width:var(--rsk-size,48px);height:var(--rsk-size,48px);flex-basis:var(--rsk-size,48px);padding:3px}.rsk-ic svg,.rsk-ic img{width:30px;height:30px}.rsk-hover b{font-size:9px}.rsk-hover small{font-size:6.5px}.rsk-hover .rsk-hover-bar{height:2px}}
    @media(hover:none){.rsk-ic:active .rsk-it:hover .rsk-ic-core,.rsk-it:focus-visible .rsk-ic-core{filter:brightness(1.2);outline:2px solid #d4af5f;outline-offset:2px}
    .rsk-it.on .rsk-ic-core{box-shadow:0 0 0 2px #e6c36a,0 0 12px #e6c36a55}
    .rsk-ic-core{filter:none;transform:none}.rsk-ic:active .rsk-hover{opacity:1;visibility:visible;transform:scale(1)}}
    @media(prefers-reduced-motion:reduce){.rsk-ic,.rsk-ic-core,.rsk-bar i,.rsk-hover{transition:none}}
  `;
  document.head.appendChild(st);
  const box=document.createElement('div');
  box.id='rpg-sk-side';
  box.className='hidden';
  document.body.appendChild(box);
  // Independent horizontal counterpart built from this exact sidebar's skill-button rendering.
  const bottom=document.createElement('div');bottom.id='rpg-sk-bottom';bottom.className='hidden';document.body.appendChild(bottom);
  const bst=document.createElement('style');bst.textContent=`#rpg-sk-bottom{position:fixed;left:50%;bottom:8px;transform:translateX(-50%);z-index:46;display:flex;flex-direction:row;align-items:stretch;justify-content:flex-start;gap:5px;padding:6px 8px;max-width:96vw;overflow-x:auto;overflow-y:visible;background:rgba(13,20,28,.92);border:1px solid rgba(212,175,95,.42);border-radius:14px;box-shadow:0 6px 20px #0008;backdrop-filter:blur(5px);scrollbar-width:thin}#rpg-sk-bottom.hidden{display:none}#rpg-sk-bottom .rsk-it{flex:0 0 88px;display:flex;flex-direction:column;gap:3px;border-radius:10px;padding:3px 4px}#rpg-sk-bottom .rsk-ic{width:46px;height:46px;flex-basis:46px}#rpg-sk-bottom .rsk-ic svg,#rpg-sk-bottom .rsk-ic img{width:32px;height:32px}#rpg-sk-bottom .rsk-label{font-size:10px;line-height:1.1;color:#f7ebd0;max-width:82px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;text-align:center}#rpg-sk-bottom .rsk-level{position:absolute;top:-9px;left:50%;transform:translateX(-50%);z-index:6;padding:2px 8px;border-radius:10px;background:#172b3b;border:1px solid #d6bd78;color:#ffe6a6;font-size:11px;font-weight:900;line-height:1.2;white-space:nowrap;font-variant-numeric:tabular-nums;box-shadow:0 2px 6px #0009;pointer-events:none}#rpg-sk-bottom .rsk-mini{width:100%;height:3px;background:#ffffff25;border-radius:3px;overflow:hidden}#rpg-sk-bottom .rsk-mini i{display:block;height:100%;background:linear-gradient(90deg,#4fc3f7,#81c784)}#rpg-sk-bottom .rsk-it:hover,#rpg-sk-bottom .rsk-it.on{background:#d4af5f20;outline:1px solid #d4af5f99}@media(max-width:600px){#rpg-sk-bottom{bottom:3px;max-width:99vw;padding:4px;gap:3px}#rpg-sk-bottom .rsk-it{flex-basis:72px;padding:2px}#rpg-sk-bottom .rsk-ic{width:38px;height:38px;flex-basis:38px}#rpg-sk-bottom .rsk-ic svg,#rpg-sk-bottom .rsk-ic img{width:27px;height:27px}#rpg-sk-bottom .rsk-label{font-size:9px}}`;document.head.appendChild(bst);
  let lastKey='';
  const gains={};
  function updateSidebar(){
    const intro=document.getElementById('intro');
    const cls=document.getElementById('v4cls');
    const slots=document.getElementById('rpg-slot-screen');
    const hide=(intro&&!intro.hidden)||!!cls||(slots&&!slots.hidden)||typeof S==='undefined'||!S.xp||typeof SKI==='undefined';
    box.classList.toggle('hidden',hide);bottom.classList.toggle('hidden',hide);
    if(hide)return;/*xp-nav-fix*/if(document.getElementById('rpg-fix-static-navigation-after-xp'))return;
    const keys=Object.keys(SKI);
    const key=keys.map(k=>S.xp[k]||0).join(',');
    if(key===lastKey){box.querySelectorAll('.rsk-it').forEach(el=>el.classList.toggle('on',el.dataset.sk===S.tab));bottom.querySelectorAll('.rsk-it').forEach(el=>el.classList.toggle('on',el.dataset.sk===S.tab));return;}
    lastKey=key;
    box.innerHTML=keys.map(k=>{
      const x=S.xp[k]||0,l=lvl(x),a=10*(l-1)**2,b=10*l*l,cur=x-a,need=Math.max(1,b-a),pct=Math.min(100,Math.max(0,cur/need*100)),i=SKI[k];
      const title=(typeof SKN!=='undefined'&&SKN[k])?SKN[k]:k;
      const g=gains[k]?'<span class="rsk-gain">+'+gains[k]+' XP</span>':'';
      const safeTitle=String(title).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
      return '<button type="button" class="rsk-it" data-sk="'+k+'" title="Go to '+safeTitle+' tab · Lv '+l+' ('+cur+'/'+need+' XP)" aria-label="Open '+safeTitle+' tab, level '+l+'">'+
        '<span class="rsk-ic" style="--rsk-pct:'+pct.toFixed(1)+'%" aria-label="'+safeTitle+' progress '+pct.toFixed(1)+'%">'+
          '<span class="rsk-ic-core">'+icon(i[0],i[1])+'</span>'+
          '<span class="rsk-hover"><b>Lv '+l+'</b><span class="rsk-hover-bar"><i style="width:'+pct.toFixed(1)+'%"></i></span><small>'+cur+' / '+need+' XP</small></span>'+
        '</span>'+
        g+'</button>';
    }).join('');
    // Render horizontal entries using the exact same generated sidebar buttons and skill data.
    bottom.innerHTML=Array.from(box.querySelectorAll('.rsk-it')).map(btn=>{const k=btn.dataset.sk,x=S.xp[k]||0,l=lvl(x),a=10*(l-1)**2,b=10*l*l,cur=x-a,need=Math.max(1,b-a),pct=Math.min(100,Math.max(0,cur/need*100)),name=(typeof SKN!=='undefined'&&SKN[k])?SKN[k]:k;return btn.outerHTML.replace('</button>','<span class="rsk-label">'+String(name).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]))+'</span><span class="rsk-level">Lv '+l+' · '+cur+'/'+need+' XP</span><span class="rsk-mini"><i style="width:'+pct.toFixed(1)+'%"></i></span></button>')}).join('');
    bottom.querySelectorAll('.rsk-it').forEach(el=>el.classList.toggle('on',el.dataset.sk===S.tab));
    // Fit every skill icon into the available sidebar height without vertical scrolling.
    const n=Math.max(1,keys.length), gap=2, usable=Math.max(30,window.innerHeight*.88-16-gap*(n-1));
    const size=Math.max(30,Math.min(76,Math.floor(usable/n)));
    box.querySelectorAll('.rsk-it').forEach(el=>el.classList.toggle('on',el.dataset.sk===S.tab));
    box.style.setProperty('--rsk-size',size+'px');
    box.style.gap=gap+'px';
  }
  function skillClick(e){const item=e.target.closest('.rsk-it[data-sk]');if(!item)return;const k=item.dataset.sk;if(typeof S==='undefined'||!k)return;S.tab=k;try{SFX.coin()}catch(_){}save();render();window.scrollTo(0,0);}
  box.addEventListener('click',skillClick);bottom.addEventListener('click',skillClick);
  window.addEventListener('resize',()=>{lastKey='';updateSidebar()},{passive:true});
  const _r=render;
  render=function(){const r=_r.apply(this,arguments);updateSidebar();return r};
  const _ax=addXp;
  addXp=function(k,n){
    const r=_ax.apply(this,arguments);
    if(k&&n>0){
      gains[k]=(gains[k]||0)+Math.round(n);
      clearTimeout(gains['_t_'+k]);
      gains['_t_'+k]=setTimeout(()=>{delete gains[k];const el=box.querySelector('.rsk-it[data-sk="'+k+'"] .rsk-gain');if(el)el.remove()},1350);
    }
    updateSidebar();
    return r;
  };
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',updateSidebar,{once:true});
  else setTimeout(updateSidebar,100);
})();;

;(function(){
  const st=document.createElement('style');
  st.textContent=`
    .rcoin-ic svg,.rcoin-ic img{width:13px!important;height:13px!important;display:block!important}
    .rsl-btn{margin-left:6px;padding:3px 8px;border-radius:6px;border:1px solid #d4af5f;background:linear-gradient(180deg,#3d2f18,#261d0e);color:#ffe49c;font-size:11px;font-weight:700;cursor:pointer}
    .rsl-btn:hover{filter:brightness(1.15)}
    #rsl-modal{position:fixed;inset:0;z-index:95;background:rgba(0,0,0,.68);display:flex;align-items:center;justify-content:center;padding:12px}
    #rsl-modal.hidden{display:none}
    .rsl-card{width:100%;max-width:340px;background:#131c26;border:1px solid #d4af5f;border-radius:14px;padding:14px;color:#f3e8ce;box-shadow:0 10px 30px rgba(0,0,0,.6)}
    .rsl-hd{display:flex;align-items:center;gap:8px;margin-bottom:10px;font-size:14px;font-weight:800}
    .rsl-row{display:flex;align-items:center;justify-content:space-between;gap:8px;margin:8px 0;font-size:12px}
    .rsl-qty{display:flex;align-items:center;gap:6px}
    .rsl-qty input{width:68px;padding:4px 6px;border-radius:6px;border:1px solid #4c6278;background:#0b1118;color:#fff;font-size:13px;text-align:center}
    .rsl-qbtns{display:flex;gap:6px;margin:6px 0}
    .rsl-qbtns button{flex:1;padding:4px 6px;border-radius:6px;border:1px solid #4c6278;background:#1b2836;color:#d7e5f2;font-size:11px;cursor:pointer}
    .rsl-tot{padding:8px;border-radius:8px;background:rgba(255,215,120,.08);border:1px solid rgba(212,175,95,.35);display:flex;justify-content:space-between;font-size:13px;font-weight:800;color:#ffd978;margin:10px 0}
    .rsl-act{display:flex;gap:8px}
    .rsl-act button{flex:1;padding:7px;border-radius:8px;border:none;font-weight:800;cursor:pointer}
    .rsl-go{background:linear-gradient(180deg,#d9a441,#a87822);color:#140e04}
    .rsl-no{background:#263442;color:#cfdbe6}
    .rsh-wrap{margin-top:10px;display:flex;flex-direction:column;gap:8px}
    .rsh-item{padding:10px;border-radius:10px;background:rgba(255,255,255,.04);border:1px solid rgba(212,175,95,.3)}
    .rsh-top{display:flex;align-items:center;justify-content:space-between;gap:8px;font-size:13px;font-weight:700}
    .rsh-sub{font-size:11px;color:#9fb3c8;margin:4px 0 8px}
    .rsh-cust{padding:7px 9px;border-radius:8px;background:rgba(79,195,247,.08);border:1px solid rgba(79,195,247,.3);font-size:12px;margin-bottom:6px}
    .rsh-btns{display:flex;gap:6px;flex-wrap:wrap}
    .rsh-btns button{padding:5px 10px;border-radius:6px;border:1px solid #4c6278;background:#1d2b38;color:#eef6ff;font-size:11px;font-weight:700;cursor:pointer}
    .rsh-btns button.acc{background:#215c3a;border-color:#4caf50;color:#dfffd6}
    .rsh-btns button.hag{background:#5c4418;border-color:#d4af5f;color:#ffe6a3}
  `;
  document.head.appendChild(st);

  const modal=document.createElement('div');
  modal.id='rsl-modal';
  modal.className='hidden';
  document.body.appendChild(modal);

  const coinTag=()=>'<span class="rcoin-ic" style="display:inline-flex;align-items:center;justify-content:center;width:14px;height:14px;vertical-align:-2px;margin:0 2px">'+(typeof icon==='function'?icon('coin'):'🪙')+'</span>';
  function unitPrice(id){
    try{
      if(window.__rpgItemDetails){
        const d=window.__rpgItemDetails(id);
        if(d&&d.price>0)return Math.max(1,Math.round(d.price));
      }
      if(typeof IT!=='undefined'){
        const it=IT.find(x=>x.id===id);
        if(it&&it.v)return Math.max(1,Math.round(it.v));
      }
      if(typeof item==='function'){
        const it=item(id);
        if(it&&it.v)return Math.max(1,Math.round(it.v));
        if(it&&it.sell)return Math.max(1,Math.round(it.sell));
        if(it&&it.cost)return Math.max(1,Math.round(it.cost*0.6));
      }
    }catch(_){}
    return 5;
  }

  function ensureListings(){
    if(typeof S==='undefined')return [];
    if(!Array.isArray(S.shopListings))S.shopListings=[];
    return S.shopListings;
  }

  function ensureTraders(){
    if(typeof S==='undefined')return [];
    const now=Date.now();
    if(!Array.isArray(S.shopTraders)||!S.shopTraders.length||S.shopTraders.every(t=>now>t.exp)){
      const pool=[];
      if(typeof ORES!=='undefined')ORES.slice(0,4).forEach(o=>pool.push({id:o.id,n:o.n,q:3+Math.floor(Math.random()*6)}));
      if(typeof FISH!=='undefined')FISH.slice(0,4).forEach(f=>pool.push({id:f.id,n:f.n,q:2+Math.floor(Math.random()*5)}));
      if(typeof IT!=='undefined')IT.slice(0,6).forEach(g=>pool.push({id:g.id,n:g.n,q:1,gear:true}));
      /*s14: often one trader asks for spare gear you own, weapons first*/
      let mine=typeof IT!=='undefined'?IT.filter(g=>g.v&&ownedCount(g.id)>0):[];
      if(mine.some(g=>g.c==='w'))mine=mine.filter(g=>g.c==='w');
      const want=mine.length&&Math.random()<0.7?mine[Math.floor(Math.random()*mine.length)]:null;
      const names=['Alden the Merchant','Mira the Collector','Borin the Smith','Lyra the Alchemist'];
      const picked=[];
      for(let i=0;i<3&&pool.length;i++){
        const idx=Math.floor(Math.random()*pool.length);
        const it=pool.splice(idx,1)[0];
        const base=unitPrice(it.id)*it.q;
        picked.push({
          trader:names[Math.floor(Math.random()*names.length)],
          id:it.id,n:it.n,q:it.q,gear:!!it.gear,
          offer:Math.max(2,Math.round(base*(1.15+Math.random()*0.25))),
          haggles:0,exp:now+180000
        });
      }
      if(want&&picked.length&&!picked.some(t=>t.id===want.id))picked[0]={trader:names[Math.floor(Math.random()*names.length)],id:want.id,n:want.n,q:1,gear:true,
        offer:Math.max(2,Math.round(unitPrice(want.id)*(1.3+Math.random()*0.4))),haggles:0,exp:now+180000};
      S.shopTraders=picked;
    }
    return S.shopTraders;
  }

  function ownedCount(id){
    const invQ=(typeof S!=='undefined'&&S.inv&&S.inv[id])||0;
    const itQ=(typeof S!=='undefined'&&S.items&&S.items[id])||0;
    const g=typeof IT!=='undefined'?IT.find(x=>x.id===id):null;
    const worn=g&&S.eq&&S.eq[g.c]===id?1:0;/*s14: never sell the equipped copy*/
    return Math.max(0,invQ+itQ-worn);
  }

  function takeOwned(id,q){
    if(S.inv&&S.inv[id]>0){
      const take=Math.min(S.inv[id],q);
      S.inv[id]-=take;q-=take;
    }
    if(q>0&&S.items&&S.items[id]>0){
      const take=Math.min(S.items[id],q);
      S.items[id]-=take;
    }
  }

  window.__openSellModal=function(id){return openSellModal(id)};
  function openSellModal(id){
    const have=ownedCount(id);
    if(have<=0)return;
    const d=window.__rpgItemDetails?window.__rpgItemDetails(id):null;
    const price=unitPrice(id);
    const name=(d&&d.name)||(typeof nm==='function'?nm(id):id);
    const color=(d&&d.rarity&&d.rarity[1])?d.rarity[1]:'#ffe49c';
    const rarLabel=(d&&d.rarity&&d.rarity[0])?d.rarity[0]:'Item';
    const desc=(d&&d.description)?d.description:'';
    const chips=(d&&d.chips&&d.chips.length)?d.chips:[];
    const ico=(d&&d.iconHtml)?d.iconHtml:'';
    let qty=1;
    modal.className='';
    function draw(){
      qty=Math.max(1,Math.min(have,Math.floor(qty)||1));
      modal.innerHTML='<div class="rsl-card">'
        +'<div class="rsl-hd">'+(ico?'<span style="width:28px;height:28px;display:inline-flex;align-items:center;justify-content:center">'+ico+'</span>':'')+'<div><div style="color:'+color+'">'+name+'</div><small style="color:#9fb3c8;font-weight:600">'+rarLabel+' · Owned ×'+have+'</small></div></div>'
        +(desc?'<div style="font-size:12px;color:#cfdbe6;margin-bottom:6px">'+desc+'</div>':'')
        +(chips.length?'<div style="display:flex;flex-wrap:wrap;gap:4px;margin-bottom:8px">'+chips.map(c=>'<span style="font-size:10px;padding:2px 6px;border-radius:5px;background:rgba(255,255,255,.07);color:#d7e5f2">'+c+'</span>').join('')+'</div>':'')
        +'<div class="rsl-row"><span>Unit price</span><b>'+price+' '+coinTag()+' coins each</b></div>'
        +'<div class="rsl-row"><span>Sell amount</span><div class="rsl-qty"><input id="rsl-in" type="number" min="1" max="'+have+'" value="'+qty+'"></div></div>'
        +'<div class="rsl-qbtns"><button type="button" data-q="1">1</button><button type="button" data-q="'+Math.max(1,Math.floor(have/2))+'">Half</button><button type="button" data-q="'+have+'">All ('+have+')</button></div>'
        +'<div class="rsl-tot"><span>Total payout</span><span>'+(qty*price)+' '+coinTag()+' coins</span></div>'
        +'<div class="rsl-act"><button type="button" class="rsl-no" id="rsl-cancel">Cancel</button><button type="button" class="rsl-go" id="rsl-ok">List in Shop</button></div></div>';
      const inp=document.getElementById('rsl-in');
      inp.oninput=()=>{qty=Math.max(1,Math.min(have,parseInt(inp.value,10)||1));modal.querySelector('.rsl-tot span:last-child').innerHTML=(qty*price)+' '+coinTag()+' coins';};
      modal.querySelectorAll('.rsl-qbtns button').forEach(b=>b.onclick=()=>{qty=parseInt(b.dataset.q,10)||1;draw();});
      document.getElementById('rsl-cancel').onclick=()=>{modal.className='hidden';};
      modal.onclick=e=>{if(e.target===modal)modal.className='hidden';};
      document.getElementById('rsl-ok').onclick=()=>{
        const q=Math.max(1,Math.min(have,parseInt(inp.value,10)||1));
        takeOwned(id,q);
        const dur=(8+q*3)*1000;
        const now=Date.now();
        ensureListings().push({
          id,qty:q,unit:price,total:q*price,
          listedAt:now,sellAt:now+Math.min(dur,120000),
          offer:Math.max(1,Math.round(q*price*(0.95+Math.random()*0.2))),
          haggles:0,ready:false
        });
        modal.className='hidden';
        if(typeof say==='function')say('Listed '+q+'x '+name+' in your Shop.');
        if(typeof save==='function')save();
        if(typeof render==='function')render();
      };
    }
    draw();
  }

  function tickListings(){
    const list=ensureListings();
    if(!list.length)return;
    const now=Date.now();
    let changed=false;
    for(const L of list){
      if(!L.ready&&now>=L.sellAt){
        L.ready=true;
        changed=true;
      }
    }
    if(changed){
      if(typeof save==='function')save();
      if(typeof S!=='undefined'&&(S.tab==='market'||S.tab==='shop')&&typeof render==='function')render();
    }
  }
  setInterval(tickListings,1000);

  if(typeof VIEWS!=='undefined'){
    function renderPlayerShop(pane){
      const list=ensureListings();
      const traders=ensureTraders();
      const now=Date.now();
      let html='<div class="card"><h3>🏪 Your Shop</h3><p style="color:var(--mute);font-size:12px">Items listed from your Inventory sell after a short timer — tap them when ready to collect your '+coinTag()+' coins, or trade directly with visiting customers below.</p>';
      if(!list.length){
        html+='<p style="color:var(--mute);padding:8px 0">No items listed yet. Tap any item in your <b>Inventory</b> to list it here.</p>';
      }else{
        html+='<div class="rsh-wrap">';
        list.forEach((L,idx)=>{
          const left=Math.max(0,Math.ceil((L.sellAt-now)/1000));
          const ready=L.ready||left<=0;
          const name=typeof nm==='function'?nm(L.id):L.id;
          html+='<div class="rsh-item" data-idx="'+idx+'">'
            +'<div class="rsh-top"><span>'+L.qty+'x '+name+'</span><span>'+L.total+' '+coinTag()+' coins</span></div>'
            +'<div class="rsh-sub">'+(ready?'<b style="color:#7ef29d">✅ Ready! Tap Collect to claim</b>':'⏳ Selling in '+left+'s...')+'</div>'
            +'<div class="rsh-btns">'
            +(ready?'<button type="button" class="acc" data-act="collect" data-idx="'+idx+'">Collect '+L.offer+' '+coinTag()+' coins</button>':'')
            +(L.haggles<3?'<button type="button" class="hag" data-act="hag" data-idx="'+idx+'">Haggle +15% ('+L.offer+' '+coinTag()+')</button>':'')
            +'</div></div>';
        });
        html+='</div>';
      }
      html+='</div><div class="card"><h3>🧑 Visiting Traders & Customers</h3><p style="color:var(--mute);font-size:12px">Traders looking for specific items at bonus prices. Sell from your Inventory or haggle!</p><div class="rsh-wrap">';
      traders.forEach((T,tidx)=>{
        const have=ownedCount(T.id);
        const canSell=have>=T.q;
        html+='<div class="rsh-item">'
          +'<div class="rsh-top"><span>'+T.trader+'</span><span>'+T.offer+' '+coinTag()+' coins</span></div>'
          +'<div class="rsh-cust">Wants: <b>'+T.q+'x '+T.n+'</b> (You have: '+have+')</div>'
          +'<div class="rsh-btns">'
          +(canSell?'<button type="button" class="acc" data-tact="sell" data-tidx="'+tidx+'">Sell '+T.q+'x for '+T.offer+' '+coinTag()+'</button>':'<button type="button" disabled style="opacity:.45">Need '+T.q+'x</button>')
          +(T.haggles<2?'<button type="button" class="hag" data-tact="hag" data-tidx="'+tidx+'">Haggle +15%</button>':'')
          +'</div></div>';
      });
      html+='</div></div>';
      if(pane){
        pane.innerHTML=html;
        pane.querySelectorAll('[data-act]').forEach(btn=>{
          btn.onclick=()=>{
            const idx=parseInt(btn.dataset.idx,10);
            const L=list[idx];if(!L)return;
            if(btn.dataset.act==='collect'){
              S.coins=(S.coins||0)+L.offer;
              if(typeof say==='function')say('Collected '+L.offer+' coins for '+L.qty+'x '+(typeof nm==='function'?nm(L.id):L.id)+'!');
              list.splice(idx,1);
              if(typeof save==='function')save();
              render();
            }else if(btn.dataset.act==='hag'){
              L.haggles++;
              if(Math.random()<0.65){
                L.offer=Math.round(L.offer*1.15);
                if(typeof say==='function')say('Customer agreed! New price: '+L.offer+' coins.');
              }else{
                L.offer=Math.max(1,Math.round(L.offer*0.92));
                if(typeof say==='function')say('Customer hesitated! Price dropped to '+L.offer+' coins.');
              }
              if(typeof save==='function')save();
              render();
            }
          };
        });
        pane.querySelectorAll('[data-tact]').forEach(btn=>{
          btn.onclick=()=>{
            const tidx=parseInt(btn.dataset.tidx,10);
            const T=traders[tidx];if(!T)return;
            if(btn.dataset.tact==='sell'){
              if(ownedCount(T.id)<T.q)return;
              takeOwned(T.id,T.q);
              S.coins=(S.coins||0)+T.offer;
              if(typeof say==='function')say('Sold '+T.q+'x '+T.n+' to '+T.trader+' for '+T.offer+' coins!');
              traders.splice(tidx,1);
              if(typeof save==='function')save();
              render();
            }else if(btn.dataset.tact==='hag'){
              T.haggles++;
              if(Math.random()<0.6){
                T.offer=Math.round(T.offer*1.15);
                if(typeof say==='function')say(T.trader+' agreed! New offer: '+T.offer+' coins.');
              }else{
                T.offer=Math.max(1,Math.round(T.offer*0.92));
                if(typeof say==='function')say(T.trader+' lowered offer to '+T.offer+' coins.');
              }
              if(typeof save==='function')save();
              render();
            }
          };
        });
      }
      return html;
    }

    VIEWS.shop=VIEWS.market=function(){return renderPlayerShop(null);};

    const _rSell=render;
    render=function(){
      const r=_rSell.apply(this,arguments);
      const pane=document.getElementById('pane');
      if(typeof S!=='undefined'&&(S.tab==='market'||S.tab==='shop')&&pane){
        renderPlayerShop(pane);
      }
      if(typeof S!=='undefined'&&(S.tab==='pack'||S.tab==='inv'||S.tab==='bag')&&pane){
        pane.querySelectorAll('.sq[data-a="info"]').forEach(el=>{
          const id=el.dataset.i;
          if(!id||el._rslBound)return;
          el._rslBound=true;
          el.addEventListener('click',e=>{
            e.preventDefault();e.stopImmediatePropagation();
            openSellModal(id);
          },true);
        });
        pane.querySelectorAll('.rec[data-a="equip"]').forEach(el=>{
          const id=el.dataset.i;
          if(!id||el.querySelector('.rsl-btn'))return;
          const have=typeof inv==='function'?inv(id):(S.inv&&S.inv[id]||0);
          if(have>0){
            const b=document.createElement('button');
            b.type='button';b.className='rsl-btn';b.textContent='Sell';
            b.onclick=e=>{e.preventDefault();e.stopPropagation();openSellModal(id);};
            el.appendChild(b);
          }
        });
      }
      return r;
    };
  }
})();

;(function(){
  if(typeof IT==='undefined')return;
  const NEW_GEAR=[
    {id:'h_leather',n:'Leather Hood',c:'head',l:1,a:'helm',col:1,hp:6,def:2,sh:0,atk:0,cr:1,v:18,r:[['hide',4]],d:'Light leather headgear'},
    {id:'h_iron',n:'Iron Helm',c:'head',l:4,a:'helm',col:2,hp:14,def:5,sh:4,atk:0,cr:1,v:55,r:[['iron',5]],d:'Forged iron helmet'},
    {id:'h_mithril',n:'Mithril Greathelm',c:'head',l:9,a:'helm',col:5,hp:28,def:10,sh:10,atk:1,cr:2,v:160,r:[['mithril',5],['core',1]],d:'Radiant mithril helm'},

    {id:'lg_leather',n:'Leather Greaves',c:'legs',l:1,a:'armor',col:1,hp:8,def:2,sh:0,atk:0,cr:0,v:20,r:[['hide',5]],d:'Supple leg guards'},
    {id:'lg_iron',n:'Iron Platelegs',c:'legs',l:4,a:'armor',col:2,hp:18,def:6,sh:4,atk:0,cr:0,v:60,r:[['iron',6]],d:'Sturdy iron leg armor'},
    {id:'lg_mithril',n:'Mithril Greaves',c:'legs',l:9,a:'armor',col:5,hp:34,def:12,sh:8,atk:0,cr:1,v:175,r:[['mithril',6],['core',1]],d:'Lightweight mithril legplates'},

    {id:'bt_leather',n:'Traveler Boots',c:'boots',l:1,a:'boot',col:1,hp:4,def:1,sh:0,atk:1,cr:2,v:16,r:[['hide',3],['silk',2]],d:'Swift leather boots'},
    {id:'bt_iron',n:'Iron Sabatons',c:'boots',l:4,a:'boot',col:2,hp:10,def:4,sh:2,atk:1,cr:3,v:50,r:[['iron',4],['hide',2]],d:'Armored boots'},
    {id:'bt_mithril',n:'Mithril Striders',c:'boots',l:9,a:'boot',col:5,hp:20,def:8,sh:6,atk:2,cr:5,v:150,r:[['mithril',4],['silk',4]],d:'Enchanted mithril boots'},

    {id:'gl_leather',n:'Leather Gloves',c:'gloves',l:1,a:'gloves',col:1,hp:2,def:1,sh:0,atk:2,cr:2,v:16,r:[['hide',3]],d:'Snug archer gloves'},
    {id:'gl_iron',n:'Iron Gauntlets',c:'gloves',l:4,a:'gloves',col:2,hp:6,def:3,sh:2,atk:4,cr:3,v:52,r:[['iron',4]],d:'Heavy spiked gauntlets'},
    {id:'gl_mithril',n:'Mithril Vambraces',c:'gloves',l:9,a:'gloves',col:5,hp:14,def:6,sh:6,atk:8,cr:5,v:155,r:[['mithril',4],['fang',2]],d:'Masterwork mithril gloves'},

    {id:'oh_wood',n:'Oak Buckler',c:'offhand',l:1,a:'shield',col:1,hp:6,def:3,sh:8,atk:0,cr:0,v:22,r:[['log',5],['copper',2]],d:'Sturdy wooden shield'},
    {id:'oh_iron',n:'Iron Kite Shield',c:'offhand',l:4,a:'shield',col:2,hp:12,def:7,sh:18,atk:1,cr:0,v:70,r:[['iron',6]],d:'Towering iron shield'},
    {id:'oh_mithril',n:'Mithril Aegis',c:'offhand',l:9,a:'shield',col:5,hp:24,def:14,sh:34,atk:2,cr:2,v:210,r:[['mithril',6],['scale',2]],d:'Aegis of the vanguard'},

    {id:'rg_copper',n:'Copper Band',c:'ring',l:1,a:'ring',col:1,hp:4,def:1,sh:0,atk:2,cr:3,v:24,r:[['copper',4]],d:'Polished copper ring'},
    {id:'rg_silver',n:'Silver Signet',c:'ring',l:4,a:'ring',col:3,hp:8,def:2,sh:4,atk:4,cr:6,v:75,r:[['silver',4],['gem',1]],d:'Engraved silver ring'},
    {id:'rg_gold',n:'Gold Dragon Ring',c:'ring',l:8,a:'ring',col:4,hp:16,def:4,sh:8,atk:8,cr:10,v:200,r:[['gold',4],['scale',2]],d:'Royal dragon signet'},

    {id:'am_bone',n:'Bone Talisman',c:'amulet',l:1,a:'amulet',col:1,hp:8,def:1,sh:4,atk:1,cr:2,v:25,r:[['bone',6],['silk',2]],d:'Carved bone charm'},
    {id:'am_emerald',n:'Emerald Pendant',c:'amulet',l:5,a:'amulet',col:3,hp:18,def:3,sh:10,atk:3,cr:4,v:90,r:[['silver',3],['gem',2]],d:'Glowing forest gem'},
    {id:'am_arcane',n:'Arcane Heart',c:'amulet',l:9,a:'amulet',col:5,hp:32,def:6,sh:20,atk:6,cr:7,v:230,r:[['mithril',3],['core',2],['wisp',2]],d:'Pulsing arcane relic'}
  ];
  NEW_GEAR.forEach(g=>{if(!IT.some(x=>x.id===g.id))IT.push(g);});

  // Monster drops for new gear
  if(window.__RPG_HOOKS&&typeof window.__RPG_HOOKS.add==='function'){
    window.__RPG_HOOKS.add('foeDown','093-new-gear-drops',function(next){
      const f=typeof fight!=='undefined'?fight:null;
      const wasDead=f&&f.dead;
      const res=next();
      if(f&&!wasDead&&f.hp<=0&&Math.random()<0.18){
        const maxLv=Math.max(1,(f.l||1)+2);
        const pool=NEW_GEAR.filter(g=>g.l<=maxLv);
        if(pool.length){
          const drop=pool[Math.floor(Math.random()*pool.length)];
          if(!S.items)S.items={};
          S.items[drop.id]=(S.items[drop.id]||0)+1;
          if(typeof say==='function')say('Looted '+drop.n+'!');
          if(typeof save==='function')save();
        }
      }
      return res;
    });
  }

  const CLASS_WEAPONS={
    warrior:['sword','axe','great','hammer','spear','katana','club','shield'],
    tank:['sword','hammer','great','club','shield'],
    archer:['bow','dagger','spear'],
    mage:['staff','wand','orb'],
    rogue:['dagger','katana','rapier','sword'],
    healer:['staff','club','hammer','shield']
  };
  function canClassEquip(it){
    if(!it)return false;
    const cls=typeof S!=='undefined'&&S.cls?S.cls:'warrior';
    if(it.cls&&it.cls!==cls)return false;
    if(it.c==='w'||it.c==='offhand'){
      const allowed=CLASS_WEAPONS[cls];
      if(allowed&&it.a&&!allowed.includes(it.a))return false;
    }
    return true;
  }

  const st=document.createElement('style');
  st.textContent=`
    .req-wrap{display:grid;grid-template-columns:340px 1fr;gap:16px;align-items:start}
    @media(max-width:820px){.req-wrap{grid-template-columns:1fr}}
    .req-doll{background:#0f1720;border:1px solid #3c5166;border-radius:14px;padding:16px}
    .req-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;max-width:306px;margin:8px auto}
    .req-slot{height:84px;border-radius:11px;border:1px solid #3c5166;background:rgba(255,255,255,.04);display:flex;flex-direction:column;align-items:center;justify-content:center;cursor:pointer;position:relative;padding:4px;transition:border-color .15s,background .15s}
    .req-slot:hover{border-color:#d4af5f;background:rgba(212,175,95,.1)}
    .req-slot.empty{opacity:.65}
    .req-slot .ico{width:36px;height:36px;display:flex;align-items:center;justify-content:center;font-size:24px}
    .req-slot .ico svg,.req-slot .ico img{width:32px;height:32px}
    .req-slot small{font-size:11px;color:#b7cde0;margin-top:4px;max-width:84px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;font-weight:600}
    .req-stats{background:#0f1720;border:1px solid #3c5166;border-radius:14px;padding:16px}
    .req-srow{display:flex;justify-content:space-between;padding:7px 0;border-bottom:1px solid rgba(255,255,255,.06);font-size:13px}
    .req-srow:last-child{border-bottom:none}
    #req-modal{position:fixed;inset:0;z-index:96;background:rgba(0,0,0,.72);display:flex;align-items:center;justify-content:center;padding:12px}
    #req-modal.hidden{display:none}
    .req-mcard{width:100%;max-width:390px;max-height:82vh;overflow-y:auto;background:#131c26;border:1px solid #d4af5f;border-radius:14px;padding:16px;color:#f3e8ce}
    .req-opt{display:flex;align-items:center;justify-content:space-between;gap:8px;padding:9px;border-radius:9px;background:rgba(255,255,255,.04);border:1px solid rgba(255,255,255,.1);margin-top:7px;cursor:pointer}
    .req-opt:hover{border-color:#d4af5f}
    .req-opt.act{border-color:#4caf50;background:rgba(76,175,80,.12)}
    .req-opt.locked{opacity:.45;cursor:not-allowed}
  `;
  document.head.appendChild(st);

  const eqModal=document.createElement('div');
  eqModal.id='req-modal';
  eqModal.className='hidden';
  document.body.appendChild(eqModal);

  const SLOT_META={
    head:{label:'Head',ico:'🪖'},
    amulet:{label:'Amulet',ico:'📿'},
    offhand:{label:'Offhand',ico:'🛡️'},
    gloves:{label:'Gloves',ico:'🧤'},
    a:{label:'Body',ico:'🦺'},
    w:{label:'Weapon',ico:'⚔️'},
    legs:{label:'Legs',ico:'👖'},
    ring:{label:'Ring',ico:'💍'},
    boots:{label:'Boots',ico:'🥾'},
    x:{label:'Axe',ico:'🪓'},
    p:{label:'Tool',ico:'⛏️'}
  };
  const GRID_ORDER=[null,'head',null,'amulet','a','offhand','gloves','legs','w','ring','boots','p'];/*rsk-axe-slot-v64*//*rsk-axe-bag-v65*/

  function openSlotPicker(slot){
    const meta=SLOT_META[slot]||{label:slot,ico:'📦'};
    const eqId=S.eq&&S.eq[slot];
    const owned=IT.filter(i=>i.c===slot&&(S.items&&S.items[i.id]>0||eqId===i.id));
    eqModal.className='';
    let html='<div class="req-mcard"><div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:8px"><b>'+meta.ico+' '+meta.label+' Slot</b><button type="button" id="req-close" style="background:#263442;color:#fff;border:none;border-radius:6px;padding:4px 9px;cursor:pointer">✕</button></div>';
    if(eqId&&!['w','a','p','x'].includes(slot)){
      html+='<button type="button" id="req-unequip" style="width:100%;padding:7px;border-radius:7px;border:1px solid #c76;background:#3a1d1d;color:#ffd0d0;font-weight:700;cursor:pointer;margin-bottom:6px">Unequip Current</button>';
    }
    if(!owned.length){
      html+='<p style="color:#9fb3c8;font-size:12px">No owned gear for this slot yet. Craft gear in Blacksmith or loot it from monsters!</p>';
    }else{
      owned.forEach(it=>{
        const isEq=eqId===it.id;
        const okCls=canClassEquip(it);
        const stTxt=[it.atk?'ATK +'+it.atk:'',it.def?'DEF +'+it.def:'',it.hp?'HP +'+it.hp:'',it.sh?'SH +'+it.sh:'',it.cr?'CRIT +'+it.cr+'%':''].filter(Boolean).join(' · ');
        const tag=isEq?'Equipped':(!okCls?'Class restricted':'Equip');
        html+='<div class="req-opt'+(isEq?' act':'')+(okCls?'':' locked')+'" data-eq="'+it.id+'" data-ok="'+(okCls?1:0)+'"><div><b>'+it.n+'</b><div style="font-size:11px;color:#9fb3c8">'+stTxt+'</div></div><span style="font-size:11px;font-weight:700;color:'+(isEq?'#7ef29d':okCls?'#ffe49c':'#ff8a7a')+'">'+tag+'</span></div>';
      });
    }
    html+='</div>';
    eqModal.innerHTML=html;
    document.getElementById('req-close').onclick=()=>{eqModal.className='hidden';};
    eqModal.onclick=e=>{if(e.target===eqModal)eqModal.className='hidden';};
    const uq=document.getElementById('req-unequip');
    if(uq)uq.onclick=()=>{delete S.eq[slot];eqModal.className='hidden';if(typeof save==='function')save();render();};
    eqModal.querySelectorAll('.req-opt').forEach(row=>{
      row.onclick=()=>{
        if(row.dataset.ok!=='1'){if(typeof say==='function')say('Your class cannot equip that item.');return;}
        const id=row.dataset.eq;
        if(!S.eq)S.eq={};
        S.eq[slot]=id;
        eqModal.className='hidden';
        if(typeof say==='function')say('Equipped '+(IT.find(x=>x.id===id)?.n||id)+'.');
        if(typeof save==='function')save();
        render();
      };
    });
  }

  function renderAdventurerEquipment(pane){
    const slotsHtml=GRID_ORDER.map(slot=>{
      if(!slot)return '<div></div>';
      const meta=SLOT_META[slot];
      const eqId=S.eq&&S.eq[slot];
      const it=eqId?IT.find(x=>x.id===eqId):null;
      let ico=meta.ico;
      if(it&&typeof iIcon==='function'){try{ico=iIcon(it)}catch(_){}}
      return '<div class="req-slot'+(it?'':' empty')+'" data-slot="'+slot+'" title="'+meta.label+(it?': '+it.n:' (Empty)')+'"><span class="ico">'+ico+'</span><small>'+(it?it.n:meta.label)+'</small></div>';
    }).join('');

    const clsName=(typeof CLS!=='undefined'&&S.cls&&CLS[S.cls])?CLS[S.cls].n:(S.cls||'Adventurer');
    const stats=[
      ['Class', clsName],
      ['Combat Level', typeof L==='function'?L('combat'):1],
      ['Max HP', typeof maxHp==='function'?maxHp():20],
      ['Max Shield', typeof maxSh==='function'?maxSh():0],
      ['Attack Power', typeof atkPow==='function'?atkPow().toFixed(1):1],
      ['Attack Speed', typeof wInt==='function'?(1/wInt()).toFixed(1)+'/s':'1.0/s'],
      ['Crit Chance', (typeof critCh==='function'?critCh().toFixed(1):0)+'%'],
      ['Defense', typeof defn==='function'?defn().toFixed(1):0]
    ];

    pane.innerHTML='<div class="card"><h3>🛡️ Equipment & Stats</h3><p style="color:var(--mute);font-size:12px;margin-bottom:12px">Tap any slot to equip or change gear (craft in Blacksmith or loot from monsters).</p><div class="req-wrap"><div class="req-doll"><div class="req-grid">'+slotsHtml+'</div></div><div class="req-stats"><h4 style="margin:0 0 8px;color:#ffd978">Combat Stats</h4>'+stats.map(r=>'<div class="req-srow"><span>'+r[0]+'</span><b>'+r[1]+'</b></div>').join('')+'</div></div></div>';

    pane.querySelectorAll('.req-slot[data-slot]').forEach(el=>{
      el.onclick=()=>openSlotPicker(el.dataset.slot);
    });
  }

  const _rAdv=render;
  render=function(){
    const r=_rAdv.apply(this,arguments);
    if(typeof S!=='undefined'&&S.tab==='adv'){
      const pane=document.getElementById('pane');
      if(pane){let done=false;if(window.__rpgAdvScreen){try{window.__rpgAdvScreen(pane);done=true}catch(err){console.error('adventurer screen',err)}}if(!done)renderAdventurerEquipment(pane)}
    }
    return r;
  };
})();
