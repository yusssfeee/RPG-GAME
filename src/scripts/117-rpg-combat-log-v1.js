
/*rcl-v1: combat side panels, step 2 (battle log).*/
(function(){
  if(window.__RCL_V1||!window.__RPG_HOOKS)return;window.__RCL_V1=1;
  var MAX=20,shown=null,armed=0,view='total';/*rsk-lootrar-v1*/
  function rc(id){try{return rar(id)[1]}catch(e){return '#cfcfc4'}}
  (function(){
    function T(){return document.getElementById('rpg-item-tooltip-v2')}
    document.addEventListener('pointerover',function(e){
      if(e.pointerType==='touch')return;
      var b=e.target.closest&&e.target.closest('#rcp-loot [data-i]');
      if(!b||b.contains(e.relatedTarget))return;
      var t=T();if(!t||!window.__rpgCardHtml)return;
      try{
        var id=b.getAttribute('data-i');
        t.style.setProperty('--tip-rarity',rc(id));
        t.innerHTML=window.__rpgCardHtml(id,{});
        t.classList.add('show');
        var r=b.getBoundingClientRect(),w=Math.min(350,innerWidth-24),h=t.offsetHeight||150,x=r.right+12;
        if(x+w>innerWidth-8)x=Math.max(8,r.left-w-12);
        t.style.left=x+'px';t.style.top=Math.max(8,Math.min(innerHeight-h-8,r.top-h/2))+'px';
      }catch(er){}
    });
    document.addEventListener('pointerout',function(e){
      var b=e.target.closest&&e.target.closest('#rcp-loot [data-i]');
      if(!b||b.contains(e.relatedTarget))return;
      var t=T();if(t)t.classList.remove('show');
    });
  })();
  function get(){
    var b=S.blog;
    if(!b||typeof b!=='object')b=S.blog={n:0,xp:0,coins:0,items:{},last:[]};
    return b;
  }
  function gained(now,before){
    var out=[];Object.keys(now||{}).forEach(function(id){var q=(now[id]||0)-(before[id]||0);if(q>0)out.push([id,q])});return out;
  }
  window.__RPG_HOOKS.add('foeDown','119-combat-log',function(next){
    var f=fight;
    if(!f||f.dead||f.hp>0)return next();
    var inv0=Object.assign({},S.inv),it0=Object.assign({},S.items),c0=S.coins,x0=S.xp.combat;
    var res=next();
    if(!res)return res;
    try{
      var b=get(),xp=Math.max(0,S.xp.combat-x0),coins=Math.max(0,S.coins-c0),drops=gained(S.inv,inv0).concat(gained(S.items,it0));
      b.n++;b.xp+=xp;b.coins+=coins;
      drops.forEach(function(d){b.items[d[0]]=(b.items[d[0]]||0)+d[1]});
      b.last.unshift({f:f.n,xp:xp,c:coins,d:drops});b.last.length=Math.min(b.last.length,MAX);
      save();draw();
    }catch(e){console.error('combat log',e)}
    return res;
  });

  function esc(s){return String(s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
  function name(id){try{var it=IT.find(function(x){return x.id===id});return it?it.n:nm(id)}catch(e){return id}}
  function ico(id){try{var it=IT.find(function(x){return x.id===id});return '<i class="rcl-ic">'+((it?iIcon(it):gIcon(id))||icon('chest','#d6ad62'))+'</i>'}catch(e){try{return '<i class="rcl-ic">'+icon('chest','#d6ad62')+'</i>'}catch(x){return ''}}}
  function num(n){return Math.round(n).toLocaleString('en-US')}
  function html(b){
    b.items=b.items||{};b.last=b.last||[];
    var ids=Object.keys(b.items).sort(function(a,c){return b.items[c]-b.items[a]});
    var sum='<div class="rcl-sum"><span>Wins <b>'+num(b.n||0)+'</b></span><span>XP <b>'+num(b.xp||0)+'</b></span><span>Coins <b>'+num(b.coins||0)+'</b></span></div>';
    var total=(ids.length?ids.map(function(id){return '<div class="rcl-row" data-i="'+esc(id)+'"><span>'+ico(id)+'<span style="color:'+rc(id)+'">'+esc(name(id))+'</span></span><b>\u00d7'+num(b.items[id])+'</b></div>'}).join(''):'<p class="rcp-soon">No drops yet.</p>');
    var latest=b.last.map(function(e){return '<div class="rcl-f"><b>'+esc(e.f)+'</b><small>+'+num(e.xp)+' XP \u00b7 +'+num(e.c)+' coins</small>'+
        (e.d.length?'<small>'+e.d.map(function(d){return '<span class="rcl-d" data-i="'+esc(d[0])+'">'+ico(d[0])+'<span style="color:'+rc(d[0])+'">'+esc(name(d[0]))+'</span> \u00d7'+d[1]+'</span>'}).join('')+'</small>':'')+'</div>'}).join('')||'<p class="rcp-soon">No fights yet.</p>';
    return '<div class="rcl-tabs">'+[['total','Total loot'],['latest','Latest loot']].map(function(t){return '<button type="button" class="rcl-tab'+(view===t[0]?' on':'')+'" data-v="'+t[0]+'">'+t[1]+'</button>'}).join('')+'</div>'+sum+'<div class="rcl-list">'+(view==='total'?total:latest)+'</div>'+
      '<button type="button" class="rcl-reset">'+(armed>Date.now()?'Confirm?':'Reset log')+'</button>';
  }
  function draw(){
    var el=document.querySelector('#rcp-loot .rcp-pane[data-t="log"]');if(!el)return;
    var h=html(S.blog&&S.blog.items?S.blog:{n:0});
    if(h===shown&&el.querySelector('.rcl-tabs'))return;
    el.innerHTML=shown=h;
  }
  var tag=document.createElement('style');tag.id='rcl-v1-css';
  tag.textContent='body.rpg-pregame .rcp{display:none!important}.rcl-sum{display:flex;flex-wrap:wrap;gap:4px 10px;color:#9fb6cc}.rcl-sum b{color:#f8d99b}'+
    '.rcl-h{margin:10px 0 4px;font:700 11px system-ui,Arial,sans-serif;color:#d7b169}'+
    '.rcl-ic{display:inline-flex;width:20px;height:20px;vertical-align:middle;margin-right:5px}.rcl-ic>*{width:100%!important;height:100%!important;object-fit:contain}.rcl-d{display:flex;align-items:center}.rcl-row{align-items:center;display:flex;justify-content:space-between;gap:8px;padding:2px 0}'+
    '.rcl-f{padding:5px 0;border-top:1px solid #8a704944}.rcl-f small{display:block;color:#9fb6cc}'+
    '.rcl-reset{width:100%;margin-top:8px;padding:6px;border:1px solid #8a704988;border-radius:8px;background:#132238;color:#cfe3f5;cursor:pointer}';
  tag.textContent+='.rcl-tabs{position:sticky;top:-10px;z-index:2;display:flex;gap:4px;margin:-10px 0 6px;padding:8px 0 4px;background:transparent}.rcl-row[data-i],.rcl-d[data-i]{cursor:help}#rcp-loot .rcp-panes{overflow:hidden}#rcp-loot .rcp-pane.on[data-t="log"]{display:flex;flex-direction:column;height:100%;min-height:0}#rcp-loot .rcl-tabs{position:static;margin:0 0 6px;padding:0;flex:none}#rcp-loot .rcl-sum{flex:none;padding:0 0 6px;margin:0 0 4px;border-bottom:1px solid #8a704966}#rcp-loot .rcl-list{flex:1;min-height:0;overflow:auto;padding-right:4px}.rcl-tab,.rcp-body .rcl-reset{transition:box-shadow .2s,background .2s,color .2s}.rcl-tab:hover,.rcp-body .rcl-reset:hover{box-shadow:0 0 9px rgba(215,177,105,.4)!important;background:rgba(215,177,105,.16)!important;color:#fff!important}/*rsk-lootfix-v1*/'+
    '.rcl-tab{flex:1;padding:4px;border:1px solid #8a704988;border-radius:8px;background:#132238;color:#cfe3f5;font:600 11px system-ui,Arial,sans-serif;cursor:pointer}'+
    '.rcl-tab.on{background:#2a4a6e;color:#fff;border-color:#d7b169}'+
    '.rcp-body .rce-x,.rcp-body .rcl-reset{position:absolute!important;top:6px!important;right:10px!important;bottom:auto!important;width:auto!important;margin:0!important;z-index:5!important;'+
    'padding:2px 8px!important;font:600 10px system-ui,Arial,sans-serif!important;border:1px solid #8a704988!important;border-radius:999px!important;background:#132238!important;color:#cfe3f5!important;box-shadow:none!important;cursor:pointer}';
  document.head.appendChild(tag);
  document.addEventListener('click',function(ev){
    if(!ev.target.closest)return;var tb=ev.target.closest('.rcl-tab');if(tb){view=tb.getAttribute('data-v');draw();return}if(!ev.target.closest('.rcl-reset'))return;
    if(armed>Date.now()){armed=0;S.blog={n:0,xp:0,coins:0,items:{},last:[]};save()}else armed=Date.now()+3000;
    draw();
  });
  setInterval(function(){try{draw()}catch(e){}},1000);
})();
