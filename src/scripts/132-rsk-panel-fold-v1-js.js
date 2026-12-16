
(function(){
  if(window.__RSK_FOLD)return;window.__RSK_FOLD=1;
  var KEY='rsk-panel-fold-v1',IDS=['rcp-stats','rcp-loot','rcp-char','rcp-mon'],st={};
  try{var sv=JSON.parse(localStorage.getItem(KEY)||'null');if(sv&&typeof sv==='object')IDS.forEach(function(i){if(sv[i]===true)st[i]=true})}catch(e){}
  function save(){try{localStorage.setItem(KEY,JSON.stringify(st))}catch(e){}}
  function apply(){IDS.forEach(function(i){var w=document.getElementById(i);if(w&&w.classList.contains('rsk-fold')!==!!st[i])w.classList.toggle('rsk-fold',!!st[i])})}
  document.addEventListener('click',function(e){
    var h=e.target.closest&&e.target.closest('.rcp-head');if(!h)return;
    if(e.target.closest('button,a,input'))return;
    var w=h.closest('.rcp-win');if(!w||IDS.indexOf(w.id)<0)return;
    st[w.id]=!st[w.id];save();apply();
    try{window.RCP&&window.RCP.layout&&window.RCP.layout()}catch(x){}
  });
  setInterval(apply,700);
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',apply);else apply();
})();
