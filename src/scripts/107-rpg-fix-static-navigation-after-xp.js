
(function(){
  const sideItems=[
    ['chronicle','book-open','Chronicle'],
    ['cook','spr:basket','Cooking'],
    ['smith','anvil','Blacksmith'],
    ['carp','spr:hammer2','Carpenter'],
    ['leather','hide','Leather'],
    ['tailor','wool','Tailor'],
    ['arcane','core','Arcana'],
    ['alch','flask','Alchemy'],['mill','spr:wheat','Mill'],
    ['prog','ring','Progress']
  ];
  const bottomItems=[
    ['farm','sprout','Farming','farm'],
    ['fish','fish','Fishing','fish'],
    ['barn','egg','Husbandry','barn'],
    ['mine','pick','Mining','mine'],
    ['wood','axe','Wood','wood'],
    ['fight','sword','Adventuring','combat'],
    ['trade','wagon','Trading','trade'],
    ['craft','spr:hammer2','Crafter','craft'],
    ['market','coin','Shop',null],
    ['upg','charm','Skill Tree',null],
    ['adv','spr:hero_face','Adventurer',null],
    ['reb','core','Rebirth',null],
    ['pack','bag','Backpack',null]
  ];
  const xpGains={};/*xp-nav-fix2*/const _fl=document.createElement('style');_fl.textContent='.rpg-xp-flash{position:fixed;z-index:90;padding:2px 6px;border-radius:10px;background:#10251b;border:1px solid #64df9a;color:#9cffbd;font-size:12px;font-weight:900;white-space:nowrap;text-shadow:0 1px 3px #000;pointer-events:none;animation:rpgBottomXp 1.6s ease-out forwards}';document.head.appendChild(_fl);function flash(key,total){try{const btn=document.querySelector('#rpg-sk-bottom .rsk-it[data-sk="'+key+'"]');if(!btn)return;const r=btn.getBoundingClientRect();const old=document.getElementById('rpg-xp-flash-'+key);if(old)old.remove();const g=document.createElement('div');g.id='rpg-xp-flash-'+key;g.className='rpg-xp-flash';g.textContent='+'+total+' XP';g.style.left=(r.left+r.width/2)+'px';g.style.top=(r.top-6)+'px';document.body.appendChild(g);setTimeout(()=>g.remove(),1700);}catch(_){}}
  const xpKeyMap={farm:'farm',fish:'fish',barn:'barn',mine:'mine',wood:'wood',combat:'fight',trade:'trade',craft:'craft'};
  let lastSnapshot='';
  function skillProgress(k){
    const x=Math.max(0,Number(S?.xp?.[k])||0);
    const l=typeof lvl==='function'?lvl(x):Math.max(1,Math.floor(Math.sqrt(x/10))+1);
    const from=10*(l-1)*(l-1),to=10*l*l,need=Math.max(1,to-from);
    return {level:l,current:Math.max(0,x-from),need,pct:Math.max(0,Math.min(100,(x-from)/need*100))};
  }
  function paint(){
    return;if(typeof icon!=='function'||typeof S==='undefined')return;
    const side=document.getElementById('rpg-sk-side');
    const bottom=document.getElementById('rpg-sk-bottom');
    if(!side||!bottom)return;
    const intro=document.getElementById('intro'),cls=document.getElementById('v4cls'),slots=document.getElementById('rpg-slot-screen');
    const hidden=(intro&&!intro.hidden)||!!cls||(slots&&!slots.hidden)||!S.xp;
    side.classList.toggle('hidden',hidden);bottom.classList.toggle('hidden',hidden);
    if(hidden)return;
    const active=S.tab||'';
    side.innerHTML=sideItems.map(([key,ic,label])=>
      '<button type="button" class="rsk-it '+(active===key?'on':'')+'" data-sk="'+key+'" title="'+label+'" aria-label="'+label+'"><span class="rsk-ic"><span class="rsk-ic-core">'+icon(ic)+'</span></span><span class="rsk-label">'+label+'</span></button>'
    ).join('');
    bottom.innerHTML=bottomItems.map(([key,ic,label,xpKey])=>{
      const p=xpKey?skillProgress(xpKey):null;
      const ring=p?' style="--skill-pct:'+p.pct.toFixed(1)+'%"':'';
      const gain=xpKey&&xpGains[xpKey]?'<span class="rpg-bottom-xp">+'+xpGains[xpKey]+' XP</span>':'';
      const ringHtml=p?'<span class="rpg-bottom-ring"'+ring+'><span class="rpg-bottom-core">'+icon(ic)+'</span></span>':'<span class="rpg-bottom-ring rpg-no-ring"><span class="rpg-bottom-core">'+icon(ic)+'</span></span>';
      const level=p?'<span class="rsk-level">Lv '+p.level+'</span>':'';
      return '<button type="button" class="rsk-it '+(active===key?'on':'')+'" data-sk="'+key+'" '+(xpKey?'data-xp-key="'+xpKey+'"':'')+' title="'+label+(p?' · Lv '+p.level+' · '+p.current+'/'+p.need+' XP':'')+'" aria-label="'+label+'">'+level+ringHtml+gain+'<span class="rsk-label">'+label+'</span></button>';
    }).join('');
    const snap=bottomItems.map(x=>x[3]?String(S.xp[x[3]]||0):'-').join('|');
    lastSnapshot=snap;
  }
  const style=document.createElement('style');
  style.textContent=`
    #rpg-sk-bottom{gap:7px!important;padding:8px 10px!important;max-width:98vw!important}
    #rpg-sk-bottom .rsk-it{position:relative;flex:0 0 98px!important;min-width:98px;gap:4px!important;padding:5px 4px!important;overflow:visible}
    #rpg-sk-bottom .rpg-bottom-ring{width:62px;height:62px;flex:0 0 62px;display:flex;align-items:center;justify-content:center;padding:4px;box-sizing:border-box;border-radius:50%;background:conic-gradient(from -90deg,#69e0a4 var(--skill-pct,0%),rgba(255,255,255,.17) 0);box-shadow:0 3px 10px #0008}
    #rpg-sk-bottom .rpg-bottom-ring.rpg-no-ring{background:rgba(255,255,255,.12)}
    #rpg-sk-bottom .rpg-bottom-core{width:100%;height:100%;display:flex;align-items:center;justify-content:center;border-radius:50%;background:#17212b;border:1px solid #60758a;box-sizing:border-box;overflow:hidden}
    #rpg-sk-bottom .rpg-bottom-core svg,#rpg-sk-bottom .rpg-bottom-core img{width:46px!important;height:46px!important;display:block}
    #rpg-sk-bottom .rsk-label{font-size:11px!important;max-width:94px!important}
    #rpg-sk-bottom .rsk-level{position:absolute;top:-9px;left:50%;transform:translateX(-50%);z-index:6;padding:2px 8px;border-radius:10px;background:#172b3b;border:1px solid #d6bd78;color:#ffe6a6;font-size:11px;font-weight:900;line-height:1.2;white-space:nowrap;font-variant-numeric:tabular-nums;box-shadow:0 2px 6px #0009;pointer-events:none}
    #rpg-sk-bottom .rpg-bottom-xp{position:absolute;top:-13px;left:50%;transform:translateX(-50%);z-index:5;padding:2px 6px;border-radius:10px;background:#10251b;border:1px solid #64df9a;color:#9cffbd;font-size:12px;font-weight:900;white-space:nowrap;text-shadow:0 1px 3px #000;pointer-events:none;animation:rpgBottomXp 1.6s ease-out forwards}
    @keyframes rpgBottomXp{0%{opacity:0;transform:translate(-50%,7px) scale(.85)}15%{opacity:1;transform:translate(-50%,0) scale(1.05)}75%{opacity:1}100%{opacity:0;transform:translate(-50%,-12px)}}
    @media(max-width:900px){#rpg-sk-bottom .rsk-it{flex-basis:86px!important;min-width:86px}#rpg-sk-bottom .rpg-bottom-ring{width:54px;height:54px;flex-basis:54px}#rpg-sk-bottom .rpg-bottom-core svg,#rpg-sk-bottom .rpg-bottom-core img{width:40px!important;height:40px!important}}
    @media(max-width:600px){#rpg-sk-bottom{gap:3px!important;padding:4px!important}#rpg-sk-bottom .rsk-it{flex-basis:72px!important;min-width:72px;padding:2px!important}#rpg-sk-bottom .rpg-bottom-ring{width:44px;height:44px;flex-basis:44px;padding:3px}#rpg-sk-bottom .rpg-bottom-core svg,#rpg-sk-bottom .rpg-bottom-core img{width:32px!important;height:32px!important}#rpg-sk-bottom .rsk-label{font-size:9px!important}#rpg-sk-bottom .rsk-level{font-size:9px;top:-8px;padding:1px 6px}}
  `;
  document.head.appendChild(style);
  const oldRender=window.render;
  if(typeof oldRender==='function')window.render=function(){const r=oldRender.apply(this,arguments);paint();return r};
  const oldAdd=window.addXp;
  if(typeof oldAdd==='function')window.addXp=function(k,n){
    const result=oldAdd.apply(this,arguments);
    if(k&&Number(n)>0&&xpKeyMap[k]){
      const key=xpKeyMap[k];
      xpGains[key]=(xpGains[key]||0)+Math.round(Number(n));flash(key,xpGains[key]);
      paint();
      clearTimeout(xpGains['_timer_'+key]);
      xpGains['_timer_'+key]=setTimeout(()=>{delete xpGains[key];paint()},1650);
    }else paint();
    return result;
  };
  window.addEventListener('resize',paint,{passive:true});
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',paint,{once:true});else setTimeout(paint,150);
})();
