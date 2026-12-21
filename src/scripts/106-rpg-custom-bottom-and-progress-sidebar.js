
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
    ['farm','sprout','Farming'],
    ['fish','fish','Fishing'],
    ['barn','egg','Husbandry'],
    ['mine','pick','Mining'],
    ['wood','axe','Wood'],
    ['fight','sword','Adventuring'],
    ['trade','wagon','Trading'],
    ['craft','spr:hammer2','Crafter'],
    ['market','coin','Shop'],
    ['upg','charm','Skill Tree'],
    ['adv','spr:hero_face','Adventurer'],
    ['reb','core','Rebirth'],
    ['pack','bag','Backpack']
  ];
  const css=document.createElement('style');
  css.textContent=`
    nav{display:none!important}
    #app{padding-bottom:112px!important}
    #rpg-sk-side{position:fixed!important;left:10px!important;top:50%!important;transform:translateY(-50%)!important;z-index:80!important;display:flex!important;flex-direction:column!important;align-items:center!important;justify-content:center!important;gap:5px!important;padding:7px 5px!important;height:auto!important;max-height:96vh!important;overflow:visible!important;border:1px solid rgba(212,175,95,.55)!important;border-radius:15px!important;background:rgba(8,18,30,.95)!important;box-shadow:0 8px 25px #0009!important;backdrop-filter:blur(7px)}
    #rpg-sk-side .rsk-it{width:58px!important;height:55px!important;padding:2px!important;display:flex!important;flex-direction:column!important;align-items:center!important;justify-content:center!important;gap:1px!important;border-radius:10px!important}
    #rpg-sk-side .rsk-ic{width:36px!important;height:36px!important;flex:0 0 36px!important;padding:1px!important}
    #rpg-sk-side .rsk-ic svg,#rpg-sk-side .rsk-ic img{width:29px!important;height:29px!important}
    #rpg-sk-side .rsk-label{display:block!important;max-width:56px!important;overflow:hidden!important;text-overflow:ellipsis!important;white-space:nowrap!important;font-size:8px!important;line-height:1!important;color:#f7ebd0!important}
    #rpg-sk-side .rsk-hover{display:none!important}
    #rpg-sk-bottom{left:50%!important;bottom:7px!important;transform:translateX(-50%)!important;max-width:98vw!important;overflow-x:auto!important;overflow-y:hidden!important;justify-content:flex-start!important;gap:4px!important;z-index:85!important;scrollbar-width:thin!important}
    #rpg-sk-bottom .rsk-it{flex:0 0 78px!important;min-width:78px!important;min-height:68px!important;align-items:center!important;justify-content:center!important}
    #rpg-sk-bottom .rsk-ic{width:35px!important;height:35px!important;flex:0 0 35px!important}
    #rpg-sk-bottom .rsk-ic svg,#rpg-sk-bottom .rsk-ic img{width:27px!important;height:27px!important}
    #rpg-sk-bottom .rsk-label{display:block!important;font-size:9px!important;max-width:74px!important;white-space:nowrap!important;text-align:center!important;color:#f7ebd0!important}
    #rpg-sk-bottom .rsk-level,#rpg-sk-bottom .rsk-mini{display:none!important}
    @media(max-width:600px){#rpg-sk-side{left:2px!important;gap:3px!important;padding:4px 2px!important}#rpg-sk-side .rsk-it{width:47px!important;height:48px!important}#rpg-sk-side .rsk-ic{width:30px!important;height:30px!important;flex-basis:30px!important}#rpg-sk-side .rsk-ic svg,#rpg-sk-side .rsk-ic img{width:24px!important;height:24px!important}#rpg-sk-side .rsk-label{font-size:7px!important;max-width:45px!important}#app{padding-left:53px!important;padding-bottom:94px!important}#rpg-sk-bottom{bottom:3px!important;max-width:99vw!important;padding:3px!important;gap:2px!important}#rpg-sk-bottom .rsk-it{flex-basis:66px!important;min-width:66px!important;min-height:61px!important;padding:2px!important}#rpg-sk-bottom .rsk-ic{width:31px!important;height:31px!important;flex-basis:31px!important}#rpg-sk-bottom .rsk-ic svg,#rpg-sk-bottom .rsk-ic img{width:23px!important;height:23px!important}#rpg-sk-bottom .rsk-label{font-size:8px!important;max-width:62px!important}}
  `;
  document.head.appendChild(css);
  function paint(){
    if(typeof icon!=='function')return;
    const intro=document.getElementById('intro'), cls=document.getElementById('v4cls'), slots=document.getElementById('rpg-slot-screen');
    const hidden=(intro&&!intro.hidden)||!!cls||(slots&&!slots.hidden)||typeof S==='undefined'||!S.xp;
    const side=document.getElementById('rpg-sk-side');
    const bottom=document.getElementById('rpg-sk-bottom');
    if(hidden){if(side)side.classList.add('hidden');if(bottom)bottom.classList.add('hidden');return;}
    if(side){
      const active=typeof S!=='undefined'&&S?S.tab:'';
      side.innerHTML=sideItems.map(([key,ic,label])=>'<button type="button" class="rsk-it '+(active===key?'on':'')+'" data-sk="'+key+'" title="'+label+'" aria-label="'+label+'"><span class="rsk-ic"><span class="rsk-ic-core">'+icon(ic)+'</span></span><span class="rsk-label">'+label+'</span></button>').join('');
      side.classList.remove('hidden');
    }
    if(bottom){
      const active=typeof S!=='undefined'&&S?S.tab:'';
      bottom.innerHTML=bottomItems.map(([key,ic,label])=>'<button type="button" class="rsk-it '+(active===key?'on':'')+'" data-sk="'+key+'" title="'+label+'" aria-label="'+label+'"><span class="rsk-ic"><span class="rsk-ic-core">'+icon(ic)+'</span></span><span class="rsk-label">'+label+'</span></button>').join('');
      bottom.classList.remove('hidden');
    }
  }
  function init(){
    paint();
    if(typeof window.render==='function'&&!window.render.__customBars){
      const previous=window.render;
      const wrapped=function(){const result=previous.apply(this,arguments);paint();return result};
      wrapped.__customBars=true;window.render=wrapped;
    }
    document.querySelector('nav')?.setAttribute('aria-hidden','true');
  }
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init,{once:true});else init();
})();
