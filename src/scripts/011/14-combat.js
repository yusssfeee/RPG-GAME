/* ---------- combat: dungeons, abilities, statuses ---------- */
let fight=null,cd=0,ecd=0,shT=0,en=100,guardT=0,focus=false,slowT=0,eatk=0,tele=0,mom=0,dot={t:0,dps:0,k:''},dotAcc=0;
const anim=(e,c)=>{if(!e)return;e.classList.remove(c);void e.offsetWidth;e.classList.add(c)};
function fx(t,c,side){const s=$('stg');if(!s)return;const e=document.createElement('span');e.className='fx '+c;e.textContent=t;e.style.left=side==='me'?'18%':(30+Math.random()*34)+'%';e.style.top=side==='me'?'60%':'26%';s.appendChild(e);setTimeout(()=>e.remove(),900)}
const statusText=()=>[guardT>0?'Guarding':'',focus?'Focused':'',slowT>0?'Slowed '+Math.ceil(slowT)+'s':'',dot.t>0?dot.k+' '+Math.ceil(dot.t)+'s':'',mom>0?'Momentum x'+mom:''].filter(Boolean).join('   ')||'No status effects';
function upd(){
  S.sh=Math.min(S.sh,maxSh());S.hp=Math.min(S.hp,maxHp());
  const set=(id,w,t)=>{const e=$(id);if(!e)return;if(w!=null)e.style.width=Math.max(0,Math.min(1,w)*100)+'%';if(t!=null)e.textContent=t};
  set('php',S.hp/maxHp());set('pht',null,Math.ceil(S.hp)+' / '+maxHp());
  set('psh',maxSh()?S.sh/maxSh():0);set('psht',null,Math.ceil(S.sh)+' / '+maxSh());
  set('pen',en/100);set('pent',null,Math.floor(en)+' / 100');
  if(fight){const f=fight;set('ehp',f.hp/f.max);set('etxt',null,(f.fin?'GREATER BOSS ':f.b?'BOSS ':f.elite?'ELITE ':'')+f.n+' '+Math.max(0,Math.ceil(f.hp))+' / '+f.max+(f.def?'   Armor '+f.def:'')+(f.rage?'   ENRAGED':''))}
  set('bPot',null,'Heal potion ('+healCount()+')');set('bf',null,buffText());set('st',null,statusText());
}
function mkFoe(name,m,flag,bm){
  const f=FOES.find(x=>x.n===name),t=TR[name]||{},boss=flag==='b'||flag==='z',k=boss?(bm||1):m,hp=Math.round(f.hp*k);
  return {...f,...t,hp,max:hp,atk:f.atk*k,xp:Math.round(f.xp*(boss?1:m)),c:Math.round(f.c*(boss?1:m)),b:boss?1:0,fin:flag==='z',elite:flag==='e',sp:f.sp*(flag==='e'?.9:1),def:t.def||0,dodge:t.dodge||0};
}
function startFight(f){if(!f)return;f.dead=false;fight=f;CAB.reset();cd=0;ecd=f.sp*1.3;eatk=0;tele=0;mom=0;focus=false;guardT=0;slowT=0;dot={t:0,dps:0,k:''};dotAcc=0}
function explore(){
  const r=Math.random(),l=L('combat');
  if(r<.15){const c=earn(rnd(8,20)+l*6,'combat');S.coins+=c;addXp('combat',2);say('You found a chest with '+c+' coins.');SFX.coin()}
  else if(r<.25){S.hp=maxHp();S.sh=maxSh();say('You rested at a quiet shrine and healed fully.');SFX.eat()}
  else{const el=FOES.filter(x=>!x.b&&x.l<=l+1),f=el[Math.floor(Math.sqrt(Math.random())*el.length)];startFight(mkFoe(f.n,1,'f'));say('A '+f.n+' appears!');SFX.bite()}
}
/* dungeon flow */
const dgDef=()=>DG.find(d=>d.id===S.dg.id);
function dgEnter(id){const d=DG.find(x=>x.id===id);if(!d||L('combat')<d.l||S.dg)return false;S.dg={id,room:0,chest:false};say('You enter the '+d.n+'. '+DGR.length+' rooms await.');SFX.boss()}
/*rsk-trail-v1*/
function rskTrail(){
  var d=dgDef(),n=DGR.length,cl=S.dg.chest?n:S.dg.room,total=n+1,now=Date.now();
  var m=window.__trail;
  if(!m||m.k!==S.dg.id||cl<m.to)m=window.__trail={k:S.dg.id,from:cl,to:cl,t:0};
  else if(cl!==m.to){m.from=m.to;m.to=cl;m.t=now}
  var pct=function(i){return (i+.5)/total*100},age=now-m.t;
  var P={f:'<path d="M5 9 3 3l5 3h8l5-3-2 6c1 2 1 4 0 6-1 3-4 5-7 5s-6-2-7-5c-1-2-1-4 0-6Z"/><path d="M9 11h.01M15 11h.01M9 15l3 1 3-1"/>',
    e:'<path d="M6 10C3 9 2 6 3 2c1 3 3 4 6 4h6c3 0 5-1 6-4 1 4 0 7-3 8 1 2 1 4 0 6-1 3-3 5-6 5s-5-2-6-5c-1-2-1-4 0-6Z"/><path d="m8 11 3 1M16 11l-3 1M9 16h6"/>',
    r:'<path d="M12 3c1 3 5 5 5 9a5 5 0 0 1-10 0c0-2 1-3 2-4 0 2 1 3 2 3-1-3 0-6 1-8ZM4 19l16 3M20 19 4 22"/>',
    b:'<path d="M12 2a8 8 0 0 0-8 8c0 3 1 4 3 6v4h10v-4c2-2 3-3 3-6a8 8 0 0 0-8-8Z"/><path d="M8.5 11h.01M15.5 11h.01M10 20v-2M14 20v-2M12 14v1"/>',
    z:'<path d="M5 7 4 2l4 3 4-4 4 4 4-3-1 5M12 8a7 7 0 0 0-7 7c0 2 1 3 3 4v3h8v-3c2-1 3-2 3-4a7 7 0 0 0-7-7Z"/><path d="M9 15h.01M15 15h.01M12 18v.5"/>',
    x:'<path d="M3 10c0-3 2-5 4-5h10c2 0 4 2 4 5v10H3ZM3 11h18M10 11v4h4v-4"/>'};
  var nodes=DGR.concat('x').map(function(r,i){
    var st=i<cl?' d':(i===cl?' c':''),big=(r==='b'||r==='z')?' big':'';
    var delay=(i===cl&&age<1300)?' style="animation-delay:'+(700-age)+'ms"':'';
    return '<span class="tn'+st+big+(st===' c'&&age<1300?' in':'')+'"'+delay+'><svg viewBox="0 0 24 24">'+P[r]+'</svg></span>'}).join('');
  var fill=age<900?'--a:'+pct(m.from)+'%;width:'+pct(cl)+'%;animation:trailfill .9s ease-in-out '+(-age)+'ms both':'width:'+pct(cl)+'%';
  return '<div class="rsk-trail"><span class="tr-side"></span><div class="tr-main"><div class="tr-name">'+d.n+'</div><div class="tr-sub">'+
    (S.dg.chest?'Treasure room':'Room '+Math.min(S.dg.room+1,n)+' of '+n)+'</div><div class="tr-road"><i class="tr-line"></i><i class="tr-fill" style="'+fill+'"></i>'+
    '<div class="tr-nodes" style="grid-template-columns:repeat('+total+',1fr)">'+nodes+'</div></div></div>'+
    '<div class="tr-side"><button class="tr-leave" data-a="dgout">Leave dungeon</button></div></div>';
}
function dgLeave(){fight=null;S.dg=null;say('You left the dungeon. Progress in it is lost.');SFX.err()}
function dgDoor(){
  if(!S.dg.chest&&S.dg.room>=DGR.length)S.dg.room=DGR.length-1;const d=dgDef(),r=DGR[S.dg.room],m=d.dm*(1+.1*S.dg.room);let f;
  if(r==='b')f=mkFoe(d.boss,1,'b',d.bm);
  else if(r==='z')f=mkFoe(d.final,1,'z',d.fm||1);
  else if(r==='e')f=mkFoe(d.elite,(1+.1*S.dg.room)*1.3,'e');
  else f=mkFoe((d.id==='goblin'&&S.dg.room===0)?'Goblin Spear':d.mons[rnd(0,d.mons.length-1)],m,'f');
  f.dgf=1;/*rsk-roomfix-v1*/startFight(f);
  if(r==='z'){say('The greater boss guards the treasure: '+f.n+'!');SFX.boss()}else if(r==='b'){say('Dungeon boss: '+f.n+'!');SFX.boss()}else{say('A '+f.n+' attacks!');SFX.bite()}
}
function dgCamp(){S.hp=Math.min(maxHp(),S.hp+maxHp()*.4);S.sh=maxSh();S.dg.room++;say('You rest by the fire: 40% health and a full shield.');SFX.eat()}
function dgChest(){toast('Treasure chest opened!','reward');
  const d=dgDef(),first=!S.clears[d.id];
  const c=earn(d.ch*(first?2.5:1)*(.8+Math.random()*.4),'combat');S.coins+=c;const got=[];
  (DROPS[d.final]||[]).forEach(x=>{const q=rnd(x[2],x[3]);S.inv[x[0]]=inv(x[0])+q;got.push(q+' '+nm(x[0]))});
  if(Math.random()<.16){const pool=IT.filter(i=>i.r&&i.l<=d.l+3);const g=pool[rnd(0,pool.length-1)];S.items[g.id]=cnt(g.id)+1;got.push(g.n)}
  S.inv.pot_hp2=inv('pot_hp2')+1;got.push('Healing Potion');
  S.clears[d.id]=(S.clears[d.id]||0)+1;if(window.__scrollClear)window.__scrollClear(d,got);addXp('combat',d.l*25);
  say('Treasure! '+c+' coins'+(first?' (first clear bonus)':'')+', '+got.join(', ')+'.');SFX.lvl();S.dg=null;
}
/* fighting */
function foeDown(){
  const f=fight;
  if(!f || f.dead || f.hp>0) return false;
  f.dead=true; f.hp=0;CAB.kill(f);
  const c=earn(f.c,'combat');S.coins+=c;addXp('combat',f.xp);S.kills++;
  const got=[];(DROPS[f.n]||[]).forEach(d=>{if(f.b||Math.random()<Math.min(1,d[1]*(f.elite?1.5:1))){const q=rnd(d[2],d[3])*(f.elite?2:1);S.inv[d[0]]=inv(d[0])+q;got.push(q+' '+nm(d[0]));drop(d[0],q,f.elite||f.b)}});
  if(Math.random()<.1){S.inv.pot_hp1=inv('pot_hp1')+1;got.push('1 Minor Healing')}
  say('Defeated the '+f.n+': '+c+' coins'+(got.length?'. Loot: '+got.join(', '):'')+'.');
  SFX.death(f);
  try{if(window.__gwDeath)window.__gwDeath(f.n);}catch(_){}
  fight=null;cd=0;ecd=0;tele=0;dot={t:0,dps:0,k:''};dotAcc=0;guardT=0;focus=false;slowT=0;mom=0;
  SFX.win();
  if(S.dg&&f.dgf){S.dg.room++;if(f.fin)S.dg.chest=true}
  return true;
}
function playerDown(){const was=!!S.dg;CAB.reset();S.hp=Math.ceil(maxHp()/2);S.sh=0;/*s13: no coin loss*/fight=null;S.dg=null;dot.t=0;say('You were knocked out.'+(was?' The dungeon run is over.':''));render()}
function strike(mult,heavy){if(window.__rskSumm&&performance.now()<window.__rskSumm)return false;
  const f=fight;if(!f||f.dead||f.hp<=0)return false;
  const crit=focus||Math.random()*100<critCh();focus=false;
  cd=wInt()*(heavy?1.3:1);
  if(Math.random()<Math.max(0,f.dodge-CAB.add('acc'))){fx('Miss','info','foe');mom=0;SFX.err();upd();return false}
  let d=atkPow()*mult*(.85+Math.random()*.3)*(1+.04*mom)*(crit?critMul():1);
  const dt=dmgType();d=CAB.out(d,f);d=Math.max(1,Math.round(d*30/(30+(dt==='true'?0:dt==='magic'?f.def*.5:f.def)*CAB.fdef())));
  const hpBefore=f.hp;
  f.hp=Math.max(0,hpBefore-d);en=Math.min(100,en+8);mom=Math.min(5,mom+1);
  crit?SFX.crit():SFX.hit();
  fx(d,dt,'foe',crit);CAB.hit(d,crit,dt,heavy,f);anim($('me'),'slash');anim($('eo'),'hurt');
  // Resolve lethal damage before any life-drain effect; a dead monster can never revive.
  if(f.hp<=0){f.hp=0;return foeDown()}
  if(f.ab==='drain'){const dealt=Math.min(hpBefore,d);f.hp=Math.min(f.max,f.hp+Math.round(dealt*.3))}
  if(f.b&&!f.rage&&f.hp<f.max*.5){f.rage=true;f.atk*=1.3;say(f.n+' is enraged!');SFX.boss()}
  upd();return false;
}
function attack(){if(!fight||cd>0)return false;return strike(1,false)}
function power(){if(!fight)return false;if(window.__rskSumm&&performance.now()<window.__rskSumm)return false;if(en<30){say('Power Strike needs 30 energy.');SFX.err();return false}en-=30;return strike(2.2,true)}
function guardAct(){if(!fight)return false;if(en<20){say('Guard needs 20 energy.');SFX.err();return false}en-=20;guardT=2.2;say('You raise your guard.');SFX.hit();upd();return false}
function focusAct(){if(!fight)return false;if(en<40){say('Focus needs 40 energy.');SFX.err();return false}en-=40;focus=true;say('Focused: your next hit is a critical.');SFX.crit();upd();return false}
function enemyAttack(heavy){
  const f=fight;if(!f||f.dead||f.hp<=0)return;let d=Math.max(1,Math.round(f.atk*(.85+Math.random()*.3)*(heavy?2:1)*25/(25+defn())));
  if(CAB.dodge(f,heavy)){upd();return}const blocked=guardT>0;
  if(blocked){d=Math.max(1,Math.round(d*.25));en=Math.min(100,en+10);fx('Block!','info','me');SFX.hit();
    const r=Math.max(1,Math.round(atkPow()*.6*30/(30+f.def)));f.hp=Math.max(0,f.hp-r);fx(String(r),'phys','foe');if(f.hp<=0){f.hp=0;foeDown();render();return}}
  d=CAB.inc(d,f,heavy,blocked);const s=Math.min(S.sh,d);S.sh-=s;S.hp-=d-s;shT=3;mom=0;CAB.hurt(d,f);
  if(!blocked){SFX.hurt();fx((heavy?'HEAVY -':'-')+d,'taken','me');anim($('stg'),'ouch');anim($('me'),'hurt')}
  if(!blocked&&f.ab&&Math.random()<.5){
    if(f.ab==='slow'){slowT=4}else if(f.ab==='burn'){dot={t:3,dps:f.atk*.25,k:'Burning'}}else if(f.ab==='drain'){f.hp=Math.min(f.max,f.hp+Math.round(d*.5))}else{dot={t:f.ab==='poison'?5:4,dps:f.atk*.18,k:f.ab==='poison'?'Poisoned':'Bleeding'}}
  }
  if(S.hp<=0){playerDown();return}
  upd();
}
function combatTick(dt){
  const f=fight;if(!f||f.dead||f.hp<=0){if(f&&f.hp<=0&&foeDown())render();return}
  en=Math.min(100,en+8*dt);guardT=Math.max(0,guardT-dt);CAB.tick(dt);
  const sl=slowT>0?1.4:1;slowT=Math.max(0,slowT-dt);if(cd>0)cd=Math.max(0,cd-dt/sl);
  if(dot.t>0){dot.t-=dt;dotAcc+=dot.dps*dt;if(dotAcc>=1){const d=Math.floor(dotAcc);dotAcc-=d;S.hp-=d;if(S.hp<=0){playerDown();return}}}
  if(f.reg)f.hp=Math.min(f.max,f.hp+f.max*f.reg*dt);
  if(tele>0){tele-=dt;if(tele<=0){enemyAttack(true);if(fight!==f||f.dead)return}}
  else{ecd-=dt;if(ecd<=0){eatk++;ecd=f.sp*(f.rage?.8:1)*(.85+Math.random()*.3);if(f.heavy&&eatk%3===0){tele=.9;SFX.bite()}else{enemyAttack(false);if(fight!==f||f.dead)return}}}
  const cdf=$('cdf');if(cdf)cdf.style.width=(100-cd/wInt()*100)+'%';
  const ef=$('ef');if(ef)ef.style.width=(tele>0?100:Math.min(100,Math.max(0,(1-ecd/f.sp)*100)))+'%';
  const w=$('warn');if(w)w.textContent=tele>0?'HEAVY ATTACK incoming! Guard now!':'';
  upd();
}
function flee(){if(S.dg){say('You cannot flee inside a dungeon.');SFX.err();return false}if(Math.random()<.6){fight=null;dot.t=0;say('You got away.');return}say('You couldn’t escape.');enemyAttack(false);return false}
function eat(){const f=FISH.find(f=>inv(f.id)>0);if(!f){say('You have no fish to eat.');SFX.err();return false}S.inv[f.id]--;const h=Math.round(f.v*1.2)+4;S.hp=Math.min(maxHp(),S.hp+h);fx('+'+h,'heal','me');say('Ate a '+f.n+' and healed '+h+'.');SFX.eat();upd();return false}

