/*rsk-top-bar-v34*/
(function(){
if(window.__rskTop)return;window.__rskTop=1;
var BAR=78;
var ORDER=['farm','fish','barn','mine','wood','cook','smith','carp','leather','tailor','arcane','alch','fight','trade'];
var MIN='(min-width:1200px)';
var CSS=[
'html body{padding-top:'+BAR+'px!important}',
'html{scroll-padding-top:'+BAR+'px}',
'@media '+MIN+'{html body #rsk-rail#rsk-rail{display:none!important}}',
'.rsk-side-xp{display:none!important}',
/* ---- top bar: skills (icon + name) ---- */
'#rsk-top{position:fixed;top:0;left:0;right:0;height:'+BAR+'px;z-index:90;display:flex;align-items:center;gap:6px;padding:0 10px;box-sizing:border-box;overflow-x:auto;overflow-y:hidden;scrollbar-width:thin;background:rgba(8,14,24,.96);;border-bottom:1px solid rgba(212,175,95,.5);box-shadow:0 4px 14px rgba(0,0,0,.5);font-family:system-ui,"Segoe UI",Tahoma,sans-serif}',
'.rt-chip{position:relative;flex:1 1 84px;min-width:76px;max-width:118px;height:68px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:3px;padding:6px 4px 3px;box-sizing:border-box;border-radius:12px;background:rgba(255,255,255,.05);border:1px solid rgba(255,255,255,.09);color:#f7ebd0;cursor:pointer;font:inherit}',
'.rt-chip:hover{background:rgba(255,255,255,.11)}',
'.rt-chip.on{border-color:rgba(255,255,255,.09);background:rgba(255,255,255,.05);box-shadow:none}.rt-chip.on .rt-nm{color:#ffd778}.rt-chip.on .rt-ic{border-color:#ffd778;box-shadow:0 0 0 2px rgba(255,215,120,.85),0 0 9px 2px rgba(255,215,120,.5)}',
'.rt-ic{flex:0 0 40px;width:40px;height:40px;transition:box-shadow .2s,border-color .2s;border-radius:50%;background:rgb(23,33,43);border:1px solid rgba(214,189,120,.6);display:flex;align-items:center;justify-content:center;overflow:hidden}',
'.rt-ic svg,.rt-ic img{width:33px;height:33px;display:block}',
'.rt-nm{max-width:100%;font:700 13px/1.15 system-ui,"Segoe UI",Tahoma,sans-serif;color:#f7ebd0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;text-shadow:0 1px 2px rgba(0,0,0,.6)}',
/* ---- right bar: other tabs + gold + settings ---- */
'#rsk-right{position:fixed;right:8px;top:'+(BAR+8)+'px;z-index:80;display:none;flex-direction:column;gap:8px;width:208px;box-sizing:border-box;padding:8px;border-radius:16px;background:rgba(10,18,28,.8);border:1px solid rgba(255,255,255,.1);box-shadow:0 6px 18px rgba(0,0,0,.45);max-height:calc(100vh - '+(BAR+16)+'px);overflow-y:auto;scrollbar-width:thin;font-family:system-ui,"Segoe UI",Tahoma,sans-serif}',
'@media '+MIN+'{html body #rsk-right,html body #rsk-left{display:flex!important}html body #rsk-gear2{display:none!important}}',
'#rsk-right .rr-grid{display:grid;grid-template-columns:1fr 1fr;gap:6px}',
'#rsk-right .rt-chip{flex:none;min-width:0;max-width:none;width:100%}',
'#rsk-coin{display:flex;align-items:center;gap:10px;padding:8px 12px;border-radius:12px;background:linear-gradient(135deg,rgba(255,215,120,.22),rgba(255,215,120,.06));border:1px solid rgba(255,215,120,.55);box-shadow:inset 0 0 12px rgba(255,215,120,.12)}',
'#rsk-coin i{flex:0 0 28px;width:28px;height:28px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#fff2b8,#e0a82a 62%,#a8720f);border:2px solid #8f5f0a;box-shadow:0 0 8px rgba(255,200,80,.5);box-sizing:border-box}',
'#rsk-coin span{display:flex;flex-direction:column;gap:3px;min-width:0}',
'#rsk-coin small{font:700 10px/1 system-ui,"Segoe UI",sans-serif;letter-spacing:.1em;text-transform:uppercase;color:#d9bd7a}',
'#rsk-coin b{font:900 22px/1.05 system-ui,"Segoe UI",sans-serif;color:#ffe6a6;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}',
'#rsk-gear{display:flex;align-items:center;justify-content:center;gap:8px;height:38px;border-radius:10px;border:1px solid rgba(212,175,95,.6);background:rgba(255,255,255,.05);color:#ffd778;font:700 13px system-ui,"Segoe UI",sans-serif;cursor:pointer}',
'#rsk-gear:hover{background:rgba(255,255,255,.12)}',
'#rsk-gear span:first-child{font-size:17px;line-height:1}',
'#rsk-gear2{position:sticky;right:0;flex:0 0 auto;margin-left:auto;width:40px;height:40px;border-radius:10px;border:1px solid rgba(212,175,95,.6);background:rgba(8,14,24,.98);color:#ffd778;font-size:18px;line-height:1;cursor:pointer;box-shadow:-8px 0 8px rgba(8,14,24,.98)}',
'#rsk-menu{position:fixed;z-index:95;display:none;flex-direction:column;gap:6px;min-width:150px;padding:8px;border-radius:12px;background:rgba(8,14,24,.97);border:1px solid rgba(212,175,95,.5);box-shadow:0 8px 20px rgba(0,0,0,.55)}',
'#rsk-menu.open{display:flex}',
'#rsk-menu button{width:100%;margin:0}',
/* ---- left bar: levels (ring icon + xp + progress), display only ---- */
'#rsk-left{position:fixed;left:8px;top:'+(BAR+8)+'px;z-index:80;display:none;flex-direction:column;gap:4px;width:216px;box-sizing:border-box;padding:8px;border-radius:16px;background:rgba(10,18,28,.8);border:1px solid rgba(255,255,255,.1);box-shadow:0 6px 18px rgba(0,0,0,.45);max-height:calc(100vh - '+(BAR+16)+'px);overflow-y:auto;scrollbar-width:thin;font-family:system-ui,"Segoe UI",Tahoma,sans-serif;user-select:none;cursor:default}',
'.lf-row{display:flex;align-items:center;gap:10px;height:var(--lfh,56px);padding:0 6px;box-sizing:border-box;border-radius:12px;border:1px solid transparent;flex:0 0 auto;transition:background .2s,box-shadow .2s,border-color .2s}',
'.lf-ic{position:relative;flex:0 0 var(--lfi,48px);width:var(--lfi,48px);height:var(--lfi,48px);border-radius:50%;background:conic-gradient(#46d39a var(--p,0%),rgba(70,211,154,.16) 0)}',
'.lf-core{position:absolute;top:4px;left:4px;right:4px;bottom:4px;border-radius:50%;background:rgb(23,33,43);border:1px solid rgba(214,189,120,.55);display:flex;align-items:center;justify-content:center;overflow:hidden}',
'.lf-core svg,.lf-core img{width:calc(var(--lfi,48px) - 14px);height:calc(var(--lfi,48px) - 14px);display:block}',
'.lf-lv{position:absolute;top:-4px;right:-5px;min-width:20px;height:20px;padding:0 4px;box-sizing:border-box;border-radius:10px;background:#0f1c2a;border:2px solid #46d39a;color:#fff;font:800 11px/16px system-ui,"Segoe UI",sans-serif;font-style:normal;text-align:center;white-space:nowrap}',
'.lf-row.on{border-color:rgba(255,215,120,.8);background:rgba(255,215,120,.12);box-shadow:0 0 12px rgba(255,215,120,.25)}',
'.lf-tx{flex:1 1 auto;min-width:0;display:flex;flex-direction:column;gap:5px}',
'.lf-xp{font:700 12px/1 system-ui,"Segoe UI",sans-serif;color:#bff3da;white-space:nowrap}',
'.lf-r2{display:flex;align-items:center;gap:6px}',
'.lf-bar{flex:1 1 auto;height:8px;border-radius:5px;background:rgba(255,255,255,.14);overflow:hidden}',
'.lf-fill{display:block;height:100%;width:0;border-radius:5px;background:linear-gradient(90deg,#3fc08a,#69e0a4);transition:width .25s}',
'.lf-pc{flex:0 0 auto;min-width:32px;text-align:right;font:800 10px system-ui,"Segoe UI",sans-serif;color:#cfeee0}',
/* ---- xp gain bubbles (next to the left bar) ---- */
'#rsk-gl{position:fixed;top:0;left:0;width:0;height:0;z-index:88;pointer-events:none}',
'#rsk-gl .rt-gain{position:absolute;display:flex;gap:6px;padding:3px 9px;border-radius:9px;background:rgba(8,14,24,.96);border:1px solid rgba(255,255,255,.16);box-shadow:0 3px 8px rgba(0,0,0,.5);font:800 13px/1.2 system-ui,"Segoe UI",sans-serif;white-space:nowrap;opacity:0;transform:translate(-6px,-50%);transition:opacity .2s,transform .2s}',
'#rsk-gl .rt-gain.show{opacity:1;transform:translate(0,-50%)}',
'#rsk-gl .gb{color:#69e0a4;font-weight:800}',
'#rsk-gl .gx{color:#fff;font-weight:800;font-size:13px}',
'#rsk-gl .gw{color:#fff}',
'#rsk-gl .gy{color:#ffd23f}',
'#rsk-gl .gx:empty{display:none}',
'@media '+MIN+'{html body #gainfeed,html body .rpg-xp-flash{display:none!important}}',
'#rsk-feed{display:flex;flex-direction:column;gap:0;margin-top:4px}',
'#rsk-feed:empty{display:none}',
'@media '+MIN+'{html body .rsk-xtoast{display:none!important}}',
'#rsk-feed .rf-i{padding:5px 9px;border-radius:9px;background:rgba(255,255,255,.05);border:1px solid rgba(255,255,255,.12);color:#e9f1ff;font:700 12px/1.3 system-ui,"Segoe UI",sans-serif;word-break:break-word}',
'#rsk-feed .rf-i i{color:#ffd778;font-style:normal}',
'#rsk-feed .rf-i{display:flex;align-items:center;gap:7px}',
'#rsk-feed .rf-i{margin-top:4px;max-height:60px;overflow:hidden;animation:rfIn .32s ease;transition:opacity .32s ease,transform .32s ease,max-height .36s ease,margin .36s ease,padding .36s ease,border-width .36s ease}',
'#rsk-feed .rf-i.out{opacity:0;transform:translateX(18px);max-height:0;margin-top:0;padding-top:0;padding-bottom:0;border-width:0}',
'#rsk-feed .rf-i.pulse{animation:rfPulse .5s ease}',
'#rsk-feed .rf-tx{display:flex;flex-direction:column;min-width:0}',
'#rsk-feed .rf-add{display:block;max-height:0;opacity:0;overflow:hidden;transform:translateY(6px);color:#ffd778;font:900 12px/1 system-ui,"Segoe UI",sans-serif;transition:max-height .22s ease,opacity .22s ease,transform .22s ease,margin .22s ease}',
'#rsk-feed .rf-add.show{max-height:16px;opacity:1;transform:none;margin-bottom:3px}',
'@keyframes rfIn{from{opacity:0;transform:translateX(18px) scale(.96)}to{opacity:1;transform:none}}',
'@keyframes rfPulse{0%{background:rgba(255,215,120,.38)}100%{background:rgba(255,255,255,.05)}}',
'#rsk-feed .rf-ic{width:24px;height:24px;flex:0 0 24px;object-fit:contain;image-rendering:pixelated;display:inline-block}'
].join('\n');
var st=document.createElement('style');st.id='rsk-top-css';st.textContent=CSS;(document.head||document.documentElement).appendChild(st);

function mkDiv(id){var d=document.createElement('div');d.id=id;return d;}
var topBar=mkDiv('rsk-top'),left=mkDiv('rsk-left'),right=mkDiv('rsk-right'),layer=mkDiv('rsk-gl'),menu=mkDiv('rsk-menu'),coin=mkDiv('rsk-coin'),grid=document.createElement('div');
grid.className='rr-grid';coin.innerHTML='<i></i><span><small>Gold</small><b>0</b></span>';
var gear=document.createElement('button');gear.type='button';gear.id='rsk-gear';gear.innerHTML='<span>\u2699</span><span>Settings</span>';
var gear2=document.createElement('button');gear2.type='button';gear2.id='rsk-gear2';gear2.textContent='\u2699';
right.appendChild(gear);right.appendChild(coin);right.appendChild(grid);
var feed=mkDiv('rsk-feed');right.appendChild(feed);
/*sb51*/
/*sb52*/
var wallet=mkDiv('rsk-wallet');wallet.appendChild(coin);wallet.appendChild(gear);topBar.appendChild(wallet);/*sb53*/var ci=coin.querySelector('i');if(ci)ci.innerHTML='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M12 6.5v11"/><path d="M14.8 9.5c0-1.6-5.6-1.6-5.6 0 0 2.5 5.6 1.2 5.6 3.6 0 1.7-5.6 1.7-5.6 0"/></svg>';
function rrFeedPos(){
  try{
    var rr=document.getElementById('rsk-right');if(!rr||!feed)return;
    var r=rr.getBoundingClientRect();if(r.width<2||r.height<2)return;
    var t=Math.round(r.bottom+8),h=innerHeight-t-8;
    feed.style.top=t+'px';feed.style.maxHeight=Math.max(0,h)+'px';
    feed.style.visibility=h<70?'hidden':'visible';
  }catch(e){}
}
setInterval(rrFeedPos,400);window.addEventListener('resize',rrFeedPos);
function rrOrder(){
  var W=['chronicle','progress','shop','skill tree','adventurer','rebirth','backpack'];
  var ch=[].slice.call(grid.children);
  function rk(c){var n=c.querySelector('.rt-nm'),t=((n?n.textContent:c.textContent)||'').trim().toLowerCase(),i=W.indexOf(t);if(t==='chronicle')c.style.display='none';return i<0?99:i;}
  var so=ch.map(function(c,i){return{c:c,i:i,k:rk(c)};}).sort(function(a,b){return a.k-b.k||a.i-b.i;});
  var diff=so.some(function(o,j){return o.c!==ch[j];});
  if(diff)so.forEach(function(o){grid.appendChild(o.c);});
}
(function(){
  var s=document.createElement('style');s.id='rsk-sb51-css';
  s.textContent='#rsk-wallet{display:none}@media '+MIN+'{'+[
    'html body #rsk-top{right:0!important}',
    'html body #rsk-right{width:109px!important}',
    'html body #rsk-right .rr-grid{grid-template-columns:1fr!important;gap:6px!important}',
    
    'html body #rsk-coin{flex-direction:column;gap:3px;padding:6px 4px;text-align:center}',
    'html body #rsk-coin span{align-items:center}',
    'html body #rsk-coin b{font-size:17px}',
    'html body #rsk-coin i{flex:0 0 22px;width:22px;height:22px}',
    'html body #rsk-gear{height:34px;font-size:12px;gap:5px}',
    'html body #rsk-feed{position:fixed;right:8px;top:200px;width:210px;box-sizing:border-box;padding:6px 8px 8px;border-radius:16px;background:rgba(10,18,28,.8);border:1px solid rgba(255,255,255,.1);box-shadow:0 6px 18px rgba(0,0,0,.45);overflow:hidden;justify-content:flex-start;margin:0;z-index:82;pointer-events:none}',
    'html body #rsk-feed .rf-i{margin-top:4px}',
    
    '@keyframes rfUp{from{opacity:0;transform:translateY(18px) scale(.96)}to{opacity:1;transform:none}}',
    /*sb52*/'html body #rsk-wallet{order:99;flex:none;display:flex;align-items:center;gap:6px}',
    'html body #rsk-wallet #rsk-coin{flex-direction:row;gap:7px;padding:4px 10px 4px 8px;border-radius:11px}',
    'html body #rsk-wallet #rsk-coin i{flex:0 0 20px;width:20px;height:20px;display:flex;background:none;border:0;border-radius:0;box-shadow:none;color:#f5c451;filter:drop-shadow(0 0 3px rgba(255,200,80,.45))}','html body #rsk-wallet #rsk-coin i svg{width:100%;height:100%;display:block}',
    'html body #rsk-wallet #rsk-coin span{align-items:flex-start;gap:2px}',
    'html body #rsk-wallet #rsk-coin small{font-size:9px}',
    'html body #rsk-wallet #rsk-coin b{font:800 18px/1 Bahnschrift,"Segoe UI Variable Display","Segoe UI",system-ui,sans-serif;font-variant-numeric:tabular-nums;letter-spacing:.02em}',
    'html body #rsk-wallet #rsk-gear{width:34px;height:34px;padding:0;flex:none}',
    'html body #rsk-wallet #rsk-gear span:nth-child(2){display:none}',
    'html body #rsk-wallet #rsk-gear span:first-child{font-size:18px}'
  ].join('')+'}';
  (document.head||document.documentElement).appendChild(s);
})();

function fmtQ(n){try{return n.toLocaleString('en-US');}catch(e){return String(n);}}
function feedOut(e){
  if(e.__out)return;e.__out=1;clearTimeout(e.__k);clearTimeout(e.__d);e.classList.add('out');
  setTimeout(function(){if(e.parentNode)e.remove();},420);
}
function feedSet(e){e.__sp.textContent='+'+fmtQ(e.__shown)+' '+e.__nm;}
function feedApply(e){
  clearTimeout(e.__d);
  if(e.__out)return;
  e.__shown+=e.__pend;e.__pend=0;e.__run=0;
  feedSet(e);
  e.__badge.classList.remove('show');
  e.classList.remove('pulse');void e.offsetWidth;e.classList.add('pulse');
}
function rskFeed(txt,col,max,icon){
  txt=(txt||'').replace(/\s+/g,' ').trim();
  if(!txt||txt.length>(max||80)||(!max&&/\bXP\b/i.test(txt)))return;
  var m=txt.match(/^\+?\s*(\d[\d,]*)\s+(.+)$/),key,q=0,nm='';
  if(m){q=parseInt(m[1].replace(/,/g,''),10);nm=m[2];key=nm.toLowerCase();}else key=txt.toLowerCase();
  var kids=feed.children,e=null,i;
  for(i=0;i<kids.length;i++){if(kids[i].__key===key&&!kids[i].__out){e=kids[i];break;}}
  if(e){
    if(m){
      e.__q+=q;e.__pend+=q;
      e.__badge.textContent='+'+fmtQ(e.__pend);e.__badge.classList.add('show');
      if(!e.__run){e.__run=1;clearTimeout(e.__d);e.__d=setTimeout(function(){feedApply(e);},1500);}
    }else{e.__c++;e.__cnt.textContent=' \u00d7'+e.__c;}
    clearTimeout(e.__k);e.__k=setTimeout(function(){feedOut(e);},9500);
    return;
  }
  e=document.createElement('div');e.className='rf-i';e.__key=key;e.__q=q;e.__shown=q;e.__pend=0;e.__run=0;e.__c=1;e.__nm=nm;
  var tx=document.createElement('span');tx.className='rf-tx';
  var bd=document.createElement('b');bd.className='rf-add';
  var sp=document.createElement('span');sp.textContent=m?'+'+fmtQ(q)+' '+nm:txt;if(col)sp.style.color=col;
  var ct=document.createElement('i');
  tx.appendChild(bd);tx.appendChild(sp);
  if(icon)e.appendChild(icon);e.appendChild(tx);e.appendChild(ct);
  e.__sp=sp;e.__cnt=ct;e.__badge=bd;
  feed.appendChild(e);
  var live=[];for(i=0;i<feed.children.length;i++)if(!feed.children[i].__out)live.push(feed.children[i]);
  while(live.length>8)feedOut(live.shift());
  e.__k=setTimeout(function(){feedOut(e);},8000);
}
function iconOf(n){
  try{
    var e=n.querySelector('img,svg,canvas');
    if(e){
      if(e.tagName==='CANVAS'){var im=new Image();im.src=e.toDataURL();im.className='rf-ic';return im;}
      var c=e.cloneNode(true);c.classList.add('rf-ic');return c;
    }
    var a=n.querySelectorAll('*');
    for(var i=0;i<a.length;i++){
      var bi=getComputedStyle(a[i]).backgroundImage;
      if(bi&&bi.indexOf('url(')>-1){var sp=document.createElement('span');sp.className='rf-ic';sp.style.backgroundImage=bi;sp.style.backgroundSize='contain';sp.style.backgroundRepeat='no-repeat';sp.style.backgroundPosition='center';return sp;}
    }
  }catch(x){}
  return null;
}
function rowTxt(n){var o=[],a=n.querySelectorAll('*');if(!a.length)a=[n];
  for(var i=0;i<a.length;i++){if(a[i].children.length)continue;var t=(a[i].textContent||'').trim();if(t&&t!=='undefined'&&t!=='null')o.push(t);}
  return o.join(' ');}
function off(k){try{return(localStorage.getItem('rskOff')||'').split(',').indexOf(k)>-1;}catch(e){return false;}}
var tDepth=0;
function wrapToast(name,ti){
  var o=window[name];if(typeof o!=='function'||o.__rsk)return;
  var w=function(){
    if(tDepth>0)return o.apply(this,arguments);
    tDepth++;var mo=new MutationObserver(function(){}),r;
    try{
      mo.observe(document.body,{childList:true,subtree:true});
      try{}catch(e){}
      r=o.apply(this,arguments);
    }finally{
      tDepth--;var rec=mo.takeRecords();mo.disconnect();
      rec.forEach(function(m){Array.prototype.forEach.call(m.addedNodes,function(n){if(n.nodeType===1)n.classList.add('rsk-xtoast');});});
    }
    return r;
  };
  w.__rsk=1;window[name]=w;
}
var feedOwner={};
function rskFeedSrc(src,txt,col,icon){
  var t=(txt||'').replace(/\s+/g,' ').trim(),m=t.match(/^\+?\s*(\d[\d,]*)\s+(.+)$/);
  if(m){
    var key=m[2].toLowerCase(),now=Date.now(),o=feedOwner[key];
    if(o&&o.src!==src&&now-o.t<4000){
      o.t=now;
      if(src==='gf'&&icon){var kd=feed.children;for(var i=0;i<kd.length;i++){if(kd[i].__key===key&&!kd[i].__out&&!kd[i].querySelector('.rf-ic')){kd[i].insertBefore(icon,kd[i].firstChild);break;}}}
      return;
    }
    feedOwner[key]={src:src,t:now};
  }
  rskFeed(t,col,0,icon);
}
function gfColor(r){var c=r.classList;return c.contains('coin')?'#ffd778':c.contains('gear')?'#c58cff':'#69e0a4';}
function gfRow(r){
  var t=rowTxt(r),m=t.match(/^\+?\s*(\d[\d,]*)\s+(.+)$/);
  if(!m){if(r.__seen||!t)return;r.__seen=1;rskFeedSrc('gf',t,gfColor(r),iconOf(r));return;}
  var q=parseInt(m[1].replace(/,/g,''),10),nm=m[2];
  if(r.__q==null){r.__q=q;rskFeedSrc('gf','+'+q+' '+nm,gfColor(r),iconOf(r));return;}
  if(q>r.__q){var dl=q-r.__q;r.__q=q;rskFeedSrc('gf','+'+dl+' '+nm,gfColor(r),null);}else r.__q=q;
}
function wrapFx(){
  try{var o=window.fx;if(typeof o!=='function'||o.__rsk)return;
    var w=function(t){try{if(typeof t==='string'){var x=t.replace(/<[^>]*>/g,'');if(/^\+\s*\d/.test(x)&&!/\b(XP|EXP|HP|MP|Energy|Mana)\b/i.test(x))rskFeedSrc('fx',x,'#69e0a4',null);}}catch(e){}return o.apply(this,arguments);};
    w.__rsk=1;window.fx=w;}catch(e){}
}
function hookFeed(){
  if(off('feed'))return;
  wrapFx();
  try{wrapToast('toast',0);wrapToast('note',1);}catch(e){}
  try{var g=document.getElementById('gainfeed');if(g&&!g.__rsk){g.__rsk=1;
    new MutationObserver(function(ms){
      var rows=[];
      ms.forEach(function(m){
        if(m.type==='childList'&&m.target===g){Array.prototype.forEach.call(m.addedNodes,function(n){if(n.nodeType===1&&rows.indexOf(n)<0)rows.push(n);});return;}
        var n=m.target;if(n&&n.nodeType===3)n=n.parentElement;
        var r=n&&n.closest?n.closest('.gn'):null;if(r&&r.parentNode===g&&rows.indexOf(r)<0)rows.push(r);
      });
      rows.forEach(gfRow);
    }).observe(g,{childList:true,subtree:true,characterData:true});}}catch(e){}
}
hookFeed();setInterval(hookFeed,1500);
/* toast killer (cheap): scans only body children (+1 level), no deep observers */
function tkWide(){try{return window.matchMedia(MIN).matches;}catch(e){return true;}}
function tkFits(r){var W=innerWidth,H=innerHeight;return r.width>=120&&r.width<=480&&r.left>W*0.55&&r.top<H*0.55&&r.bottom>0;}
function tkScan(){
  if(!tkWide()||document.hidden)return;
  try{
    var list=[],b=document.body.children,i,j;
    for(i=0;i<b.length&&i<80;i++){list.push(b[i]);var k=b[i].children;if(k.length<=40)for(j=0;j<k.length;j++)list.push(k[j]);}
    for(i=0;i<list.length;i++){
      var e=list[i];if(e.classList.contains('rsk-xtoast'))continue;
      var st=getComputedStyle(e);
      if((st.position!=='fixed'&&st.position!=='sticky')||st.display==='none'||st.visibility==='hidden')continue;
      if(e.closest(OWN+',[id*="tooltip" i],[class*="tooltip" i],#rpg-dock,nav'))continue;
      var r=e.getBoundingClientRect();
      if(tkFits(r)){if((e.textContent||'').trim().length>=8)e.classList.add('rsk-xtoast');continue;}
      if(r.width>480&&e.children.length<=20){
        for(j=0;j<e.children.length;j++){var c=e.children[j];if(c.classList.contains('rsk-xtoast'))continue;
          if(tkFits(c.getBoundingClientRect())&&(c.textContent||'').trim().length>=8)c.classList.add('rsk-xtoast');}
      }
    }
  }catch(x){}
}
var tkT=0;
function tkSoon(){if(tkT)return;tkT=setTimeout(function(){tkT=0;tkScan();},40);}
function tkStart(){
  if(tkStart.d||off('tk'))return;tkStart.d=1;
  try{new MutationObserver(function(){tkSoon();}).observe(document.body,{childList:true});}catch(e){}
  setInterval(tkScan,900);
}
if(document.readyState==='complete')setTimeout(tkStart,3000);
else window.addEventListener('load',function(){setTimeout(tkStart,3000);});


var xcache={};try{xcache=JSON.parse(localStorage.getItem('rsk-xpmax2')||'{}')||{};}catch(e){}
function saveX(){try{localStorage.setItem('rsk-xpmax2',JSON.stringify(xcache));}catch(e){}}
var tchips={},rchips={},rows={},srcs={},prevs={},sigS='',sigO='',lastXp=null,tick=0,pick=null,pickT=0;
function paintOn(k){var isSk=!!rows[k],q;
  for(q in tchips){var on=isSk&&q===k;tchips[q].classList.toggle('on',on);if(rows[q])rows[q].classList.toggle('on',on);}
  for(q in rchips)rchips[q].classList.toggle('on',q===k);}
function mkGain(){var g=document.createElement('div');g.className='rt-gain';g.innerHTML='<b class="gb"></b><span class="gx"></span>';layer.appendChild(g);return g;}
function placeGain(f){var r=f.chip.getBoundingClientRect();if(!r.width){f.gain.classList.remove('show');return;}f.gain.style.left=(r.right+8)+'px';f.gain.style.top=(r.top+r.height/2)+'px';}
function showGain(f,n,x,label){
  f.lastFlash=Date.now();
  f.gain.querySelector('.gb').textContent=label||('+'+fmtQ(Math.round(n))+' XP');
  var gxe=f.gain.querySelector('.gx'),xr=Math.round(x||0);
  if(xr>0){gxe.innerHTML='<span class="gw">('+fmtQ(Math.max(0,Math.round(n)-xr))+'</span> <span class="gy">+ '+fmtQ(xr)+' bonus</span><span class="gw">)</span>';}else gxe.textContent='';
  placeGain(f);f.gain.classList.add('show');
  clearTimeout(f.gT);f.gT=setTimeout(function(){f.gain.classList.remove('show');},1800);
}
function setGain(f,total,extra){showGain(f,total,extra);f.lastToast=Date.now();}

function esc(s){return s.replace(/[.*+?^${}()|[\]\\]/g,'\\$&');}
function setT(el,t){if(el.textContent!==t)el.textContent=t;}
function levelEl(it){var l=it.querySelector('.rsk-level');if(l&&/\d/.test(l.textContent||''))return l;var a=it.querySelectorAll('*');for(var i=0;i<a.length;i++){if(!a[i].children.length&&/^\s*\d+\s*$/.test(a[i].textContent||''))return a[i];}return null;}
function lvOf(it){var l=levelEl(it);if(!l)return null;var m=(l.textContent||'').match(/\d+/);return m?parseInt(m[0],10):null;}
function nameOf(it){var l=it.querySelector('.rsk-label');return((l&&l.textContent)||it.getAttribute('aria-label')||it.getAttribute('data-sk')||'').trim();}
function isActive(it){return /(^|\s)(active|on|sel|selected|cur|current)(\s|$)/.test(it.className||'')||it.getAttribute('aria-pressed')==='true'||it.getAttribute('aria-current')==='true'||it.getAttribute('aria-selected')==='true';}
function fromGradient(bg){
  if(!bg||bg.indexOf('conic-gradient')<0)return null;
  var s=bg.replace(/from\s+-?[\d.]+(?:deg|turn|rad)/,'');
  var m=s.match(/(\d+(?:\.\d+)?)%/);if(m)return Math.max(0,Math.min(100,parseFloat(m[1])));
  m=s.match(/(\d+(?:\.\d+)?)deg/);if(m)return Math.max(0,Math.min(100,parseFloat(m[1])/3.6));
  return null;
}
function pct(it){
  var els=[it.querySelector('.rsk-ring'),it.querySelector('.rsk-ic'),it],ps=['','::before','::after'];
  for(var i=0;i<els.length;i++){var e=els[i];if(!e)continue;
    for(var q=0;q<e.style.length;q++){var n=e.style[q];
      if(n.indexOf('--')===0&&n!=='--d'&&/pct|prog|fill|xp|^--p$/i.test(n)){var x=parseFloat(e.style.getPropertyValue(n));if(!isNaN(x))return x<=1?x*100:Math.min(100,x);}}
    for(var j=0;j<ps.length;j++){var v=fromGradient(getComputedStyle(e,ps[j]||null).backgroundImage);if(v!=null)return v;}
  }
  return null;
}
var OWN='#rsk-top,#rsk-left,#rsk-right,#rsk-gl,#rsk-menu,#rsk-rail,#rpg-sk-side,#rpg-sk-bottom';
function xpFromRing(list){
  var rs=document.querySelectorAll('.rpg-skill-ring[title]');
  for(var i=0;i<rs.length;i++){var r=rs[i];if(r.closest(OWN))continue;if(!r.getClientRects().length)continue;
    var m=(r.getAttribute('title')||'').match(/Level\s+(\d+)\D+?([\d,.]+)\s*\/\s*([\d,.]+)\s*XP/i);if(!m)continue;
    var row=r.closest('.sk')||r.parentElement,t=((row&&row.textContent)||'').toLowerCase();
    for(var j=0;j<list.length;j++){if(list[j].lv===parseInt(m[1],10)&&t.indexOf(list[j].name.toLowerCase())>=0)return{k:list[j].k,cur:m[2],max:m[3]};}
  }
  return null;
}
function ringMap(list){
  var map={},n=0,rs=document.querySelectorAll('.rpg-skill-ring[title]'),pass,i,j;
  for(pass=0;pass<2;pass++){
    for(i=0;i<rs.length;i++){var r=rs[i];if(r.closest(OWN))continue;
      var vis=!!r.getClientRects().length;if(pass===0?vis:!vis)continue;
      var m=(r.getAttribute('title')||'').match(/Level\s+(\d+)\D+?([\d,.]+)\s*\/\s*([\d,.]+)\s*XP/i);if(!m)continue;
      var row=r.closest('.sk')||r.parentElement,t=((row&&row.textContent)||'').toLowerCase(),best=null;
      for(j=0;j<list.length;j++){var nm=list[j].name.toLowerCase();if(nm&&t.indexOf(nm)>=0&&(!best||nm.length>best.name.length))best=list[j];}
      if(!best)continue;
      if(!map[best.k])n++;
      map[best.k]={k:best.k,cur:m[2],max:m[3],vis:vis};
    }
  }
  map.__n=n;return map;
}
function xpInfo(list,actKey,ring){
  if(!actKey||actKey==='-')return null;
  if(ring)return ring.k===actKey?ring:null;
  var sk=null,q;for(q=0;q<list.length;q++)if(list[q].k===actKey){sk=list[q];break;}
  if(!sk)return null;
  var T=Date.now();
  if(xpInfo.k===actKey&&xpInfo.e&&xpInfo.e.isConnected&&T-(xpInfo.t||0)<8000){
    var mm=(xpInfo.e.textContent||'').match(/^\s*([\d,.]+)\s*\/\s*([\d,.]+)\s*$/);
    if(mm)return(xpInfo.v={k:actKey,cur:mm[1],max:mm[2],soft:1});
  }
  if(xpInfo.k===actKey&&!xpInfo.e&&T-(xpInfo.t||0)<800)return xpInfo.v;
  xpInfo.t=T;xpInfo.k=actKey;xpInfo.e=null;
  var lvRe=new RegExp('(^|\\D)'+sk.lv+'(\\D|$)'),nm=sk.name.toLowerCase(),all=document.querySelectorAll('body *');
  for(var i=0;i<all.length;i++){var e=all[i];if(e.children.length)continue;
    var m=(e.textContent||'').match(/^\s*([\d,.]+)\s*\/\s*([\d,.]+)\s*$/);if(!m)continue;
    if(e.closest(OWN))continue;
    if(!e.getClientRects().length)continue;
    var p=e;
    for(var d=0;d<3;d++){p=p.parentElement;if(!p)break;var tx=p.textContent||'';
      if(tx.length<400&&lvRe.test(tx)&&tx.toLowerCase().indexOf(nm)>=0){xpInfo.e=e;return(xpInfo.v={k:actKey,cur:m[1],max:m[2],soft:1});}}
  }
  return(xpInfo.v=null);
}
var XSEL='.rpg-xp-flash,.rsk-side-xp,[data-xk]',pendX={};
function xnum(el){var m=el&&(el.textContent||'').match(/\+\s*([\d,.]+)\s*XP/i);return m?parseFloat(m[1].replace(/,/g,'')):null;}
function xKey(e){var m=(e.id||'').match(/^(?:rpg-xp-flash|rsk-side-xp)-(.+)$/);return m?m[1]:((e.getAttribute&&e.getAttribute('data-xk'))||null);}
function applyXp(k){
  var x=k==='fight'?'combat':k,a=k==='combat'?'fight':k;/*xp-key-alias*/
  var f=(rows[k]&&rows[k].__f)||(rows[a]&&rows[a].__f)||(rows[x]&&rows[x].__f);if(!f)return;
  var base=xnum(document.getElementById('rpg-xp-flash-'+a)||document.getElementById('rpg-xp-flash-'+x)),total=xnum(document.getElementById('rsk-side-xp-'+x)||document.getElementById('rsk-side-xp-'+a));
  if(total==null)total=xnum(document.querySelector('.v4x[data-xk="'+x+'"] b'));
  if(base==null&&total==null)return;
  if(base==null)base=total;if(total==null)total=base;
  setGain(f,Math.max(total,base),Math.max(0,total-base));
}
var updT=0,updT2=0,lastU=0;
function queueUpd(slow){
  if(!updT){var gap=slow?350:200,w=Math.max(30,gap-(Date.now()-lastU));updT=setTimeout(function(){updT=0;update();},w);}
  if(!slow&&!updT2){updT2=setTimeout(function(){updT2=0;update();},520);}
}
function railPct(it){
  var ic=it.querySelector('.rsk-ic');
  if(ic){var v=parseFloat(ic.style.getPropertyValue('--p'));if(!isNaN(v))return Math.max(0,Math.min(100,v));}
  var a=it.querySelectorAll('[style*="width"]'),r=null;
  for(var i=0;i<a.length;i++){var w=a[i].style.width;if(w&&w.slice(-1)==='%'){var x=parseFloat(w);if(!isNaN(x))r=Math.max(0,Math.min(100,x));}}
  return r;
}
var lastRingSig='';
function pollRing(){
  if(document.hidden)return;
  var rs=document.querySelectorAll('.rpg-skill-ring[title]'),sig='',i;
  for(i=0;i<rs.length&&i<60;i++){var r=rs[i];if(r.closest(OWN))continue;sig+=(r.getAttribute('title')||'')+'|';}
  var rl=document.querySelectorAll('.rsk-it'),rsig='';
  for(i=0;i<rl.length&&i<60;i++){if(rl[i].closest('#rsk-top,#rsk-left,#rsk-right'))continue;rsig+=railPct(rl[i])+'|';}
  sig+='#'+rsig;
  if(sig!==lastRingSig){lastRingSig=sig;if(Date.now()-lastU>60)update();else queueUpd();}
}
function hookRail(){
  var rl=document.getElementById('rpg-sk-side');
  if(!rl||rl.__rsk||off('xp'))return;rl.__rsk=1;
  try{new MutationObserver(function(){queueUpd(1);}).observe(rl,{subtree:true,attributes:true,characterData:true,childList:true,attributeFilter:['style','class','title','aria-pressed','aria-current']});}catch(e){}
}
function queueXp(k){if(!k||pendX[k])return;pendX[k]=setTimeout(function(){delete pendX[k];applyXp(k);queueUpd();},40);}
function xHit(n){
  if(n&&n.nodeType===3)n=n.parentElement;
  if(!n||n.nodeType!==1)return;
  if(n.closest&&n.closest('#rsk-top,#rsk-left,#rsk-right,#rsk-gl,#rsk-menu'))return;
  if(xpInfo.e&&(n===xpInfo.e||n.parentElement===xpInfo.e)){queueUpd();return;}
  if(n.classList&&(n.classList.contains('rpg-skill-ring')||n.classList.contains('sk'))){queueUpd();return;}
  if(n.childElementCount<=12&&n.querySelector&&n.querySelector('.rpg-skill-ring')){queueUpd();return;}
  if(n.childElementCount<=3){var tt=n.textContent;if(tt&&tt.length<40&&/^\s*[\d,.]+\s*\/\s*[\d,.]+\s*$/.test(tt)){queueUpd();return;}}
  var e=n.closest?n.closest(XSEL):null;if(e){queueXp(xKey(e));return;}
  if(n.childElementCount<=10&&n.querySelectorAll){var q=n.querySelectorAll(XSEL);for(var i=0;i<q.length;i++)queueXp(xKey(q[i]));}
}
if(!off('xp'))try{new MutationObserver(function(ms){ms.forEach(function(m){
  if(m.type==='characterData'){xHit(m.target);return;}
  Array.prototype.forEach.call(m.addedNodes,xHit);
});}).observe(document.documentElement,{childList:true,subtree:true,characterData:true});}catch(e){}

/* ---------- building blocks ---------- */
function cloneIcon(it,holder){
  if(holder.firstChild)return;
  var src=it.querySelector('.rsk-ic-core svg,.rsk-ic svg,.rsk-ic img,svg,img');if(!src)return;
  var cl=src.cloneNode(true);cl.removeAttribute('width');cl.removeAttribute('height');holder.appendChild(cl);
}
function rskGo(k,n){var b=srcs[k];if(!b||!b.isConnected){window.__rskGoStale=(window.__rskGoStale||0)+1;b=null;try{var d=collect(),a=d.sk.concat(d.ot),i;for(i=0;i<a.length;i++)if(a[i].k===k){b=a[i].it;break;}}catch(e){}}if(b&&b.isConnected){b.click();return;}if((n||0)<5)setTimeout(function(){rskGo(k,(n||0)+1);},80);}/*go-fix-v1*/function mkChip(k){
  var c=document.createElement('button');c.type='button';c.className='rt-chip';
  c.innerHTML='<span class="rt-ic"></span><span class="rt-nm"></span>';
  c.addEventListener('click',function(){pick=k;pickT=Date.now();paintOn(k);requestAnimationFrame(function(){setTimeout(function(){rskGo(k,0);},0);});});
  c.__f={ic:c.querySelector('.rt-ic'),nm:c.querySelector('.rt-nm')};return c;
}
function mkRow(){
  var r=document.createElement('div');r.className='lf-row';
  r.innerHTML='<span class="lf-ic"><span class="lf-core"></span><i class="lf-lv"></i></span><span class="lf-tx"><span class="lf-xp"></span><span class="lf-r2"><span class="lf-bar"><span class="lf-fill"></span></span><span class="lf-pc"></span></span></span>';
  r.__f={ic:r.querySelector('.lf-ic'),core:r.querySelector('.lf-core'),lv:r.querySelector('.lf-lv'),xp:r.querySelector('.lf-xp'),fill:r.querySelector('.lf-fill'),pc:r.querySelector('.lf-pc'),gain:mkGain(),chip:r};
  return r;
}
function collect(){
  var all=document.querySelectorAll('.rsk-it'),seen={},sk=[],ot=[];
  for(var i=0;i<all.length;i++){
    var it=all[i];if(it.closest('#rsk-top,#rsk-left,#rsk-right'))continue;
    var k=it.getAttribute('data-sk')||('n:'+nameOf(it));if(seen[k])continue;seen[k]=1;
    var lv=lvOf(it);
    if(lv==null)ot.push({k:k,it:it,name:nameOf(it)});else sk.push({k:k,it:it,lv:lv,name:nameOf(it)});
  }
  sk.sort(function(a,b){var x=ORDER.indexOf(a.k),y=ORDER.indexOf(b.k);x=x<0?99:x;y=y<0?99:y;return x-y;});
  return{sk:sk,ot:ot};
}
function clear(el,sel){var a=el.querySelectorAll(sel);for(var i=0;i<a.length;i++)a[i].remove();}

function fitLeft(){
  var n=left.querySelectorAll('.lf-row').length;if(!n)return;
  var avail=innerHeight-(BAR+16)-16-2-(n-1)*4,h=Math.max(40,Math.min(56,Math.floor(avail/n)));
  if(left.__h!==h){left.__h=h;left.style.setProperty('--lfh',h+'px');left.style.setProperty('--lfi',(h-8)+'px');}
}
function update(){
  var b=document.body;if(!b)return;lastU=Date.now();hookRail();
  if(!topBar.isConnected)b.insertBefore(topBar,b.firstChild);
  if(!left.isConnected)b.appendChild(left);
  if(!right.isConnected)b.appendChild(right);
  if(!layer.isConnected)b.appendChild(layer);
  if(!menu.isConnected)b.appendChild(menu);
  var d=collect();srcs={};
  d.sk.forEach(function(s){srcs[s.k]=s.it;});d.ot.forEach(function(s){srcs[s.k]=s.it;});
  var s1=d.sk.map(function(s){return s.k;}).join(','),s2=d.ot.map(function(s){return s.k;}).join(',');
  if(s1!==sigS){
    sigS=s1;clear(topBar,'.rt-chip');clear(left,'.lf-row');
    d.sk.forEach(function(s){if(!tchips[s.k])tchips[s.k]=mkChip(s.k);if(!rows[s.k])rows[s.k]=mkRow();topBar.appendChild(tchips[s.k]);left.appendChild(rows[s.k]);});
    topBar.appendChild(gear2);
  }
  if(!gear2.isConnected)topBar.appendChild(gear2);
  if(s2!==sigO){
    sigO=s2;clear(grid,'.rt-chip');
    d.ot.forEach(function(s){if(!rchips[s.k])rchips[s.k]=mkChip(s.k);grid.appendChild(rchips[s.k]);});try{rrOrder()}catch(e){}
  }
  var rmap=ringMap(d.sk),ring=null;if(rmap.__n===1){for(var rk in rmap){if(rk!=='__n')ring=rmap[rk];}}
  var actL=d.sk.filter(function(s){return isActive(s.it);}),actKey=null,picked=!!pick&&Date.now()-pickT<1500;
  if(picked)actKey=d.sk.some(function(s){return s.k===pick;})?pick:'-';
  else if(ring&&ring.vis)actKey=ring.k;
  else if(actL.length===1)actKey=actL[0].k;else if(ring)actKey=ring.k;
  if(picked&&ring&&ring.k===pick)pick=null;if(ring&&!ring.vis&&actKey&&actKey!=='-'&&ring.k!==actKey)ring=null;/*glow-fix-v1*/
  lastXp=xpInfo(d.sk,actKey,ring);
  d.sk.forEach(function(s){
    var c=tchips[s.k],r=rows[s.k],f=r.__f,cf=c.__f,xp=rmap[s.k]||(lastXp&&lastXp.k===s.k?lastXp:null),p=pct(s.it);
    if(xp){var a=parseFloat(xp.cur.replace(/,/g,'')),m=parseFloat(xp.max.replace(/,/g,''));if(m>0)p=Math.min(100,a/m*100);}
    var rp=railPct(s.it),est=false;
    if(rp!=null){
      var mx0=xcache[s.k+':'+s.lv]||(20*s.lv-10);
      if(xp){var am=parseFloat(xp.max.replace(/,/g,'')),ac=parseFloat(xp.cur.replace(/,/g,''));
        if(am>0&&Math.abs(ac/am*100-rp)>0.08){xp={k:s.k,cur:String(Math.round(rp/100*mx0)),max:String(mx0),soft:1,est:1};p=rp;est=true;}}
      else p=rp;
    }
    cloneIcon(s.it,cf.ic);cloneIcon(s.it,f.core);
    setT(cf.nm,s.name);
    var on=s.k===actKey;
    if(c.classList.contains('on')!==on)c.classList.toggle('on',on);
    if(r.classList.contains('on')!==on)r.classList.toggle('on',on);
    setT(f.lv,String(s.lv));
    var curN=xp?parseFloat(xp.cur.replace(/,/g,'')):null,xt='';
    if(xp){var mxN=parseFloat(xp.max.replace(/,/g,'')),kk=s.k+':'+s.lv;if(!xp.soft&&mxN>0&&xcache[kk]!==mxN){xcache[kk]=mxN;saveX();}xt=xp.cur+' / '+xp.max+' XP';}
    else if(p!=null){var ck=xcache[s.k+':'+s.lv],mx=ck||(20*s.lv-10);xt=Math.round(p/100*mx)+' / '+mx+' XP';}
    setT(f.xp,xt);
    setT(f.pc,p==null?'\u2014':Math.round(p)+'%');
    var w=(p==null?0:p).toFixed(1)+'%';if(f.fill.style.width!==w)f.fill.style.width=w;
    if(f.ic.style.getPropertyValue('--p')!==w)f.ic.style.setProperty('--p',w);
    var pv=prevs[s.k]||(prevs[s.k]={cur:null,p:null,lv:s.lv});
    if(s.lv>pv.lv){showGain(f,0,0,'Level up!');}
    else if(!est&&Date.now()-Math.max(f.lastFlash||0,f.lastToast||0)>2500){
      if(curN!=null&&pv.cur!=null&&curN>pv.cur){showGain(f,curN-pv.cur,0);}
      else if(curN==null&&p!=null&&pv.p!=null&&p>pv.p){var mx2=xcache[s.k+':'+s.lv]||(20*s.lv-10),dd=Math.round((p-pv.p)/100*mx2);if(dd>=1)showGain(f,dd,0);}
    }
    if(!est){pv.cur=curN;pv.p=p;}pv.lv=s.lv;
    if(f.gain.classList.contains('show'))placeGain(f);
  });
  d.ot.forEach(function(s){
    var c=rchips[s.k],cf=c.__f;cloneIcon(s.it,cf.ic);setT(cf.nm,s.name);
    var on=picked?s.k===pick:isActive(s.it);if(c.classList.contains('on')!==on)c.classList.toggle('on',on);
  });
  fitLeft();
  extras();
}

/* ---------- header -> settings menu + gold ---------- */
var hdrEl=null;
function openMenu(g){
  var o=menu.classList.toggle('open');if(!o)return;
  if(g===gear&&gear.closest('#rsk-top')){var q2=gear.getBoundingClientRect();menu.style.top=(q2.bottom+6)+'px';menu.style.left='auto';menu.style.bottom='auto';menu.style.right=Math.max(8,innerWidth-q2.right)+'px';}else if(g===gear){var r=gear.getBoundingClientRect();menu.style.top='auto';menu.style.left='auto';menu.style.right=(innerWidth-r.left+8)+'px';menu.style.bottom=Math.max(8,innerHeight-r.bottom)+'px';}
  else{menu.style.left='auto';menu.style.bottom='auto';menu.style.right='8px';menu.style.top=(BAR+4)+'px';}
}
gear.addEventListener('click',function(e){e.stopPropagation();openMenu(gear);});
gear2.addEventListener('click',function(e){e.stopPropagation();openMenu(gear2);});
document.addEventListener('click',function(e){if(!menu.contains(e.target))menu.classList.remove('open');});
function findBtn(re){var b=document.querySelectorAll('button');for(var i=0;i<b.length;i++){var t=(b[i].textContent||'').trim();if(re.test(t)&&!b[i].closest(OWN))return b[i];}return null;}
function okHdr(h){return h&&!h.querySelector('.rsk-it')&&h.querySelectorAll('button').length<=3&&(h.textContent||'').length<150&&/RPG Game/i.test(h.textContent||'');}
function climb(n){var h=n;for(var d=0;d<6&&h;d++){if(okHdr(h))return h;h=h.parentElement;}return null;}
function locateHdr(){
  if(hdrEl&&hdrEl.isConnected)return hdrEl;
  var a=findBtn(/^Title$/i)||findBtn(/^Sound\b/i),h=a?climb(a):null;
  if(!h&&Date.now()-(locateHdr.t||0)>5000){locateHdr.t=Date.now();var all=document.querySelectorAll('body *');for(var i=0;i<all.length&&!h;i++){var e=all[i];if(!e.children.length&&/^\s*RPG Game\s*$/i.test(e.textContent||'')&&!e.closest(OWN))h=climb(e);}}
  return h;
}
function readCoins(h){var a=h.querySelectorAll('*'),best=null,bv=-1,mul={k:1e3,m:1e6,b:1e9};for(var i=0;i<a.length;i++){if(a[i].children.length)continue;var t=(a[i].textContent||'').trim(),q=t.match(/^([\d,.]+)\s*([kKmMbB]?)$/);if(!q)continue;var v=parseFloat(q[1].replace(/,/g,''))*(mul[q[2].toLowerCase()]||1);if(v>bv){bv=v;best=t;}}return best;}
function fmtCoin(t){return /^[\d,]+$/.test(t)?Number(t.replace(/,/g,'')).toLocaleString('en-US'):t;}
function coinFallback(){
  var q=document.querySelectorAll('[id*="gold" i],[id*="coin" i],[class*="gold" i],[class*="coin" i],[data-gold],[data-coins]'),mul={k:1e3,m:1e6,b:1e9},best=null,bv=-1;
  for(var i=0;i<q.length;i++){var e=q[i];if(e.closest(OWN))continue;
    var L=e.querySelectorAll('*'),arr=L.length?Array.prototype.slice.call(L):[e];
    for(var j=0;j<arr.length;j++){if(arr[j].children.length)continue;var t=(arr[j].textContent||'').trim(),m=t.match(/^([\d,.]+)\s*([kKmMbB]?)$/);if(!m)continue;var v=parseFloat(m[1].replace(/,/g,''))*(mul[m[2].toLowerCase()]||1);if(v>bv){bv=v;best=t;}}}
  return best;
}
function extras(){
  var h=locateHdr(),c=null;if(h){hdrEl=h;c=readCoins(h);}
  var ce=document.getElementById('coins');if(ce&&/\d/.test(ce.textContent||''))c=(ce.textContent||'').trim();
  if((c==null||/^0+$/.test(c))&&Date.now()-(extras.t||0)>3000){extras.t=Date.now();c=coinFallback()||c;}
  if(!h){if(c!=null){var f0=fmtCoin(c),b0=coin.querySelector('b');if(b0.textContent!==f0)b0.textContent=f0;}return;}
  if(c!=null){var f=fmtCoin(c),bEl=coin.querySelector('b');if(bEl.textContent!==f)bEl.textContent=f;}
  [['title',/^Title$/i],['sound',/^Sound\b/i]].forEach(function(p){
    var btn=null,all=h.querySelectorAll('button');
    for(var i=0;i<all.length;i++){if(p[1].test((all[i].textContent||'').trim())){btn=all[i];break;}}
    if(!btn)return;
    var old=menu.querySelector('[data-rsk="'+p[0]+'"]');if(old)old.remove();
    btn.setAttribute('data-rsk',p[0]);menu.appendChild(btn);
  });
  var ord=menu.querySelector('[data-rsk="title"]');if(ord)menu.insertBefore(ord,menu.firstChild);
  h.style.setProperty('display','none','important');
}
window.__rskTop={update:update};
function start(){update();window.addEventListener('resize',fitLeft);setInterval(function(){if(!document.hidden)update();},1000);setInterval(pollRing,100);document.addEventListener('click',function(){setTimeout(update,60);setTimeout(update,400);},true);}
if(document.body)start();else document.addEventListener('DOMContentLoaded',start);
})();

