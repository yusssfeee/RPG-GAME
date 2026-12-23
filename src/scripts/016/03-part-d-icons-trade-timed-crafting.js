/* ================= part D · reference icons · trade map · timed crafting · alerts ================= */
const SPR4={"wp_gauntlet": "{{BLOB:b0282.webp}}", "wp_club": "{{BLOB:b0283.webp}}", "wp_leathervest": "{{BLOB:b0284.webp}}", "wp_bow": "{{BLOB:b0285.webp}}", "wp_ring": "{{BLOB:b0286.webp}}", "wp_katana": "{{BLOB:b0287.webp}}", "wp_robe": "{{BLOB:b0288.webp}}", "wp_saber": "{{BLOB:b0289.webp}}", "wp_hammer": "{{BLOB:b0290.webp}}", "wp_drakehelm": "{{BLOB:b0291.webp}}", "wp_staff": "{{BLOB:b0292.webp}}", "wp_rapier": "{{BLOB:b0293.webp}}", "wp_mithgaunt": "{{BLOB:b0294.webp}}", "wp_dragonfang": "{{BLOB:b0295.webp}}", "wp_obsshield": "{{BLOB:b0296.webp}}", "wp_starsteel": "{{BLOB:b0297.webp}}", "wp_dagger": "{{BLOB:b0298.webp}}", "wp_short": "{{BLOB:b0299.webp}}", "wp_axe": "{{BLOB:b0300.webp}}", "wp_spear": "{{BLOB:b0301.webp}}", "wp_great": "{{BLOB:b0302.webp}}", "wp_mithblade": "{{BLOB:b0303.webp}}", "wp_obscleaver": "{{BLOB:b0304.webp}}", "t_sapling": "{{BLOB:b0305.webp}}", "t_oak": "{{BLOB:b0306.webp}}", "t_pine": "{{BLOB:b0307.webp}}", "t_arcane": "{{BLOB:b0308.webp}}", "t_birch": "{{BLOB:b0309.webp}}", "t_elder": "{{BLOB:b0310.webp}}", "t_dark": "{{BLOB:b0311.webp}}", "t_fruit": "{{BLOB:b0312.webp}}", "m2_thread": "{{BLOB:b0313.webp}}", "m2_cloth": "{{BLOB:b0314.webp}}", "m2_silk": "{{BLOB:b0315.webp}}", "fs_silver": "{{BLOB:b0316.webp}}", "fs_gold": "{{BLOB:b0317.webp}}", "fs_blue": "{{BLOB:b0318.webp}}", "fs_pale": "{{BLOB:b0319.webp}}", "fs_trout": "{{BLOB:b0320.webp}}", "fs_angler": "{{BLOB:b0321.webp}}", "fs_puffer": "{{BLOB:b0322.webp}}", "fs_cod": "{{BLOB:b0323.webp}}", "fs_eel": "{{BLOB:b0324.webp}}", "fs_koi": "{{BLOB:b0325.webp}}", "m2_leather": "{{BLOB:b0326.webp}}", "m2_linen": "{{BLOB:b0327.webp}}", "m2_cured": "{{BLOB:b0328.webp}}", "m2_cured2": "{{BLOB:b0329.webp}}", "m2_mana": "{{BLOB:b0330.webp}}", "m2_rune": "{{BLOB:b0331.webp}}", "m2_essence": "{{BLOB:b0332.webp}}", "m2_focus": "{{BLOB:b0333.webp}}", "bg_f1": "{{BLOB:b0334.webp}}", "bg_f2": "{{BLOB:b0335.webp}}", "bg_f3": "{{BLOB:b0336.webp}}", "bg_f4": "{{BLOB:b0337.webp}}", "c_radish": "{{BLOB:b0338.webp}}", "c_sage": "{{BLOB:b0339.webp}}", "c_herb": "{{BLOB:b0340.webp}}", "c_wheat": "{{BLOB:b0341.webp}}", "c_pumpkin_g": "{{BLOB:b0342.webp}}", "c_hay": "{{BLOB:b0343.webp}}", "c_clover": "{{BLOB:b0344.webp}}", "c_corn": "{{BLOB:b0345.webp}}", "c_potato": "{{BLOB:b0346.webp}}", "c_turnip": "{{BLOB:b0347.webp}}", "c_garlic": "{{BLOB:b0348.webp}}", "c_strawberry": "{{BLOB:b0349.webp}}", "c_rice": "{{BLOB:b0350.webp}}", "c_grapes": "{{BLOB:b0351.webp}}", "c_apple": "{{BLOB:b0352.webp}}", "c_pumpkin": "{{BLOB:b0353.webp}}", "c_tomato_v": "{{BLOB:b0354.webp}}", "c_tomato": "{{BLOB:b0355.webp}}", "c_melon": "{{BLOB:b0356.webp}}", "c_cabbage": "{{BLOB:b0357.webp}}", "fe_none": "{{BLOB:b0358.webp}}", "fe_manure": "{{BLOB:b0359.webp}}", "fe_compost": "{{BLOB:b0360.webp}}", "fe_bone": "{{BLOB:b0361.webp}}", "fe_miracle": "{{BLOB:b0362.webp}}", "map_oak": "{{BLOB:b0363.webp}}"};
Object.keys(SPR4).forEach(k=>{if(k.startsWith('bg_')||k==='map_oak')return;P['spr:'+k]=()=>'<image href="'+SPR4[k]+'" x="0" y="0" width="64" height="64" preserveAspectRatio="xMidYMid meet"/>'});
window.V4MAP=SPR4.map_oak;
const spf=(k,f)=>()=>P['spr:'+k]().replace('/>',f?' style="filter:'+f+'"/>':'/>');
/* crops + fertilizers */
const CRK={Radish:'c_radish',Wheat:'c_wheat',Herb:'c_herb',Pumpkin:'c_pumpkin',Tomato:'c_tomato',Melon:'c_melon',Hay:'c_hay',Clover:'c_clover',Corn:'c_corn',Potato:'c_potato',Turnip:'c_turnip',Cabbage:'c_cabbage',Garlic:'c_garlic',Strawberry:'c_strawberry',Rice:'c_rice',Grapes:'c_grapes',Apple:'c_apple'};
CROPS.forEach(c=>{if(CRK[c.n])c.ic='spr:'+CRK[c.n]});
[['carrot','c_radish'],['radish','c_radish'],['wheat','c_wheat'],['herb','c_herb'],['pumpkin','c_pumpkin'],['tomato','c_tomato'],['melon','c_melon'],['hay','c_hay'],['corn','c_corn']].forEach(([n,k])=>{P[n]=spf(k)});
const FEK=['fe_none','fe_manure','fe_compost','fe_bone','fe_miracle'];
if(typeof fEls!=='undefined')fEls.forEach((b,i)=>{const c=b.firstElementChild;if(c)c.outerHTML=icon('spr:'+FEK[i])});
if(typeof seedEls!=='undefined')seedEls.forEach((b,i)=>{const c=b.firstElementChild;if(c&&CROPS[i])c.outerHTML=icon(CROPS[i].ic)});
/* fish */
const FSP={sardine:['fs_blue'],carp:['fs_gold'],bass:['fs_silver'],trout:['fs_trout'],salmon:['fs_trout','sepia(.7) saturate(2.5) hue-rotate(-25deg)'],tuna:['fs_cod','hue-rotate(200deg) saturate(1.8) brightness(.8)'],swordfish:['fs_cod','hue-rotate(150deg) saturate(1.5)'],puffer:['fs_puffer'],eel:['fs_eel'],angler:['fs_angler'],
 perch:['fs_pale','hue-rotate(40deg) saturate(2)'],bluegill:['fs_blue','hue-rotate(40deg) saturate(1.5)'],catfish:['fs_silver','sepia(.8) brightness(.6)'],koi:['fs_koi'],grayling:['fs_pale'],pike:['fs_trout','hue-rotate(60deg) saturate(1.4)'],sturgeon:['fs_cod','grayscale(.8) brightness(.8)'],
 mackerel:['fs_blue','hue-rotate(160deg) saturate(1.6)'],snapper:['fs_koi','hue-rotate(-20deg) saturate(1.4)'],moonfish:['fs_pale','brightness(1.4)'],lanternfish:['fs_angler','hue-rotate(100deg) saturate(1.6)'],ghostfish:['fs_pale','brightness(1.6) saturate(.2)'],voidray:['fs_angler','hue-rotate(250deg) saturate(1.5) brightness(.8)']};
Object.keys(FSP).forEach(id=>{P['fish:'+id]=spf(FSP[id][0],FSP[id][1]);const f=FISH.find(x=>x.id===id);if(f)f.ic='fish:'+id});
P.fish=spf('fs_blue');
/* materials */
[['thread','m2_thread'],['cloth','m2_cloth'],['silkcloth','m2_silk'],['leather','m2_leather'],['cured','m2_cured'],['mana','m2_mana'],['rune','m2_rune'],['essence','m2_essence'],['focus','m2_focus'],['linen','m2_linen']].forEach(([id,k])=>{if(MATS[id])MATS[id].ic='spr:'+k});
/* weapons, armor, tools */
const WP={w_rusty:['wp_short','sepia(.8) brightness(.65) saturate(.7)'],w_dagger:['wp_dagger'],w_club:['wp_club'],w_short:['wp_short'],w_bow:['wp_bow'],w_axe:['wp_axe'],w_katana:['wp_katana'],w_spear:['wp_spear'],w_saber:['wp_saber'],w_hammer:['wp_hammer'],w_great:['wp_great'],w_staff:['wp_staff'],w_rapier:['wp_rapier'],w_mithril:['wp_mithblade'],w_dragon:['wp_dragonfang'],w_steel:['wp_short','brightness(1.25) saturate(.4)'],w_obs:['wp_obscleaver'],w_star:['wp_starsteel'],
 w_oakbow:['wp_bow','sepia(.35) saturate(1.3)'],w_pinebow:['wp_bow','hue-rotate(60deg)'],w_elderbow:['wp_bow','hue-rotate(230deg) saturate(1.3)'],w_oakstaff:['wp_spear','sepia(.3)'],w_birchstaff:['wp_spear','brightness(1.3) saturate(.5)'],w_elderstaff:['wp_spear','hue-rotate(230deg)'],w_birchdag:['wp_dagger','brightness(1.25) saturate(.6)'],w_ebon:['wp_dagger','grayscale(.6) brightness(.7)'],
 k_wand:['wp_staff','hue-rotate(40deg) brightness(1.1)'],k_scepter:['wp_rapier','hue-rotate(200deg)'],k_storm:['wp_starsteel','hue-rotate(60deg) brightness(1.2)'],
 a_cloth:['wp_robe','sepia(.8) saturate(.5) brightness(.9)'],a_leather:['wp_leathervest'],a_copper:['wp_gauntlet','hue-rotate(-15deg) saturate(1.4)'],a_fur:['wp_leathervest','sepia(.6) brightness(.8)'],a_iron:['wp_gauntlet'],a_silk:['wp_robe','hue-rotate(60deg)'],a_knight:['wp_mithgaunt','brightness(.9)'],a_silver:['wp_mithgaunt'],a_gold:['wp_drakehelm','sepia(1) saturate(3) hue-rotate(-10deg) brightness(1.1)'],a_brute:['wp_leathervest','hue-rotate(-20deg) saturate(1.5)'],a_mithril:['wp_mithgaunt','hue-rotate(10deg) saturate(1.6)'],a_dragon:['wp_drakehelm'],
 t_robe:['wp_robe','sepia(.5) saturate(.6) brightness(1.1)'],t_silk:['wp_robe','hue-rotate(40deg) brightness(1.1)'],t_arch:['wp_robe','hue-rotate(250deg) saturate(1.4)'],l_vest:['wp_leathervest','brightness(1.1)'],l_stud:['wp_leathervest','contrast(1.2) brightness(.9)'],l_cloak:['wp_leathervest','sepia(.5) brightness(.75)'],a_steel:['wp_mithgaunt','brightness(1.1) saturate(.5)'],a_obs:['wp_obsshield'],a_star:['wp_obsshield','hue-rotate(200deg) saturate(1.8) brightness(1.2)'],
 p_stone:['pick','grayscale(.8)'],p_copper:['pick','sepia(1) saturate(3) hue-rotate(-20deg)'],p_iron:['pick'],p_silver:['pick','brightness(1.4) saturate(.4)'],p_gold:['pick','sepia(1) saturate(4) hue-rotate(-5deg) brightness(1.2)'],p_mithril:['pick2','hue-rotate(10deg)'],p_steel:['pick','brightness(1.2) contrast(1.1)'],p_obs:['pick','brightness(.5) contrast(1.3)'],p_star:['pick2','hue-rotate(60deg) brightness(1.2)']};
