
/*rcf-v1: shrink #pane on Adventuring so the side panels fit.*/
(function(){
  if(window.__RCF_V1)return;window.__RCF_V1=1;
  var SIDE=306,BASE=940,MIN=.8,DESK=901;
  function edge(id,prop,def){var e=document.getElementById(id);if(!e)return def;var r=e.getBoundingClientRect();return r.width<2?def:r[prop]}
  function fit(){
    var p=document.getElementById('pane');if(!p||!window.RCP)return;
    var cw=document.documentElement.clientWidth,z=1;
    if(cw>=DESK&&RCP.mode()&&!document.body.classList.contains('rpg-pregame')){
      var room=window.innerWidth-17-224-210-2*SIDE;
      z=Math.max(MIN,Math.min(1,room/BASE));
    }
    var v=z<.999?String(Math.floor(z*100)/100):'';
    if((p.style.zoom||'')!==v){
      p.style.zoom=v;
      [['width',BASE+'px'],['max-width',BASE+'px'],['margin-left','auto'],['margin-right','auto'],['justify-self','center'],['align-self','start']].forEach(function(a){
        if(v)p.style.setProperty(a[0],a[1],'important');else p.style.removeProperty(a[0])});
      RCP.layout();
    }
  }
  var gut=document.createElement('style');gut.textContent='html{scrollbar-gutter:stable}';document.head.appendChild(gut);
  var last=null;
  function top(){var m=window.RCP&&RCP.mode();if(last==='A'&&m&&m!=='A')window.scrollTo(0,0);last=m}
  function tick(){fit();top()}
  var pn=document.getElementById('pane');if(pn)new MutationObserver(tick).observe(pn,{childList:true});
  window.addEventListener('resize',fit);
  document.addEventListener('click',function(){setTimeout(fit,0)});
  setInterval(tick,200);
})();
