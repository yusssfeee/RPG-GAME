/*rsk-badge-hover-v3*/
(function(){
if(window.__rskBadgeHover3)return;window.__rskBadgeHover3=1;
var P=['html body #rpg-sk-bottom#rpg-sk-bottom','html body #rpg-sk-side#rpg-sk-side'];
var E='cubic-bezier(.4,0,.2,1)';
var C=[
'%P .rsk-it .rsk-ic .rsk-ic-core>.rsk-x{display:none!important}',
'%P .rsk-it.rsk-skill .rsk-ic .rsk-ic-core>:not(.rsk-x),%P .rsk-it.rsk-skill:hover .rsk-ic .rsk-ic-core>:not(.rsk-x),%P .rsk-it.rsk-skill:active .rsk-ic .rsk-ic-core>:not(.rsk-x),%P .rsk-it.rsk-skill:focus-visible .rsk-ic .rsk-ic-core>:not(.rsk-x){left:15%!important;top:15%!important;width:70%!important;height:70%!important;opacity:1!important}',
'%P .rsk-it .rsk-ic>.rsk-badge{position:absolute;top:-10px;bottom:auto;left:50%;right:auto;transform:translateX(-50%);z-index:5;min-width:21px;height:21px;padding:0 5px;box-sizing:border-box;border-radius:11px;background:#14202d;border:2px solid #65d7a0;color:#ffe49c;font:900 12px/17px system-ui,"Segoe UI",sans-serif;text-align:center;font-variant-numeric:tabular-nums;text-shadow:0 1px 2px #000;box-shadow:0 2px 4px rgba(0,0,0,.6);pointer-events:none}',
'%P .rsk-it.rsk-hasp{position:relative!important}',
'%P .rsk-it.rsk-hasp .rsk-ic{transition:transform .3s '+E+',opacity .25s ease!important}',
'%P .rsk-it>.rsk-hv{position:absolute;z-index:6;box-sizing:border-box;padding:0;border-radius:50%;background:radial-gradient(circle at 50% 30%,#304a63,#111d2a 78%);border:1.5px solid rgba(101,215,160,.85);box-shadow:0 3px 10px rgba(0,0,0,.55);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2px;opacity:0;transform:translate(-50%,40%);transition:transform .3s '+E+',opacity .25s ease;pointer-events:none;font-family:system-ui,"Segoe UI",sans-serif;font-variant-numeric:tabular-nums}',
'%P .rsk-hv .l{font-weight:900;font-size:14px;line-height:1;color:#ffe49c;text-shadow:0 1px 2px #000;white-space:nowrap}',
'%P .rsk-hv .n{font-weight:700;font-size:11px;line-height:1;color:#eef3f8;white-space:nowrap}',
'%P .rsk-hv .b{position:relative;width:64%;height:13px;border-radius:7px;background:rgba(255,255,255,.16);overflow:hidden}',
'%P .rsk-hv .b i{position:absolute;left:0;top:0;bottom:0;background:linear-gradient(#86ecbb,#3aae76);transition:width .3s ease}',
'%P .rsk-hv .b span{position:relative;display:block;text-align:center;font-weight:800;font-size:10.5px;line-height:13px;color:#fff;text-shadow:0 1px 2px #000}'
];
var H=[
'%P .rsk-it.rsk-hasp:hover .rsk-ic,%P .rsk-it.rsk-hasp:focus-visible .rsk-ic{transform:translateY(-80%)!important;opacity:0!important}',
'%P .rsk-it.rsk-hasp:hover>.rsk-hv,%P .rsk-it.rsk-hasp:focus-visible>.rsk-hv{opacity:1;transform:translate(-50%,0)}'
];
function x(a){return P.map(function(p){return a.join('').replace(/%P/g,p);}).join('');}
var css=x(C)+'@media(hover:hover){'+x(H)+'}';
var SEL='#rpg-sk-bottom .rsk-it,#rpg-sk-side .rsk-it';
var AL={fight:'combat'};
function fmt(n){n=Math.floor(n);if(n>=1e6)return(n/1e6).toFixed(1).replace(/\.0$/,'')+'m';if(n>=1000)return(n/1000).toFixed(1).replace(/\.0$/,'')+'k';return String(n);}
/* Reads XP straight from the save, so badges never wait for other modules to redraw. */
function data(btn){
  var k=btn.dataset.sk,kk=AL[k]||k;
  try{
    if(typeof S!=='undefined'&&S&&S.xp&&Object.prototype.hasOwnProperty.call(S.xp,kk)){
      var x=Math.max(0,+S.xp[kk]||0),l=(typeof lvl==='function')?lvl(x):Math.floor(Math.sqrt(x/10))+1;
      var a=10*(l-1)*(l-1),b=10*l*l,cur=Math.max(0,x-a),need=Math.max(1,b-a);
      return {l:String(l),xp:fmt(cur)+'/'+fmt(need),p:Math.max(0,Math.min(100,cur/need*100))};
    }
  }catch(_){}
  return {l:'',xp:'',p:0};
}
function mk(t,c,par){var e=document.createElement(t);e.className=c;par.appendChild(e);return e;}
function sync(){
  document.querySelectorAll(SEL).forEach(function(btn){
    var ic=btn.querySelector('.rsk-ic');if(!ic)return;
    var d=data(btn),b=ic.querySelector(':scope>.rsk-badge'),hv=btn.querySelector(':scope>.rsk-hv');
    if(!d.l){if(b)b.remove();if(hv)hv.remove();btn.classList.remove('rsk-hasp');return;}
    if(!b)b=mk('span','rsk-badge',ic);
    if(b.textContent!==d.l)b.textContent=d.l;
    if(!hv){hv=mk('span','rsk-hv',btn);mk('span','l',hv);mk('span','n',hv);var bar=mk('span','b',hv);mk('i','',bar);mk('span','',bar);}
    btn.classList.add('rsk-hasp');var pp=d.p.toFixed(1)+'%';if(ic.__p!==pp){ic.__p=pp;ic.style.setProperty('--p',pp);}
    var L='Lv '+d.l,N=d.xp,Pc=Math.round(d.p)+'%';
    if(hv.children[0].textContent!==L)hv.children[0].textContent=L;
    if(hv.children[1].textContent!==N)hv.children[1].textContent=N;
    var bar2=hv.children[2];if(bar2.lastChild.textContent!==Pc){bar2.lastChild.textContent=Pc;bar2.firstChild.style.width=d.p.toFixed(1)+'%';}
    var t=ic.offsetTop+'px',lf=(ic.offsetLeft+ic.offsetWidth/2)+'px',D=Math.max(ic.offsetWidth,ic.offsetHeight)+8,h=D+'px';t=(ic.offsetTop+ic.offsetHeight/2-D/2)+'px';
    if(hv.style.top!==t)hv.style.top=t;if(hv.style.left!==lf)hv.style.left=lf;if(hv.style.height!==h){hv.style.height=h;hv.style.width=h;}
  });
}
window.__rskSync=sync;function start(){
  var s=document.createElement('style');s.id='rsk-badge-hover-css';s.textContent=css;document.head.appendChild(s);
  /* Redraw badges in the same frame whenever a bar is rebuilt (farm/barn ticks, mining). */
  var busy=0,obs=new MutationObserver(function(){if(busy)return;busy=1;try{sync();}finally{busy=0;}}),seen=new WeakSet();
  function hook(){['rpg-sk-bottom','rpg-sk-side'].forEach(function(id){var e=document.getElementById(id);if(e&&!seen.has(e)){seen.add(e);obs.observe(e,{childList:true,subtree:true});}});}
  hook();sync();setInterval(function(){if(!document.hidden){hook();sync();}},500);
}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',start);else start();
})();