Object.keys(WP).forEach(id=>{P['it:'+id]=spf(WP[id][0],WP[id][1])});
const _ii=iIcon;iIcon=(it,cl)=>P['it:'+it.id]?icon('it:'+it.id,null,cl):_ii(it,cl);
P.ring=spf('wp_ring');
/* trees + forest backgrounds */
const TRS={oak:['t_oak'],birch:['t_birch'],maple:['t_oak','hue-rotate(-40deg) saturate(1.5)'],pine:['t_pine'],willow:['t_elder','hue-rotate(35deg) saturate(.9)'],cedar:['t_pine','hue-rotate(-35deg) brightness(.85)'],ironwood:['t_dark'],redwood:['t_elder','hue-rotate(-35deg) saturate(1.3)'],elder:['t_arcane']};
treeSvg=t=>{const m=TRS[t.id]||['t_oak'];return '<svg viewBox="0 0 64 64" style="overflow:visible"><ellipse cx="32" cy="61" rx="22" ry="3" fill="#0005"/>'+P['spr:'+m[0]]().replace('x="0" y="0" width="64" height="64"','x="0" y="-2" width="64" height="64"').replace('/>',m[1]?' style="filter:'+m[1]+'"/>':'/>')+'</svg>'};
const ZBG=['bg_f1','bg_f2','bg_f4','bg_f2','bg_f3'],ZBF=['','','','sepia(.5) brightness(.8)',''];
V4.zoneBg=i=>'background:linear-gradient(#0000,#0003),url('+SPR4[ZBG[i]||'bg_f1']+') center/cover;'+(ZBF[i]?'':'');
{const c=document.createElement('style');c.textContent=`
.v4wd{background-size:cover!important}.v4tree{width:200px;height:230px;margin-left:-100px;bottom:8px}
.cv-map{aspect-ratio:960/418;height:auto!important;min-height:0!important;padding:0!important}
.cv-map .bgs{position:absolute;inset:0}.cv-map .bgs img{width:100%;height:100%;display:block;pointer-events:none}
.cv-map .bgs svg{position:absolute;inset:0;width:100%;height:100%;opacity:.65}
.cv-map .town{transform:translate(-50%,-50%)!important;background:#1c1409d9!important;border:2px solid #ffd778!important;border-radius:10px;padding:2px 6px!important;font-size:10px!important;z-index:3}
.cv-map .town{width:30px;height:30px;border-radius:50%!important;padding:3px!important;display:flex;align-items:center;justify-content:center}
.cv-map .town span{display:none!important}.cv-map .tip{display:none!important}
.cv-map .town .ic{width:20px!important;height:20px!important}
@media(min-width:900px){.cv-map .town{width:40px;height:40px}.cv-map .town .ic{width:26px!important;height:26px!important}}
.cv-map .town.here{box-shadow:0 0 0 3px #e0594a,0 0 14px #e0594a;animation:v4pulse 1.2s infinite}
@keyframes v4pulse{50%{transform:translate(-50%,-50%) scale(1.12)}}
.cv-map .wagon{transform:translate(-50%,-70%)!important;transition:left 1s linear,top 1s linear;z-index:4;filter:drop-shadow(0 2px 3px #000a)}
.cv-map .wagon .ic{width:30px!important;height:30px!important}
#v4ti{margin-top:8px;font-size:12px}#v4ti .g{display:grid;grid-template-columns:repeat(auto-fit,minmax(130px,1fr));gap:4px 10px;margin:6px 0}#v4ti b{color:#ffd778}
#v4ti .ok{color:#7dffb0}#v4ti .bad{color:#ff8a7a}
.v4job{border:2px solid #ffd778;border-radius:12px;background:linear-gradient(135deg,#1b2a3a,#0d1520);padding:8px 10px;margin-bottom:8px}
.v4job .hd{display:flex;align-items:center;gap:8px}.v4job .hd .ic{width:30px;height:30px}.v4job .hd b{flex:1}.v4job .jt{font-weight:800;color:#ffd778}
.v4job .bar2{margin:6px 0}.v4job .btn{padding:6px 10px;font-size:12px}
#v4mg{position:fixed;inset:0;z-index:95;background:#000b;display:flex;align-items:center;justify-content:center;padding:14px}
#v4mg .box{width:min(380px,100%);border:3px solid #ffd778;border-radius:16px;background:linear-gradient(160deg,#1b2a3a,#0b121c);color:#fff;padding:14px;text-align:center;animation:v4pop .25s ease-out}
#v4mg .box .ic{width:70px;height:70px}#v4mg h3{margin:4px 0}
#seeds{display:grid!important;grid-template-columns:repeat(auto-fill,minmax(88px,1fr));gap:6px}
#seeds .seed .ic{width:42px!important;height:42px!important}
@media(min-width:900px){#grid{max-width:800px;margin-inline:auto;width:100%}#seeds{max-width:800px;margin-inline:auto}}
.v4pop{animation:v4popit .5s ease-out}
@keyframes v4popit{0%{transform:scale(1)}40%{transform:scale(1.18)}100%{transform:scale(1)}}
.v4sprk{position:absolute;pointer-events:none;z-index:6;font-size:16px;animation:v4chip .7s ease-out forwards}
`;document.head.appendChild(c)}

/* ---------- trade map info ---------- */
V4.tradeInfo=()=>{
  const old=$('v4ti');if(old)old.remove();
  const C=window.__cv,d=document.querySelector('.cv-detail');if(!C||!d)return;
  const sel=C.CVR.find(r=>r.id===S.cv.sel);if(!sel)return;
  const st=C.cvSt(),y=C.cvYield(st),dur=C.cvDur(sel,st),risk=C.cvRisk(sel,st);
  const lootV=sel.loot.reduce((a,[id,ch,lo,hi])=>a+ch*(lo+hi)/2*y*(VAL[id]||4),0),coinsV=(sel.coins[0]+sel.coins[1])/2*y;
  const gross=lootV+coinsV,net=gross*(1-risk*.5)-sel.cost,perMin=net/(dur/60);
  const rl=risk<.06?['Low','ok']:risk<.14?['Medium','']:['High','bad'];
  const nx=C.CVR.find(r=>r.l>L('trade'));
  const el=document.createElement('div');el.id='v4ti';el.className='card2';
  el.innerHTML='<b>Route intelligence</b><div class="g"><span>Travel time: <b>'+Math.round(dur)+'s</b> each way</span><span>Outfit: <b>'+sel.cost+'</b> coins</span><span>Bandit risk: <b class="'+rl[1]+'">'+rl[0]+' ('+Math.round(risk*100)+'%)</b></span><span>Rough haul value: <b>'+Math.round(gross)+'</b> coins</span><span>Expected profit: <b class="'+(net>0?'ok':'bad')+'">'+(net>0?'+':'')+Math.round(net)+'</b></span><span>Profit per minute: <b>'+Math.round(perMin)+'</b></span><span>Times completed: <b>'+(S.cv.done[sel.id]||0)+'</b></span><span>Free caravans: <b>'+(C.cvSlots()-S.cv.runs.length)+' / '+C.cvSlots()+'</b></span></div>'
   +'<small>Tip: '+(risk>=.14?'Use the Cautious stance or buy guards to protect the cargo.':risk>=.06?'Balanced stance is a good fit for this route.':'This road is safe. Daring stance earns more.')+(nx?' Next route: '+nx.n+' at Trading level '+nx.l+'.':' Every route unlocked.')+'</small>';
  d.parentNode.insertBefore(el,d.nextSibling);
};

