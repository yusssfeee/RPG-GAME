
(()=>{
 'use strict';
 if(typeof IT==='undefined'||typeof S==='undefined'||typeof CLS==='undefined')return;
 const addWeapon=(id,n,art,atk,sp,cr,level,rarity,kind,passive,magic)=>{
   const it=W(id,n,art,rarity,atk,sp,cr,level,0,[]);
   it.k=kind;it.allowed=[kind];it.passive=passive||'';it.magic=!!magic;it.starter=true;IT.push(it);return it;
 };
 const addArmor=(id,n,art,def,sh,hp,kind,passive)=>{
   const it=A(id,n,art,rarityColor(kind),def,sh,hp,0,0,[],0);
   it.allowed=[kind];it.passive=passive||'';it.starter=true;IT.push(it);return it;
 };
 function rarityColor(k){return ({warrior:0,tank:2,archer:8,mage:5,rogue:4,healer:6})[k]||0}
 const starters={
  warrior:{w:'w_start_warrior',a:'a_start_warrior'},
  tank:{w:'w_start_tank',a:'a_start_tank'},
  archer:{w:'w_start_archer',a:'a_start_archer'},
  mage:{w:'w_start_mage',a:'a_start_mage'},
  rogue:{w:'w_start_rogue',a:'a_start_rogue'},
  healer:{w:'w_start_healer',a:'a_start_healer'}
 };
 addWeapon('w_start_warrior','Recruit’s Longsword','sword',6,1,7,0,0,'warrior','Balanced Edge · +4% physical damage',false);
 addWeapon('w_start_tank','Ironbound Mace','hammer',5,1.35,3,0,2,'tank','Crushing Weight · +5% damage against armored foes',false);
 addWeapon('w_start_archer','Trailblazer Bow','bow',5,.78,13,0,8,'archer','Eagle Eye · +3% critical chance',false);
 addWeapon('w_start_mage','Apprentice Arcstaff','staff',5.25,.95,5,0,5,'mage','Arcane Focus · +5% magic damage',true);
 addWeapon('w_start_rogue','Quickfang Daggers','dagger',4,.62,13,0,4,'rogue','Backstab · +5% critical damage',false);
 addWeapon('w_start_healer','Dawnlight Staff','staff',4,1.05,4,0,6,'healer','Restoring Light · +3% healing',true);
 addArmor('a_start_warrior','Recruit’s Chain Vest','mail',3,0,7,'warrior','Stalwart · +2% defense');
 addArmor('a_start_tank','Ironwall Guard','plate',5,5,18,'tank','Bulwark · +5% shield strength');
 addArmor('a_start_archer','Ranger’s Leather','leather',2,0,5,'archer','Lightstep · +3% attack speed');
 addArmor('a_start_mage','Apprentice Mantle','robe',1,2,4,'mage','Mana Weave · +3% magic damage');
 addArmor('a_start_rogue','Shadowrunner Garb','leather',2,0,4,'rogue','Evasion · +2% critical chance');
 addArmor('a_start_healer','Novice Healer Robe','robe',2,3,8,'healer','Sanctuary · +3% healing');
 // Restrict every existing weapon to classes that can sensibly wield its weapon family.
 const family={
  sword:['warrior','tank'],great:['warrior','tank'],hammer:['warrior','tank'],
  bow:['archer'],dagger:['rogue'],rapier:['rogue','warrior'],
  staff:['mage','healer'],spear:['warrior','tank','mage','healer'],katana:['warrior','rogue'],axe:['warrior','tank']
 };
 IT.filter(x=>x.c==='w'&&!x.starter).forEach(x=>{
   const fam=String(x.a||'').toLowerCase();
   x.allowed=family[fam]||['warrior','tank'];
   if(x.k)x.allowed=[x.k];
   if(x.allowed.length===1)x.k=x.allowed[0];
   x.magic=x.k==='mage'||x.k==='healer'||fam==='staff';
 });
 // Class selection grants a complete, class-matched starter kit only on first selection.
 function applyClassKit(k,first){
  const kit=starters[k];if(!kit)return;
  if(first){
   S.items[kit.w]=(S.items[kit.w]||0)+1;S.items[kit.a]=(S.items[kit.a]||0)+1;
   // Remove the generic tutorial kit so the class kit is the true starting equipment.
   ['w_rusty','a_cloth'].forEach(id=>{if(S.items[id])delete S.items[id]});
   S.eq.w=kit.w;S.eq.a=kit.a;
  }else{
   const w=IT.find(x=>x.id===S.eq.w),a=IT.find(x=>x.id===S.eq.a);
   if(!w||w.c!=='w'||(w.allowed&&!w.allowed.includes(k)))S.eq.w=kit.w;
   if(!a||a.c!=='a'||(a.allowed&&!a.allowed.includes(k)))S.eq.a=kit.a;
   S.items[kit.w]=Math.max(1,S.items[kit.w]||0);S.items[kit.a]=Math.max(1,S.items[kit.a]||0);
  }
 }
 window.__applyClassKit=applyClassKit;
 // Guard the actual equip action too, not merely the inventory display.
 equip=function(id){
  const it=IT.find(x=>x.id===id);if(!it||cnt(id)<1)return;
  if(it.allowed&&!it.allowed.includes(S.cls)){say('This equipment is restricted to the '+it.allowed.map(k=>CLS[k]?.n||k).join(' / ')+' class.');try{SFX.err()}catch(_){}return}
  if(it.c==='w'||it.c==='a'){
   if(S.eq[it.c]!==id){S.eq[it.c]=id;say('Equipped '+it.n+'.');try{SFX.forge()}catch(_){}}
  }
 };
 // Rebuild the tooltip with clean, color-coded stat chips. No recipe HTML is ever printed.
 const oldTip=document.getElementById('rpg-item-tooltip-v2');
 if(oldTip)oldTip.remove();
 const pane=$('pane');if(!pane)return;
 const tip=document.createElement('div');tip.id='rpg-item-tooltip-v2';document.body.appendChild(tip);
 const esc=v=>String(v==null?'':v).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
 const colors={phys:'#ff9b45',magic:'#58baff',speed:'#ffd34e',crit:'#ff626d',def:'#72d6a0',hp:'#f18ab2',special:'#c6a0ff',muted:'#bdc9d6'};
 /*s16: stat and slot icons, drawn here (no external art)*/
if(!window.__statIcon){(function(){
 var P=function(d){return '<svg viewBox="0 0 24 24" aria-hidden="true">'+d+'</svg>'};
 var AXE=P('<path d="M6 21.5L14.5 9"/><path d="M9 7.5l4.5-4c3.2.2 6.2 2.2 7 5.5l-4.8 3.5z"/>');
 var BOLT=P('<path d="M13.5 2.5L5.5 13.5h6l-1 8 8-11.5h-6z"/>');
 var HEART=P('<path d="M12 20.5C6.5 16.5 3 13 3 9.2 3 6.7 4.9 5 7.2 5c1.9 0 3.7 1 4.8 2.8C13.1 6 14.9 5 16.8 5 19.1 5 21 6.7 21 9.2c0 3.8-3.5 7.3-9 11.3z"/>');
 var MAGIC=P('<circle cx="16.5" cy="7.5" r="4"/><path d="M13.7 10.3L4 20M10.5 6.5L4.5 8.5M17.5 13.5l-2 6"/>');
 var CROSS=P('<circle cx="12" cy="12" r="6.5"/><path d="M12 2.5v5M12 16.5v5M2.5 12h5M16.5 12h5"/><circle cx="12" cy="12" r="1.2" fill="currentColor"/>');
 var BURST=P('<path d="M12 2l2.4 5.2 5.6-1-3 4.8 4.6 3.2-5.5.5-1.6 5.3L12 16.5 9.5 20l-1.6-5.3L2.4 14.2 7 11 4 6.2l5.6 1z"/>');
 var SHIELD=P('<path d="M12 3l7.5 2.8v6c0 4.7-3.1 7.8-7.5 9.2-4.4-1.4-7.5-4.5-7.5-9.2v-6z"/>');
 var BARRIER=P('<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="4.8" stroke-dasharray="2.2 2.2"/>');
 var PICK=P('<path d="M6 21l8.5-9"/><path d="M3 11C6.5 5 14.5 4 21 8.5c-4.5-1.5-8-.5-9.5 2.5z"/>');
 var SPARK=P('<path d="M11 3l1.9 5.1L18 10l-5.1 1.9L11 17l-1.9-5.1L4 10l5.1-1.9z"/><path d="M19 15.5v5M16.5 18h5"/>');
 var CLASS=P('<circle cx="12" cy="8" r="3.5"/><path d="M5 21c.5-4.5 3.5-7 7-7s6.5 2.5 7 7"/>');
 var LEVEL=P('<path d="M6 11l6-6 6 6M6 18l6-6 6 6"/>');
 var SWORD=P('<path d="M20.5 3.5L9.5 14.5"/><path d="M7.5 12.5l4 4"/><path d="M9.5 14.5L5 19"/><circle cx="4" cy="20" r="1.2"/>');
 var BODY=P('<path d="M7.5 3.5L3 6.5l2.2 4 2.3-1V21h9V9.5l2.3 1L21 6.5l-4.5-3c-.8 1.7-2.3 2.7-4.5 2.7S8.3 5.2 7.5 3.5z"/><path d="M7.5 15h9"/>');
 var HELM=P('<path d="M5 20v-8a7 7 0 0 1 14 0v8h-4.5v-4h-5v4z"/><path d="M9 12h6"/>');
 var GLOVE=P('<path d="M7 21v-6l-2.5-3.5 1.7-1.2L8 12V5.5a1.5 1.5 0 0 1 3 0V10V4a1.5 1.5 0 0 1 3 0v6V5.5a1.5 1.5 0 0 1 3 0V14l2-2 1.5 1.3L17 21z"/>');
 var BOOT=P('<path d="M8 3h6v7.5l6 3V20H5v-7z"/>');
 var LEGS=P('<path d="M7 3h10l1.5 18h-5L12 12l-1.5 9h-5z"/>');
 var RING=P('<circle cx="12" cy="15" r="6"/><path d="M9.5 6.5L11 3h2l1.5 3.5L12 9z"/>');
 var AMULET=P('<path d="M5 3c0 7 4 9 7 9s7-2 7-9"/><path d="M12 12l3 4-3 5-3-5z"/>');
 var OFFH=P('<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="3.5"/>');
 var COIN=P('<circle cx="12" cy="12" r="9"/><path d="M12 6.5v11"/><path d="M14.8 9.5c0-1.6-5.6-1.6-5.6 0 0 2.5 5.6 1.2 5.6 3.6 0 1.7-5.6 1.7-5.6 0"/>');
 var BOX=P('<rect x="5" y="5" width="14" height="14" rx="3"/>');
 var ST={'physical damage':AXE,'attack power':AXE,'magic damage':MAGIC,'attack speed':BOLT,'critical chance':CROSS,'crit chance':CROSS,'critical damage':BURST,'defense':SHIELD,'shield':BARRIER,'max shield':BARRIER,'max hp':HEART,'mining power':PICK,'special trait':SPARK,'class':CLASS,'level':LEVEL,'coin':COIN};
 var SL={w:SWORD,a:BODY,p:PICK,h:HELM,head:HELM,g:GLOVE,gloves:GLOVE,b:BOOT,boots:BOOT,legs:LEGS,ring:RING,amulet:AMULET,offhand:OFFH};
 var LB={w:'Weapon slot',a:'Body slot',p:'Tool slot',h:'Head slot',head:'Head slot',g:'Gloves slot',gloves:'Gloves slot',b:'Boots slot',boots:'Boots slot',legs:'Legs slot',ring:'Ring slot',amulet:'Amulet slot',offhand:'Off-hand slot'};
 window.__statIcon=function(n){return ST[String(n||'').toLowerCase()]||BOX};
 window.__slotIcon=function(c){return SL[c]||BOX};
 window.__slotLabel=function(c){return LB[c]||(String(c)+' slot')};
})()}
const chip=(label,value,color)=>'<div class="st'+(label==='Special trait'?' wide':'')+'" style="--c:'+color+'"><i class="ic">'+window.__statIcon(label)+'</i><div class="tx"><em>'+esc(label)+'</em><b>'+esc(value)+'</b></div></div>';
 function getDetails(id){
  const it=IT.find(x=>x.id===id),rarity=rar(id),qty=IT.some(x=>x.id===id)?cnt(id):inv(id);
  const name=it?.n||nm(id);let chips=[],desc='',price=0,ico='',equip=null;
  try{ico=it?iIcon(it):gIcon(id)}catch(_){}
  if(it){
   if(it.c==='w'){
    const magical=!!it.magic||['mage','healer'].includes(it.k);
    chips.push(chip(magical?'Magic damage':'Physical damage',it.atk,magical?colors.magic:colors.phys));
    chips.push(chip('Attack speed',(1/it.sp).toFixed(2)+'/s',colors.speed));
    if(it.cr)chips.push(chip('Critical chance','+'+it.cr+'%',colors.crit));
    chips.push(chip('Critical damage','×'+pc(critMul()),colors.crit));
    if(it.passive)chips.push(chip('Special trait',it.passive,colors.special));
    desc='Weapon · '+(magical?'Magic':'Physical')+' damage';
   }else if(it.c==='a'){
    chips.push(chip('Defense','+'+it.def,colors.def));
    if(it.sh)chips.push(chip('Shield','+'+it.sh,colors.magic));
    if(it.hp)chips.push(chip('Max HP','+'+it.hp,colors.hp));
    if(it.cr)chips.push(chip('Critical chance','+'+it.cr+'%',colors.crit));
    if(it.passive)chips.push(chip('Special trait',it.passive,colors.special));
    desc='Armor · '+(it.allowed?'Class restricted':'General use');
   }else if(it.c==='x'){chips.push(chip('Axe damage','+'+it.dm,colors.special));chips.push(chip('Swing delay',it.dl+' ms',colors.special));chips.push(chip('Sharpness',it.sg+'%',colors.crit));desc='Woodcutting tool';try{(window.__w5PerkList?window.__w5PerkList(it.id):[]).forEach(function(p){chips.push(chip(p[0],p[1]+'%',colors.special))});desc+=(window.__w5PerkDesc?window.__w5PerkDesc(it.id):'')}catch(_){}}else if(it.c==='p'){chips.push(chip('Mining power','+'+it.pw,colors.special));desc='Mining tool'}
   const allowed=it.allowed?it.allowed.map(k=>CLS[k]?.n||k).join(', '):'All classes';
   equip={slot:it.c,classes:allowed,lvl:it.l||0,worn:!!(S.eq&&S.eq[it.c]===it.id),bad:!!(it.allowed&&S.cls&&!it.allowed.includes(S.cls))};
   if(it.v)price=earn(it.v,'smith');
  }else{
   const ore=ORES.find(x=>x.id===id),fish=FISH.find(x=>x.id===id),pot=POTS.find(x=>x.id===id),fert=FERTS.find(x=>x.id===id),tr=TRADE.find(x=>x.id===id);
   if(ore)desc='Mining material';else if(fish)desc='Fish caught while fishing';else if(pot)desc=pot.d||'Consumable potion';else if(fert)desc='Fertilizer';else if(tr)desc='Trade good';else desc=MATS[id]?.d||'Crafting material';
   price=earn(VAL[id]||tr?.b||fish?.v||pot?.v||0,catOf(id));
  }
  return {name,rarity,qty,chips,desc,price,ico,equip};
 }
 /*s17*/function chipsFromDesc(t){
 if(!t)return [];
 var M={ATK:['Attack Power','#ffb35a'],DEF:['Defense','#6fb8ff'],HP:['Max HP','#ff7a7a'],SH:['Max Shield','#7fe0ff'],CRIT:['Crit Chance','#ff9a4a']};
 var out=[];
 String(t).split(/\s*[\u00B7|,]\s*/).forEach(function(p){
  var m=/^([A-Za-z]+)\s*([+\-\u2212]?)\s*([\d.]+)(%?)/.exec(p.trim());
  if(!m)return;
  var k=M[m[1].toUpperCase()];if(!k)return;
  out.push('<div class="st" style="--c:'+k[1]+'"><i class="ic">'+(window.__statIcon?window.__statIcon(k[0]):'')+'</i><div class="tx"><em>'+k[0]+'</em><b>'+((m[2]==='-'||m[2]==='\u2212')?'-':'+')+m[3]+m[4]+'</b></div></div>');
 });
 return out;
}
function cardHtml(d,c,o){
 o=o||{};
 var E=d.equip,ico=function(n){return window.__statIcon?window.__statIcon(n):''};
 var fb=o.fb;
 if(!fb&&!d.chips.length&&o.id&&window.__gearDesc){try{fb=window.__gearDesc(o.id)}catch(e){}}
 var ch=d.chips.length?d.chips:chipsFromDesc(fb);
 var badges=(E?'<span class="cls'+(E.bad?' bad':'')+'">'+esc(E.classes)+'</span>':'')+'<span class="rar" style="color:'+esc(c)+';border-color:'+esc(c)+'88">'+(d.rarity?esc(d.rarity[0]):'Item')+'</span>';
 var price=d.price?'<div class="pr" title="Sells for '+d.price+' coins each"><i class="ic">'+ico('coin')+'</i><span>'+d.price+' coins</span></div>':'';
 var mini=E?'<div class="mini"><span class="mi"><i class="ic">'+(window.__slotIcon?window.__slotIcon(E.slot):'')+'</i>'+esc(window.__slotLabel?window.__slotLabel(E.slot):E.slot)+'</span><span class="mi"><i class="ic">'+ico('level')+'</i>Lv '+E.lvl+'</span></div>':'';
 var note=E?(E.bad?'<div class="note bad">Your class cannot equip this</div>':E.worn?'<div class="note ok">Currently equipped</div>':''):'';
 return '<div class="head"><span class="ico">'+d.ico+'</span><div class="hn"><b style="color:'+esc(c)+'">'+esc(d.name)+'</b><small>Owned \u00D7'+d.qty+'</small></div><div class="hr"><div class="bd">'+badges+'</div>'+price+'</div></div>'
  +(ch.length?'<div class="stats">'+ch.join('')+'</div>':'')
  +'<div class="more">'+(d.desc?'<div class="desc">'+esc(d.desc)+'</div>':'')+mini+note+'</div>';
}
window.__rpgGearReq=function(id){var d=getDetails(id);return d&&d.equip?{bad:!!d.equip.bad,classes:d.equip.classes,lvl:Number(d.equip.lvl)||0}:null};window.__rpgCardHtml=function(id,o){
 o=o||{};o.id=id;
 var d=getDetails(id),h=cardHtml(d,d.rarity&&d.rarity[1]||'#c6a56a',o);
 if(o.cmp&&window.__gearCmpRows&&window.__rpgMerge){try{var r=window.__gearCmpRows(id);if(r)h=window.__rpgMerge(h,r)}catch(e){}}
 return h;
};
function place(anchor){const r=anchor.getBoundingClientRect(),w=Math.min(350,innerWidth-24),h=tip.offsetHeight||150;let x=Math.max(12,Math.min(innerWidth-w-12,r.left+r.width/2-w/2)),y=r.top-h-9;if(y<8)y=Math.min(innerHeight-h-8,r.bottom+9);tip.style.left=x+'px';tip.style.top=Math.max(8,y)+'px'}
 let active=null,timer=null,longShown=false;
 function show(b){if(!b?.isConnected||!b.dataset.i)return;active=b;const d=getDetails(b.dataset.i),c=d.rarity?.[1]||'#c6a56a';tip.style.setProperty('--tip-rarity',c);tip.innerHTML=window.__rpgCardHtml?window.__rpgCardHtml(b.dataset.i,{cmp:true}):cardHtml(d,c);tip.classList.add('show');place(b)}
 function hide(){clearTimeout(timer);timer=null;tip.classList.remove('show');active=null;longShown=false}
 const target=e=>e.target.closest?.('#pane .sq[data-a="info"],#pane .rec[data-a="equip"],#pane .slot[data-a="info"]');
 pane.addEventListener('pointerover',e=>{if(e.pointerType==='touch')return;const b=target(e);if(b&&!b.contains(e.relatedTarget))show(b)});
 pane.addEventListener('pointerout',e=>{if(e.pointerType==='touch')return;const b=target(e);if(b&&active===b&&!b.contains(e.relatedTarget))hide()});
 pane.addEventListener('pointerdown',e=>{const b=target(e);if(!b||e.pointerType==='mouse')return;clearTimeout(timer);longShown=false;active=b;timer=setTimeout(()=>{show(b);longShown=true},430)});
 const cancel=()=>{clearTimeout(timer);timer=null};pane.addEventListener('pointerup',cancel);pane.addEventListener('pointercancel',cancel);pane.addEventListener('pointerleave',cancel);
 pane.addEventListener('click',e=>{const b=target(e);if(longShown&&b){e.preventDefault();e.stopImmediatePropagation();hide()}else if(!b)hide()},true);
 document.addEventListener('pointerdown',e=>{if(!e.target.closest('#rpg-item-tooltip-v2,#pane .sq[data-a="info"],#pane .rec[data-a="equip"],#pane .slot[data-a="info"]'))hide()});
 window.addEventListener('scroll',()=>{if(active&&tip.classList.contains('show'))place(active)},{passive:true});
 window.addEventListener('resize',()=>{if(active&&tip.classList.contains('show'))place(active)});
})();
