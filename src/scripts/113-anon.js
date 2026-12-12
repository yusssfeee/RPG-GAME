/*rsk-left-rail-v1*/
(function(){
if(window.__rskRail)return;window.__rskRail=1;
var GROUPS=[
 ['Gathering',['farm','fish','barn','mine','wood']],
 ['Crafting',['cook','smith','carp','leather','tailor','arcane','alch']],
 ['Adventure',['fight','adv','upg','reb']],
 ['Trade',['trade','market']],
 ['General',['chronicle','prog','pack']]
];
var MQ='(min-width:1200px)',R='html body #rsk-rail#rsk-rail';
var css='@media '+MQ+'{'
+'#rsk-rail{position:fixed;left:8px;top:50%;transform:translateY(-50%);transform-origin:left center;z-index:80;display:grid;grid-template-columns:repeat(3,84px);column-gap:6px;row-gap:6px;align-items:start;padding:8px 6px 10px;border-radius:16px;background:rgba(10,18,28,.78);border:1px solid rgba(255,255,255,.08);box-shadow:0 6px 18px rgba(0,0,0,.45)}'
+R+' #rpg-sk-side,'+R+' #rpg-sk-bottom{display:contents!important}'
+R+' .rsk-it{position:relative!important;width:84px!important;margin:0!important;display:flex!important;flex-direction:column!important;align-items:center!important;justify-content:flex-start!important}'
+R+' .rsk-it .rsk-label{max-width:84px;text-align:center;white-space:nowrap}'
+R+' .rsk-gh{grid-column:1/-1;padding:4px 4px 0;font:800 11px/1.2 system-ui,"Segoe UI",sans-serif;color:#ffd778;opacity:.85;border-top:1px solid rgba(255,215,120,.22)}'
+R+' .rsk-gh.first{border-top:0;padding-top:0}'
+'html body #app{padding-bottom:20px!important}'
+'.rpg-xp-flash{display:none!important}'
+'}';
GROUPS.forEach(function(g,gi){g[1].forEach(function(k,j){css+=R+' .rsk-it[data-sk="'+k+'"]{order:'+(gi*100+j+1)+'}';});css+=R+' .rsk-gh[data-g="'+gi+'"]{order:'+(gi*100)+'}';});
var st=document.createElement('style');st.id='rsk-left-rail-css';st.textContent=css;(document.head||document.documentElement).appendChild(st);
var rail=document.createElement('div');rail.id='rsk-rail';
GROUPS.forEach(function(g,gi){var h=document.createElement('div');h.className='rsk-gh'+(gi?'':' first');h.dataset.g=gi;h.textContent=g[0];rail.appendChild(h);});
var mq=matchMedia(MQ),IDS=['rpg-sk-side','rpg-sk-bottom'];
function fit(){rail.style.transform='';var h=rail.offsetHeight,max=(innerHeight-58)*.96;rail.style.transform='translateY(-50%)'+(h>max?' scale('+(max/h).toFixed(3)+')':'');}
function place(){
  var on=mq.matches;window.__rskRailOn=on;
  IDS.forEach(function(id){
    var e=document.getElementById(id);if(!e)return;
    if(on){if(e.parentNode!==rail){e.__home=e.parentNode;rail.appendChild(e);}}
    else if(e.parentNode===rail){(e.__home&&e.__home.isConnected?e.__home:document.body).appendChild(e);}
  });
  if(on){if(!rail.isConnected)document.body.appendChild(rail);fit();}
  else if(rail.isConnected)rail.remove();
  return !!(document.getElementById(IDS[0])&&document.getElementById(IDS[1]));
}
function start(){
  /* Move the bars the moment they exist, before the first paint. */
  if(!place()){var mo=new MutationObserver(function(){if(place())mo.disconnect();});mo.observe(document.documentElement,{childList:true,subtree:true});setTimeout(function(){mo.disconnect();},30000);}
  new MutationObserver(place).observe(document.body,{childList:true});
  if(mq.addEventListener)mq.addEventListener('change',place);else mq.addListener(place);
  addEventListener('resize',function(){if(mq.matches)fit();});
  setInterval(function(){if(!document.hidden)place();},1000);
}
if(document.body)start();else document.addEventListener('DOMContentLoaded',start);
})();
