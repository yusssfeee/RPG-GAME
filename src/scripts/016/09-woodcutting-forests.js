/* ================= 3) WOODCUTTING: choose forest + tree, then chop ================= */
const FOR5=[
 {id:'meadow',n:'Meadow Grove',type:'Temperate',l:1,bg:'bg_f1',f:'',t:[['oak',60],['birch',25],['maple',15]],trait:'Calm winds: wider timing window.',ring:1.12,bonus:0,xp:1},
 {id:'pine',n:'Pine Ridge',type:'Conifer',l:4,bg:'bg_f2',f:'',t:[['pine',50],['cedar',30],['birch',20]],trait:'Resin: +4% bonus-log chance.',ring:1,bonus:.04,xp:1},
 {id:'marsh',n:'Willow Marsh',type:'Wetland',l:6,bg:'bg_f4',f:'hue-rotate(35deg) saturate(.9)',t:[['willow',45],['maple',30],['birch',25]],trait:'Swaying branches: the spot drifts. +10% XP.',ring:1,bonus:0,xp:1.1,drift:true},
 {id:'ironwood',n:'Ironwood Hollow',type:'Hardwood',l:9,bg:'bg_f2',f:'sepia(.4) brightness(.8)',t:[['ironwood',40],['cedar',30],['pine',20],['redwood',10]],trait:'Dense timber: tougher trees, +15% XP.',ring:.92,bonus:0,xp:1.15,tough:true},
 {id:'redwood',n:'Redwood Cathedral',type:'Giant',l:12,bg:'bg_f3',f:'sepia(.45) saturate(1.3)',t:[['redwood',55],['cedar',25],['ironwood',20]],trait:'Giants: huge trees, +1 log per fall, +10% XP.',ring:1,bonus:0,xp:1.1,giant:true},
 {id:'elder',n:'Elderwood Depths',type:'Enchanted',l:13,bg:'bg_f3',f:'hue-rotate(230deg) saturate(1.2) brightness(.8)',t:[['elder',45],['redwood',30],['ironwood',25]],trait:'Arcane flickers: the spot teleports. +25% XP, crystals.',ring:.9,bonus:0,xp:1.25,flicker:true,rare:true}
];
{const c=document.createElement('style');c.textContent=['bg_f1','bg_f2','bg_f3','bg_f4'].map(k=>'.w5-'+k+'{background-image:url('+SPR4[k]+')}').join('');document.head.appendChild(c)}
const NEST='<svg viewBox="0 0 40 40"><ellipse cx="20" cy="27" rx="16" ry="9" fill="#7a4a24" stroke="#241a35" stroke-width="2"/><ellipse cx="14" cy="22" rx="4.5" ry="5.5" fill="#cfe8ff" stroke="#241a35" stroke-width="1.5"/><ellipse cx="25" cy="21" rx="4.5" ry="5.5" fill="#f4ead2" stroke="#241a35" stroke-width="1.5"/><path d="M6 28q14 8 28 0" fill="none" stroke="#b88a5a" stroke-width="2"/></svg>';
const W5={st:'pick',fo:(S.w5&&S.w5.f)||'meadow',sp:(S.w5&&S.w5.sp)||'any',tree:null,ring:null,rid:0,streak:0,best:0,frenzy:0,busy:false,stun:0,ev:null,evT:8,raf:0,last:0,fells:0,logs:0,hits:0,perf:0,ambT:0,skip:0,side:1,enter:false};
const foAt=id=>FOR5.find(f=>f.id===id)||FOR5[0];
const foOk=f=>L('wood')>=f.l;
const $s=()=>document.getElementById('w5s');
function pool5(){
  const f=foAt(W5.fo);
  
  const p=f.t.map(([id,w])=>[TR2.find(x=>x.id===id),w]).filter(([t])=>t&&L('wood')>=t.l);
  return p.length?p:[[TR2[0],1]];
}
/*rsk-wood-hits-v61*/
function newTree5(){
  const list=pool5();let r=Math.random()*list.reduce((a,x)=>a+x[1],0),t=list[0][0];
  for(const[tt,w]of list){r-=w;if(r<=0){t=tt;break}}
  const f=foAt(W5.fo),strong=Math.random()<.2;
  let hp=t.hp*1.6*(strong?1.5:1)*(f.giant?1.5:1)*(f.tough?1.1:1)*(1-.08*S.up.axeup);
  hp=Math.max(2,Math.round(hp));
  W5.tree={t,hp,max:hp,hits:0,perf:0,strong,v:w5Var()};W5.ring=null;W5.ev=null;
}
const w5Nm=T=>(T.strong?'Strong ':'')+T.t.n+' tree';
const w5Ax=()=>item('x');
const w5Lv=()=>Math.max(0,L('wood')-1);
const wDmg=()=>w5Ax().dm*(1+.02*w5Lv());
/*rsk-wood-axes-v63*/
function w5Delay(){return Math.round(w5Ax().dl*(1-Math.min(.2,.01*w5Lv())))}
function w5Dmg(T){let d=wDmg();W5.crit=Math.random()*100<(w5Ax().sg||0);if(W5.crit)d*=2;return Math.min(d,T.max/2)}
function w5AxeInner(){
  const cur=w5Ax(),own=IT.filter(i=>i.c==='x'&&(i.id==='x_stone'||cnt(i.id)>0));
  return '<div class="info"><b>'+cur.n+'</b><br>Damage '+wDmg().toFixed(1)+' · '+(1000/w5Delay()).toFixed(1)+' swings/s · Sharpness '+(cur.sg||0)+'%'+w5PerkLine(cur.id)+'</div>'
   +'<div class="btns">'+own.map(i=>'<button class="btn '+(i.id===cur.id?'':'alt')+'" data-w5="axe" data-i="'+i.id+'">'+i.n+'</button>').join('')+'</div>';
}
function w5AxeHTML(){return '<div class="ttl">Your axe</div><div id="w5axebox">'+w5AxeInner()+'</div>'}
function w5Equip(id){
  const it=IT.find(x=>x.id===id);
  if(!it||it.c!=='x'||(id!=='x_stone'&&cnt(id)<1))return;
  S.eq.x=id;save();
  const bx=document.getElementById('w5axebox');if(bx)bx.innerHTML=w5AxeInner();
}
/*rsk-plank-tiers-v62*/
function w5Logs(t,T){
  const i=Math.max(0,TR2.findIndex(x=>x.id===t.id)),base=4*Math.pow(.75,Math.floor(i/2));
  const x=(base+Math.min(2,S.up.sawup||0))*(T.strong?1.5:1);
  let q=Math.floor(x);if(Math.random()<x-q)q++;
  return Math.max(1,q);
}
function pickHTML(){
  const lv=L('wood'),f=foAt(W5.fo);
  const cards=FOR5.map(q=>{const ok=foOk(q);
    return '<button class="w5-f'+(q.id===W5.fo?' on':'')+(ok?'':' lk')+'" data-w5="forest" data-i="'+q.id+'"><span class="pic w5-'+q.bg+'" style="'+(q.f?'filter:'+q.f:'')+'"></span>'+(ok?'':'<span class="lv">Lv '+q.l+'</span>')
     +'<span class="tx"><span class="ty">'+q.type+' forest'+w8Txt(q.id)+'</span><b>'+(ok?'':'🔒 ')+q.n+'</b><small>'+(ok?q.trait:'Reach Woodcutting level '+q.l+' to enter.')+'</small></span></button>'}).join('');
  const sps=[...new Set(f.t.map(x=>x[0]))].map(id=>TR2.find(t=>t.id===id));
  const sp='<button class="w5-sp'+(W5.sp==='any'?' on':'')+'" data-w5="species" data-i="any">'+icon('spr:axe')+'<span><b>Any tree</b><small>Whatever grows here</small></span></button>'
   +sps.map(t=>{const ok=lv>=t.l;return '<button class="w5-sp'+(W5.sp===t.id?' on':'')+(ok?'':' lk')+'" data-w5="species" data-i="'+t.id+'">'+gIcon(t.id,'ic')+'<span><b>'+t.n+'</b><small>'+(ok?'HP '+t.hp+' · XP '+t.xp:'Lv '+t.l)+'</small></span></button>'}).join('');
  return skillBar('wood')+'<div class="w5-head"><h3>Choose your forest</h3><p class="h">Each forest grows different trees and has its own quirk. Pick one, then choose which tree type to hunt.</p></div>'
   +'<div class="w5-fgrid">'+cards+'</div>'
   +'<div class="w5-sel"><h4>'+f.n+'</h4><p>'+f.trait+'</p><p class="h" style="margin:0 0 8px">Trees grow at random here, like ore veins in a mine.</p><button class="btn full" data-w5="enter"'+(foOk(f)?'':' disabled')+'>Enter '+f.n+'</button></div>'
   +'<div class="ttl">Your logs</div>'+logsRow();
}
const logsRow=()=>'<div class="w5-logs">'+TR2.map(x=>'<span>'+gIcon(x.id,'ic')+x.n+' '+inv(x.id)+'</span>').join('')+'</div>';
function sceneHTML(){
  const f=foAt(W5.fo);if(!W5.tree)newTree5();const T=W5.tree,t=T.t;W5.ev=null;
  const spn=W5.sp==='any'?'Any tree':(TR2.find(x=>x.id===W5.sp)||{n:'Any tree'}).n;
  return '<div id="w5skill">'+skillBar('wood')+'</div>'
   +'<div class="w5-bar"><button class="btn alt" data-w5="leave">◀ Leave forest</button><div class="info"><b>'+f.n+'</b> · '+f.type+'<br>Trees grow at random here</div></div>'
   +'<div class="w5-stage" id="w5s" data-w5="tap"><div class="w5-bg w5-'+f.bg+'" style="'+(f.f?'filter:'+f.f:'')+'"></div><div class="w5-rays"></div><div class="w5-amb" id="w5amb"></div>'
   +'<div class="w5-hpbar"><i id="w5hp" style="width:'+(T.hp/T.max*100)+'%"></i><b id="w5hpt" class="w5-hpt">'+w5HpTxt(T)+'</b></div><div class="w5-name" id="w5nm">'+w5Nm(T)+'</div>'
   +'<div class="w5-tree" id="w5tree"'+(T.strong?' style="filter:drop-shadow(0 0 8px #ffd35a)"':'')+'>'+w5TreeSvg(t,T)+'<div class="w5-notches" id="w5notch"></div></div>'
   +'<div class="w5-axe" id="w5axe">'+icon('spr:axe')+'</div>'+'<svg class="w5-cd rdy" id="w5cd" viewBox="0 0 44 44"><circle class="dk" cx="22" cy="22" r="17"/><circle class="bg" cx="22" cy="22" r="17" pathLength="100"/><circle class="fg" cx="22" cy="22" r="17" pathLength="100"/></svg>'+'<div class="w5-walk" id="w5walk"></div>'
   +'<div class="w5-msg" id="w5msg">Tap the tree to swing your axe. Every tap is one hit.</div></div>'
   +'<button class="btn full" data-w5="swing" style="margin-top:8px">Swing axe</button>'
   +'<div class="w5-stats"><div><b id="w5s1">'+W5.fells+'</b>trees felled</div><div><b id="w5s2">'+W5.logs+'</b>logs</div></div>'
   +'<p class="h">Tap the tree (or the button) to chop. Strong trees take more hits but give 1.5x the logs.</p>'+w5AxeHTML()
   +'<div class="ttl">Your logs</div>'+logsRow();
}
VIEWS.wood=()=>{
  if(W5.stateRef!==S){
    W5.stateRef=S;const cfg=S.w5&&typeof S.w5==='object'?S.w5:{};
    W5.fo=FOR5.some(f=>f.id===cfg.f)?cfg.f:'meadow';
    W5.sp=cfg.sp==='any'||TR2.some(t=>t.id===cfg.sp)?(cfg.sp||'any'):'any';
    W5.st='pick';W5.tree=null;W5.ring=null;W5.ev=null;W5.busy=false;W5.enter=false;W5.streak=0;W5.frenzy=0;
  }
  if(!foOk(foAt(W5.fo))){W5.fo='meadow';W5.sp='any'}
  return W5.st==='scene'?sceneHTML():pickHTML();
};
woodLoop=function(){WS.raf=0};
/* ---------- little helpers ---------- */
const wmsg=t=>{const m=document.getElementById('w5msg');if(m)m.textContent=t};
function wStreakUI(){const e=document.getElementById('w5streak');if(!e)return;const now=performance.now();let h='';if(W5.streak>1)h+='Streak ×'+W5.streak;if(W5.frenzy>now)h+=(h?'<br>':'')+'FRENZY '+Math.ceil((W5.frenzy-now)/1000)+'s';e.innerHTML=h}
function wStatsUI(){[['w5s1',W5.fells],['w5s2',W5.logs],['w5s3',W5.best],['w5s4',W5.hits?Math.round(100*W5.perf/W5.hits)+'%':'–']].forEach(([id,v])=>{const e=document.getElementById(id);if(e)e.textContent=v})}
function wFly(p,cls,css,kf,dur,ease){const e=document.createElement('i');e.className=cls;Object.assign(e.style,css);p.appendChild(e);ani(e,kf,{duration:dur,easing:ease||'ease-out',fill:'forwards'});setTimeout(()=>e.remove(),dur+80);return e}
function wText(s,x,y,txt,crit){const e=document.createElement('span');e.className='w5-fx'+(crit?' crit':'');e.textContent=txt;e.style.left=x+'px';e.style.top=y+'px';s.appendChild(e);ani(e,[{transform:'translateY(0)',opacity:1},{transform:'translateY(-54px)',opacity:0}],{duration:850,easing:'ease-out',fill:'forwards'});setTimeout(()=>e.remove(),900)}
function wBanner(s,txt,top){const e=document.createElement('div');e.className='w5-ban';e.textContent=txt;e.style.top=top||'26%';s.appendChild(e);ani(e,[{transform:'scale(.4)',opacity:0},{transform:'scale(1.15)',opacity:1,offset:.25},{transform:'scale(1)',opacity:1,offset:.7},{transform:'scale(1)',opacity:0}],{duration:1000,fill:'forwards'});setTimeout(()=>e.remove(),1050)}
/* ---------- the swing ---------- */
function wSwing(e,viaBtn){
  const now=performance.now(),s=$s(),tr=document.getElementById('w5tree');
  if(!s||!tr||W5.busy||!W5.tree||now<(W5.cd||0))return;
  w5SetCd(now);
  const T=W5.tree,dmg=w5Dmg(T),crit=W5.crit;if(T.hp<=0)return;
  T.hits++;W5.hits++;
  const rx=96+Math.random()*18,ry=150+Math.random()*70;W5.side=rx<105?-1:1;
  const ax=document.getElementById('w5axe');
  if(ax)ani(ax,[{transform:'scaleX(-1) rotate(-12deg)'},{transform:'scaleX(-1) translate(-20px,-30px) rotate(-70deg)',offset:.35},{transform:'scaleX(-1) translate(60px,10px) rotate(28deg)',offset:.6},{transform:'scaleX(-1) rotate(-12deg)'}],{duration:300,easing:'cubic-bezier(.4,0,.2,1)'});
  setTimeout(()=>{
    const s2=$s(),t2=document.getElementById('w5tree');if(!s2||!t2||W5.tree!==T||T.hp<=0)return;
    T.hp=Math.round((T.hp-dmg)*1000)/1000;sfx('chop');if(T.hp>0&&w5Roll('tim')){T.hp=0;w5Pop('Lumberjack! Instant fell','#ffd35a')}
    ani(t2,[{transform:'rotate(0)'},{transform:'rotate(-3.5deg)',offset:.3},{transform:'rotate(2.5deg)',offset:.7},{transform:'rotate(0)'}],{duration:220,easing:'ease-out'});
    const sx=t2.offsetLeft+rx,sy=t2.offsetTop+ry;
    for(let i=0;i<6;i++)wFly(s2,'w5-chip',{left:sx+'px',top:sy+'px',background:T.t.trunk},[{transform:'translate(0,0) rotate(0)',opacity:1},{transform:'translate('+(Math.random()*140-70)+'px,'+(Math.random()*-90-10)+'px) rotate(280deg)',opacity:0}],600);
    for(let i=0;i<3;i++)wFly(s2,'w5-leaf',{left:(t2.offsetLeft+50+Math.random()*110)+'px',top:(t2.offsetTop+20+Math.random()*60)+'px',background:T.t.leaf},[{transform:'translate(0,0) rotate(0)',opacity:1},{transform:'translate('+(Math.random()*80-40)+'px,150px) rotate(300deg)',opacity:0}],1400,'ease-in');
    const nb=document.getElementById('w5notch');if(nb){w5Scar(nb,rx,ry,dmg,crit)}
    wText(s2,sx-30,sy-40,'-'+(Math.round(dmg*10)/10)+(crit?'!':''),!!crit);
    w5HpUI(T);
    wStatsUI();
    if(T.hp<=0){wFell(s2,t2,T)}
    else if(T.hp<=T.max*.3){wmsg('The trunk is creaking...');sfx('creak')}
  },170);
}
function wFell(s,tr,T){
  W5.busy=true;wEndEv();const t=T.t,f=foAt(W5.fo),side=W5.side;
  let q=w5Logs(t,T);
  if(f.giant)q++;
  if(Math.random()<f.bonus+.03*w8Tier(f.id))q++;if(f.extra&&Math.random()<f.extra)q++;
  const wisP=w5Roll('wis'),bonP=w5Roll('bon');if(bonP){q++;w5Pop('Bounty! +1 log','#9be37a')}if(wisP)w5Pop('Wisdom! x1.5 XP','#8fd0ff');
  wBanner(s,'TIMBER!','24%');sfx('timber');
  ani(tr,[{transform:'rotate(0)'},{transform:'rotate('+6*side+'deg)',offset:.3},{transform:'rotate('+86*side+'deg) translateX('+40*side+'px)',opacity:.1}],{duration:800,easing:'ease-in',fill:'forwards'});
  setTimeout(()=>{
    const s2=$s();
    if(s2){
      ani(s2,[{transform:'translate(0,0)'},{transform:'translate(-4px,3px)'},{transform:'translate(4px,-2px)'},{transform:'translate(0,0)'}],{duration:240});
      for(let i=0;i<7;i++)wFly(s2,'w5-dust',{left:(tr.offsetLeft+80+i*10)+'px',top:(tr.offsetTop+220)+'px'},[{transform:'translate(0,0) scale(1)',opacity:.7},{transform:'translate('+(Math.random()*120-30)+'px,-18px) scale(2.2)',opacity:0}],800);
      for(let i=0;i<Math.min(5,q+1);i++){const l=document.createElement('div');l.className='w5-log';l.innerHTML=gIcon(t.id,'ic');l.style.left=(tr.offsetLeft+110+i*14)+'px';l.style.top=(tr.offsetTop+190)+'px';s2.appendChild(l);
        ani(l,[{transform:'translate(0,0) scale(.6)',opacity:1},{transform:'translate('+(i*18-30)+'px,-50px) scale(1.1)',offset:.3},{transform:'translate(160px,-190px) scale(.5)',opacity:0}],{duration:1000,delay:i*80,easing:'ease-in',fill:'both'});setTimeout(()=>l.remove(),1300)}
    }
    S.inv[t.id]=inv(t.id)+q;
    addXp('wood',Math.max(1,Math.round(t.xp*f.xp*(T.strong?1.5:1)*(wisP?1.5:1)*(1+.04*w8Tier(f.id)))));
    if(Math.random()<.08)S.inv.honey=inv('honey')+1;
    if(Math.random()<.06)S.inv.feather=inv('feather')+1;
    if(f.rare&&Math.random()<.05)S.inv.crystal=inv('crystal')+1;if(f.drop&&Math.random()<f.drop[1])S.inv[f.drop[0]]=inv(f.drop[0])+1;w8Add(f.id);
    W5.fells++;W5.logs+=q;wStatsUI();
    wmsg((T.strong?'Strong tree! ':'Timber! ')+'+'+q+' '+t.n+' log'+(q>1?'s':''));
    const sk=document.getElementById('w5skill');if(sk)sk.innerHTML=skillBar('wood');
    save();
  },620);
  setTimeout(w5Walk,800);
}
/*rsk-wood-walk-v66*/
var W5_WALK_SCALE=.27;
(function(){
  if(document.getElementById('w5-walk-css'))return;
  const st=document.createElement('style');st.id='w5-walk-css';
  st.textContent='.w5-walk{position:absolute;inset:0;z-index:4;display:none;overflow:hidden;pointer-events:none}'
  +'.w5-wk-cam{position:absolute;left:0;top:0;width:100%;height:100%}'
  +'.w5-wk-sky{position:absolute;left:0;right:0;top:-20px;background:linear-gradient(#17301f,#2f5a3c 55%,#a3c8ae)}'
  +'.w5-wk-ground{position:absolute;left:0;right:0;bottom:-20px;background:radial-gradient(ellipse at 50% 0,#6b5a3a 0,#4a3f27 28%,#2d3a1d 62%,#18220f 100%)}'
  +'.w5-wk-path{position:absolute;left:0;right:0;bottom:-20px;background:linear-gradient(#9a835c,#5a4a32);clip-path:polygon(47% 0,53% 0,94% 100%,6% 100%)}'
  +'.w5-wk-fog{position:absolute;left:0;right:0;height:64px;background:linear-gradient(transparent,#d4e8d877,transparent);z-index:200}'
  +'.w5-wt{position:absolute;width:100px;height:120px;transform-origin:50% 100%;will-change:transform}'
  +'.w5-wt svg{width:100%;height:100%;overflow:visible}'
  +'.w5-wst{position:absolute;left:40%;right:40%;height:5px;border-radius:3px;background:#efe0b066;transform-origin:50% 0;will-change:transform}'
  +'.w5-cd{position:absolute;right:calc(6% - 6px);bottom:38px;width:132px;height:132px;transform:rotate(-90deg);z-index:8;pointer-events:none}'
  +'.w5-cd circle{fill:none;stroke-width:3;stroke-linecap:round}'
  +'.w5-cd .bg{stroke:#0008}'
  +'.w5-cd .fg{stroke:#ffb347;stroke-dasharray:100;stroke-dashoffset:0;filter:drop-shadow(0 0 2px #ffb347aa)}'
  +'.w5-cd.rdy .fg{stroke:#6ff09a;filter:drop-shadow(0 0 3px #6ff09a)}';
  document.head.appendChild(st);
})();
/*rsk-wood-fx-v67*/
(function(){
  if(document.getElementById('w5-fx-css'))return;
  const st=document.createElement('style');st.id='w5-fx-css';
  st.textContent='#w5s .w5-hpbar{left:50%;right:auto;width:170px;margin-left:-85px;top:78px;height:17px;border-radius:9px}'
  +'#w5s .w5-name{top:57px;font-size:12px}'
  +'.w5-hpt{position:absolute;left:0;right:0;top:0;bottom:0;display:flex;align-items:center;justify-content:center;font-size:10.5px;font-weight:800;font-style:normal;color:#fff;text-shadow:0 1px 2px #000,0 0 3px #000;pointer-events:none}'
  +'.w5-scar{position:absolute;pointer-events:none}.w5-scar svg{width:100%;height:100%;overflow:visible}'
  +'.w5-cd{right:calc(6% + 37px);bottom:170px;width:46px;height:46px;overflow:visible}'
  +'.w5-cd circle{stroke-width:3.4}.w5-cd .dk{fill:#000b;stroke:none}'
  +'.w5-cd .fg,.w5-cd.rdy .fg{filter:none}';
  document.head.appendChild(st);
})();
function w5HpTxt(T){return Math.max(0,Math.ceil(T.hp-1e-9))+' / '+T.max+' \u00b7 '+Math.max(0,Math.round(T.hp/T.max*100))+'%'}
function w5HpUI(T){
  const h=document.getElementById('w5hp'),x=document.getElementById('w5hpt');if(!h)return;
  const f=Math.max(0,T.hp/T.max);h.style.width=(f*100)+'%';
  h.style.background=f>.6?'linear-gradient(#7fe08a,#2f9b5a)':f>.3?'linear-gradient(#ffd36a,#d98a1c)':'linear-gradient(#ff8a7a,#c0392b)';
  if(x)x.textContent=w5HpTxt(T);
}
function w5Scar(nb,rx,ry,dmg,crit){
  while(nb.children.length>14)nb.removeChild(nb.firstChild);
  const sz=Math.round(15+Math.min(9,dmg*1.5)+(crit?6:0)),e=document.createElement('div'),rot='rotate('+(Math.random()*60-30).toFixed(0)+'deg)';
  e.className='w5-scar';e.style.cssText='left:'+(rx-sz/2)+'px;top:'+(ry-sz/2)+'px;width:'+sz+'px;height:'+sz+'px;transform:'+rot;
  const c1=crit?'#ffd95a':'#f2cf8f',c2=crit?'#fff3b0':'#fff0c8';
  e.innerHTML='<svg viewBox="0 0 20 20"><path d="M1 10 L10 4 L19 10 L10 16Z" fill="#2b1809"/><path d="M4 10 L10 6.2 L16 10 L10 13.8Z" fill="'+c1+'"/><path d="M7 10 L10 8.2 L13 10 L10 11.8Z" fill="'+c2+'"/><path d="M2 5 L5 7 M18 5 L15 7 M3 16 L6 13.5 M17 16 L14 13.5" stroke="#5a3a1a" stroke-width="1.2" stroke-linecap="round" fill="none"/></svg>';
  nb.appendChild(e);
  if(e.animate)e.animate([{transform:rot+' scale(.2)',opacity:0},{transform:rot+' scale(1.25)',opacity:1,offset:.5},{transform:rot+' scale(1)',opacity:1}],{duration:200,easing:'ease-out'});
}
/*rsk-axe-perks-v68*/
var W5_PERKS={x_copper:{wis:6},x_iron:{bon:8},x_silver:{tim:2,wis:6},x_gold:{fast:8,bon:10},x_mithril:{tim:4,wis:10,bon:10}};
var W5_PN={tim:['Lumberjack','fells the tree instantly'],wis:['Wisdom','1.5x XP on felling'],bon:['Bounty','+1 log on felling'],fast:['Swift Strike','next swing has no cooldown']};
(function(){
  if(document.getElementById('w5-perk-css'))return;
  const st=document.createElement('style');st.id='w5-perk-css';
  st.textContent='.w5-perk{position:absolute;left:50%;top:112px;font-weight:800;font-size:15px;text-shadow:0 1px 3px #000,0 0 6px #000;z-index:9;pointer-events:none;white-space:nowrap}';
  document.head.appendChild(st);
})();
function w5Perk(k){const a=w5Ax();return((W5_PERKS[a&&a.id]||{})[k])||0}
function w5Roll(k){const p=w5Perk(k);return p>0&&Math.random()*100<p}
function w5PerkList(id){const o=W5_PERKS[id]||{};return Object.keys(o).map(function(k){return[W5_PN[k][0],o[k],W5_PN[k][1]]})}
function w5PerkLine(id){const l=w5PerkList(id);return l.length?'<br>'+l.map(function(p){return p[0]+' '+p[1]+'%'}).join(' \u00b7 '):''}
function w5PerkDesc(id){const l=w5PerkList(id);return l.length?'. '+l.map(function(p){return p[0]+': '+p[2]}).join('; '):''}
/*rsk-card-fix-v71*/window.__w5PerkList=w5PerkList;window.__w5PerkDesc=w5PerkDesc;
function w5Pop(txt,col){
  const s=$s();if(!s)return;
  const e=document.createElement('div');e.className='w5-perk';e.textContent=txt;e.style.color=col||'#ffe27a';
  e.style.marginLeft=(Math.random()*70-35)+'px';s.appendChild(e);
  if(e.animate)e.animate([{transform:'translate(-50%,10px) scale(.8)',opacity:0},{transform:'translate(-50%,-6px) scale(1.06)',opacity:1,offset:.25},{transform:'translate(-50%,-36px) scale(1)',opacity:0}],{duration:1200,easing:'ease-out'});
  setTimeout(function(){e.remove()},1250);
}
function w5SetCd(now){
  const d=w5Delay();
  if(w5Roll('fast')){W5.cd=now;w5CdRing(40);w5Pop('Swift Strike!','#6ff09a')}
  else{W5.cd=now+d;w5CdRing(d)}
}
/*rsk-axe-handles-v69*/
(function(){
  if(document.getElementById('w5-axeslot-css'))return;
  const st=document.createElement('style');st.id='w5-axeslot-css';
  st.textContent='.adv-body{position:relative}.adv-body>.adv-slot{position:absolute;left:0;bottom:0;z-index:2}';
  document.head.appendChild(st);
})();
function w5Mix(c,p){const n=parseInt(String(c).slice(1),16),t=p<0?0:255,a=Math.abs(p),f=function(v){return Math.round((t-v)*a+v)};return '#'+((1<<24)+(f(n>>16)<<16)+(f(n>>8&255)<<8)+f(n&255)).toString(16).slice(1)}
function w5Var(){return {s:.9+Math.random()*.24,lean:(Math.random()-.5)*7,c:Math.floor(Math.random()*3),d:Math.random()}}
function w5TreeSvg(t,T){
  const v=(T&&T.v)||{s:1,lean:0,c:0,d:.5},id=t.id,k=t.k||'round',lf=t.leaf,L1=w5Mix(lf,.3),D1=w5Mix(lf,-.25),D2=w5Mix(lf,-.5),tk=t.trunk,tkD=w5Mix(tk,-.35);
  const bw=id==='redwood'?19:(id==='ironwood'||id==='cedar')?15:12,tw=bw*.62,top=k==='cone'?(id==='redwood'?150:185):k==='willow'?115:125;
  let g='<ellipse cx="105" cy="246" rx="'+(bw*3.4)+'" ry="9" fill="#000" opacity=".28"/>';
  g+='<path d="M'+(105-bw)+' 246 C'+(105-bw+3)+' 215 '+(105-tw)+' '+(top+40)+' '+(105-tw)+' '+top+' L'+(105+tw)+' '+top+' C'+(105+tw)+' '+(top+40)+' '+(105+bw-3)+' 215 '+(105+bw)+' 246 Z" fill="'+tk+'"/>';
  g+='<path d="M'+(105+tw*.1)+' '+top+' L'+(105+tw)+' '+top+' C'+(105+tw)+' '+(top+40)+' '+(105+bw-3)+' 215 '+(105+bw)+' 246 L'+(105+bw*.35)+' 246 C'+(105+bw*.3)+' 210 '+(105+tw*.2)+' '+(top+40)+' '+(105+tw*.1)+' '+top+' Z" fill="'+tkD+'" opacity=".55"/>';
  g+='<path d="M'+(105-bw)+' 244 q-10 1 -15 6 q10 0 16 -3z M'+(105+bw)+' 244 q10 1 15 6 q-10 0 -16 -3z" fill="'+tk+'"/>';
  if(id==='birch'){for(let j=0;j<5;j++)g+='<rect x="'+(105-bw*.6+((j*7)%9))+'" y="'+(top+25+j*22)+'" width="7" height="3" rx="1" fill="#3a3a3a" opacity=".8"/>'}
  else{for(let j=0;j<3&&top+30+j*38<226;j++)g+='<path d="M'+(105-tw+j*bw*.55)+' '+(top+30+j*38)+' q2 10 -1 22" fill="none" stroke="'+tkD+'" stroke-width="1.7" opacity=".6" stroke-linecap="round"/>'}
  if(k==='cone'){
    const n=3+v.c%3,sp=150/n,off=id==='redwood'?-20:0;
    for(let i=0;i<n;i++){
      const by=212-i*sp*.86+off,hw=(64-i*(40/n))*(id==='cedar'?1.1:id==='redwood'?.85:1),h=sp*1.35+14;
      g+='<polygon points="'+(105-hw)+','+by+' 105,'+(by-h)+' '+(105+hw)+','+by+'" fill="'+lf+'"/>'
       +'<polygon points="105,'+(by-h)+' '+(105+hw)+','+by+' 105,'+by+'" fill="'+D1+'"/>'
       +'<ellipse cx="105" cy="'+by+'" rx="'+hw+'" ry="5" fill="'+D2+'" opacity=".5"/>'
       +'<path d="M105 '+(by-h)+' L'+(105-hw)+' '+by+'" stroke="'+L1+'" stroke-width="2" opacity=".6" fill="none"/>';
    }
  }else if(k==='willow'){
    const nS=9+2*(v.c%3);
    g+='<ellipse cx="105" cy="98" rx="64" ry="46" fill="'+D1+'"/><ellipse cx="105" cy="92" rx="62" ry="42" fill="'+lf+'"/><ellipse cx="88" cy="72" rx="28" ry="14" fill="'+L1+'" opacity=".55"/>';
    for(let i=0;i<nS;i++){
      const x=48+i*(114/(nS-1)),len=62+((i*37+Math.round(v.d*50))%42),y0=96+Math.abs(x-105)*.28;
      g+='<path d="M'+x+' '+y0+' q'+(i%2?7:-7)+' '+(len*.5)+' '+(i%2?-3:3)+' '+len+'" fill="none" stroke="'+(i%2?L1:lf)+'" stroke-width="4.2" stroke-linecap="round"/>';
    }
  }else{
    const CR=[[[105,92,50],[66,120,36],[144,120,36],[105,58,35]],[[105,100,46],[62,112,34],[148,112,34],[80,70,32],[130,72,32],[105,52,30]],[[105,88,44],[75,112,32],[135,112,32],[105,58,36],[105,126,30]]][v.c%3];
    if(id==='elder')g+='<circle cx="105" cy="90" r="68" fill="'+lf+'" opacity=".2"/>';
    CR.forEach(function(c){g+='<circle cx="'+c[0]+'" cy="'+(c[1]+5)+'" r="'+c[2]+'" fill="'+D1+'"/>'});
    CR.forEach(function(c){g+='<circle cx="'+c[0]+'" cy="'+c[1]+'" r="'+(c[2]*.94)+'" fill="'+lf+'"/>'});
    CR.forEach(function(c){g+='<circle cx="'+(c[0]-c[2]*.28)+'" cy="'+(c[1]-c[2]*.32)+'" r="'+(c[2]*.5)+'" fill="'+L1+'" opacity=".8"/>'});
    if(id==='maple')CR.forEach(function(c){g+='<circle cx="'+(c[0]+c[2]*.35)+'" cy="'+(c[1]+c[2]*.2)+'" r="4.5" fill="#f2b23a" opacity=".8"/>'});
    if(id==='ironwood')CR.forEach(function(c){g+='<circle cx="'+(c[0]+c[2]*.2)+'" cy="'+(c[1]-c[2]*.2)+'" r="'+(c[2]*.4)+'" fill="#b9cbc4" opacity=".22"/>'});
    if(id==='elder')CR.forEach(function(c){g+='<circle cx="'+(c[0]-c[2]*.2)+'" cy="'+(c[1]+c[2]*.3)+'" r="2.8" fill="#efe0ff"/>'});
  }
  return '<svg viewBox="0 0 210 250" style="overflow:visible"><g transform="translate(105 246) rotate('+v.lean.toFixed(1)+') scale('+v.s.toFixed(2)+') translate(-105 -246)">'+g+'</g></svg>';
}
function w5CdRing(ms){
  const r=document.getElementById('w5cd'),fg=r&&r.querySelector('.fg');if(!fg)return;
  r.classList.remove('rdy');
  if(W5.cdAnim)try{W5.cdAnim.cancel()}catch(e){}
  const a=fg.animate([{strokeDashoffset:100},{strokeDashoffset:0}],{duration:ms,easing:'linear',fill:'forwards'});
  W5.cdAnim=a;
  a.onfinish=function(){r.classList.add('rdy');r.animate([{transform:'rotate(-90deg) scale(1.12)'},{transform:'rotate(-90deg) scale(1)'}],{duration:240})};
}
function w5Walk(){
  newTree5();W5.streak=0;
  const s=$s(),tr=document.getElementById('w5tree'),wk=document.getElementById('w5walk');
  if(!s||!tr||!wk||S.tab!=='wood'||W5.st!=='scene'){W5.busy=false;return}
  const T=W5.tree,W=s.clientWidth||360,H=s.clientHeight||360,hz=Math.round(H*.44),K=W5_WALK_SCALE;
  tr.getAnimations&&tr.getAnimations().forEach(function(a){a.cancel()});
  tr.style.opacity='0';tr.style.filter=T.strong?'drop-shadow(0 0 8px #ffd35a)':'';
  tr.innerHTML=w5TreeSvg(T.t,T)+'<div class="w5-notches" id="w5notch"></div>';
  const nm=document.getElementById('w5nm'),hp=document.getElementById('w5hp'),bar=s.querySelector('.w5-hpbar');
  if(nm){nm.textContent=w5Nm(T);nm.style.opacity='0'}w5HpUI(T);if(bar)bar.style.opacity='0';
  const cd=document.getElementById('w5cd');if(W5.cdAnim)try{W5.cdAnim.cancel()}catch(e){}if(cd)cd.classList.add('rdy');W5.cd=0;
  wmsg('Walking deeper into the forest...');
  const sp=pool5().map(function(x){return x[0]});
  let html='<div class="w5-wk-cam" id="w5cam"><div class="w5-wk-sky" style="height:'+(hz+20)+'px"></div><div class="w5-wk-ground" style="top:'+hz+'px"></div><div class="w5-wk-path" style="top:'+hz+'px"></div>';
  for(let i=0;i<7;i++)html+='<i class="w5-wst" style="top:'+hz+'px"></i>';
  for(let i=0;i<10;i++){const tt=sp[Math.floor(Math.random()*sp.length)];html+='<div class="w5-wt" style="left:'+(W/2-50)+'px;top:'+(hz-120)+'px;z-index:'+(60-i)+'">'+w5TreeSvg(tt,{v:w5Var()})+'</div>'}
  html+='</div><div class="w5-wk-fog" style="top:'+(hz-32)+'px"></div>';
  wk.innerHTML=html;wk.style.display='block';
  wk.animate([{opacity:0},{opacity:1}],{duration:150,fill:'forwards'});
  const ease='cubic-bezier(.55,.05,.9,.6)';let end=0;
  wk.querySelectorAll('.w5-wt').forEach(function(el,i){
    const side=i%2?1:-1,dx=side*(W*.5+Math.random()*W*.16),dy=H-hz+14,d=(650+i*60)*K,dl=i*110*K;
    el.animate([{transform:'translate('+(side*8)+'px,0) scale(.07)',opacity:0},{opacity:1,offset:.18},{transform:'translate('+dx+'px,'+dy+'px) scale(3.3)',opacity:1}],{duration:d,delay:dl,easing:ease,fill:'both'});
    end=Math.max(end,dl+d);
  });
  wk.querySelectorAll('.w5-wst').forEach(function(el,i){
    const d=(620+i*80)*K,dl=i*150*K;
    el.animate([{transform:'translateY(0) scale(.3,.4)',opacity:0},{opacity:.45,offset:.3},{transform:'translateY('+(H-hz)+'px) scale(2.6,4)',opacity:0}],{duration:d,delay:dl,easing:ease,fill:'both'});
    end=Math.max(end,dl+d);
  });
  const cam=document.getElementById('w5cam');
  if(cam)cam.animate([{transform:'translateY(0)'},{transform:'translateY(-7px)'},{transform:'translateY(0)'}],{duration:340,iterations:Math.max(1,Math.ceil(end/340)),easing:'ease-in-out'});
  setTimeout(function(){
    const k=document.getElementById('w5walk');
    if(k){k.animate([{opacity:1},{opacity:0}],{duration:240,fill:'forwards'});setTimeout(function(){k.style.display='none';k.innerHTML='';k.getAnimations().forEach(function(a){a.cancel()})},280)}
    const t2=document.getElementById('w5tree');
    if(t2){t2.style.opacity='1';t2.animate([{transform:'scale(.35) translateY(26px)',opacity:0},{transform:'scale(1) translateY(0)',opacity:1}],{duration:560,easing:'cubic-bezier(.2,.8,.3,1)'})}
    const n2=document.getElementById('w5nm'),b2=document.querySelector('#w5s .w5-hpbar');
    if(n2)n2.style.opacity='';if(b2)b2.style.opacity='';
    wmsg(T.strong?'A strong tree stands ahead!':'A '+T.t.n+' tree stands ahead. Tap to chop.');
    W5.busy=false;
  },end+30);
}
/* ---------- ambient loop (hit-based chopping, step 61) ---------- */
function wEndEv(){W5.ev=null}
function w5Loop(){
  const s=$s();
  if(!s||S.tab!=='wood'||W5.st!=='scene'){W5.raf=0;return}
  const now=performance.now(),dt=Math.min(.1,(now-(W5.last||now))/1000);W5.last=now;
  if(!W5.tree)newTree5();
  W5.ambT-=dt;const am=document.getElementById('w5amb');
  if(am&&W5.ambT<=0&&am.children.length<9){W5.ambT=.7+Math.random()*.8;const l=document.createElement('i');l.className='w5-leaf';l.style.left=(Math.random()*100)+'%';l.style.background=(W5.tree?W5.tree.t.leaf:'#6fbf5a');l.style.opacity='.8';am.appendChild(l);
    ani(l,[{transform:'translate(0,0) rotate(0)'},{transform:'translate('+(Math.random()*120-40)+'px,'+(s.clientHeight+30)+'px) rotate('+(Math.random()*540)+'deg)'}],{duration:5000+Math.random()*3000,easing:'ease-in-out',fill:'forwards'});setTimeout(()=>l.remove(),8200)}
  W5.raf=requestAnimationFrame(w5Loop);
}
/* ---------- input ---------- */
const WFAST=new Set(['tap','swing','dodge','nest']);
function wAct(b,e){
  const a=b.dataset.w5,i=b.dataset.i;
  if(a==='forest'){const f=foAt(i);if(!foOk(f)){say('Reach Woodcutting level '+f.l+' to enter '+f.n+'.');sfx('err');return}W5.fo=i;W5.sp='any';S.w5=Object.assign(S.w5||{},{f:W5.fo,sp:W5.sp});save();render()}
  else if(a==='species'){const t=TR2.find(x=>x.id===i);if(i!=='any'&&(!t||L('wood')<t.l)){sfx('err');return}W5.sp=i;S.w5=Object.assign(S.w5||{},{f:W5.fo,sp:W5.sp});save();render()}
  else if(a==='enter'){const f=foAt(W5.fo);if(!foOk(f))return;S.w5=Object.assign(S.w5||{},{f:W5.fo,sp:W5.sp});W5.st='scene';W5.tree=null;W5.ring=null;W5.streak=0;W5.fells=0;W5.logs=0;W5.hits=0;W5.perf=0;W5.best=0;W5.frenzy=0;W5.stun=0;W5.busy=true;W5.enter=true;newTree5();save();sfx('creak');render()}
  else if(a==='axe'){w5Equip(i)}
  else if(a==='leave'){W5.st='pick';W5.tree=null;W5.ring=null;W5.ev=null;W5.busy=false;render()}
  else if(a==='tap')wSwing(e,false);
  else if(a==='swing')wSwing(e,true);
  
}
$('pane').addEventListener('pointerdown',e=>{const b=e.target.closest('[data-w5]');if(!b||!WFAST.has(b.dataset.w5)||b.disabled)return;W5.skip=performance.now()+900;wAct(b,e)});
$('pane').addEventListener('click',e=>{const b=e.target.closest('[data-w5]');if(!b||b.disabled)return;if(WFAST.has(b.dataset.w5)&&performance.now()<W5.skip)return;wAct(b,e)});
{const _rw=render;render=function(){
  const r=_rw.apply(this,arguments);
  if(S.tab==='wood'&&W5.st==='scene'){
    const s=$s();
    if(s&&W5.enter){W5.enter=false;try{s.scrollIntoView({block:'center'})}catch(_){}const f=foAt(W5.fo),o=document.createElement('div');o.className='w5-enter';o.innerHTML='<b>Entering '+f.n+'</b><small>'+f.trait+'</small>';s.appendChild(o);
      ani(o,[{opacity:1},{opacity:1,offset:.6},{opacity:0}],{duration:1000,fill:'forwards'});setTimeout(()=>{o.remove();W5.busy=false},1000)}
    if(!W5.raf){W5.last=0;W5.raf=requestAnimationFrame(w5Loop)}
  }
  return r}}



