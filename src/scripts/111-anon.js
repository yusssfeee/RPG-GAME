/*rsk-side-labels-v2*/
(function(){
if(window.__rskSideLabels2)return;window.__rskSideLabels2=1;
var GAP='10px';
var st=document.createElement('style');st.id='rsk-side-labels-css';
var gapCss='html body #rpg-sk-side#rpg-sk-side{gap:'+GAP+'!important}';
st.textContent=gapCss;(document.head||document.documentElement).appendChild(st);
var last='';
/* Copy the bottom bar's label style to the side bar. Runs as soon as the bottom bar exists, before it is painted. */
function sync(){
  var ref=document.querySelector('#rpg-sk-bottom .rsk-it .rsk-label');if(!ref)return false;
  var c=getComputedStyle(ref),k=[c.fontSize,c.lineHeight,c.fontWeight,c.letterSpacing,c.fontFamily].join('|');
  if(k!==last){last=k;st.textContent=gapCss+'html body #rpg-sk-side#rpg-sk-side .rsk-it .rsk-label{font-size:'+c.fontSize+'!important;line-height:'+c.lineHeight+'!important;font-weight:'+c.fontWeight+'!important;letter-spacing:'+c.letterSpacing+'!important;font-family:'+c.fontFamily+'!important}';}
  return true;
}
if(!sync()){
  var mo=new MutationObserver(function(){if(sync())mo.disconnect();});
  mo.observe(document.documentElement,{childList:true,subtree:true});
  setTimeout(function(){mo.disconnect();},30000);
}
addEventListener('resize',sync);
setInterval(function(){if(!document.hidden)sync();},1000);
})();