/* ---------- timed crafting jobs ---------- */
S.jobs=S.jobs||{smith:null,carp:null};
const fmt=s=>{s=Math.max(0,Math.round(s));return s>=60?Math.floor(s/60)+'m '+String(s%60).padStart(2,'0')+'s':s+'s'};
const jobLeft=j=>Math.max(0,(j.t0+j.dur*1000-Date.now())/1000);
const spd=k=>1-Math.min(.45,.012*L(k));
function startJob(k,j){j.t0=Date.now();S.jobs[k]=j;save();try{SFX.forge()}catch(_){}render()}
function finishJob(k){
  const j=S.jobs[k];if(!j)return;S.jobs[k]=null;
  if(j.t==='it'){
    const it=IT.find(x=>x.id===j.id);let n=1;
    if(k==='smith'&&Math.random()<.003*L('smith')+.06*S.up.bellows)n=2;
    S.items[j.id]=cnt(j.id)+n;
    let s='';if(it&&sc(it)>sc(item(it.c))){S.eq[it.c]=it.id;s=' Equipped.'}
    addXp(k,j.xp);note('text','✔ <b>'+j.n+'</b> is ready'+(n>1?' (double!)':'')+'.'+s,0,'#7dffb0');
  }else{S.inv[j.id]=inv(j.id)+j.out;addXp(k,j.xp);note('text','✔ <b>'+j.n+'</b> finished at the workshop.',0,'#7dffb0')}
  try{SFX.lvl()}catch(_){}save();if(S.tab===k||(k==='smith'&&S.tab==='smith'))render();
}
const jobCard=k=>{
  const j=S.jobs[k];if(!j)return '';const left=jobLeft(j),p=1-left/j.dur,cost=Math.max(5,Math.ceil(left*.6));
  const ic=j.t==='it'?iIcon(IT.find(x=>x.id===j.id)||IT[0]):gIcon(j.id,'ic');
  return '<div class="v4job" data-k="'+k+'"><div class="hd">'+ic+'<b>'+(k==='smith'?'Forging ':'Crafting ')+j.n+'</b><span class="jt">'+fmt(left)+'</span></div><div class="bar2"><i class="jf" style="width:'+(p*100)+'%"></i></div><button class="btn alt" data-v4="rush" data-i="'+k+'">Rush it ('+cost+' coins)</button></div>';
};
setInterval(()=>{
  ['smith','carp'].forEach(k=>{const j=S.jobs[k];if(!j)return;
    if(jobLeft(j)<=0){finishJob(k);return}
    const c=document.querySelector('.v4job[data-k="'+k+'"]');if(c){c.querySelector('.jt').textContent=fmt(jobLeft(j));c.querySelector('.jf').style.width=((1-jobLeft(j)/j.dur)*100)+'%';const b=c.querySelector('[data-v4="rush"]');if(b)b.textContent='Rush it ('+Math.max(5,Math.ceil(jobLeft(j)*.6))+' coins)'}});
},400);
{const _s=VIEWS.smith;VIEWS.smith=()=>jobCard('smith')+_s();const _c=VIEWS.carp;VIEWS.carp=()=>jobCard('carp')+_c()}
/*patch87-carp-parts*/
try{(function(){
 const CC=window.CraftComponents,CE=window.CraftEngine;
 if(!CC||!CE||!CE.reg||typeof VIEWS==='undefined'||!VIEWS.carp||typeof craftSec==='undefined'||typeof skillBar==='undefined'){console.warn('patch87: prerequisites missing, skipped');return}
 /* existing handles become components (same ids, so saves are untouched) */
 [['handle','Wooden Handle',1,8],['handle_hard','Hardwood Handle',6,22],['handle_heart','Heartwood Handle',11,45]]
  .forEach(h=>CC.reg({id:h[0],n:h[1],ic:'spr:log',col:null,skill:'carp',lvl:h[2],v:h[3]}));
 /* new wood parts (option A: few, merged parts) */
 const P=[
  ['limb_oak','Oak Bow Limb',2,[['plank',3]],18],
  ['limb_pine','Pine Bow Limb',6,[['plank_hard',3]],48],
  ['limb_elder','Elder Bow Limb',12,[['elder',8]],150],
  ['shaft_oak','Oak Staff Shaft',2,[['plank',3]],18],
  ['shaft_birch','Birch Staff Shaft',4,[['plank',4]],30],
  ['shaft_elder','Elder Staff Shaft',12,[['elder',8]],150],
  ['hilt_birch','Birch Dagger Hilt',3,[['plank',2]],14],
  ['hilt_ironwood','Ironwood Dagger Hilt',8,[['ironwood',4]],70],
  ['arrowshaft','Arrow Shaft',3,[['birch',1]],6,10]
 ];
 const PARTS=[];
 P.forEach(p=>{if(CC.reg({id:p[0],n:p[1],ic:'spr:log',col:null,skill:'carp',lvl:p[2],v:p[4]}))PARTS.push({id:p[0],n:p[1],lvl:p[2],reqs:p[3],out:p[5]||1})});
 let cat='main';
 const tabs=()=>'<div class="btns">'+[['main','Workshop'],['parts','Parts']].map(x=>'<button class="btn '+(x[0]===cat?'':'alt')+'" data-cpcat="'+x[0]+'">'+x[1]+'</button>').join('')+'</div>';
 CE.reg({key:'carpparts',skill:'carp',view:'carp',verb:'Carved',missName:'Carpentry',sfx:'forge',
  hint:'Turn planks and logs into parts: bow limbs, staff shafts, dagger hilts and arrow shafts. Assemble them into finished gear at the Crafter. Parts give XP when they are used there.',
  active:()=>cat==='parts',
  head:()=>skillBar('carp')+tabs(),
  speed:()=>{try{return typeof spd==='function'?spd('carp'):1}catch(_){return 1}},
  recipes:()=>PARTS.map(p=>({id:p.id,name:p.n+(p.out>1?' \u00d7'+p.out:''),lvl:p.lvl,coins:0,reqs:p.reqs,sec:craftSec(p.lvl),xp:0,out:[[p.id,p.out||1]]}))});
 /* add the tab buttons to the normal Workshop view (idempotent) */
 const _w=VIEWS.carp;
 VIEWS.carp=()=>{let h=_w();try{if(typeof h==='string'&&h.indexOf('data-cpcat')<0){const k='<p class="h">Chop logs';h=h.indexOf(k)>=0?h.replace(k,tabs()+k):tabs()+h}}catch(e){console.error('patch87 tabs:',e)}return h};
 const pane=document.getElementById('pane');
 if(pane)pane.addEventListener('click',e=>{const b=e.target&&e.target.closest?e.target.closest('[data-cpcat]'):null;if(!b)return;cat=b.getAttribute('data-cpcat')==='parts'?'parts':'main';render()});
 window.__carpParts=PARTS;
})()}catch(e){console.error('patch87 carp parts:',e)}
/*patch88c-mill*/
try{(function(){
 if(typeof VIEWS==='undefined'||typeof addMat!=='function'||typeof gIcon!=='function'||typeof inv!=='function'){console.warn('patch88c: prerequisites missing, skipped');return}
 addMat('salt','Salt Stone','ore','#f4f1ea',6);
 addMat('ground_salt','Ground Salt','ore','#ffffff',4);
 /* [input id, input amount, output id, output amount] - later patches push more recipes into window.__millRecipes */
 const MR=window.__millRecipes=window.__millRecipes||[['salt',1,'ground_salt',3]];
 const nmOf=id=>(typeof MATS!=='undefined'&&MATS[id]&&MATS[id].n)||id;
 const maxOf=r=>Math.max(0,Math.floor(inv(r[0])/r[1]));
 const box='width:44px;height:44px;display:flex;align-items:center;justify-content:center';
 VIEWS.mill=()=>{
  const rows=MR.map((r,i)=>{const mx=maxOf(r);
   const b=(q,l)=>'<button class="btn'+(mx<(q==='max'?1:q)?' alt':'')+'" data-mill="grind" data-i="'+i+'" data-q="'+q+'">'+l+'</button>';
   return '<div style="display:flex;align-items:center;gap:12px;flex-wrap:wrap;padding:9px 11px;margin:7px 0;border:1px solid rgba(255,255,255,.14);border-radius:11px;background:rgba(255,255,255,.04)">'
    +'<span style="'+box+'">'+gIcon(r[0])+'</span>'
    +'<div style="flex:1;min-width:170px"><b>'+nmOf(r[0])+' \u00d7'+r[1]+' \u2192 '+nmOf(r[2])+' \u00d7'+r[3]+'</b><div style="font-size:12px;opacity:.8">You have '+inv(r[0])+' '+nmOf(r[0])+' \u00b7 '+inv(r[2])+' '+nmOf(r[2])+'</div></div>'
    +'<span style="'+box+'">'+gIcon(r[2])+'</span>'
    +'<div style="display:flex;gap:6px;flex-wrap:wrap">'+b(1,'Grind \u00d71')+b(10,'\u00d710')+b('max','All ('+mx+')')+'</div></div>'}).join('');
  return '<div class="ttl">Mill</div><p class="h">Grind raw materials into ground materials. No level and no XP. More recipes will be added later.</p>'+rows};
 const pane=document.getElementById('pane');
 if(pane)pane.addEventListener('click',e=>{const b=e.target&&e.target.closest?e.target.closest('[data-mill="grind"]'):null;if(!b)return;
  const r=MR[+b.getAttribute('data-i')];if(!r)return;
  const q=b.getAttribute('data-q'),mx=maxOf(r),n=q==='max'?mx:Math.min(+q||1,mx);
  if(n<1){try{say('Not enough '+nmOf(r[0])+' to grind.');SFX.err()}catch(_){}return}
  S.inv[r[0]]=inv(r[0])-n*r[1];S.inv[r[2]]=inv(r[2])+n*r[3];
  try{say('Ground '+n*r[1]+' '+nmOf(r[0])+' into '+n*r[3]+' '+nmOf(r[2])+'.');SFX.forge()}catch(_){}
  render()});
})()}catch(e){console.error('patch88c mill:',e)}
/*patch88-leather-sizes*/
try{(function(){
 const CC=window.CraftComponents,CE=window.CraftEngine;
 if(!CC||!CE||!CE.reg||typeof VIEWS==='undefined'||!VIEWS.leather||typeof craftSec==='undefined'||typeof skillBar==='undefined'||typeof addMat!=='function'||typeof gIcon!=='function'||typeof inv!=='function'){console.warn('patch88: prerequisites missing, skipped');return}
 /* leather tiers by animal size (Leather already exists) */
 [['tough_leather','Tough Leather',18,'#a47c4f'],['heavy_leather','Heavy Leather',30,'#7c5a3a'],['beast_leather','Beast Leather',60,'#5b5f6b']].forEach(m=>addMat(m[0],m[1],'hide',m[3],m[2]));
 addMat('salt','Salt Stone','ore','#f4f1ea',6);
 /* tanning moves to the Tanning tab, so the old salt-free recipe is removed from the Workshop list */
 if(typeof RM!=='undefined'&&RM.leather)RM.leather=RM.leather.filter(r=>r[0]!=='leather');
 /* [hide id, hide name, leather id, leather name, level, salt] - the row id is the hide id */
 const T=[
  ['rabbit_hide','Rabbit Hide','leather','Leather',1,1],
  ['goat_hide','Goat Hide','tough_leather','Tough Leather',3,1],
  ['deer_hide','Deer Hide','tough_leather','Tough Leather',3,1],
  ['cow_hide','Cow Hide','heavy_leather','Heavy Leather',5,2],
  ['horse_hide','Horse Hide','heavy_leather','Heavy Leather',5,2],
  ['hide','Monster Hide','beast_leather','Beast Leather',7,3],
  ['fur','Wolf Fur','beast_leather','Beast Leather',7,3]
 ];
 /* parts */
 const P=[
  ['lgrip_leather','Leather Grip',1,[['leather',2]],8],
  ['lstrap_leather','Leather Strap',1,[['leather',1]],5],
  ['lpanel_leather','Leather Panel',2,[['leather',4]],14],
  ['llining','Padded Lining',3,[['leather',1],['wool',2]],20],
  ['lgrip_cured','Cured Leather Grip',4,[['cured',2]],22],
  ['lstrap_cured','Cured Leather Strap',4,[['cured',1]],14],
  ['lpanel_tough','Tough Leather Panel',4,[['tough_leather',4]],30],
  ['lpanel_cured','Cured Leather Panel',5,[['cured',4]],40],
  ['lpanel_heavy','Heavy Leather Panel',6,[['heavy_leather',4]],58],
  ['lpanel_beast','Beast Leather Panel',8,[['beast_leather',4]],150]
 ];
 const PARTS=[];
 P.forEach(p=>{if(CC.reg({id:p[0],n:p[1],ic:'hide',col:null,skill:'leather',lvl:p[2],v:p[4]}))PARTS.push({id:p[0],n:p[1],lvl:p[2],reqs:p[3]})});
 let cat='main';
 const tabs=()=>'<div class="btns">'+[['main','Workshop'],['tan','Tanning'],['parts','Parts']].map(x=>'<button class="btn '+(x[0]===cat?'':'alt')+'" data-lpcat="'+x[0]+'">'+x[1]+'</button>').join('')+'</div>';
 CE.reg({key:'tan',skill:'leather',view:'leather',verb:'Tanned',missName:'Leatherworking',sfx:'forge',
  hint:'Tan hides with Ground Salt (grind Salt Stone at the Mill). Small animals give Leather, medium ones Tough Leather, large ones Heavy Leather. Monster hide and wolf fur give rare Beast Leather.',
  active:()=>cat==='tan',
  head:()=>skillBar('leather')+tabs(),
  speed:()=>1,
  recipes:()=>T.map(t=>({id:t[0],name:t[3]+' ('+t[1]+')',lvl:t[4],coins:0,reqs:[[t[0],2],['ground_salt',t[5]]],sec:craftSec(t[4]),xp:6+3*t[4],out:[[t[2],1]],have:inv(t[2]),icon:gIcon(t[2])}))});
 CE.reg({key:'leatherparts',skill:'leather',view:'leather',verb:'Stitched',missName:'Leatherworking',sfx:'forge',
  hint:'Cut leather into parts: grips, straps, a lining and one armor panel per leather type. Assemble them into finished gear at the Crafter. Parts give XP when they are used there.',
  active:()=>cat==='parts',
  head:()=>skillBar('leather')+tabs(),
  speed:()=>1,
  recipes:()=>PARTS.map(p=>({id:p.id,name:p.n,lvl:p.lvl,coins:0,reqs:p.reqs,sec:craftSec(p.lvl),xp:0,out:[[p.id,1]]}))});
 /* add the tab buttons to the normal Workshop view (idempotent) */
 const _w=VIEWS.leather;
 VIEWS.leather=()=>{let h=_w();try{if(typeof h==='string'&&h.indexOf('data-lpcat')<0){const k='<p class="h">Tan hides';h=h.indexOf(k)>=0?h.replace(k,tabs()+k):tabs()+h}}catch(e){console.error('patch88 tabs:',e)}return h};
 const pane=document.getElementById('pane');
 if(pane)pane.addEventListener('click',e=>{const b=e.target&&e.target.closest?e.target.closest('[data-lpcat]'):null;if(!b)return;const v=b.getAttribute('data-lpcat');cat=v==='parts'?'parts':v==='tan'?'tan':'main';render()});
 window.__leatherParts=PARTS;window.__leatherTan=T;
})()}catch(e){console.error('patch88 leather sizes:',e)}
/*patch89-90-tailor-arcane-parts*/
try{(function(){
 const CC=window.CraftComponents,CE=window.CraftEngine;
 if(!CC||!CE||!CE.reg||typeof VIEWS==='undefined'||!VIEWS.tailor||!VIEWS.arcane||typeof craftSec==='undefined'||typeof skillBar==='undefined'||typeof inv!=='function'||typeof gIcon!=='function'){console.warn('patch89-90: prerequisites missing, skipped');return}
 /* [id, name, level, requirements, value, output count, icon, color] */
 const DEF={
  tailor:{verb:'Sewn',list:[
   ['bowstring','Bowstring',1,[['thread',3]],6,1,'wool','#e8e2cf'],
   ['fletching','Fletching',1,[['feather',10],['thread',1]],2,10,'feather','#d9e6f2'],
   ['cloth_lining','Cloth Lining',2,[['cloth',2]],18,1,'wool','#c9b79a'],
   ['robe_panel','Robe Panel',3,[['cloth',3]],28,1,'wool','#9fb8a0'],
   ['silk_panel','Silk Panel',5,[['silkcloth',2]],48,1,'wool','#d7a6d9']],
   hint:'Sew parts: bowstrings, fletching, a lining and robe panels. Assemble them into finished gear at the Crafter. Parts give XP when they are used there.'},
  arcane:{verb:'Infused',list:[
   ['core_mana','Mana Core',1,[['mana',4]],30,1,'core','#7ad8ff'],
   ['core_rune','Rune Core',3,[['rune',3]],60,1,'core','#6fe0a8'],
   ['core_essence','Essence Core',6,[['essence',2]],110,1,'core','#b36bff'],
   ['core_storm','Storm Core',10,[['essence',3],['starstone',1]],260,1,'core','#ffd166']],
   hint:'Bind refined magic into cores for staffs and wands. Assemble them at the Crafter. Cores give XP when they are used there.'}
 };
 const cat={tailor:'main',arcane:'main'};
 const tabs=k=>'<div class="btns">'+[['main','Workshop'],['parts','Parts']].map(x=>'<button class="btn '+(x[0]===cat[k]?'':'alt')+'" data-mpcat="'+k+':'+x[0]+'">'+x[1]+'</button>').join('')+'</div>';
 ['tailor','arcane'].forEach(k=>{
  const d=DEF[k],PARTS=[];
  d.list.forEach(p=>{if(CC.reg({id:p[0],n:p[1],ic:p[6],col:p[7],skill:k,lvl:p[2],v:p[4]}))PARTS.push({id:p[0],n:p[1],lvl:p[2],reqs:p[3],out:p[5]})});
  CE.reg({key:k+'parts',skill:k,view:k,verb:d.verb,missName:k==='tailor'?'Tailoring':'Arcana',sfx:'forge',hint:d.hint,
   active:()=>cat[k]==='parts',
   head:()=>skillBar(k)+tabs(k),
   speed:()=>1,
   recipes:()=>PARTS.map(p=>({id:p.id,name:p.n+(p.out>1?' \u00d7'+p.out:''),lvl:p.lvl,coins:0,reqs:p.reqs,sec:craftSec(p.lvl),xp:0,out:[[p.id,p.out]]}))});
  const w=VIEWS[k];
  VIEWS[k]=()=>{let h=w();try{if(typeof h==='string'&&h.indexOf('data-mpcat')<0){const m='<div class="ttl">Materials</div>';h=h.indexOf(m)>=0?h.replace(m,tabs(k)+m):tabs(k)+h}}catch(e){console.error('patch89-90 tabs:',e)}return h};
  window['__'+k+'Parts']=PARTS;
 });
 const pane=document.getElementById('pane');
 if(pane)pane.addEventListener('click',e=>{const b=e.target&&e.target.closest?e.target.closest('[data-mpcat]'):null;if(!b)return;const [k,v]=b.getAttribute('data-mpcat').split(':');cat[k]=v==='parts'?'parts':'main';render()});
})()}catch(e){console.error('patch89-90 parts:',e)}
/*patch91-workshop-queue*/
try{(function(){
 const CE=window.CraftEngine,pane=document.getElementById('pane');
 if(!CE||!CE.reg||!pane||typeof RM==='undefined'||typeof GOODS==='undefined'){console.warn('patch91: prerequisites missing, skipped');return}
 const tab={carp:'main',tailor:'main',arcane:'main',leather:'main'};
 /* capture phase: runs before the tab handlers call render() */
 pane.addEventListener('click',e=>{const b=e.target&&e.target.closest?e.target.closest('[data-cpcat],[data-mpcat],[data-lpcat]'):null;if(!b)return;
  if(b.dataset.cpcat)tab.carp=b.dataset.cpcat;else if(b.dataset.lpcat)tab.leather=b.dataset.lpcat;else{const [k,v]=b.dataset.mpcat.split(':');tab[k]=v}},true);
 const gear=(i,lv)=>({hidden:1,id:i.id,item:i.id,name:i.n,icon:iIcon(i),note:stat(i),have:cnt(i.id),lvl:i.l,coins:i.g,reqs:i.r,sec:craftSec(i.l),xp:lv});
 const reg=(k,o)=>{const base=VIEWS[k];
  CE.reg(Object.assign({key:k+'shop',skill:k,view:k,sfx:'forge',active:()=>tab[k]==='main',
   head:()=>{const m=String(base()).match(/<div class="btns"><button[^>]*data-(?:cp|mp|lp)cat=[\s\S]*?<\/div>/);
    return (k==='carp'?jobCard('carp'):'')+skillBar(k)+(m?m[0]:'')}},o))};
 reg('carp',{verb:'Built',missName:'Carpentry',lv:cLv,speed:()=>{try{return spd('carp')}catch(_){return 1}},
  recipes:()=>GOODS.map(g=>({id:g.id,name:g.n+(g.out>1?' \u00d7'+g.out:''),icon:icon(g.ic,g.col||null),have:inv(g.give||g.id),lvl:g.l,coins:0,reqs:g.r,sec:craftSec(g.l),xp:g.xp,out:[[g.give||g.id,g.out]]}))
   .concat(IT.filter(i=>i.x==='wood').map(i=>Object.assign(gear(i,10+i.l*3),{after:()=>{if(sc(i)>sc(item(i.c)))S.eq[i.c]=i.id}})))});
 [['tailor','Sewn','Tailoring'],['arcane','Infused','Arcana'],['leather','Crafted','Leatherworking']].forEach(([k,verb,n])=>
  reg(k,{verb:verb,missName:n,speed:()=>1,
   recipes:()=>RM[k].map(r=>({id:r[0],name:r[1],lvl:r[2],coins:r[3],reqs:r[4],sec:craftSec(r[2]),xp:6+r[2]*3,out:[[r[0],r[5]]]}))
    .concat(IT.filter(i=>i.x===k).map(i=>gear(i,6+i.l*3)))}));
})()}catch(e){console.error('patch91 workshop:',e)}
/*patch92-crafter-assembly*/
try{(function(){
 const CC=window.CraftComponents,CE=window.CraftEngine,pane=document.getElementById('pane');
 if(!CC||!CE||!CE.reg||!pane||!VIEWS.craft||!VIEWS.smith){console.warn('patch92: prerequisites missing, skipped');return}
 const METAL={cbar:'copper',ibar:'iron',sbar:'silver',gbar:'gold',mbar:'mithril'};
 const PER={blade:2,pickhead:2,axehead:2,plate:3};
 const handle=l=>l<6?'handle':l<11?'handle_hard':'handle_heart';
 const grip=l=>l<4?'lgrip_leather':'lgrip_cured';
 const strap=l=>l<4?'lstrap_leather':'lstrap_cured';
 /* [components, raw materials they replace] for gear whose parts are not metal-based */
 const SET={
  w_oakbow:[[['limb_oak',2],['bowstring',1]],['oak','silk']],
  w_pinebow:[[['limb_pine',2],['bowstring',1]],['pine']],
  w_elderbow:[[['limb_elder',2],['bowstring',2]],['elder']],
  w_oakstaff:[[['shaft_oak',1],['lgrip_leather',1]],['oak']],
  w_birchstaff:[[['shaft_birch',1],['lgrip_cured',1]],['birch']],
  w_elderstaff:[[['shaft_elder',1],['lgrip_cured',1]],['elder']],
  w_birchdag:[[['blade_iron',1],['hilt_birch',1]],['birch','ibar']],
  w_ebon:[[['blade_silver',1],['hilt_ironwood',1]],['ironwood']],
  k_wand:[[['core_rune',1],['shaft_oak',1]],['rune','oak']],
  k_scepter:[[['core_essence',1],['shaft_elder',1]],['essence','elder']],
  k_storm:[[['core_storm',1],['shaft_elder',1]],['essence','starstone']],
  t_robe:[[['cloth_lining',2]],['cloth']],
  t_silk:[[['silk_panel',2],['cloth_lining',1]],['silkcloth']],
  t_arch:[[['silk_panel',3],['core_essence',1]],['silkcloth','essence']],
  l_vest:[[['lpanel_leather',2],['lstrap_leather',1]],['leather']],
  l_stud:[[['lpanel_heavy',1],['lstrap_cured',1]],['cured']],
  l_cloak:[[['lpanel_beast',1],['llining',1],['lstrap_cured',1]],['cured']]
 };
 const build=i=>{
  if(SET[i.id]){const [c,drop]=SET[i.id];return{comps:c,raw:i.r.filter(x=>!drop.includes(x[0]))}}
  const comps=[],raw=[];let metal=false,h=null;
  const kind=i.c==='w'?'blade':i.c==='p'?'pickhead':i.c==='x'?'axehead':'plate';
  i.r.forEach(([id,n])=>{
   if(METAL[id]){metal=true;comps.push([kind+'_'+METAL[id],Math.max(1,Math.round(n/PER[kind]))])}
   else if(id.indexOf('handle')===0)h=id;
   else if(!(i.c==='a'&&id==='hide'))raw.push([id,n])});
  if(i.c==='w')comps.push([handle(i.l),1],[grip(i.l),1]);
  else if(i.c==='a'){
   if(!metal)comps.push([i.l<2?'lpanel_leather':i.l<5?'lpanel_cured':i.l<8?'lpanel_heavy':'lpanel_beast',1]);
   comps.push([strap(i.l),1]);if(metal)comps.push(['llining',1])}
  else comps.push([h||handle(i.l),1]);
  return{comps,raw}};
 const skillOf=i=>i.x==='wood'?'carp':i.x||'smith';
 const have=k=>k==='carp'?cLv():L(k);
 const recipe=i=>{const b=build(i),need={};
  need[skillOf(i)]=i.l;
  b.comps.forEach(([id])=>{const d=CC.defs[id];need[d.skill]=Math.max(need[d.skill]||1,d.lvl)});
  const txt=Object.keys(need).map(k=>(SKN[k]||(k==='arcane'?'Arcana':k==='tailor'?'Tailoring':'Leatherworking'))+' '+need[k]).join(', ');
  const rec={comps:b.comps.map(([id,n])=>({id,n})),xp:6+i.l*3};
  return{id:i.id,item:i.id,name:i.n,icon:iIcon(i),have:cnt(i.id),lvl:1,coins:i.g||0,reqs:b.comps.concat(b.raw),sec:craftSec(i.l),xp:0,
   need:txt,note:stat(i)+' \u00b7 Needs '+txt,gate:()=>Object.keys(need).every(k=>have(k)>=need[k]),
   deliver:()=>{const t=S.ctray||(S.ctray={}),k=window.__gradeId?window.__gradeId(i):i.id;t[k]=(t[k]||0)+1},
   after:()=>{CC.award(rec,1)}}};
 const CATS=[['w','Weapons'],['a','Armor'],['p','Tools']];let cat='w';
 const list=()=>IT.filter(i=>i.r&&i.r.length&&['w','a','p','x'].includes(i.c)&&i.id.indexOf('_start_')<0);
 CE.reg({key:'crafter',skill:'craft',view:'craft',verb:'Assembled',missName:'Crafter',sfx:'forge',
  hint:'Assemble parts from the crafting stations into finished gear. Each part gives XP to its own skill.',
  head:()=>skillBar('craft')+'<div class="btns">'+CATS.map(x=>'<button class="btn '+(x[0]===cat?'':'alt')+'" data-crcat="'+x[0]+'">'+x[1]+'</button>').join('')+'</div>',
  speed:()=>1,
  /* current category is visible; the rest stay resolvable so a running job continues */
  recipes:()=>list().map(i=>Object.assign(recipe(i),{hidden:(i.c==='x'?'p':i.c)!==cat})).sort((a,b)=>a.sec-b.sec)});
 pane.addEventListener('click',e=>{const b=e.target&&e.target.closest?e.target.closest('[data-crcat]'):null;if(!b)return;cat=b.dataset.crcat;render()});
 /* Blacksmith keeps Smelter and Parts only */
 const sm=VIEWS.smith;
 VIEWS.smith=()=>{if(forgeCat!=='bar'&&forgeCat!=='parts')forgeCat='bar';
  return String(sm()).replace(/<button[^>]*data-a="cat"[^>]*data-i="[wap]"[^>]*>[^<]*<\/button>/g,'')};
 window.__crafterRecipes=()=>list().map(recipe);
})()}catch(e){console.error('patch92 crafter:',e)}
/*patch93-crafter-anim*/
try{(function(){
 if(!VIEWS.craft||!window.__crafterRecipes){console.warn('patch93: prerequisites missing, skipped');return}
 const css=document.createElement('style');
 css.textContent='.cfa{display:flex;flex-direction:column;align-items:center;margin:6px 0;padding:6px;border:1px solid #ffffff22;border-radius:12px;background:#0b1626}'
 +'.cfa svg{width:100%;max-width:260px;height:auto}.cfa small{color:#ffe9a8;font-weight:800}'
 +'.cfa .arm,.cfa .fx{animation-duration:.9s;animation-iteration-count:infinite;animation-delay:var(--d);transform-origin:70px 52px}'
 +'.cfa .hammer .arm{animation-name:cfa-hit}.cfa .carve .arm{animation-name:cfa-saw}.cfa .stitch .arm{animation-name:cfa-sew}.cfa .magic .arm{animation-name:cfa-cast;animation-duration:1.8s}'
 +'.cfa .fx{animation-name:cfa-fx;transform-origin:120px 62px}.cfa .magic .fx{animation-name:cfa-orb;animation-duration:1.8s}'
 +'@keyframes cfa-hit{0%,100%{transform:rotate(-55deg)}55%{transform:rotate(18deg)}65%{transform:rotate(8deg)}}'
 +'@keyframes cfa-saw{0%,100%{transform:translateX(-9px)}50%{transform:translateX(10px)}}'
 +'@keyframes cfa-sew{0%,100%{transform:translate(0,0)}50%{transform:translate(8px,-14px) rotate(-12deg)}}'
 +'@keyframes cfa-cast{0%,100%{transform:rotate(-20deg)}50%{transform:rotate(6deg)}}'
 +'@keyframes cfa-fx{0%,50%,100%{opacity:0;transform:scale(.4)}60%{opacity:1;transform:scale(1.2)}80%{opacity:0}}'
 +'@keyframes cfa-orb{0%,100%{opacity:.35;transform:scale(.7)}50%{opacity:1;transform:scale(1.25)}}';
 document.head.appendChild(css);
 const line=(d,c,w)=>'<path d="'+d+'" stroke="'+c+'" stroke-width="'+(w||5)+'" fill="none" stroke-linecap="round"/>';
 const ART={
  hammer:{label:'Forging',bench:'<path d="M98 66h46l-8 9h-9v11h9v6h-30v-6h9V75h-9z" fill="#8a97a8"/>',tool:line('M70 52L108 52','#e3b27a')+line('M108 52l8 0','#8a5a2b',4)+'<rect x="111" y="44" width="10" height="17" rx="2" fill="#cfd8e3"/>',fx:'<path d="M120 52v9M108 56l7 7M133 56l-7 7" stroke="#ffd166" stroke-width="3"/>'},
  carve:{label:'Carving',bench:'<rect x="94" y="68" width="56" height="10" rx="4" fill="#a8743f"/><path d="M102 78v14M142 78v14" stroke="#6b4a2a" stroke-width="5"/>',tool:line('M70 52L102 64','#e3b27a')+'<path d="M102 60h30l-3 8h-4l-3-3-3 3-3-3-3 3-3-3-3 3h-5z" fill="#cfd8e3"/>',fx:'<path d="M108 74l-5 5M128 74l6 6M118 76v7" stroke="#e8c27a" stroke-width="3"/>'},
  stitch:{label:'Stitching',bench:'<path d="M94 68q28-8 56 0v12H94z" fill="#9fb8a0"/><path d="M100 80v12M144 80v12" stroke="#6b4a2a" stroke-width="5"/>',tool:line('M70 52L108 62','#e3b27a')+line('M108 62l14 9','#e8f0fa',2)+line('M108 62q-8 14 8 14','#d7a6d9',1.5),fx:'<circle cx="122" cy="68" r="4" fill="#ffffff"/>'},
  magic:{label:'Infusing',bench:'<path d="M102 80h36l6 12H96z" fill="#5b4a8a"/>',tool:line('M70 52L100 46','#e3b27a')+line('M96 56l18-20','#8a5a2b',4)+'<circle cx="115" cy="34" r="5" fill="#b36bff"/>',fx:'<circle cx="120" cy="62" r="11" fill="#7ad8ff"/><circle cx="120" cy="62" r="5" fill="#ffffff"/>'}
 };
 const METAL=/^(blade|pickhead|axehead|plate)_/;
 const kind=r=>{const i=IT.find(x=>x.id===r.id);if(!i)return 'hammer';
  if(i.x==='wood')return 'carve';if(i.x==='arcane')return 'magic';
  if(i.x==='tailor'||i.x==='leather'||(i.c==='a'&&!r.reqs.some(x=>METAL.test(x[0])||/bar$|^steel$|^obsal$|^starsteel$/.test(x[0]))))return 'stitch';
  return 'hammer'};
 const stage=()=>{const j=S.cj&&S.cj.crafter;if(!j)return '';
  const r=window.__crafterRecipes().find(x=>x.id===j.id);if(!r)return '';
  const k=kind(r),a=ART[k];
  return '<div class="cfa" style="--d:-'+(Date.now()%1800)/1000+'s"><svg class="'+k+'" viewBox="0 0 170 98">'
   +'<path d="M10 93h150" stroke="#ffffff33" stroke-width="2"/>'
   +line('M56 70L46 92','#3b5b8a',8)+line('M62 70L74 92','#3b5b8a',8)+line('M59 46L59 70','#c0504d',17)
   +'<circle cx="62" cy="31" r="11" fill="#e3b27a"/><path d="M50 29q2-16 24-9v4z" fill="#f2b134"/><circle cx="67" cy="31" r="1.6" fill="#222"/>'
   +a.bench+'<g class="arm">'+a.tool+'</g><g class="fx">'+a.fx+'</g></svg><small>'+a.label+' '+r.name+'\u2026</small></div>'};
 const v=VIEWS.craft;
 VIEWS.craft=()=>{const h=String(v());try{const s=stage();if(!s)return h;const at=h.indexOf('<div class="cft-q">');return at<0?s+h:h.slice(0,at)+s+h.slice(at)}catch(e){console.error('patch93 stage:',e);return h}};
})()}catch(e){console.error('patch93 anim:',e)}
/*patch94-crafter-take*/
try{(function(){
 const pane=document.getElementById('pane');
 if(!VIEWS.craft||!window.__crafterRecipes||!pane){console.warn('patch94: prerequisites missing, skipped');return}
 const css=document.createElement('style');
 css.textContent='.cft-tray{margin:6px 0;padding:8px;border:1px solid #ffe9a866;border-radius:12px;background:#0b1626;display:flex;flex-direction:column;gap:6px}'
 +'.cft-tray>div{display:flex;align-items:center;justify-content:space-between;gap:8px}.cft-tray span{display:flex;align-items:center;gap:6px}';
 document.head.appendChild(css);
 const tray=()=>{const t=S.ctray||{},ids=Object.keys(t).filter(id=>t[id]>0&&IT.some(i=>i.id===id));
  if(!ids.length)return '';
  return '<div class="cft-tray"><b>Ready to take</b>'+ids.map(id=>{const i=IT.find(x=>x.id===id);
   return '<div><span>'+iIcon(i)+'<b>'+i.n+' \u00d7'+t[id]+'</b></span><button class="btn" data-crtake="'+id+'">Take</button></div>'}).join('')+'</div>'};
 const v=VIEWS.craft;
 VIEWS.craft=()=>{const h=String(v());try{const s=tray();if(!s)return h;const at=h.indexOf('<div class="cft-q">');return at<0?s+h:h.slice(0,at)+s+h.slice(at)}catch(e){console.error('patch94 tray:',e);return h}};
 pane.addEventListener('click',e=>{const b=e.target&&e.target.closest?e.target.closest('[data-crtake]'):null;if(!b)return;
  const id=b.dataset.crtake,i=IT.find(x=>x.id===id),n=(S.ctray&&S.ctray[id])||0;if(!i||n<1)return;
  delete S.ctray[id];S.items[id]=cnt(id)+n;
  if(sc(i)>sc(item(i.c)))S.eq[i.c]=id;
  say('Took '+n+' '+i.n+'.');save();render()});
})()}catch(e){console.error('patch94 take:',e)}
/*patch95-crafter-table*/
try{(function(){
 const CE=window.CraftEngine,pane=document.getElementById('pane'),c=CE&&CE.st&&CE.st.crafter;
 if(!c||!VIEWS.craft||!pane){console.warn('patch95: prerequisites missing, skipped');return}
 let sel=null;const put=new Set();
 const css=document.createElement('style');
 css.textContent='.ct-wrap{display:flex;flex-wrap:wrap;gap:8px;align-items:flex-start;margin-top:6px}'
 +'.ct-list{flex:1 1 170px;display:flex;flex-direction:column;gap:5px;max-height:420px;overflow:auto}.ct-mid{flex:2 1 260px;text-align:center}.ct-bag{flex:1 1 150px;display:flex;flex-direction:column;gap:5px;max-height:420px;overflow:auto}'
 +'.ct-wrap button.ct-it{display:flex;align-items:center;gap:6px;text-align:left;padding:6px 8px;border-radius:10px;border:1px solid #ffffff22;background:#0b1626;color:#e7f0fa;cursor:pointer}'
 +'.ct-it.on{border-color:#ffe9a8!important}.ct-it.dim{opacity:.35}'
 +'.ct-table{position:relative;height:270px;border-radius:14px;background:linear-gradient(#5a3b24,#7a5032);border:3px solid #a8764a;overflow:hidden}'
 +'.ct-ghost{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;pointer-events:none}.ct-ghost>*{transform:scale(4.5);filter:grayscale(1) contrast(1.4) brightness(1.3);mix-blend-mode:screen;opacity:var(--o)}'
 +'.ct-ghost.full>*{filter:drop-shadow(0 0 4px #ffc43d);mix-blend-mode:normal;opacity:1;animation:ct-glow 1.4s infinite}@keyframes ct-glow{50%{filter:drop-shadow(0 0 10px #fff2b0)}}'
 +'.ct-wrap button.ct-slot{position:absolute;transform:translate(-50%,-50%);width:58px;height:58px;border-radius:12px;border:2px dashed #ffe9a8aa;background:#0b1626bb;color:#e7f0fa;display:flex;flex-direction:column;align-items:center;justify-content:center;font-size:10px;cursor:pointer}'
 +'.ct-wrap button.ct-slot.full{border-style:solid;border-color:#48d68c}.ct-bar{height:10px;border-radius:5px;background:#ffffff22;margin:6px 0;overflow:hidden}.ct-bar>i{display:block;height:100%;background:#f2b134}';
 document.head.appendChild(css);
 const POS={w:[[72,22],[46,50],[22,78],[78,72],[24,24]],a:[[50,20],[24,52],[76,52],[50,82],[18,18]]};
 const jobOf=()=>S.cj&&S.cj.crafter;
 const trayIds=()=>Object.keys(S.ctray||{}).filter(id=>S.ctray[id]>0&&IT.some(i=>i.id===id));
 const recs=()=>c.recipes();
 const ready=r=>r&&r.reqs.every(x=>put.has(x[0])&&inv(x[0])>=x[1])&&(!r.gate||r.gate())&&S.coins>=r.coins;
 const prev=VIEWS.craft;
 const view=()=>{
  const old=String(prev()),anim=(old.match(/<div class="cfa"[\s\S]*?<\/small><\/div>/)||[''])[0];
  const j=jobOf();if(j&&j.left>1)j.left=1;
  const all=recs(),list=all.filter(r=>!r.hidden),tray=trayIds(),busy=!!j||tray.length>0;
  let r=all.find(x=>x.id===(j?j.id:sel));
  if(!busy&&(!r||r.hidden)){r=list[0];sel=r&&r.id;put.clear()}
  const left='<div class="ct-list">'+list.map(x=>'<button class="ct-it'+(r&&x.id===r.id?' on':'')+(x.gate&&!x.gate()?' dim':'')+'" data-ctr="'+x.id+'">'+x.icon+'<b>'+x.name+'</b></button>').join('')+'</div>';
  let mid='',bag='';
  if(j&&r){
   const p=j.on?Math.min(100,100*(1-(j.t0+j.dur*1000-Date.now())/1000/j.dur)):0;
   mid=anim+'<div class="ct-bar"><i id="ct-fill" style="width:'+p+'%"></i></div><b>Assembling '+r.name+'</b><br><button class="btn alt" data-cx="stop" data-st="crafter">Stop</button>';
  }else if(tray.length){
   mid=tray.map(id=>{const i=IT.find(x=>x.id===id);return '<div class="ct-table"><div class="ct-ghost full">'+iIcon(i)+'</div></div><p><b>'+i.n+' \u00d7'+S.ctray[id]+'</b> is ready</p><button class="btn" data-crtake="'+id+'">Take</button>'}).join('');
  }else if(r){
   const it=IT.find(x=>x.id===r.id),pos=POS[it&&it.c==='a'?'a':'w'],n=r.reqs.filter(x=>put.has(x[0])).length;
   mid='<p><b>'+r.name+'</b> \u00b7 <b style="color:'+(n===r.reqs.length?'#48d68c':'#ffe9a8')+'">'+Math.round(100*n/r.reqs.length)+'%</b></p>'
    +'<div class="ct-table"><div class="ct-ghost" style="--o:.28">'+r.icon+'</div>'
    +'<div class="ct-ghost full" style="animation:none;clip-path:inset('+(n?73-46*n/r.reqs.length:100)+'% 0 0 0)">'+r.icon+'</div>'
    +r.reqs.map((x,k)=>{const q=pos[k%pos.length],f=put.has(x[0]);return '<button class="ct-slot'+(f?' full':'')+'" style="left:'+q[0]+'%;top:'+q[1]+'%" data-ctslot="'+x[0]+'" title="'+nm(x[0])+'">'+(f?gIcon(x[0]):'+')+'<span>'+(f?'\u00d7'+x[1]:nm(x[0]))+'</span></button>'}).join('')
    +'</div><p>'+(r.note||'')+(r.coins?' \u00b7 '+coinText(r.coins):'')+'</p><button class="btn" data-ctgo="1"'+(ready(r)?'':' disabled style="opacity:.45"')+'>Craft</button>';
   const need={};r.reqs.forEach(x=>need[x[0]]=x[1]);
   const owned=new Set();all.forEach(x=>x.reqs.forEach(q=>{if(inv(q[0])>0)owned.add(q[0])}));
   const ids=Object.keys(need).concat([...owned].filter(id=>!need[id]));
   bag='<div class="ct-bag">'+ids.map(id=>'<button class="ct-it'+(need[id]?(put.has(id)?' on':''):' dim')+'" data-ctadd="'+id+'">'+gIcon(id)+'<span><b>'+nm(id)+'</b><br>'+inv(id)+(need[id]?' / '+need[id]:'')+'</span></button>').join('')+'</div>';
  }
  return c.head()+'<div class="ct-wrap">'+left+'<div class="ct-mid">'+mid+'</div>'+bag+'</div>'};
 VIEWS.craft=()=>{try{return view()}catch(e){console.error('patch95 view:',e);return prev()}};
 const err=m=>{say(m);try{SFX.err()}catch(_){}};
 pane.addEventListener('click',e=>{const b=e.target&&e.target.closest?e.target.closest('[data-ctr],[data-ctadd],[data-ctslot],[data-ctgo]'):null;if(!b)return;
  const d=b.dataset;
  if(jobOf()||trayIds().length){err(jobOf()?'One item at a time. Wait or press Stop.':'Take the finished item first.');return}
  if(d.ctr){sel=d.ctr;put.clear();render();return}
  const r=recs().find(x=>x.id===sel);if(!r)return;
  if(d.ctadd){const q=r.reqs.find(x=>x[0]===d.ctadd);if(!q){err('Not part of this recipe.');return}
   if(inv(q[0])<q[1]){err('Not enough '+nm(q[0])+': '+inv(q[0])+' / '+q[1]+'.');return}put.add(q[0])}
  else if(d.ctslot){if(put.has(d.ctslot))put.delete(d.ctslot);else{err('Pick '+nm(d.ctslot)+' from the parts panel.');return}}
  else{if(!ready(r)){err('Fill every slot and check levels and coins.');return}
   (S.cj||(S.cj={})).crafter={id:r.id,left:1,done:0,k:0,t0:Date.now(),dur:0,on:0};put.clear();save()}
  render()});
 setInterval(()=>{const j=jobOf(),f=document.getElementById('ct-fill');if(j&&j.on&&f)f.style.width=Math.min(100,100*(1-(j.t0+j.dur*1000-Date.now())/1000/j.dur))+'%'},300);
})()}catch(e){console.error('patch95 table:',e)}
/*patch97-crafter-grades*/
try{(function(){
 if(typeof IT==='undefined'||!window.__crafterRecipes){console.warn('patch97: prerequisites missing, skipped');return}
 const ODDS=[[-3,4],[-2,8],[-1,15],[0,46],[1,15],[2,8],[3,4]],STEP=.08;
 const BASE=IT.filter(i=>i.r&&i.r.length&&['w','a','p','x'].includes(i.c)&&i.id.indexOf('_start_')<0);
 const map=new Map(BASE.map(i=>[i.id,i]));
 BASE.forEach(b=>ODDS.forEach(([g])=>{if(!g)return;
  const v=Object.assign({},b,{id:b.id+'~g'+g,n:b.n+' '+(g>0?'+'+g:g),base:b.id,grade:g,g:0,v:Math.round((b.v||0)*(1+g*STEP))});
  delete v.r;delete v.x;
  ['atk','def','sh','hp','dm','pw'].forEach(k=>{if(typeof b[k]==='number')v[k]=Math.round(b[k]*(1+g*STEP)*10)/10});
  IT.push(v)}));
 window.__gradeId=i=>{if(!map.has(i.id))return i.id;let x=Math.random()*100,g=0;
  for(const [k,p] of ODDS){if(x<p){g=k;break}x-=p}
  return g?i.id+'~g'+g:i.id};
 const draw=iIcon;
 iIcon=(it,cl)=>draw(it&&it.base?map.get(it.base):it,cl);
})()}catch(e){console.error('patch97 grades:',e)}
/*patch98-crafter-catalysts*/
try{(function(){
 const pane=document.getElementById('pane');
 if(!window.__gradeId||!VIEWS.craft||!pane){console.warn('patch98: prerequisites missing, skipped');return}
 const G=[-3,-2,-1,0,1,2,3];
 const ODDS={'':[4,8,15,46,15,8,4],mana:[3,6,12,46,18,10,5],rune:[2,4,9,44,22,13,6],
  essence:[1,2,6,40,27,16,8],starstone:[0,1,3,34,30,21,11]};
 let use='';
 const job=()=>S.cj&&S.cj.crafter;
 const need=id=>{const q=need.id&&need.id.reqs.find(a=>a[0]===id);return q?q[1]:0};
 window.__gradeId=i=>{if(!IT.some(x=>x.id===i.id+'~g1'))return i.id;
  const j=job(),odds=ODDS[(j&&j.cat)||'']||ODDS[''];let x=Math.random()*100,g=0;
  for(let k=0;k<G.length;k++){if(x<odds[k]){g=G[k];break}x-=odds[k]}
  return g?i.id+'~g'+g:i.id};
 const panel=()=>{const n=need(use);if(use&&inv(use)<n+1)use='';
  const btn=id=>{const have=id?inv(id):0,ok=!id||have>=need(id)+1;
   return '<button class="btn'+(use===id?'':' alt')+'" data-ctcat="'+id+'"'+(ok?'':' disabled style="opacity:.4"')+'>'+(id?gIcon(id)+' '+nm(id)+' ('+have+')':'No catalyst')+'</button>'};
  return '<div style="display:flex;flex-wrap:wrap;gap:4px;justify-content:center;margin:6px 0">'+Object.keys(ODDS).map(btn).join('')+'</div>'
   +'<div style="display:flex;gap:6px;justify-content:center;margin:6px 0;font-size:12px">'+G.map((g,k)=>'<span style="color:'+(g>0?'#48d68c':g<0?'#ff8a80':'#ffe9a8')+'"><b>'+(g>0?'+'+g:g)+'</b><br>'+ODDS[use][k]+'%</span>').join('')+'</div>'};
 const v=VIEWS.craft,MARK='<button class="btn" data-ctgo="1"';
 VIEWS.craft=()=>{const h=String(v());try{if(h.indexOf(MARK)<0)return h;
  /* the selected recipe is read from the new html, the pane may still show the old one */
  const m=h.match(/class="ct-it on[^"]*" data-ctr="([^"]+)"/),r=m&&window.__crafterRecipes().find(x=>x.id===m[1]);
  need.id=r;return h.replace(MARK,panel()+MARK)}catch(e){console.error('patch98 view:',e);return h}};
 pane.addEventListener('click',e=>{const t=e.target&&e.target.closest?e.target:null;if(!t)return;
  if(t.closest('[data-cx="stop"][data-st="crafter"]')){const j=job();if(j&&j.cat){S.inv[j.cat]=inv(j.cat)+1;delete j.cat}}},true);
 pane.addEventListener('click',e=>{const t=e.target&&e.target.closest?e.target:null;if(!t)return;
  const b=t.closest('[data-ctcat]');if(b){use=b.dataset.ctcat;render();return}
  if(t.closest('[data-ctgo]')){const j=job();if(j&&use&&!j.cat&&inv(use)>0){S.inv[use]-=1;j.cat=use;use='';save();render()}}});
})()}catch(e){console.error('patch98 catalysts:',e)}
/*patch99-recipe-scrolls*/
try{(function(){
 const pane=document.getElementById('pane'),H=window.__RPG_HOOKS;
 if(!window.__gradeId||!window.__crafterRecipes||!VIEWS.craft||!pane||!H){console.warn('patch99: prerequisites missing, skipped');return}
 const MULT={1:1.5,2:2,3:3};let use=0,forId='';
 const bag=()=>S.scrolls||(S.scrolls={});
 const roll=(d,p1,p2)=>{const x=Math.random(),g=x<p2?2:x<p1+p2?1:0;if(!g)return '';
  const all=IT.filter(i=>i.c==='w'&&i.r&&i.r.length&&i.id.indexOf('_start_')<0&&i.l<=d.l+3),near=all.filter(i=>i.l>=d.l-4),pool=near.length?near:all;
  if(!pool.length)return '';const w=pool[Math.floor(Math.random()*pool.length)],k=w.id+':'+g;
  bag()[k]=(bag()[k]||0)+1;return w.n+' +'+g+' scroll'};
 H.add('foeDown','099-scrolls',function(next){const f=fight,run=S.dg,d=run&&f&&f.dgf&&DG.find(x=>x.id===run.id);
  const res=next();if(res&&d){const t=roll(d,window.__TEST_MODE?.5:.004,window.__TEST_MODE?.5:.001);if(t){say('A monster dropped a '+t+'!');save()}}return res});
 window.__scrollClear=(d,got)=>{const t=roll(d,window.__TEST_MODE?.5:.05,window.__TEST_MODE?.5:.02);if(t)got.push(t)};
 const grade=window.__gradeId;
 window.__gradeId=i=>{const j=S.cj&&S.cj.crafter;return j&&j.scroll?i.id+'~g'+j.scroll.g:grade(i)};
 const total=(n,g)=>Math.ceil(n*MULT[g]);
 const rec=id=>window.__crafterRecipes().find(x=>x.id===id);
 const v=VIEWS.craft,MARK='<button class="btn" data-ctgo="1"';
 VIEWS.craft=()=>{const h=String(v());try{
  const owned=Object.keys(bag()).filter(k=>bag()[k]>0).map(k=>{const [id,g]=k.split(':'),i=IT.find(x=>x.id===id);return i?i.n+' +'+g+' \u00d7'+bag()[k]:''}).filter(Boolean);
  const head=owned.length?'<p class="h">Recipe scrolls: '+owned.join(', ')+'</p>':'';
  if(h.indexOf(MARK)<0)return head+h;
  const m=h.match(/class="ct-it on[^"]*" data-ctr="([^"]+)"/),r=m&&rec(m[1]);if(!r)return head+h;
  if(forId!==r.id||!bag()[r.id+':'+use]){use=0;forId=r.id}
  const gs=[1,2,3].filter(g=>bag()[r.id+':'+g]>0);if(!gs.length)return head+h;
  const btn=g=>'<button class="btn'+(use===g?'':' alt')+'" data-ctscroll="'+g+'">'+(g?'Scroll +'+g:'No scroll')+'</button>';
  const cost=use?'<p><b style="color:#48d68c">Guaranteed +'+use+'</b> (odds and catalyst ignored). Total cost: '
   +r.reqs.map(x=>nm(x[0])+' '+inv(x[0])+'/'+total(x[1],use)).concat(r.coins?['coins '+total(r.coins,use)]:[]).join(', ')+'</p>':'';
  return head+h.replace(MARK,'<div style="display:flex;gap:4px;justify-content:center;margin:6px 0">'+[0].concat(gs).map(btn).join('')+'</div>'+cost+MARK)
 }catch(e){console.error('patch99 view:',e);return h}};
 pane.addEventListener('click',e=>{const t=e.target&&e.target.closest?e.target:null;if(!t)return;
  if(t.closest('[data-cx="stop"][data-st="crafter"]')){const j=S.cj&&S.cj.crafter,s=j&&j.scroll;if(!s)return;
   s.extra.forEach(x=>S.inv[x[0]]=inv(x[0])+x[1]);S.coins+=s.coins;const k=j.id+':'+s.g;bag()[k]=(bag()[k]||0)+1;delete j.scroll;return}
  if(t.closest('[data-ctgo]')&&use){const r=rec(forId);
   if(!r||!r.reqs.every(x=>inv(x[0])>=total(x[1],use))||S.coins<total(r.coins,use)){e.stopPropagation();say('Not enough materials for the scroll recipe.');try{SFX.err()}catch(_){}}}},true);
 pane.addEventListener('click',e=>{const t=e.target&&e.target.closest?e.target:null;if(!t)return;
  const b=t.closest('[data-ctscroll]');if(b){use=+b.dataset.ctscroll;render();return}
  if(!t.closest('[data-ctgo]')||!use)return;
  const j=S.cj&&S.cj.crafter,r=j&&rec(j.id),k=j&&j.id+':'+use;if(!r||j.scroll||j.id!==forId||!(bag()[k]>0))return;
  if(j.cat){S.inv[j.cat]=inv(j.cat)+1;delete j.cat}
  const extra=r.reqs.map(x=>[x[0],total(x[1],use)-x[1]]),coins=total(r.coins,use)-r.coins;
  extra.forEach(x=>S.inv[x[0]]-=x[1]);S.coins-=coins;bag()[k]-=1;j.scroll={g:use,extra,coins};use=0;save();render()});
})()}catch(e){console.error('patch99 scrolls:',e)}
/*patch100-boss-chest*/
try{(function(){
 const pane=document.getElementById('pane'),H=window.__RPG_HOOKS;
 if(!VIEWS.pack||!pane||!H){console.warn('patch100: prerequisites missing, skipped');return}
 const boxes=()=>S.boxes||(S.boxes={});let last='';
 H.add('foeDown','100-boss-chest',function(next){const f=fight,run=S.dg,d=run&&f&&f.dgf&&f.fin&&DG.find(x=>x.id===run.id);
  const res=next();if(res&&d&&Math.random()<(window.__TEST_MODE?1:.05)){boxes()[d.id]=(boxes()[d.id]||0)+1;say(d.n+' Boss Chest dropped! It is in your bag.');save()}return res});
 const pick=(d,cats)=>{const all=IT.filter(i=>cats.includes(i.c)&&i.r&&i.r.length&&i.id.indexOf('_start_')<0&&i.l<=d.l+3),near=all.filter(i=>i.l>=d.l-4),p=near.length?near:all;
  return p.length?p[Math.floor(Math.random()*p.length)]:null};
 function open(id){const d=DG.find(x=>x.id===id);if(!d||!(boxes()[id]>0))return;boxes()[id]-=1;
  const got=[];(DROPS[d.final]||DROPS[d.boss]||[]).forEach(x=>{const q=(x[2]+Math.floor(Math.random()*(x[3]-x[2]+1)))*2;S.inv[x[0]]=inv(x[0])+q;got.push(q+' '+nm(x[0]))});
  const coins=50*d.l;S.coins+=coins;got.push(coins+' coins');
  if(Math.random()<.15){const g=pick(d,['w','a']);if(g){S.items[g.id]=cnt(g.id)+1;got.push(g.n)}}
  if(Math.random()<(window.__TEST_MODE?1:.08)){const w=pick(d,['w']);if(w){const k=w.id+':3';(S.scrolls||(S.scrolls={}))[k]=(S.scrolls[k]||0)+1;got.push(w.n+' +3 scroll')}}
  last=d.n+' chest: '+got.join(', ');say(last);save();render()}
 const v=VIEWS.pack;
 VIEWS.pack=()=>{const h=String(v());try{
  const ids=Object.keys(boxes()).filter(k=>boxes()[k]>0);
  if(!ids.length&&!last)return h;
  return '<div class="ttl">Boss chests</div>'+ids.map(id=>{const d=DG.find(x=>x.id===id);return d?'<button class="rec" data-boxopen="'+id+'"><div><b>'+d.n+' chest \u00d7'+boxes()[id]+'</b><small>Open 1 \u00b7 boss materials and coins, 15% gear, 8% +3 scroll</small></div></button>':''}).join('')
   +(last?'<p class="h">'+last+'</p>':'')+h}catch(e){console.error('patch100 view:',e);return h}};
 pane.addEventListener('click',e=>{const b=e.target&&e.target.closest?e.target.closest('[data-boxopen]'):null;if(b)open(b.dataset.boxopen)});
})()}catch(e){console.error('patch100 chest:',e)}
/*patch100b-test-mode*/
window.__TEST_MODE=true; /* set to false to restore the real drop rates and hide the fill button */
try{(function(){
 /* dungeon drops for the Monster window */
 window.__dgDropRows=f=>{try{
  if(!f||!f.dgf||!S.dg)return '';const d=DG.find(x=>x.id===S.dg.id);if(!d)return '';const T=window.__TEST_MODE;
  const r=(ic,n,ch)=>'<div class="rmp-d"><span class="rmp-di">'+ic+'</span><span class="rmp-dn">'+n+'</span><span class="rmp-dc">'+ch+'%</span><span class="rmp-dq">x1</span></div>';
  const lv='Lv '+Math.max(1,d.l-4)+'\u2013'+(d.l+3)+' weapon';
  let h=r('\uD83D\uDCDC','Recipe scroll +1 ('+lv+')',T?50:0.4)+r('\uD83D\uDCDC','Recipe scroll +2 ('+lv+')',T?50:0.1);
  if(f.fin)h+=r('\uD83E\uDDF0',d.n+' Boss Chest',T?100:5)+r('\uD83D\uDCDC','Dungeon clear: scroll +1 / +2',T?'50 / 50':'5 / 2');
  return h}catch(e){console.error('patch100b drops:',e);return ''}};
 /* test button: top up everything the Crafter can ask for */
 const pane=document.getElementById('pane');
 if(!pane||!VIEWS.craft||!window.__crafterRecipes){console.warn('patch100b: crafter not found, fill button skipped');return}
 const _v=VIEWS.craft;
 VIEWS.craft=()=>{const h=_v();if(!window.__TEST_MODE||typeof h!=='string')return h;
  return '<div class="btns"><button class="btn" data-testfill="1">TEST: Fill Crafter materials</button></div>'+h};
 pane.addEventListener('click',e=>{if(!window.__TEST_MODE||!e.target.closest||!e.target.closest('[data-testfill]'))return;
  const ids=new Set(['mana','rune','essence','starstone']);
  window.__crafterRecipes().forEach(r=>(r.reqs||[]).forEach(q=>ids.add(q[0])));
  ids.forEach(id=>{if(MATS[id])S.inv[id]=Math.max(inv(id),99)});
  S.coins=Math.max(S.coins,1000000);
  say('TEST: Crafter materials filled.');save();render()});
})()}catch(e){console.error('patch100b test mode:',e)}
/*patch88b-salt-material*/
try{if(typeof addMat==='function')addMat('salt','Salt Stone','ore','#f4f1ea',6)}catch(e){console.error('patch88b salt:',e)}
anvilAct=function(){
  const it=IT.find(x=>x.id===forgeSel);
  if(!it){say('Choose something to forge from the list below.');try{SFX.err()}catch(_){}return}
  if(S.jobs.smith){say('The forge is busy. Wait for the current item or rush it.');try{SFX.err()}catch(_){}return}
  if(!hasMats(it)){forgeHits=0;say(missMsg('Smithing','smith',it.l,it.r,it.g,{q:qEff}));try{SFX.err()}catch(_){}return}
  const hits=it.c==='w'?hitsNeed(L('smith')):1;forgeHits++;try{SFX.forge()}catch(_){}
  if(forgeHits>=hits){
    forgeHits=0;it.r.forEach(x=>S.inv[x[0]]-=qEff(x[1]));S.coins-=it.g;
    const base=(it.c==='w'?20:it.c==='a'?16:14)+it.l*(it.c==='w'?12:it.c==='a'?10:9);
    startJob('smith',{k:'smith',t:'it',id:it.id,n:it.n,xp:6+it.l*6,dur:Math.max(8,Math.round(base*spd('smith')))});
    say('Forging started. It will be ready soon.');
  }else say('Keep hammering ('+forgeHits+'/'+hits+').');
};
/* mini-game for carpentry weapons */
function minigame(title,ic,rounds,cb){
  const root=document.createElement('div');root.id='v4mg';let n=0,perf=0,mk=0,dir=1,raf=0,last=0,zc=30+Math.random()*40,zw=20;
  root.innerHTML='<div class="box">'+ic+'<h3>'+title+'</h3><p class="h">Tap <b>Carve</b> when the marker is in the green zone. Round <span id="v4mr">1</span>/'+rounds+'</p><div class="v4mt"><i class="zn" id="v4mz"></i><i class="mk" id="v4mm"></i></div><button class="btn full" id="v4mb">Carve</button></div>';
  document.body.appendChild(root);
  const z=root.querySelector('#v4mz'),m=root.querySelector('#v4mm'),setz=()=>{z.style.left=(zc-zw/2)+'%';z.style.width=zw+'%'};setz();
  const loop=ts=>{const dt=Math.min(.05,(ts-(last||ts))/1000);last=ts;mk+=dir*dt*(110+n*18);if(mk>=100){mk=100;dir=-1}if(mk<=0){mk=0;dir=1}m.style.left=mk+'%';raf=requestAnimationFrame(loop)};
  raf=requestAnimationFrame(loop);
  root.querySelector('#v4mb').onclick=()=>{
    if(Math.abs(mk-zc)<=zw/2){perf++;try{SFX.mine()}catch(_){}}else{try{SFX.err()}catch(_){}}
    n++;if(n>=rounds){cancelAnimationFrame(raf);root.remove();cb(perf);return}
    root.querySelector('#v4mr').textContent=n+1;zc=25+Math.random()*50;zw=Math.max(12,zw-2);setz();
  };
}
function carpGood(id,btn){
  const g=GOODS.find(x=>x.id===id);if(!g)return;
  if(S.jobs.carp){say('The workbench is busy. Wait or rush the current job.');try{SFX.err()}catch(_){}return}
  if(cLv()<g.l||!g.r.every(([a,n])=>inv(a)>=n)){say(missMsg('Carpentry',null,g.l,g.r,0,{lv:cLv()}));try{SFX.err()}catch(_){}return}
  g.r.forEach(([a,n])=>S.inv[a]=inv(a)-n);
  startJob('carp',{k:'carp',t:'gd',id:g.give||g.id,n:g.n,out:g.out,xp:g.xp,dur:Math.max(4,Math.round((4+g.l*3)*spd('carp')))});
}
function carpMake(id,btn){
  const it=IT.find(x=>x.id===id);if(!it)return;
  if(S.jobs.carp){say('The workbench is busy. Wait or rush the current job.');try{SFX.err()}catch(_){}return}
  if(cLv()<it.l||S.coins<it.g||!it.r.every(x=>inv(x[0])>=x[1])){say(missMsg('Carpentry',null,it.l,it.r,it.g,{lv:cLv()}));try{SFX.err()}catch(_){}return}
  minigame('Carve the '+it.n,iIcon(it),3,perf=>{
    it.r.forEach(x=>S.inv[x[0]]-=x[1]);S.coins-=it.g;
    const base=18+it.l*9,f=1-.14*perf;
    startJob('carp',{k:'carp',t:'it',id:it.id,n:it.n,xp:Math.round((10+it.l*3)*(1+.15*perf)),dur:Math.max(8,Math.round(base*spd('carp')*f))});
    note('text',perf>=3?'<b>Masterwork cuts!</b> Crafting time slashed.':perf?perf+'/3 clean cuts — faster crafting.':'Rough cuts. Normal crafting time.',0,perf>=2?'#ffd778':'#9fb7c9');
  });
}
$('pane').addEventListener('click',e=>{
  const b=e.target.closest('[data-v4="rush"]');if(!b)return;const k=b.dataset.i,j=S.jobs[k];if(!j)return;
  const cost=Math.max(5,Math.ceil(jobLeft(j)*.6));
  if(S.coins<cost){say('Not enough coins to rush ('+cost+').');try{SFX.err()}catch(_){}return}
  S.coins-=cost;j.dur=0;finishJob(k);
});

/* ---------- completion alerts ---------- */
const seen=new Set();V4.seen=seen;let firstPass=true;
setInterval(()=>{
  if(!$('intro').hidden||document.getElementById('v4cls'))return;
  const readyP=[],readyA=[];
  S.plots.forEach((p,i)=>{if(p.open&&p.c>=0&&prog(p)>=1){const k='p'+i+':'+p.at;if(!seen.has(k)){seen.add(k);readyP.push(CROPS[p.c].n)}}});
  S.barn.forEach((p,i)=>{const k='a'+i;if(!p||p.baby||aProg(p)<1){seen.delete(k);return}if(i<cap()&&!seen.has(k)){seen.add(k);readyA.push(ANI[p.t]?ANI[p.t].n:'Animal')}});
  if(readyP.length)note('text','🌱 <b>'+readyP.length+'</b> crop'+(readyP.length>1?'s':'')+' ready to harvest: '+[...new Set(readyP)].join(', ')+'.',0,'#7dffb0');
  if(readyA.length)note('text','🐾 <b>'+readyA.length+'</b> animal'+(readyA.length>1?'s':'')+' ready to collect: '+[...new Set(readyA)].join(', ')+'.',0,'#ffd778');
  (S.cv.runs||[]).forEach(r=>{const k='c'+r.t0;if(Date.now()>=r.t0+r.dur*1000&&!seen.has(k)){seen.add(k);const rt=window.__cv&&window.__cv.CVR.find(x=>x.id===r.r);note('text','🐪 Caravan returned from <b>'+(rt?rt.n:'the road')+'</b>. Collect the haul in Trade.',0,'#ffb35a')}});
  firstPass=false;
},1000);

/* ---------- farm: plant all + harvest sparkle ---------- */
{
  const fb=$('v4fbar');
  if(fb&&!fb.querySelector('[data-q="plant"]'))fb.insertAdjacentHTML('afterbegin','<button class="btn alt" data-q="plant">Plant all</button>');
  fb&&fb.addEventListener('click',e=>{const b=e.target.closest('[data-q="plant"]');if(!b)return;let n=0;
    S.plots.forEach((p,i)=>{if(p.open&&p.c<0&&S.coins>=CROPS[S.sel].cost){tapPlot(i);n++}});if(!n)say('No empty plots, or not enough coins for seeds.');});
  document.addEventListener('click',e=>{const t=e.target.closest&&e.target.closest('#grid .plot');V4.lastPlot=null;if(!t)return;const i=[...t.parentNode.children].indexOf(t),p=S.plots[i];if(p&&p.open&&p.c>=0&&prog(p)>=1)V4.lastPlot=i},true);
  const _r4=render;render=function(){const r=_r4.apply(this,arguments);
    if(S.tab==='farm'&&V4.lastPlot!=null){const t=$('grid')&&$('grid').children[V4.lastPlot];
      if(t){t.classList.add('v4pop');['✨','🌿','⭐','🪙'].forEach((s,k)=>{const c=document.createElement('i');c.className='v4sprk';c.textContent=s;c.style.left=(20+k*20)+'%';c.style.top='30%';c.style.setProperty('--dx',(k%2?1:-1)*(8+k*6)+'px');c.style.setProperty('--dy',(-26-k*6)+'px');t.appendChild(c);setTimeout(()=>c.remove(),700)})}
      V4.lastPlot=null}
    if(S.tab==='trade')V4.tradeInfo();
    return r};
}


