(function(){/*xp-skill-ring6v3*/
if(window.__rpgSkillRing6v3)return;window.__rpgSkillRing6v3=1;
/* Buttons that have no XP of their own but should show the progress of a skill.
   The Adventurer button shows the Combat skill. Change the value to any key of S.xp
   (farm, barn, fish, mine, combat, trade, wood, smith, alch, arcane, tailor, leather, cook, carp). */
var ALIAS={fight:'combat'};
var BARS=['rpg-sk-bottom','rpg-sk-side'];
var EASE='cubic-bezier(.4,0,.2,1)';
function hv(sel,decl){
  return '@media(hover:hover){%P .rsk-it.rsk-skill:hover '+sel+'{'+decl+'}}'
    +'%P .rsk-it.rsk-skill:active '+sel+',%P .rsk-it.rsk-skill:focus-visible '+sel+'{'+decl+'}';
}
function css(){
  var T=[
  '%P .rsk-it .rsk-ic{position:relative!important;background:none!important;padding:0!important;border-radius:50%!important;overflow:visible!important;--rt:max(3px,calc(var(--d,44px)*.085))}',
  '%P .rsk-it .rsk-ring{position:absolute;inset:0;border-radius:50%;pointer-events:none;z-index:2;background:conic-gradient(from -90deg,#65d7a0 var(--p,0%),rgba(255,255,255,.18) 0);-webkit-mask:radial-gradient(farthest-side,transparent calc(100% - var(--rt)),#000 calc(100% - var(--rt)));mask:radial-gradient(farthest-side,transparent calc(100% - var(--rt)),#000 calc(100% - var(--rt)));transition:filter .2s ease}',
  '%P .rsk-it:not(.rsk-skill) .rsk-ring{background:rgba(212,175,95,.4)}',
  '%P .rsk-it:hover .rsk-ring{filter:brightness(1.25)}',
  '%P .rsk-it .rsk-ic .rsk-ic-core{position:absolute!important;inset:calc(var(--rt) + 1px)!important;width:auto!important;height:auto!important;margin:0!important;padding:0!important;border-radius:50%!important;overflow:hidden!important;display:block!important;background:radial-gradient(circle at 50% 28%,#304a63,#111d2a 75%)!important;box-shadow:none!important;outline:none!important;filter:none!important;transform:none!important}',
  '%P .rsk-it .rsk-ic .rsk-ic-core>:not(.rsk-x){position:absolute!important;left:15%!important;top:15%!important;width:70%!important;height:70%!important;max-width:none!important;max-height:none!important;margin:0!important;object-fit:contain;transition:top .3s '+EASE+',opacity .25s ease}',
  '%P .rsk-it.rsk-skill .rsk-ic .rsk-ic-core>:not(.rsk-x){left:21%!important;top:5%!important;width:58%!important;height:58%!important}',
  hv('.rsk-ic .rsk-ic-core>:not(.rsk-x)','top:-80%!important;opacity:0'),
  '%P .rsk-it .rsk-x{position:absolute;pointer-events:none;box-sizing:border-box}',
  '%P .rsk-it .rsk-lv{left:0;right:0;top:64%;height:25%;display:flex;align-items:center;justify-content:center;font-weight:900;font-size:calc(var(--d,44px)*var(--lvf,.19));line-height:1;color:#ffe49c;text-shadow:0 1px 2px #000,0 0 3px #000;white-space:nowrap;font-variant-numeric:tabular-nums;transition:top .3s '+EASE+',font-size .3s '+EASE+'}',
  '%P .rsk-it .rsk-lv.sm{--lvf:.15}',
  hv('.rsk-lv','top:14%;font-size:calc(var(--d,44px)*var(--lvf,.19)*1.1)'),
  '%P .rsk-it .rsk-xt{left:0;right:0;top:112%;height:20%;display:flex;align-items:center;justify-content:center;font-size:calc(var(--d,44px)*var(--xtf,.15));font-weight:800;color:#d7e8f6;text-shadow:0 1px 2px #000;white-space:nowrap;font-variant-numeric:tabular-nums;transition:top .3s '+EASE+'}',
  '%P .rsk-it .rsk-xt.sm{--xtf:.125}',
  hv('.rsk-xt','top:39%;transition-delay:.04s'),
  '%P .rsk-it .rsk-xb{left:14%;right:14%;top:125%;height:max(3px,calc(var(--d,44px)*.055));border-radius:4px;background:rgba(255,255,255,.22);overflow:hidden;transition:top .3s '+EASE+'}',
  '%P .rsk-it .rsk-xb i{display:block;height:100%;width:0;background:linear-gradient(90deg,#4fc3f7,#81c784);border-radius:inherit;transition:width .3s ease}',
  hv('.rsk-xb','top:65%;transition-delay:.08s'),
  '%P .rsk-it.on .rsk-ic{box-shadow:0 0 0 2px #e6c36a,0 0 12px #e6c36a66!important}',
  '%P .rsk-it .rsk-ic .rsk-hover{display:none!important}',
  '%P .rsk-it.rsk-nt,%P .rsk-it.rsk-nt *{transition:none!important}',
  '@media(prefers-reduced-motion:reduce){%P .rsk-it .rsk-x,%P .rsk-it .rsk-ic-core>*,%P .rsk-it .rsk-xb i{transition:none!important}}'
  ].join('');
  return ['html body #rpg-sk-bottom','html body #rpg-sk-side'].map(function(P){return T.replace(/%P/g,P);}).join('');
}
function fmt(n){
  n=Math.floor(n);
  if(n>=1e6)return (n/1e6).toFixed(1).replace(/\.0$/,'')+'m';
  if(n>=1000)return (n/1000).toFixed(1).replace(/\.0$/,'')+'k';
  return String(n);
}
function mk(l,cur,need){return{l:l,cur:cur,need:need,pct:Math.max(0,Math.min(100,cur/need*100))};}
function info(btn){
  var k=btn.dataset.sk,xk=null;
  try{
    if(typeof S!=='undefined'&&S&&S.xp){
      var xp=S.xp,kk=ALIAS[k]||k;
      if(Object.prototype.hasOwnProperty.call(xp,kk))xk=kk;
      else if(kk==='combat'&&Object.prototype.hasOwnProperty.call(xp,'fight'))xk='fight';
    }
    if(xk){
      var x=Math.max(0,Number(S.xp[xk])||0);
      var l=(typeof lvl==='function')?lvl(x):Math.floor(Math.sqrt(x/10))+1;
      var a=10*(l-1)*(l-1),b=10*l*l;
      return mk(l,Math.max(0,x-a),Math.max(1,b-a));
    }
  }catch(_){}
  var m=(btn.getAttribute('title')||'').match(/Lv\s*(\d+)\D+(\d+)\s*\/\s*(\d+)\s*XP/i);
  if(m)return mk(+m[1],+m[2],Math.max(1,+m[3]));
  return null;
}
function el(tag,cls){var e=document.createElement(tag);e.className=cls;return e;}
function enhance(bar){
  var btns=bar.querySelectorAll('.rsk-it[data-sk]');
  for(var i=0;i<btns.length;i++){
    var btn=btns[i],ic=btn.querySelector('.rsk-ic'),core=ic&&ic.querySelector('.rsk-ic-core');
    if(!core)continue;
    if(!btn.__e){btn.__e=1;btn.classList.add('rsk-nt');(function(b){setTimeout(function(){b.classList.remove('rsk-nt');},150);})(btn);}
    var w=ic.offsetWidth;
    if(w>0&&ic.__w!==w){ic.__w=w;ic.style.setProperty('--d',w+'px');}
    if(!ic.querySelector('.rsk-ring'))ic.insertBefore(el('span','rsk-ring rsk-x'),ic.firstChild);
    var inf=info(btn);
    if(!inf){btn.classList.remove('rsk-skill');continue;}
    btn.classList.add('rsk-skill');
    var lv=core.querySelector('.rsk-lv'),xt=core.querySelector('.rsk-xt'),xb=core.querySelector('.rsk-xb');
    if(!lv){lv=el('span','rsk-x rsk-lv');core.appendChild(lv);}
    if(!xt){xt=el('span','rsk-x rsk-xt');core.appendChild(xt);}
    if(!xb){xb=el('span','rsk-x rsk-xb');xb.appendChild(document.createElement('i'));core.appendChild(xb);}
    var t1='Lv '+inf.l;
    if(lv.textContent!==t1){lv.textContent=t1;lv.classList.toggle('sm',t1.length>5);}
    var t2=fmt(inf.cur)+'/'+fmt(inf.need);
    if(xt.textContent!==t2){xt.textContent=t2;xt.classList.toggle('sm',t2.length>7);}
    var p=inf.pct.toFixed(1)+'%';
    if(ic.__p!==p){ic.__p=p;ic.style.setProperty('--p',p);xb.firstChild.style.width=p;}
  }
}
function run(){
  BARS.forEach(function(id){
    var bar=document.getElementById(id);
    if(!bar)return;
    if(!bar.__ro6){bar.__ro6=1;new MutationObserver(function(){run();}).observe(bar,{childList:true,subtree:true});}
    enhance(bar);
  });
}
function start(){
  var s=document.createElement('style');s.id='rpg-skill-ring6-css';s.textContent=css();document.head.appendChild(s);
  run();
  setInterval(function(){if(!document.hidden)run();},800);
}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',start);else start();
})();