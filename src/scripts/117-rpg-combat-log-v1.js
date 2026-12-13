/*rcl-v2: detailed battle events + persistent loot summary. */
(function(){
  if(window.__RCL_V2||!window.__RPG_HOOKS)return;window.__RCL_V2=1;
  var MAX=200,armed=0;
  function get(){var b=S.blog;if(!b||typeof b!=='object')b=S.blog={n:0,xp:0,coins:0,items:{},last:[],events:[]};if(!b.items)b.items={};if(!Array.isArray(b.last))b.last=[];if(!Array.isArray(b.events))b.events=[];return b}
  function push(text,kind){
    try{var b=get(),d=new Date(),stamp=d.toLocaleTimeString([],{hour:'2-digit',minute:'2-digit',second:'2-digit'});b.events.unshift({text:String(text),kind:kind||'info',time:stamp});if(b.events.length>MAX)b.events.length=MAX;safeSave();if(window.RCP)RCP.draw('battle')}catch(e){}
  }
  function safe(fn,fallback){try{return fn()}catch(e){return fallback}}
  function safeSave(){try{save()}catch(e){}}
  function snapshot(){return safe(function(){return fight},null)}
  function wrap(name,fn){
    try{var old=window[name];if(typeof old!=='function'||old.__rclWrapped)return;var w=function(){return fn.call(this,old,arguments)};w.__rclWrapped=true;window[name]=w}catch(e){}
  }
  /* Damage numbers are emitted by the game's own combat feedback function. */
  wrap('fx',function(old,args){
    var text=args[0],type=args[1],side=args[2],crit=!!args[3],f=snapshot();
    var result=old.apply(this,args);
    if(side==='foe'&&f&&typeof text==='number')push((crit?'CRIT · ':'')+(f.n||'Monster')+' took '+Math.round(text)+' '+String(type||'')+' damage.','damage');
    else if(side==='me'&&String(text).toLowerCase().indexOf('dodge')>=0)push('You dodged the attack.','defense');
    else if(side==='foe'&&String(text).toLowerCase().indexOf('miss')>=0)push('Your attack missed.','miss');
    else if(type==='heal'&&side==='me')push('You were healed: '+String(text).replace(/^\+/,'')+'.','heal');
    return result;
  });
  wrap('enemyAttack',function(old,args){
    var f=snapshot(),hp0=safe(function(){return S.hp},0),sh0=safe(function(){return S.sh},0);
    var result=old.apply(this,args),dh=Math.max(0,hp0-safe(function(){return S.hp},hp0)),ds=Math.max(0,sh0-safe(function(){return S.sh},sh0));
    if(f&&(dh||ds))push((args[0]?'Heavy attack':'Monster attack')+' · '+(f.n||'Monster')+' dealt '+(dh+ds)+' damage ('+ds+' absorbed by shield, '+dh+' to HP).','taken');
    return result;
  });
  ['attack','power','guardAct','focusAct','eat','flee'].forEach(function(name){
    wrap(name,function(old,args){
      var e0=safe(function(){return en},null),f0=snapshot(),hp0=f0?f0.hp:null,ph0=safe(function(){return S.hp},null);
      var result=old.apply(this,args),spent=e0!=null&&safe(function(){return en},e0)<e0,healed=name==='eat'&&ph0!=null&&safe(function(){return S.hp},ph0)>ph0;
      if(spent||healed||name==='attack'&&f0&&f0.hp!==hp0)push(({attack:'You used a basic attack.',power:'You used Power Strike.',guardAct:'You activated Guard.',focusAct:'You activated Focus.',eat:'You used food to recover.',flee:'You attempted to flee.'})[name],'action');
      return result;
    });
  });
  if(window.CAB&&typeof CAB.use==='function'){
    var use=CAB.use;CAB.use=function(){var e0=en,f0=snapshot(),hp0=f0&&f0.hp,r=use.apply(this,arguments);if(en<e0)push('Class ability used: '+(safe(function(){return CLS[S.cls].n},S.cls))+'.','action');return r};
  }
  function gained(now,before){var out=[];Object.keys(now||{}).forEach(function(id){var q=(now[id]||0)-(before[id]||0);if(q>0)out.push([id,q])});return out}
  window.__RPG_HOOKS.add('startFight','rcl-v2-start',function(next){
    var f=arguments.length>1?arguments[1]:null,r=next.apply(this,Array.prototype.slice.call(arguments,1));
    var foe=snapshot()||f;if(foe)push('Encounter started: '+foe.n+'.','start');return r;
  });
  window.__RPG_HOOKS.add('foeDown','rcl-v2-loot',function(next){
    var f=snapshot();if(!f||f.dead||f.hp>0)return next();
    var inv0=Object.assign({},S.inv),it0=Object.assign({},S.items),c0=S.coins,x0=S.xp.combat;
    var res=next();if(!res)return res;
    try{
      var b=get(),xp=Math.max(0,S.xp.combat-x0),coins=Math.max(0,S.coins-c0),drops=gained(S.inv,inv0).concat(gained(S.items,it0));
      b.n++;b.xp+=xp;b.coins+=coins;drops.forEach(function(d){b.items[d[0]]=(b.items[d[0]]||0)+d[1]});
      b.last.unshift({f:f.n,xp:xp,c:coins,d:drops});b.last.length=Math.min(b.last.length,20);
      push('Victory: '+f.n+' defeated · +'+xp+' XP · +'+coins+' coins.','victory');
      if(window.RCP){RCP.draw('loot');RCP.draw('battle')}
      save();
    }catch(e){console.error('combat log',e)}
    return res;
  });
  /* Capture dungeon transitions and player defeat without changing their behavior. */
  wrap('playerDown',function(old,args){push('You were defeated. Dungeon progress was lost if you were inside one.','defeat');return old.apply(this,args)});
  document.addEventListener('click',function(ev){
    var t=ev.target&&ev.target.closest?ev.target.closest('.rcl-reset'):null;if(!t)return;
    if(armed>Date.now()){armed=0;delete S.blog;save();push('Battle and loot history cleared.','info')}else{armed=Date.now()+3000;push('Click Reset log again within 3 seconds to confirm.','info')}
  });
  setInterval(function(){try{if(window.RCP){RCP.draw('battle');RCP.draw('loot');RCP.draw('monster');RCP.draw('character')}}catch(e){}},1000);
})();