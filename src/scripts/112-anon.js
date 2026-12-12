/*rsk-xp-live-v1*/
(function(){
if(window.__rskXpLive||typeof addXp!=='function')return;window.__rskXpLive=1;
var s=document.createElement('style');
s.textContent='.rsk-side-xp{position:fixed;z-index:90;transform:translateY(-50%);padding:2px 7px;border-radius:10px;background:#10251b;border:1px solid #64df9a;color:#9cffbd;font:900 12px/1.3 system-ui,"Segoe UI",sans-serif;white-space:nowrap;text-shadow:0 1px 3px #000;pointer-events:none;animation:rskSideXp 1.6s ease-out forwards}'
+'@keyframes rskSideXp{0%{opacity:0;margin-left:-6px}12%{opacity:1;margin-left:0}70%{opacity:1}100%{opacity:0;margin-left:14px}}';
document.head.appendChild(s);
var gains={},timers={},q=0;
function flash(k,d){
  var sk=k==='combat'?'fight':k,btn=document.querySelector('#rpg-sk-side .rsk-it[data-sk="'+sk+'"]')||(window.__rskRailOn&&document.querySelector('#rpg-sk-bottom .rsk-it[data-sk="'+sk+'"]'));if(!btn)return;
  gains[k]=(gains[k]||0)+d;clearTimeout(timers[k]);timers[k]=setTimeout(function(){gains[k]=0;},1600);
  var r=btn.getBoundingClientRect(),id='rsk-side-xp-'+k,old=document.getElementById(id);if(old)old.remove();
  var g=document.createElement('div');g.id=id;g.className='rsk-side-xp';g.textContent='+'+Math.round(gains[k])+' XP';
  g.style.left=(r.right+8)+'px';g.style.top=(r.top+r.height/2)+'px';document.body.appendChild(g);
  setTimeout(function(){g.remove();},1700);
}
var prev=addXp;
addXp=function(k){
  var before=(typeof S!=='undefined'&&S&&S.xp)?(+S.xp[k]||0):0;
  var res=prev.apply(this,arguments);
  try{
    var d=(+S.xp[k]||0)-before;
    if(d>0)flash(k,d);
    if(!q&&window.__rskSync){q=1;queueMicrotask(function(){q=0;window.__rskSync();});}
  }catch(_){}
  return res;
};
})();
