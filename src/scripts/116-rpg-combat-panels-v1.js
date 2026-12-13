/*rcp-v2: four independent Adventuring side windows; desktop only. */
(function(){
  if(window.__RCP_V2)return;window.__RCP_V2=1;
  var KEY='rpg-combat-panels-v2',DESK=901,GAP=10,HND=30,MAXW=260,MINW=140;
  var DEF={
    battle:{side:'l',title:'Battle log',icon:'⚔',tabs:[['events','Events']]},
    loot:{side:'l',title:'Loot history',icon:'✦',tabs:[['summary','Summary']]},
    character:{side:'r',title:'Character',icon:'♙',tabs:[['gear','Gear'],['stats','Stats'],['class','Class']]},
    monster:{side:'r',title:'Monster',icon:'☠',tabs:[['overview','Overview'],['drops','Drops']]}
  };
  var st={};
  Object.keys(DEF).forEach(function(k){st[k]={open:false,tab:DEF[k].tabs[0][0]}});
  try{
    var old=JSON.parse(localStorage.getItem(KEY)||'null');
    if(old)Object.keys(DEF).forEach(function(k){var v=old[k];if(v){if(typeof v.open==='boolean')st[k].open=v.open;if(DEF[k].tabs.some(function(t){return t[0]===v.tab}))st[k].tab=v.tab}});
    var legacy=JSON.parse(localStorage.getItem('rpg-combat-panels-v1')||'null');
    if(legacy){if(legacy.l&&legacy.l.open)st.battle.open=true;if(legacy.r&&legacy.r.open)st.character.open=true}
  }catch(e){}
  function save(){try{localStorage.setItem(KEY,JSON.stringify(st))}catch(e){}}
  function S0(){try{return S}catch(e){return null}}
  function F0(){try{return fight}catch(e){return null}}
  function mode(){var s=S0();if(!s||s.tab!=='fight')return null;return F0()?'C':(s.dg?'B':'A')}
  function esc(x){return String(x==null?'':x).replace(/[&<>"']/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]})}
  function n(x){return Math.round(Number(x)||0).toLocaleString('en-US')}
  function call(fn,fallback){try{return fn()}catch(e){return fallback}}
  function panelHtml(k){
    var d=DEF[k];
    return '<div class="rcp-clip"><section class="rcp-body"><header class="rcp-head"><span>'+d.icon+'</span>'+d.title+'</header><nav class="rcp-tabs">'+d.tabs.map(function(t){return '<button type="button" class="rcp-tab" data-t="'+t[0]+'">'+t[1]+'</button>'}).join('')+'</nav><div class="rcp-panes"></div></section></div><button type="button" class="rcp-h" aria-label="'+d.title+'" aria-expanded="false"><span class="rcp-hi"></span><span class="rcp-ht">'+d.title+'</span></button>';
  }
  var css=[
    '.rcp{position:fixed;z-index:85;display:flex;align-items:flex-start;pointer-events:none;font:12px/1.4 system-ui,"Segoe UI",Arial,sans-serif;color:#e8f3ff}',
    '.rcp-l{flex-direction:row}.rcp-r{flex-direction:row-reverse}',
    '.rcp-clip{width:var(--rcp-w,240px);height:100%;overflow:hidden;pointer-events:none}',
    '.rcp.open .rcp-clip{pointer-events:auto}',
    '.rcp-body{height:100%;box-sizing:border-box;display:flex;flex-direction:column;background:linear-gradient(155deg,rgba(8,32,48,.98),rgba(5,17,31,.98));border:1px solid rgba(120,210,240,.48);border-radius:14px;box-shadow:0 10px 28px #0009,inset 0 0 0 1px #8deaff18;transition:transform .25s ease,opacity .25s ease;opacity:0}',
    '.rcp-l .rcp-body{transform:translateX(100%)}.rcp-r .rcp-body{transform:translateX(-100%)}.rcp.open .rcp-body{transform:none;opacity:1}',
    '.rcp-head{display:flex;align-items:center;gap:8px;padding:10px 12px 7px;font:700 13px Georgia,serif;color:#f2f8ff;letter-spacing:.25px;text-shadow:0 0 10px #3fe0ff35}',
    '.rcp-tabs{display:flex;gap:4px;padding:0 8px 7px;border-bottom:1px solid #55cce044}',
    '.rcp-tab{flex:1;min-width:0;padding:6px 4px;border:1px solid #70cde044;border-radius:8px;background:linear-gradient(#17384e,#10283b);color:#cfe3f5;font:600 11px system-ui,Arial,sans-serif;cursor:pointer}',
    '.rcp-tab.on{background:linear-gradient(#218fc0,#12618f);color:#fff;border-color:#67e4ff;box-shadow:0 0 10px #3fe0ff45}',
    '.rcp-panes{flex:1;min-height:0;overflow:auto;padding:10px;scrollbar-width:thin;scrollbar-color:#397b98 #091a29}',
    '.rcp-h{pointer-events:auto;flex:0 0 '+HND+'px;width:'+HND+'px;height:102px;margin-top:14px;padding:3px 0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px;border:1px solid #54c9e7;border-radius:9px;background:linear-gradient(160deg,#153b53,#0a2033);color:#d7f7ff;cursor:pointer;box-shadow:0 6px 18px #0008}',
    '.rcp-h:hover,.rcp.open .rcp-h{background:linear-gradient(160deg,#17658a,#0b314b);box-shadow:0 0 13px #3fe0ff55}',
    '.rcp-ht{writing-mode:vertical-rl;font:700 10px system-ui,Arial,sans-serif;letter-spacing:.35px}',
    '.rcp-hi{font:700 15px/1 Arial,sans-serif}.rcp-l .rcp-hi:before{content:"‹"}.rcp-r .rcp-hi:before{content:"›"}.rcp.open .rcp-hi:before{content:"×"}',
    '.rcp-card{margin:0 0 8px;padding:8px 9px;border:1px solid #64cce533;border-radius:9px;background:linear-gradient(145deg,#123047aa,#0a1c2caa)}',
    '.rcp-card b{color:#f2d28c}.rcp-muted{color:#9fb8c9}.rcp-grid{display:grid;grid-template-columns:1fr 1fr;gap:6px}.rcp-stat{padding:7px;border:1px solid #5fc7e533;border-radius:8px;background:#10283a}.rcp-stat small{display:block;color:#9fb8c9}.rcp-stat strong{color:#f2d28c;font-size:13px}',
    '.rcp-row{display:flex;align-items:center;justify-content:space-between;gap:8px;padding:6px 2px;border-bottom:1px solid #6bcde51c}.rcp-row:last-child{border:0}.rcp-row span{min-width:0;overflow-wrap:anywhere}.rcp-tag{color:#9fc9dc;font-size:10px}.rcp-empty{padding:18px 6px;text-align:center;color:#9fb8c9}',
    '.rcp-clear{width:100%;margin-top:9px;padding:7px;border:1px solid #61cce566;border-radius:8px;background:#12334a;color:#dff7ff;cursor:pointer}'
  ].join('\n');
  var tag=document.createElement('style');tag.id='rcp-v2-css';tag.textContent=css;document.head.appendChild(tag);
  var roots={};
  function build(k){
    var r=document.createElement('div');r.id='rcp-'+k;r.className='rcp rcp-'+DEF[k].side;r.innerHTML=panelHtml(k);
    r.querySelector('.rcp-h').addEventListener('click',function(){st[k].open=!st[k].open;save();paint(k);layout()});
    r.querySelectorAll('.rcp-tab').forEach(function(b){b.addEventListener('click',function(){st[k].tab=b.getAttribute('data-t');save();paint(k)})});
    document.body.appendChild(r);roots[k]=r;paint(k);
  }
  function paint(k){var r=roots[k];if(!r)return;r.classList.toggle('open',st[k].open);r.querySelector('.rcp-h').setAttribute('aria-expanded',st[k].open?'true':'false');r.querySelectorAll('.rcp-tab').forEach(function(b){b.classList.toggle('on',b.dataset.t===st[k].tab)});draw(k)}
  function content(k){
    var s=S0()||{},f=F0(),cls=call(function(){return CLS[s.cls]},null);
    if(k==='battle'){
      var ev=s.blog&&Array.isArray(s.blog.events)?s.blog.events:[];
      return ev.length?ev.slice(0,200).map(function(e){return '<div class="rcp-row"><span>'+esc(e.text)+'</span><small class="rcp-tag">'+esc(e.time||'')+'</small></div>'}).join(''):'<div class="rcp-empty">No battle events yet. Start a fight to record actions and damage.</div>';
    }
    if(k==='loot'){
      var b=s.blog||{},items=b.items||{},ids=Object.keys(items).sort(function(a,c){return (items[c]||0)-(items[a]||0)});
      var out='<div class="rcp-grid"><div class="rcp-stat"><small>Victories</small><strong>'+n(b.n)+'</strong></div><div class="rcp-stat"><small>Combat XP</small><strong>'+n(b.xp)+'</strong></div><div class="rcp-stat"><small>Coins gained</small><strong>'+n(b.coins)+'</strong></div><div class="rcp-stat"><small>Item types</small><strong>'+ids.length+'</strong></div></div><div class="rcp-card"><b>Collected drops</b>';
      out+=ids.length?ids.map(function(id){return '<div class="rcp-row"><span>'+esc(call(function(){return nm(id)},id))+'</span><strong>×'+n(items[id])+'</strong></div>'}).join(''):'<div class="rcp-empty">No drops collected yet.</div>';
      out+='</div><div class="rcp-card"><b>Recent victories</b>';
      out+=(b.last||[]).length?(b.last||[]).slice(0,20).map(function(e){return '<div class="rcp-row"><span>'+esc(e.f||'Enemy')+'<small class="rcp-tag">+'+n(e.xp)+' XP · +'+n(e.c)+' coins</small></span></div>'}).join(''):'<div class="rcp-empty">No victories yet.</div>';
      return out+'</div><button class="rcp-clear" type="button" data-rcp-clear="loot">Reset loot history</button>';
    }
    if(k==='monster'){
      if(!f)return '<div class="rcp-empty">No active monster. Enter a dungeon room or start an encounter.</div>';
      if(st[k].tab==='drops'){
        var ds=call(function(){return DROPS[f.n]||[]},[]);
        return ds.length?'<div class="rcp-card"><b>Possible drops</b>'+ds.map(function(d){return '<div class="rcp-row"><span>'+esc(call(function(){return nm(d[0])},d[0]))+'</span><small class="rcp-tag">'+n(d[2])+'–'+n(d[3])+'</small></div>'}).join('')+'</div>':'<div class="rcp-empty">No drop table is available for this monster.</div>';
      }
      return '<div class="rcp-card"><b>'+esc(f.n)+'</b><p class="rcp-muted">'+(f.fin?'Greater boss':f.b?'Boss':f.elite?'Elite enemy':'Current encounter')+'</p><div class="rcp-grid"><div class="rcp-stat"><small>Health</small><strong>'+n(f.hp)+' / '+n(f.max)+'</strong></div><div class="rcp-stat"><small>Armor</small><strong>'+n(f.def)+'</strong></div><div class="rcp-stat"><small>Reward XP</small><strong>'+n(f.xp)+'</strong></div><div class="rcp-stat"><small>Coins</small><strong>'+n(f.c)+'</strong></div></div></div>';
    }
    if(k==='character'){
      if(st[k].tab==='gear'){
        var slots=[['w','Weapon'],['a','Armor'],['p','Off-hand'],['h','Head'],['g','Gloves'],['b','Boots']];
        return '<div class="rcp-card"><b>Equipped gear</b>'+slots.map(function(x){var it=call(function(){return item(x[0])},null);return '<div class="rcp-row"><span>'+x[1]+'</span><strong>'+esc(it&&it.n||'Empty')+'</strong></div>'}).join('')+'</div>';
      }
      if(st[k].tab==='stats'){
        var vals=[['Attack',call(function(){return atkPow().toFixed(1)},'—')],['Defense',call(function(){return defn().toFixed(1)},'—')],['Critical chance',call(function(){return critCh().toFixed(1)+'%'},'—')],['Critical damage',call(function(){return '×'+critMul().toFixed(2)},'—')],['Max HP',call(maxHp,'—')],['Max shield',call(maxSh,'—')],['Attack speed',call(function(){return (1/wInt()).toFixed(2)+'/s'},'—')],['Kills',n(s.kills)]];
        return '<div class="rcp-grid">'+vals.map(function(v){return '<div class="rcp-stat"><small>'+v[0]+'</small><strong>'+v[1]+'</strong></div>'}).join('')+'</div>';
      }
      var lines=call(function(){return CAB.lines(s.cls)||[]},[]);
      return '<div class="rcp-card"><b>'+esc(cls&&cls.n||s.cls||'Adventurer')+'</b><p class="rcp-muted">'+esc(cls&&cls.d||'Class information is not available.')+'</p></div><div class="rcp-card"><b>Class abilities</b>'+(lines.length?lines.map(function(x){return '<div class="rcp-row"><span>'+esc(x)+'</span></div>'}).join(''):'<div class="rcp-empty">No ability details available.</div>')+'</div>';
    }
    return '';
  }
  function draw(k){var r=roots[k];if(!r)return;var box=r.querySelector('.rcp-panes');if(!box)return;var h=content(k);if(box.innerHTML!==h)box.innerHTML=h}
  function layout(){
    if(!roots.battle)return;
    var pane=document.getElementById('pane'),m=mode(),cw=document.documentElement.clientWidth;
    if(!pane||!m||cw<DESK){Object.keys(roots).forEach(function(k){roots[k].style.display='none'});return}
    var pr=pane.getBoundingClientRect(),tb=document.getElementById('rsk-top'),top=(tb?tb.getBoundingClientRect().bottom:0)+10;
    var lr=document.getElementById('rsk-left'),rr=document.getElementById('rsk-right');
    var sideInfo={l:{keys:['battle','loot'],space:pr.left-GAP-HND-4,edge:pr.left-GAP-HND},r:{keys:['character','monster'],space:cw-pr.right-GAP-HND-4,edge:pr.right+GAP}};
    Object.keys(sideInfo).forEach(function(side){
      var a=sideInfo[side],opened=a.keys.filter(function(k){return st[k].open}),free=side==='l'?Math.max(0,a.edge-(lr&&lr.getBoundingClientRect().right<pr.left?lr.getBoundingClientRect().right+8:8)):Math.max(0,(rr?cw-235:cw-8)-a.edge);
      var w=Math.max(MINW,Math.min(MAXW,free>=MINW?free:Math.min(240,a.space)));
      var totalH=Math.max(220,Math.min(560,window.innerHeight-top-14)),split=opened.length>1,gap=split?8:0,h=split?Math.max(150,(totalH-gap)/2):totalH;
      a.keys.forEach(function(k,i){
        var r=roots[k];r.style.display=a.space<MINW?'none':'flex';r.style.setProperty('--rcp-w',Math.round(Math.min(w,a.space))+'px');var y=split?top+i*(h+gap):(st[k].open?top:(opened.length?top+112:top+i*112));r.style.top=y+'px';r.style.height=h+'px';
        if(side==='l'){r.style.left=Math.round(pr.left-GAP-HND-Math.min(w,a.space))+'px';r.style.right='auto'}else{r.style.left=Math.round(pr.right+GAP)+'px';r.style.right='auto'}
        r.setAttribute('data-mode',m);
      });
    });
  }
  function soon(){if(soon.q)return;soon.q=requestAnimationFrame(function(){soon.q=0;try{layout()}catch(e){}})}
  document.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('[data-rcp-clear]');if(!b)return;var s=S0();if(!s)return;if(b.dataset.rcpClear==='loot'){s.blog={n:0,xp:0,coins:0,items:{},last:[],events:[]};call(save,function(){});draw('loot');draw('battle')}});
  function init(){var p=document.getElementById('pane');if(!p){setTimeout(init,300);return}Object.keys(DEF).forEach(build);try{new MutationObserver(soon).observe(p,{childList:true,subtree:true,attributes:true,attributeFilter:['class','style']});new ResizeObserver(soon).observe(p)}catch(e){}window.addEventListener('resize',soon);setInterval(function(){Object.keys(DEF).forEach(draw);soon()},800);soon()}
  window.RCP={st:st,mode:mode,layout:layout,paint:paint,draw:draw};
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init);else init();
})();