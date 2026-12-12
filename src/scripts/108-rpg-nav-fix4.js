(function(){/*xp-nav-fix4v3*/
if(window.__rpgNavFix4v3)return;window.__rpgNavFix4v3=1;
var IDS=['rpg-sk-bottom','rpg-sk-side'];
var d=Object.getOwnPropertyDescriptor(Element.prototype,'innerHTML');
function guard(el){
  if(el.__g4)return;el.__g4=1;
  var id=el.id,lastRaw=null,pending=null,pressed=false,downKey=null,downAt=0,swallow=0,synth=false;
  function apply(){
    if(pending===null)return;
    var h=pending;pending=null;lastRaw=h;d.set.call(el,h);
    if(id==='rpg-sk-side')setTimeout(function(){window.dispatchEvent(new Event('resize'));},0);
  }
  function flush(){if(pending!==null&&!pressed&&!el.matches(':hover'))apply();}
  Object.defineProperty(el,'innerHTML',{configurable:true,
    get:function(){return d.get.call(el);},
    set:function(h){
      h=String(h);
      if(h===lastRaw){pending=null;return;}
      if(pressed||el.matches(':hover')){pending=h;return;}
      pending=null;lastRaw=h;d.set.call(el,h);
    }});
  el.addEventListener('pointerleave',function(){setTimeout(flush,0);});
  setInterval(flush,500);
  el.addEventListener('pointerdown',function(e){
    if(e.button>0)return;
    var b=e.target.closest?e.target.closest('.rsk-it[data-sk]'):null;
    downKey=b?b.dataset.sk:null;downAt=Date.now();pressed=true;
  },true);
  function release(e){
    if(!pressed&&downKey===null)return;
    pressed=false;
    var k=downKey;downKey=null;
    if(k&&e.type==='pointerup'&&Date.now()-downAt<2500){
      var t=document.elementFromPoint(e.clientX,e.clientY);
      var b=t&&t.closest?t.closest('.rsk-it[data-sk]'):null;
      if(b&&el.contains(b)&&b.dataset.sk===k){
        swallow=Date.now()+500;synth=true;
        try{b.click();}finally{synth=false;}
      }
    }
    setTimeout(flush,350);
  }
  window.addEventListener('pointerup',release,true);
  window.addEventListener('pointercancel',release,true);
  el.addEventListener('click',function(e){
    if(synth)return;
    if(Date.now()<swallow){e.stopPropagation();e.preventDefault();}
  },true);
}
function find(){
  var ok=true;
  IDS.forEach(function(i){var el=document.getElementById(i);if(el)guard(el);else ok=false;});
  return ok;
}
if(!find()){
  var mo=new MutationObserver(function(){if(find())mo.disconnect();});
  mo.observe(document.documentElement,{childList:true,subtree:true});
  setTimeout(function(){mo.disconnect();},30000);
}
})();