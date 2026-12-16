
/*rce-v2: simple battle log. Observes combat; does not change combat rules.*/
(function(){
  if(window.__RCE_V2)return;window.__RCE_V2=1;
  var MAX=200,move=null,src=null,mute=0,foe=null,sh0=0,st0=null,heavy=false,rage=false,dl=null,armed=0,dirty=true;
  function log(){return S.clog||(S.clog=[])}
  function add(c,t){var l=log(),e=[c,String(t)];l.unshift(e);if(l.length>MAX)l.length=MAX;dirty=true;return e}
  function sync(){if(fight&&fight!==foe){foe=fight;rage=false;dl=null;add('sep','New fight'+(fight.n?': '+fight.n:''))}return foe}
  function end(c,t){dl=null;add(c,t);try{save()}catch(e){}}
  function safe(f){try{f()}catch(e){console.error('battle log',e)}}
  /* one growing line per damage-over-time effect */
  function dotLine(kind,n){
    var now=Date.now(),l=log();
    if(dl&&dl.k===kind&&now-dl.t<4000&&l.indexOf(dl.e)>=0){dl.n+=n;dl.t=now;dl.e[1]=kind+': '+dl.n+' damage';dirty=true;return}
    var cls=kind==='Poisoned'?'psn':kind==='Burning'?'burn':'bleed';
    dl={k:kind,n:n,t:now,e:add(cls,kind+': '+n+' damage')};
  }

  function onFx(v,kind,side,crit){
    if(!fight)return;sync();
    var s=String(v);
    if(side==='foe'&&/^\d+$/.test(s))add(crit?'crit':'you',(src||move||'Hit')+' '+s+(kind&&kind!=='phys'?' '+kind:'')+(crit?' (crit)':''));
    else if(s==='Miss')add('info','Missed');
    else if(kind==='heal'&&!mute&&/^\+\d+$/.test(s))add('heal',(src||move||'Heal')+' '+s+' HP');
  }

  var installed=0;
  function install(){
    if(installed)return;installed=1;
    function wrap(name,fn){var o=window[name];if(typeof o==='function')window[name]=fn(o)}
    function cab(name,fn){var o=CAB[name];if(typeof o==='function')CAB[name]=fn(o)}
    wrap('fx',function(o){return function(v,k,side,crit){safe(function(){onFx(v,k,side,crit)});return o.apply(this,arguments)}});
    wrap('power',function(o){return function(){safe(sync);var p=move;move='Power Strike';try{return o.apply(this,arguments)}finally{move=p}}});
    wrap('guardAct',function(o){return function(){if(fight&&en>=20)safe(function(){sync();add('guard','Guard')});return o.apply(this,arguments)}});
    wrap('focusAct',function(o){return function(){if(fight&&en>=40)safe(function(){sync();add('focus','Focus')});return o.apply(this,arguments)}});
    cab('use',function(o){return function(){
      var n='Class ability',e0=en,p=move;
      safe(function(){sync();var l=CAB.lines(S.cls)[0]||'';var m=l.match(/^\W*(.+?) \(/);if(m)n=m[1]});
      move=n;var at=log().length?log()[0]:null;
      try{return o.apply(this,arguments)}finally{move=p;if(en<e0)safe(function(){var l=log(),i=at?l.indexOf(at):l.length;l.splice(i<0?l.length:i,0,['info','Used '+n]);dirty=true})}
    }});
    function item(name,label){wrap(name,function(o){return function(){
      var h=S.hp,p=move,a=arguments,n=label(a);mute++;move=n;
      try{return o.apply(this,a)}finally{mute--;move=p;if(fight&&S.hp>h)safe(function(){sync();add('heal',n+' +'+Math.round(S.hp-h)+' HP')})}
    }})}
    item('eat',function(){return 'Food'});
    wrap('useHeal',function(o){return function(){mute++;try{return o.apply(this,arguments)}finally{mute--}}});
    item('drink',function(a){var p=POTS.find(function(x){return x.id===a[0]});return p?p.n:'Potion'});

    cab('dodge',function(o){return function(f,h){
      safe(function(){sync();sh0=S.sh;heavy=!!h;st0={slow:slowT}});
      src='Guard counter';var r=o.apply(this,arguments);
      if(r){src=null;safe(function(){add('info','Dodged'+(h?' (heavy)':''))})}
      return r;
    }});
    cab('hurt',function(o){return function(d,f){
      var blocked=guardT>0;
      safe(function(){var abs=Math.max(0,Math.round(sh0-S.sh));
        add('foe',f.n+(heavy?' heavy hit ':' hit ')+d+(blocked?' (blocked)':'')+(abs?' (-'+abs+' shield)':''))});
      src='Thorns';var r;try{r=o.apply(this,arguments)}finally{src=null}
      var was=st0;
      queueMicrotask(function(){safe(function(){if(was&&fight===f&&slowT>was.slow)add('slow','Slowed')})});
      return r;
    }});
    cab('hit',function(o){return function(){var p=src;src='Bonus arrow';try{return o.apply(this,arguments)}finally{src=p}}});
    cab('tick',function(o){return function(){var p=src;src='Burn / regen effect';try{return o.apply(this,arguments)}finally{src=p}}});
    cab('kill',function(o){return function(f){safe(function(){sync();end('end','Enemy defeated')});return o.apply(this,arguments)}});

    wrap('combatTick',function(o){return function(dt){
      var f=fight,tickDmg=0,kind='';
      safe(function(){if(!f||f.dead||f.hp<=0)return;sync();
        if(dot.t>0){var a=dotAcc+dot.dps*dt;if(a>=1){tickDmg=Math.floor(a);kind=dot.k}}});
      if(tickDmg)safe(function(){dotLine(kind,tickDmg)});
      var r=o.apply(this,arguments);
      safe(function(){if(f&&fight===f&&f.rage&&!rage){rage=true;add('foe','Enraged')}});
      return r;
    }});
    wrap('playerDown',function(o){return function(){if(fight)safe(function(){sync();end('end','You were knocked out')});return o.apply(this,arguments)}});
    function leave(name){wrap(name,function(o){return function(){var f=fight,r=o.apply(this,arguments);if(f&&!fight&&!f.dead)safe(function(){end('end','You left the fight')});return r}})}
    leave('flee');leave('dgLeave');

    var tag=document.createElement('style');
    tag.textContent='.rce{padding:2px 0;border-top:1px solid #8a704933;font-size:12px;overflow-wrap:anywhere}.rce-sep{margin-top:6px;color:#f8d99b;font-weight:700;border-color:#d7b169}.rce-you{color:#e8f3ff}.rce-crit{color:#ffd84d;font-weight:700}.rce-foe{color:#ff6b6b}.rce-heal{color:#7dffa0}.rce-info{color:#9fb6cc}.rce-guard{color:#6ec1ff}.rce-focus{color:#ffd84d}.rce-slow{color:#9fe6ff}.rce-burn{color:#ffb02a;font-weight:700}.rce-psn{color:#7dff6a;font-weight:700}.rce-bleed{color:#ff6a6a;font-weight:700}.rce-end{color:#f8d99b;font-weight:700}.rce-x{position:sticky;bottom:0;width:100%;margin-top:8px;padding:6px;border:1px solid #8a7049;border-radius:8px;background:#132238;color:#cfe3f5;cursor:pointer}';
    document.head.appendChild(tag);
    document.addEventListener('click',function(e){
      if(!e.target.closest||!e.target.closest('.rce-x'))return;
      if(armed>Date.now()){armed=0;S.clog=[];dl=null;try{save()}catch(x){}}else armed=Date.now()+3000;
      dirty=true;draw();
    });
    setInterval(function(){safe(draw)},250);
  }
  function esc(s){return s.replace(/[&<>]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;'}[c]})}
  var RI={sword:'<path d="M3 13L12 4" stroke="#dbe8f5" stroke-width="2.2" stroke-linecap="round"/><path d="M4.5 8.5l3 3" stroke="#d7b169" stroke-width="1.8" stroke-linecap="round"/><circle cx="2.8" cy="13.2" r="1.2" fill="#d7b169"/>',crit:'<polygon points="8,1 10,6 15,6.2 11,9.5 12.5,15 8,11.8 3.5,15 5,9.5 1,6.2 6,6" fill="#ffd84d"/>',guard:'<path d="M8 1l6 2v4c0 4-3 7-6 8-3-1-6-4-6-8V3z" fill="#6ec1ff"/>',heal:'<path d="M8 14S1.5 10 1.5 5.8A3.3 3.3 0 0 1 8 4.2 3.3 3.3 0 0 1 14.5 5.8C14.5 10 8 14 8 14z" fill="#7dffa0"/>',focus:'<path d="M1 8s2.7-5 7-5 7 5 7 5-2.7 5-7 5-7-5-7-5z" fill="none" stroke="#ffd84d" stroke-width="1.5"/><circle cx="8" cy="8" r="2.2" fill="#ffd84d"/>',dodge:'<path d="M13 2C7 2 3 6 3 11l-1 3 3-1c5 0 8-5 8-11z" fill="#9fb6cc"/>',miss:'<path d="M3.5 3.5l9 9M12.5 3.5l-9 9" stroke="#9fb6cc" stroke-width="2" stroke-linecap="round"/>',used:'<path d="M9 1L3 9h4l-1 6 7-9H9z" fill="#cfe3f5"/>',claw:'<path d="M3 2l3 12M7.5 2l3 12M12 2l3 12" stroke="#ff6b6b" stroke-width="1.7" stroke-linecap="round"/>',rage:'<path d="M8 1.5L15 14H1z" fill="#ff6b6b"/><rect x="7.2" y="6" width="1.6" height="4.5" fill="#0b131d"/><circle cx="8" cy="12" r="1" fill="#0b131d"/>',skull:'<path d="M8 1.5C4.7 1.5 3 3.8 3 6.4c0 1.7.8 2.8 2 3.4V12h6V9.8c1.2-.6 2-1.7 2-3.4C13 3.8 11.3 1.5 8 1.5z" fill="#f8d99b"/><circle cx="6" cy="6.5" r="1.3" fill="#0b131d"/><circle cx="10" cy="6.5" r="1.3" fill="#0b131d"/>',exit:'<path d="M6 3H3v10h3M7 8h7m-3-3l3 3-3 3" fill="none" stroke="#f8d99b" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>',burn:'<path d="M8 1c1 3 4 4.5 4 8a4 4 0 0 1-8 0c0-1.7.8-2.8 1.8-3.6C6 6.8 6.6 7.6 7 8 7.6 5.8 7.6 3.4 8 1z" fill="#ffb02a"/>',psn:'<path d="M7 2C5.2 5.2 3 7 3 9.8a4 4 0 0 0 8 0C11 7 8.8 5.2 7 2z" fill="#7dff6a"/><circle cx="12.5" cy="3.5" r="1.5" fill="none" stroke="#7dff6a" stroke-width="1.2"/><circle cx="13" cy="8" r="1" fill="none" stroke="#7dff6a" stroke-width="1.1"/>',bleed:'<path d="M6.5 2C4.8 5 3 6.8 3 9.4a3.7 3.7 0 0 0 7.4 0C10.4 6.8 8.2 5 6.5 2z" fill="#ff6a6a"/><path d="M12.5 8c-.8 1.4-1.6 2-1.6 3.2a1.6 1.6 0 0 0 3.2 0c0-1.2-.8-1.8-1.6-3.2z" fill="#ff6a6a"/>',slow:'<circle cx="8" cy="8" r="6" fill="none" stroke="#9fe6ff" stroke-width="1.6"/><path d="M8 4.5V8l2.8 1.8" fill="none" stroke="#9fe6ff" stroke-width="1.6" stroke-linecap="round"/>',phys:'<circle cx="8" cy="8" r="3.4" fill="#c8ccd2"/><path d="M8 1v2.4M8 12.6V15M1 8h2.4M12.6 8H15M3 3l1.7 1.7M11.3 11.3L13 13M13 3l-1.7 1.7M4.7 11.3L3 13" stroke="#c8ccd2" stroke-width="1.4" stroke-linecap="round"/>',magic:'<path d="M8 1l1.6 5.4L15 8l-5.4 1.6L8 15l-1.6-5.4L1 8l5.4-1.6z" fill="#b98cff"/>',true:'<path d="M8 1l7 7-7 7-7-7z" fill="#ffffff" stroke="#d7b169" stroke-width="1.2"/>'};
  var RT={sword:'Your hit',crit:'Critical hit',guard:'Guard',heal:'Healing',focus:'Focus',dodge:'Dodged',miss:'Missed',used:'Ability used',claw:'Monster hit',rage:'Enraged',skull:'End of fight',exit:'Left the fight',burn:'Burning',psn:'Poisoned',bleed:'Bleeding',slow:'Slowed',phys:'Physical damage',magic:'Magic damage','true':'True damage'};
  var YB='<svg viewBox="0 0 10 10"><circle cx="5" cy="3.2" r="1.8" fill="#fff"/><path d="M1.5 9c0-2 1.5-3.2 3.5-3.2S8.5 7 8.5 9z" fill="#fff"/></svg>',MB='<svg viewBox="0 0 10 10"><path d="M1 2l2 1.5h4L9 2 8.5 6 7 9 5 7.5 3 9 1.5 6z" fill="#fff"/></svg>';
  function ic(k){return '<span class="ri" title="'+RT[k]+'"><svg viewBox="0 0 16 16" width="13" height="13">'+RI[k]+'</svg></span>'}
  function bg(f){return f?'<span class="rb rb-foe" title="Monster">'+MB+'</span>':'<span class="rb rb-you" title="You">'+YB+'</span>'}
  function rowHtml(e){
    var c=String(e[0]),t=String(e[1]),f={foe:1,slow:1,burn:1,psn:1,bleed:1}[c]===1,k,h=esc(t),m;
    if(c==='sep')return h;
    if(c==='end')return ic(/left/.test(t)?'exit':'skull')+h;
    k={you:'sword',crit:'crit',foe:'claw',heal:'heal',guard:'guard',focus:'focus',slow:'slow',burn:'burn',psn:'psn',bleed:'bleed',info:'used'}[c];
    if(c==='info')k=/^Missed/.test(t)?'miss':/^Dodged/.test(t)?'dodge':'used';
    if(c==='foe'&&/^Enraged/.test(t))k='rage';
    if(!k)return h;
    if(c==='you'||c==='crit'){m=t.match(/^(.*?) (\d+)(?: (magic|true))?((?: \(crit\))?)$/);if(m)h=esc(m[1])+' '+m[2]+' '+ic(m[3]||'phys')+esc(m[4])}
    return bg(f)+ic(k)+h;
  }
  var DC={phys:'#ff9b45',magic:'#58baff','true':'#ffffff'},DN={phys:'Physical damage',magic:'Magic damage','true':'True damage'},SHC='#72d6a0';
  var TRUEI='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2.5l9.5 9.5-9.5 9.5L2.5 12z"/><path d="M12 8v8M8 12h8"/></svg>';
  RI.claw=RI.claw.replace(/#ff6b6b/g,'#ff9b45');
  function sico(t){var si=window.__statIcon,svg=t==='true'?TRUEI:(si?si(t==='magic'?'magic damage':'physical damage'):'');return svg?'<span class="ri rs" title="'+DN[t]+'" style="color:'+DC[t]+'">'+svg+'</span>':ic(t)}
  function shico(){var si=window.__statIcon;return si?'<span class="ri rs" title="Absorbed by shield" style="color:'+SHC+'">'+si('shield')+'</span>':ic('guard')}
  function col(c,h){return '<span style="color:'+c+'">'+h+'</span>'}
  function rowHtml2(e){
    var c=String(e[0]),t=String(e[1]),m,ty,sh;
    if(c==='you'||c==='crit'){m=t.match(/^(.*?) (\d+)(?: (magic|true))?((?: \(crit\))?)$/);
      if(m){ty=m[3]||'phys';return bg(false)+ic(c==='crit'?'crit':'sword')+col(DC[ty],esc(m[1])+' '+m[2])+' '+sico(ty)+col(DC[ty],esc(m[4]))}}
    if(c==='foe'){m=t.match(/^(.*? hit )(\d+)(.*?)(?:, shield (\d+)| \(-(\d+) shield\))?$/);
      if(m){sh=+(m[4]||m[5]||0);return bg(true)+ic('claw')+col(DC.phys,esc(m[1])+m[2])+' '+sico('phys')+col(DC.phys,esc(m[3]))+(sh?' '+col(SHC,'(-'+sh+' ')+shico()+col(SHC,')'):'')}
      if(/^Enraged/.test(t))return bg(true)+ic('rage')+col('#f8d99b',esc(t))}
    return rowHtml(e);
  }
  /*rsk-logunseen-v1*/
  var known=new WeakSet(),born=new WeakMap(),unseen=new Set(),arr=null,rows=[],atEnd=true,jb=null,bd=null,GT=1600;
  var us=document.createElement('style');
  us.textContent='#rcp-blog .rcp-panes{overflow-anchor:none}#rcp-blog .rce{padding-left:7px}'+
    '.rce-glow{animation:rceGlow 1.6s ease-out both}@keyframes rceGlow{0%,45%{box-shadow:inset 3px 0 0 #ffd36a,inset 14px 0 12px -10px #ffd36a}100%{box-shadow:inset 3px 0 0 rgba(255,211,106,0),inset 14px 0 12px -10px rgba(255,211,106,0)}}'+
    '.rce-jump{position:absolute;top:6px;z-index:5;padding:2px 8px;font:700 10px system-ui,Arial,sans-serif;border:1px solid #d7b169;border-radius:999px;background:#2a4a6e;color:#fff;cursor:pointer;white-space:nowrap}.rce-jump:hover{box-shadow:0 0 9px rgba(215,177,105,.6)}.rce-jump[hidden],.rce-bd[hidden]{display:none}'+
    '.rcp-h[aria-controls="rcp-blog"]{position:relative}.rce-bd{position:absolute;top:-7px;left:50%;transform:translateX(-50%);min-width:18px;padding:0 4px;box-sizing:border-box;font:700 10px/16px system-ui,Arial,sans-serif;border-radius:999px;background:#b3262e;border:1px solid #ff9a9a;color:#fff;text-align:center}';
  document.head.appendChild(us);
  function scr(){return document.querySelector('#rcp-blog .rcp-panes')}
  function shown(sc){var w=document.getElementById('rcp-blog');return !!(w&&sc&&w.classList.contains('open')&&sc.offsetParent!==null&&sc.clientHeight>20)}
  function toEnd(){var sc=scr();atEnd=true;if(sc)sc.scrollTop=sc.scrollHeight;sync2()}
  function glow(e){var t=born.get(e),a=t?Date.now()-t:GT;return a<GT?' rce-glow" style="animation-delay:-'+a+'ms':''}
  function before(l){
    var sc=scr(),keep=null,first=arr!==l,i,els,top;arr=l;
    if(first)unseen.clear();
    l.forEach(function(e){if(known.has(e))return;known.add(e);if(first)return;born.set(e,Date.now());if(e[0]!=='sep'&&!(atEnd&&shown(sc)))unseen.add(e)});
    if(!atEnd&&shown(sc)){els=sc.querySelectorAll('.rce');top=sc.getBoundingClientRect().top;
      for(i=0;i<els.length;i++){var r=els[i].getBoundingClientRect();if(r.bottom>top){keep={e:rows[i],y:r.top};break}}}
    return keep;
  }
  function after(l,keep){
    rows=l.slice().reverse();var sc=scr();if(!sc)return;
    if(atEnd){sc.scrollTop=sc.scrollHeight}
    else if(keep){var el=sc.querySelectorAll('.rce')[rows.indexOf(keep.e)];if(el)sc.scrollTop+=el.getBoundingClientRect().top-keep.y}
    sync2();
  }
  function sync2(){
    var sc=scr(),w=document.getElementById('rcp-blog'),h=document.querySelector('.rcp-h[aria-controls="rcp-blog"]');if(!sc||!w||!h)return;
    var on=shown(sc),l=log();
    unseen.forEach(function(e){if(l.indexOf(e)<0)unseen.delete(e)});
    if(on){
      if(atEnd){if(sc.scrollHeight-sc.scrollTop-sc.clientHeight>1)sc.scrollTop=sc.scrollHeight;unseen.clear()}
      else{var els=sc.querySelectorAll('.rce'),bot=sc.getBoundingClientRect().bottom;for(var i=0;i<els.length;i++)if(els[i].getBoundingClientRect().bottom<=bot+2)unseen.delete(rows[i])}
    }
    var n=unseen.size,body=w.querySelector('.rcp-body'),x=body.querySelector('.rce-x');
    if(!jb){jb=document.createElement('button');jb.type='button';jb.className='rce-jump';jb.addEventListener('click',toEnd);body.appendChild(jb)}
    if(!bd){bd=document.createElement('span');bd.className='rce-bd';h.appendChild(bd)}
    jb.hidden=!(n&&on);bd.hidden=!(n&&!on);
    var t='\u2193 '+n+' new';if(jb.textContent!==t)jb.textContent=t;
    t=n>99?'99+':String(n);if(bd.textContent!==t)bd.textContent=t;
    jb.style.right=(x?x.offsetWidth+16:10)+'px';
  }
  document.addEventListener('scroll',function(e){var sc=e.target;if(sc!==scr()||!shown(sc))return;atEnd=sc.scrollHeight-sc.scrollTop-sc.clientHeight<30;safe(sync2)},true);
  setInterval(function(){safe(sync2)},250);
  var seen=null,was=false,cnt=-1;
  function draw(){
    var el=document.querySelector('#rcp-blog .rcp-pane');if(!el)return;
    var l=log(),arm=armed>Date.now();
    if(!dirty&&seen===l&&was===arm)return;dirty=false;seen=l;was=arm;
    var keep=before(l);el.innerHTML=l.length?l.slice().reverse().map(function(e){return '<div class="rce rce-'+e[0]+glow(e)+'">'+rowHtml2(e)+'</div>'}).join('')+'<button type="button" class="rce-x">'+(arm?'Click again to clear':'Clear log')+'</button>':'<p class="rcp-soon">No fights yet.</p>';after(l,keep);
  }
  function start(){setTimeout(function(){safe(install)},500)}
  if(document.readyState==='complete')start();else window.addEventListener('load',start);
})();
