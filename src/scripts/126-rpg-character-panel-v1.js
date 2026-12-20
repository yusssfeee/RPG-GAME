
/*rch-v1: Character window content (Gear / Stats / Class).*/
(function(){
  if(window.__RCH_V1)return;window.__RCH_V1=1;
  /* same slot layout and labels as the Adventurer screen */
  var ORDER=[null,'head',null,'amulet','a','offhand','gloves','legs','w','ring','boots','p'];
  var META={head:['Head','\uD83E\uDE96'],amulet:['Amulet','\uD83D\uDCFF'],offhand:['Offhand','\uD83D\uDEE1\uFE0F'],gloves:['Gloves','\uD83E\uDDE4'],a:['Body','\uD83E\uDDBA'],w:['Weapon','\u2694\uFE0F'],legs:['Legs','\uD83D\uDC56'],ring:['Ring','\uD83D\uDC8D'],boots:['Boots','\uD83E\uDD7E'],p:['Tool','\u26CF\uFE0F'],x:['Axe','\uD83E\uDE93']};
  var last={};
  function esc(s){return String(s==null?'':s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
  function safe(f,d){try{return f()}catch(e){return d}}
  function num(f,d){return safe(f,d)}

  function gear(){
    var cells=ORDER.map(function(k){
      if(!k)return '<div></div>';
      var m=META[k],id=safe(function(){return S.eq&&S.eq[k]},null);
      var it=id?safe(function(){return IT.find(function(x){return x.id===id})},null):null;
      var ico=m[1];if(it)ico=safe(function(){return iIcon(it)},m[1]);
      var col=it?safe(function(){var r=rar(it.id);return r&&r[1]?r[1]:''},''):'';
      var tip=it?it.n+' \u00B7 '+safe(function(){return stat(it)},''):m[0]+' (empty)';
      return '<div class="rch-s'+(it?'':' e')+'" title="'+esc(tip)+'"'+(col?' style="border-color:'+esc(col)+'"':'')+'><span class="rch-i">'+ico+'</span><small>'+esc(it?it.n:m[0])+'</small></div>';
    }).join('');
    return /*s25*/'<div class="rch-g">'+cells+'</div>';
  }
  function stats(){
    var cn=safe(function(){return CLS[S.cls].n},safe(function(){return S.cls},'Adventurer'));
    var rows=[
      ['Class',cn],
      ['Combat Level',num(function(){return L('combat')},1)],
      ['Max HP',num(function(){return maxHp()},0)],
      ['Max Shield',num(function(){return maxSh()},0)],
      ['Attack Power',num(function(){return atkPow().toFixed(1)},'-')],
      ['Attack Speed',num(function(){return (1/wInt()).toFixed(1)+'/s'},'-')],
      ['Crit Chance',num(function(){return critCh().toFixed(1)+'%'},'-')],
      ['Defense',num(function(){return defn().toFixed(1)},'-')]
    ];
    return rows.map(function(r){return '<div class="rch-r"><span>'+esc(r[0])+'</span><b>'+esc(r[1])+'</b></div>'}).join('');
  }
  function klass(){
    var k=safe(function(){return S.cls},''),cn=safe(function(){return CLS[k].n},k||'Adventurer');
    var abil=safe(function(){return CAB.lines(k)||[]},[]);
    var bon=safe(function(){return (window.V4&&V4.bonusLines?V4.bonusLines(k):[])||[]},[]).filter(function(x){return abil.indexOf(x)<0});
    var h='<div class="rch-cn">'+esc(cn)+'</div>';
    if(bon.length)h+='<div class="rch-h">Bonuses</div>'+bon.map(function(x){return '<div class="rch-l">'+esc(x)+'</div>'}).join('');
    h+='<div class="rch-h">Combat abilities</div>'+
      '<div class="rch-a"><b>Power Strike</b><span>30 energy</span></div>'+
      '<div class="rch-a"><b>Guard</b><span>20 energy</span></div>'+
      '<div class="rch-a"><b>Focus</b><span>40 energy</span></div>'+
      abil.map(function(x){return '<div class="rch-a cls"><b>'+esc(x)+'</b></div>'}).join('')+
      '<div class="rch-a free">Empty ability slot</div><div class="rch-a free">Empty ability slot</div>';
    return h;
  }
  /*rch-advfig-v1*/
  var LCOL=['w','a','gloves','legs','p'],RCOL=['head','amulet','offhand','ring','boots'];
  function slot2(k,col,row){
    var m=META[k],id=safe(function(){return S.eq&&S.eq[k]},null);
    var it=id?safe(function(){return IT.find(function(x){return x.id===id})},null):null;
    var rc=it?safe(function(){var r=rar(it.id);return r&&r[1]?r[1]:''},''):'';
    var ico=it?safe(function(){return iIcon(it)},m[1]):'<span class="rch-ph">'+safe(function(){return window.__slotIcon(k)},m[1])+'</span>';
    var tip=it?it.n+' \u00B7 '+safe(function(){return stat(it)},''):m[0]+' (empty)';
    return '<div class="rch-x'+(it?'':' e')+'" data-slot="'+k+'" title="'+esc(tip)+'" style="grid-column:'+col+';grid-row:'+row+(rc?';--rc:'+esc(rc):'')+'"><span class="rch-i">'+ico+'</span><small>'+esc(it?it.n:m[0])+'</small></div>';
  }
  function gear2(){
    var cn=safe(function(){return CLS[S.cls].n},safe(function(){return S.cls},'Adventurer'));
    var lv=safe(function(){return L('combat')},1);
    var fig=safe(function(){return window.__advBodySvg?window.__advBodySvg():''},'');
    var cells=LCOL.map(function(k,i){return slot2(k,1,i+1)}).join('')
      +'<div class="rch-fig" style="grid-column:2;grid-row:1/6">'+fig+'</div>'
      +RCOL.map(function(k,i){return slot2(k,3,i+1)}).join('');
    return '<div class="rch-ban"><b>'+esc(cn)+'</b><span>Combat Lv '+esc(lv)+'</span></div><div class="rch-g">'+cells+'</div>';
  }
  (function(){var t=document.createElement('style');t.textContent='#rcp-char .rch-ban{display:flex;justify-content:space-between;align-items:center;margin-bottom:6px;padding:4px 8px;border:1px solid #d4af5f66;border-radius:8px;background:#d4af5f14;color:#ffe49c}#rcp-char .rch-ban b{font-size:12px;text-transform:uppercase;letter-spacing:.5px}#rcp-char .rch-ban span{font-size:10px;color:#cfd9e4}#rcp-char .rch-g{display:grid;grid-template-columns:48px minmax(0,1fr) 48px;grid-template-rows:repeat(5,48px);gap:4px 6px}#rcp-char .rch-x{width:48px;height:48px;box-sizing:border-box;padding:2px;border-radius:9px;border:2px solid var(--rc,#3c5166);background:#0d1620;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:1px;cursor:pointer;min-width:0}#rcp-char .rch-x.e{border-style:dashed;opacity:.7}#rcp-char .rch-x:hover{border-color:#d4af5f;background:#1a2431;opacity:1}#rcp-char .rch-x .rch-i{width:26px;height:26px}#rcp-char .rch-x .rch-i svg,#rcp-char .rch-x .rch-i img{width:24px;height:24px}#rcp-char .rch-ph{display:inline-flex;color:#6f8399}#rcp-char .rch-ph svg{width:20px;height:20px;fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}#rcp-char .rch-x small{max-width:42px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;font-size:8px;color:#9fb3c8;font-weight:600}#rcp-char .rch-fig{display:flex;align-items:center;justify-content:center;min-width:0;min-height:0;overflow:hidden}#rcp-char .rch-fig .adv-fig{width:100%;height:100%;max-height:none;object-fit:contain}';document.head.appendChild(t)})();
  var VIEWS_={gear:gear2,stats:stats,klass:klass};
  var MAP=[['gear','gear'],['class','klass']];
  function draw(){
    MAP.forEach(function(m){
      var el=document.querySelector('#rcp-char .rcp-pane[data-t="'+m[0]+'"]');if(!el)return;
      var h=safe(VIEWS_[m[1]],'');
      if(last[m[0]]===h)return;last[m[0]]=h;el.innerHTML=h;
    });
  }
  var tag=document.createElement('style');
  tag.textContent='.rch-st{display:grid;grid-template-columns:1fr 1fr;column-gap:10px;margin-bottom:8px;padding:0 2px 4px;border-bottom:1px solid #8a704966}.rch-st .rch-r{padding:3px 0;font-size:10px;border-bottom:0}.rch-g{display:grid;grid-template-columns:repeat(3,1fr);gap:6px}.rch-s{min-width:0;height:64px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2px;padding:3px;background:#132238;border:1px solid #8a704966;border-radius:9px;box-sizing:border-box}.rch-s.e{opacity:.55}.rch-i{width:30px;height:30px;display:flex;align-items:center;justify-content:center;font-size:20px}.rch-i svg,.rch-i img{width:28px;height:28px}.rch-s small{max-width:100%;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;font-size:9px;color:#b7cde0;font-weight:600}.rch-r{display:flex;justify-content:space-between;gap:6px;padding:5px 0;border-bottom:1px solid #8a704933;font-size:11px}.rch-r:last-child{border-bottom:0}.rch-r span{color:#9fb6cc}.rch-r b{color:#f8d99b;text-align:right}.rch-cn{font:700 14px Georgia,serif;color:#fff7df;margin-bottom:4px}.rch-h{margin:8px 0 4px;color:#f8d99b;font-weight:700;font-size:11px;border-bottom:1px solid #8a704966;padding-bottom:3px}.rch-l{font-size:11px;color:#cfe3f5;padding:2px 0}.rch-a{display:flex;justify-content:space-between;gap:6px;align-items:center;padding:5px 7px;margin-top:4px;background:#132238;border:1px solid #8a704944;border-radius:7px;font-size:11px;color:#cfe3f5}.rch-a span{color:#9fb6cc}.rch-a.cls{border-color:#d7b16988}.rch-a.free{justify-content:center;border-style:dashed;color:#6f879d;background:transparent}';
  document.head.appendChild(tag);
  function start(){setInterval(function(){try{draw()}catch(e){console.error('character panel',e)}},400)}
  if(document.readyState==='complete')start();else window.addEventListener('load',start);
})();
