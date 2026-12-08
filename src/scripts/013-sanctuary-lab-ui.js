
/* Isolated visual layer for the sanctuary laboratory. The base Barn grid remains in
   the file for compatibility, but is hidden whenever this experimental view renders. */
(function(){
  const host=document.createElement('div');host.id='sanctuary-host';
  $('bgrid').insertAdjacentElement('afterend',host);
  /* The Barn tab renders about 4 times a second. Rewriting identical markup replaces every button under the pointer (lost clicks, broken drags), so unchanged markup is skipped. */
  /* Morph, do not replace: keep the animals' DOM nodes (running move transitions, sprite animations, hover) alive between renders. */
  const KEEP_CLS=['moving','face-l'],HTMLNS='http://www.w3.org/1999/xhtml';
  const isAnimalEl=n=>n.nodeType===1&&n.hasAttribute('data-animal-id');
  const sigOf=n=>n.nodeType!==1?'#'+n.nodeType:n.tagName+'|'+(n.getAttribute('data-animal-id')||(n.getAttribute('class')||'').split(' ')[0])+'|'+(n.getAttribute('data-species')||'');
  function morphAttrs(a,b){
    const animal=isAnimalEl(a);
    Array.from(a.attributes).forEach(at=>{if(animal&&at.name==='style')return;if(!b.hasAttribute(at.name))a.removeAttribute(at.name)});
    Array.from(b.attributes).forEach(at=>{
      if(animal&&at.name==='style')return;
      if(animal&&at.name==='class'){const next=at.value.split(/\s+/).filter(Boolean).concat(KEEP_CLS.filter(c=>a.classList.contains(c))).join(' ');if(a.className!==next)a.className=next;return}
      if(a.getAttribute(at.name)!==at.value)a.setAttribute(at.name,at.value)});
  }
  function morphNode(a,b){
    if(a.nodeType!==1){if(a.nodeValue!==b.nodeValue)a.nodeValue=b.nodeValue;return}
    if(a.namespaceURI!==HTMLNS){const src=b.outerHTML;if(a._src!==src){a.replaceWith(b);b._src=src}return}   /* svg: the icon-fit script edits it in place, so compare with its remembered source */
    if(!isAnimalEl(a)&&a.isEqualNode(b))return;
    morphAttrs(a,b);morphKids(a,b);
  }
  function morphKids(a,b){
    const olds=Array.from(a.childNodes),news=Array.from(b.childNodes);let p=0;
    for(const n of news){
      const s=sigOf(n);let j=-1;
      for(let q=p;q<olds.length;q++)if(sigOf(olds[q])===s){j=q;break}
      if(j<0){a.insertBefore(n,p<olds.length?olds[p]:null);continue}
      for(let q=p;q<j;q++)olds[q].remove();
      morphNode(olds[j],n);p=j+1;
    }
    for(let q=p;q<olds.length;q++)olds[q].remove();
  }
  Object.defineProperty(host,'html',{set(v){if(host._html===v)return;host._html=v;
    try{const tpl=document.createElement('template');tpl.innerHTML=v;morphKids(host,tpl.content)}catch(err){host.innerHTML=v}}});
  const api=window.RPGSanctuaries;const EAT_MS=2900,AEAT_MS=2400;function placeMenu(){const m=ui.menu;if(!m)return;const mel=document.querySelector('.sanctuary-menu'),wk=(window.__sanctuaryWalk||{})[m.zone+'-'+m.slot];if(!mel||!wk)return;mel.style.left=Math.max(18,Math.min(82,wk.x)).toFixed(2)+'%';mel.style.top=(wk.y*.76).toFixed(1)+'%';mel.classList.toggle('up',wk.y*.76>38);const ae=document.querySelector('[data-animal-id="'+m.zone+'-'+m.slot+'"]'),off=ae?Math.round(ae.offsetHeight/2)+8:30;mel.style.translate=mel.classList.contains('up')?'-50% calc(-100% - '+off+'px)':'-50% '+off+'px'}const isEating=(p,key,now)=>{const w=(window.__sanctuaryWalk||{})[key];return now-(p.ea||0)<(p.baby?EAT_MS:AEAT_MS)||!!(w&&w.eatFrom&&now>=w.eatFrom&&now<w.eatTo)};
  const zoneFor=id=>SANCTUARY_ZONES[id]||SANCTUARY_ZONES.meadow;
  const activeZone=()=>{const s=api.migrate();return {...s.zones[s.active],id:s.active}};
  const animalAt=(zone,slot)=>zone.animals.find(animal=>animal.slot===slot)||null;
  const openSlot=zone=>{for(let slot=0;slot<api.capacity(zone.id);slot++)if(!animalAt(zone,slot))return slot;return -1};
  function selectSanctuary(zone,slot){const animal=animalAt(zone,slot);if(!animal)return false;api.migrate().selected={zone:zone.id,slot};return true}
  function buySanctuaryAnimal(index){
    const zone=activeZone(),animal=ANI[index];
    if(!S.sanctuaries.built){say('Build the barn first.');SFX.err();return false}
    if(!api.isUnlocked(zone.id)){say('This sanctuary is still locked.');SFX.err();return false}
    if(!animal||!zoneFor(zone.id).species.includes(animal.id)){say('Choose an animal native to this sanctuary.');SFX.err();return false}
    const slot=openSlot(zone);if(slot<0){say(zoneFor(zone.id).name+' is full.');SFX.err();return false}
    if(S.coins<animal.cost){say('A '+animal.n+' costs '+animal.cost+' coins.');SFX.err();return false}
    S.coins-=animal.cost;zone.animals.push({t:index,at:Date.now(),d:aDur(animal),f:60,m:50,slot,baby:true,growFed:0,growPet:0});selectSanctuary(zone,slot);SFX.coin();save();render();return true;
  }
  function collectSanctuaryAnimal(id,slot){
    const zone=api.migrate().zones[zoneFor(id).id],animal=animalAt(zone,slot);if(!animal||aProg(bst(animal))<1)return false;
    const species=ANI[animal.t],meta=zoneFor(id),base=Math.random()<.004*L('barn')+.06*S.up.brush+(animal.m>=60?.1:0)?2:1,q=Math.max(1,Math.floor(base*meta.multiplier));
    species.give.forEach(itemId=>S.inv[itemId]=inv(itemId)+q);
    if(species.extra&&Math.random()<species.extra[1])S.inv[species.extra[0]]=inv(species.extra[0])+1;
    meta.bonusDrops.forEach(drop=>{if(Math.random()<drop.chance)S.inv[drop.id]=inv(drop.id)+1});
    if(Math.random()<Math.min(1,.5+.08*S.up.bin))S.inv.manure=inv('manure')+q;
    addXp('barn',3+Math.max(0,ANI.indexOf(species))*2);animal.at=Date.now();animal.d=aDur(species);animal.m=Math.max(0,(animal.m||50)-4);SFX.harvest();save();render();return true;
  }
  function breedSanctuaryAnimals(id,slot){
    const zone=api.migrate().zones[zoneFor(id).id],open=openSlot({...zone,id});
    const reserved=zone.animals.filter(a=>a.breedUntil&&a.breedUntil>Date.now()).length;
    if(!S.sanctuaries.built||!api.isUnlocked(id))return false;
    if(open<0||zone.animals.length+reserved>=api.capacity(id)){say('No space left in '+zoneFor(id).name+'.');SFX.err();return false}
    const adults=zone.animals.filter(animal=>!animal.baby&&!animal.breedUntil);
    const target=slot!=null?animalAt(zone,slot):null;
    const parents=target&&!target.baby&&!target.breedUntil?(adults.some(other=>other!==target&&other.t===target.t)?target:null):adults.find((animal,index,animals)=>animals.slice(index+1).some(other=>other.t===animal.t));
    if(!parents||inv('clover')<2)return false;
    const species=ANI[parents.t];S.inv.clover-=2;parents.breedUntil=Date.now()+30000;say('Breeding started for '+species.n+' (30s)...');SFX.coin();save();render();return true;
  }
  function buildSanctuary(){
    const s=api.migrate();if(s.built)return false;
    const st=api.buildStatus();
    if(!st.ok){say('You still need: '+st.rows.filter(r=>r.have<r.need).map(r=>r.label+' '+r.have+'/'+r.need).join(', ')+'.');SFX.err();return false}
    const b=api.buildCost;S.coins-=b.coins;Object.keys(b.wood).forEach(id=>{S.inv[id]=inv(id)-b.wood[id]});
    s.built=true;say('You built the barn! Your first animals can move in.');try{SFX.lvl()}catch(e){}save();render();return true;
  }
  const ui={menu:null};
  const foodLabel=item=>item===api.feed.medicine?'Healing Herb':nm(item);
  function addWater(zoneId){
    const s=api.migrate();if(!s.built)return false;
    const zone=s.zones[zoneFor(zoneId).id];
    zone.water=Math.min(8,(zone.water||0)+4);say('Water trough filled.');try{SFX.eat()}catch(e){}save();render();return true;
  }
  function feedAnimal(zoneId,slot,item){
    const s=api.migrate(),feed=api.feed;if(!s.built)return false;
    const zone=s.zones[zoneFor(zoneId).id],animal=animalAt(zone,slot);if(!animal||!feed.foods[item])return false;
    const sp=ANI[animal.t]||ANI[0],diet=(api.diets&&api.diets[sp.id])||[];
    if(!diet.includes(item)){say(sp.n+' does not eat '+foodLabel(item)+'.');SFX.err();return false}
    if(inv(item)<1){say('You have no '+foodLabel(item)+'.');SFX.err();return false}
    S.inv[item]=inv(item)-1;bst(animal);
    animal.f=Math.min(100,animal.f+feed.foods[item].sat);
    animal.m=Math.min(100,animal.m+Math.round(feed.foods[item].mood*1.5)+(item===diet[0]?30:0));
    animal.ea=Date.now();if(feed.foods[item].slow)animal.slowUntil=Date.now()+feed.foods[item].slow;if(animal.baby)animal.growFed=Math.min(2,(animal.growFed||0)+1);try{SFX.eat()}catch(e){}say('Fed '+sp.n+' with '+foodLabel(item)+'.');save();render();return true;
  }
  function dropFood(zoneId,item){
    const s=api.migrate(),feed=api.feed;if(!s.built)return false;
    const zone=s.zones[zoneFor(zoneId).id];
    if(!feed.foods[item]){say('Animals will not eat that.');SFX.err();return false}
    const diets=api.diets||{},accepted=zone.animals.some(a=>(diets[(ANI[a.t]||ANI[0]).id]||[]).includes(item));
    if(!accepted){say('No animal here eats '+foodLabel(item)+'.');SFX.err();return false}
    if(inv(item)<1){say('You have no '+foodLabel(item)+'.');SFX.err();return false}
    const trough=zone.trough||(zone.trough={}),total=Object.keys(trough).reduce((n,k)=>n+trough[k],0);
    if(total>=feed.troughCap){say('The trough is full.');SFX.err();return false}
    S.inv[item]=inv(item)-1;trough[item]=(trough[item]||0)+1;try{SFX.eat()}catch(e){}save();render();return true;
  }
  function cureAnimal(zoneId,slot){
    const zone=api.migrate().zones[zoneFor(zoneId).id],animal=animalAt(zone,slot),med=api.feed.medicine;if(!animal)return false;
    if(!animal.sick){say('That animal is not sick.');SFX.err();return false}
    if(inv(med)<1){say('You need a Healing Herb.');SFX.err();return false}
    S.inv[med]=inv(med)-1;animal.sick=false;animal.m=Math.min(100,(animal.m==null?50:animal.m)+15);
    try{SFX.win()}catch(e){}say('The '+(ANI[animal.t]||ANI[0]).n+' feels better.');save();render();return true;
  }
  function sellSanctuaryAnimal(zoneId,slot){
    const s=api.migrate(),zone=s.zones[zoneFor(zoneId).id],animal=animalAt(zone,slot);if(!animal)return false;
    const a=ANI[animal.t]||ANI[0];S.coins+=Math.floor(a.cost*.5);zone.animals.splice(zone.animals.indexOf(animal),1);
    ui.menu=null;s.selected=null;say('Sold the '+a.n+'.');SFX.coin();save();render();return true;
  }
  function collectAllSanctuary(){
    const s=api.migrate(),zone=s.zones[s.active];let n=0;
    zone.animals.filter(p=>aProg(bst(p))>=1).map(p=>p.slot).forEach(slot=>{if(collectSanctuaryAnimal(s.active,slot))n++});
    return n;
  }
  const petHold=new WeakMap();let petTimer=0,petXY=null,lastHeart=0;
  function petHandEl(){let el=document.getElementById('pet-hand');if(!el){el=document.createElement('div');el.id='pet-hand';el.textContent='\u270B';el.style.display='none';document.body.appendChild(el)}return el}
  function petTick(){const hand=petHandEl();const el=petXY&&document.elementFromPoint(petXY[0],petXY[1]),a=el&&el.closest?el.closest('.sanctuary-animal'):null;if(!a){hand.classList.remove('petting');return}
    const s=api.migrate(),zone=s.zones[s.active],slot=Number(a.dataset.slot),an=animalAt(zone,slot);if(!an){hand.classList.remove('petting');return}
    hand.classList.add('petting');bst(an);an.m=Math.min(100,(an.m==null?50:an.m)+1.2);if(an.f>0)an.at-=100;
    const wk=(window.__sanctuaryWalk||{})[s.active+'-'+slot];if(wk){wk.pauseUntil=Math.max(wk.pauseUntil||0,Date.now()+1200);wk.mv=false}a.classList.remove('moving');
    const ph=(petHold.get(an)||0)+200;if(ph>=1500){petHold.set(an,0);if(an.baby)an.growPet=Math.min(2,(an.growPet||0)+1)}else petHold.set(an,ph);
    const n=Date.now();if(n-lastHeart>600){lastHeart=n;const r=a.getBoundingClientRect(),hr=document.createElement('span');hr.className='pet-heart';hr.textContent='\u2665';hr.style.left=(r.x+r.width/2+Math.random()*16-8)+'px';hr.style.top=r.y+'px';document.body.appendChild(hr);setTimeout(()=>hr.remove(),900)}}
  function petStart(){if(petTimer)return;try{SFX.water()}catch(e){}petTick();petTimer=setInterval(petTick,200)}
  function petStop(){if(!petTimer)return;clearInterval(petTimer);petTimer=0;petHandEl().classList.remove('petting');save()}
  function setPetMode(on){ui.pet=on;ui.menu=null;api.migrate().selected=null;if(!on){petStop();petHandEl().style.display='none'}render()}
  document.addEventListener('pointerdown',e=>{if(!ui.pet)return;petXY=[e.clientX,e.clientY];const a=e.target.closest&&e.target.closest('.sanctuary-animal');if(a&&(e.button||0)===0){e.preventDefault();petStart()}},true);
  document.addEventListener('pointermove',e=>{if(!ui.pet)return;petXY=[e.clientX,e.clientY];const hand=petHandEl(),sc=document.getElementById('sanctuary-scene'),r=sc&&sc.getBoundingClientRect();const inside=!!r&&e.clientX>=r.left&&e.clientX<=r.right&&e.clientY>=r.top&&e.clientY<=r.bottom;hand.style.display=inside?'block':'none';hand.style.left=(e.clientX-14)+'px';hand.style.top=(e.clientY-20)+'px'});
  document.addEventListener('pointerup',petStop);document.addEventListener('pointercancel',petStop);
  document.addEventListener('keydown',e=>{if(e.key==='Escape'&&ui.pet)setPetMode(false)});
  function sanctuaryAction(kind){
    const s=api.migrate(),sel=ui.menu;if(!sel||sel.zone!==s.active)return false;
    const zone=s.zones[sel.zone],animal=animalAt(zone,sel.slot);if(!animal)return false;
    if(kind==='pet'){if(petA(bst(animal))&&animal.baby)animal.growPet=Math.min(2,(animal.growPet||0)+1);save();render();return true}
    if(kind==='breed'){ui.menu=null;const br=breedSanctuaryAnimals(sel.zone,sel.slot);if(!br){say('Breeding needs two matching adults, two Clover, and an empty sanctuary position.');SFX.err()}return br===true}
    if(kind==='sell')return sellSanctuaryAnimal(sel.zone,sel.slot);
    return false;
  }
  function tickSanctuaries(){
    if(!$('intro').hidden)return;
    const s=api.migrate(),feed=api.feed,now=Date.now();
    Object.keys(s.zones).forEach(id=>{
      const zone=s.zones[id],trough=zone.trough||{};
      zone.animals.slice().forEach(animal=>{
        bst(animal);
        if(!animal.sick&&animal.m<20&&Math.random()<.004)animal.sick=true;
        if(animal.sick){if(aProg(animal)<1)animal.at+=1000;animal.sk=(animal.sk||0)+1000}else animal.sk=0;
        if(animal.f<=0)animal.hs=(animal.hs||0)+1000;else{animal.hs=0;if(!animal.sick)animal.warned=false}
        if(!animal.warned&&(animal.hs>=SANCTUARY_DEATH.hungryWarnMs||animal.sk>=SANCTUARY_DEATH.sickDeathMs*.6)){
          animal.warned=true;say('\u26A0 '+(ANI[animal.t]||ANI[0]).n+' is in danger of dying! Feed or cure it.');
        }
        if(animal.hs>=SANCTUARY_DEATH.hungryDeathMs||animal.sk>=SANCTUARY_DEATH.sickDeathMs){
          const idx=zone.animals.indexOf(animal);if(idx>=0)zone.animals.splice(idx,1);
          say((ANI[animal.t]||ANI[0]).n+' died from neglect.');return;
        }
        if(animal.breedUntil&&now>=animal.breedUntil){
          delete animal.breedUntil;const slot=openSlot({id,animals:zone.animals});
          if(slot>=0){const sp=ANI[animal.t]||ANI[0];zone.animals.push({t:animal.t,at:now,d:aDur(sp),f:60,m:50,w:80,baby:true,growFed:0,growPet:0,slot});say('A baby '+sp.n+' joins '+zoneFor(id).name+'!')}
        }
        if(animal.baby){
          if((animal.growFed||0)>=2&&(animal.growPet||0)>=2){
            if(!animal.growAt)animal.growAt=now+60000;
            else if(now>=animal.growAt){animal.baby=false;delete animal.growAt;delete animal.growFed;delete animal.growPet;say((ANI[animal.t]||ANI[0]).n+' grew into an adult!')}
          }
        }
        if(animal.w==null)animal.w=80;
        if(animal.w<feed.eatBelow&&now-(animal.wa||0)>=feed.eatEvery*1000&&(zone.water||0)>0){
          zone.water--;animal.w=Math.min(100,animal.w+45);animal.wa=now;
        }
        animal.w=Math.max(0,animal.w-.25);
        if(animal.baby)animal.at+=1000;
        if(aProg(animal)>=1)return;
        if(animal.f<feed.eatBelow&&now-(animal.ea||0)>=feed.eatEvery*1000){
          const diet=(api.diets&&api.diets[(ANI[animal.t]||ANI[0]).id])||Object.keys(feed.foods);
          const food=diet.find(k=>trough[k]>0&&feed.foods[k]);
          if(food){trough[food]--;if(trough[food]<=0)delete trough[food];animal.f=Math.min(100,animal.f+feed.foods[food].sat);animal.m=Math.min(100,animal.m+Math.round(feed.foods[food].mood*1.5)+(food===diet[0]?30:0));animal.ea=now;if(feed.foods[food].slow)animal.slowUntil=now+feed.foods[food].slow;if(animal.baby)animal.growFed=Math.min(2,(animal.growFed||0)+1)}
        }
        const drain=(animal.slowUntil&&now<animal.slowUntil)?feed.drain*.45:feed.drain;
        if(animal.f>0)animal.f=Math.max(0,animal.f-drain);
        else{if(!animal.baby&&!(id==='meadow'&&(animal.sick||animal.fox)))animal.at+=1000;animal.m=Math.max(0,animal.m-.15)}
      });
    });
  }
  function renderSanctuaryScene(){
    const s=api.migrate(),id=s.active,meta=zoneFor(id),zone=s.zones[id],selected=s.selected||{};{const hi=ANI.findIndex(x=>x.id==='horse');Object.values(s.zones).forEach(z=>(z.animals||[]).forEach(q=>{if(hi>=0&&(ANI[q.t]||{}).id==='pig')q.t=hi}))}
    $('bgrid').hidden=true;
    const oldTabs=$('bsk').querySelector('.sanctuary-tabs');if(oldTabs)oldTabs.remove();
    const oldShopBar=$('bsk').querySelector('.sanctuary-shop-bar');if(oldShopBar)oldShopBar.remove();
    const bx=$('bx');
    $('barn').classList.toggle('sanctuary-unbuilt',!s.built);$('barn').classList.toggle('sanctuary-on',!!s.built);
    if(!s.built){
      const st=api.buildStatus();
      host.html='<div id="sanctuary-build"><h3>Build your barn</h3><p>Raise a barn before animals can move in. Gather the materials and reach the farming level.</p><ul>'+st.rows.map(r=>'<li class="'+(r.have>=r.need?'ok':'no')+'"><span>'+(r.have>=r.need?'\u2713':'\u2717')+'</span><b>'+r.label+(r.have<r.need&&r.hint?' <small>'+r.hint+'</small>':'')+'</b><em>'+r.have+' / '+r.need+'</em></li>').join('')+'</ul><button class="btn" data-sanctuary-build '+(st.ok?'':'aria-disabled="true"')+'>Build barn</button></div>';
      $('aseeds').innerHTML='';if(bx)bx.hidden=true;return;
    }
    if(bx)bx.hidden=true;
    $('bsk').insertAdjacentHTML('beforeend','<div class="sanctuary-tabs">'+Object.values(SANCTUARY_ZONES).map(z=>'<button class="btn '+(z.id===id?'':'alt')+'" data-sanctuary="'+z.id+'" '+(api.isUnlocked(z.id)?'':'aria-disabled="true"')+'>'+z.name+(api.isUnlocked(z.id)?'':' · Lv '+z.unlockLevel)+'</button>').join('')+'</div><div class="sanctuary-shop-bar"><button class="btn alt" data-sanctuary-shop-toggle>\u{1F6D2} Buy Animals</button></div>');
    const Y=v=>(v*.84).toFixed(1),feedOf=p=>p.f==null?60:p.f,tr=zone.trough||{},trN=Object.keys(tr).reduce((n,k)=>n+tr[k],0),readyN=zone.animals.filter(p=>aProg(p)>=1).length;
    const menuAnimal=ui.menu&&ui.menu.zone===id?animalAt(zone,ui.menu.slot):null,menuPos=menuAnimal&&meta.positions[ui.menu.slot];
    const menuDiet=menuAnimal?((api.diets&&api.diets[(ANI[menuAnimal.t]||ANI[0]).id])||[]):[];
    const menuX=menuPos?Math.max(18,Math.min(82,menuPos.x)):50;
    const babyInfo=menuAnimal&&menuAnimal.baby?'<br>\u{1F331} Grow: '+(menuAnimal.growAt?'\u23F1 '+Math.max(0,Math.ceil((menuAnimal.growAt-Date.now())/1000))+'s \u00b7 ':'')+'\u{1F33E} '+(menuAnimal.growFed||0)+'/2 \u00b7 \u2665 '+(menuAnimal.growPet||0)+'/2'+(menuAnimal.growAt?'':' (then 60s)'):'';
    const menuHtml=menuAnimal&&menuPos?'<div class="sanctuary-menu'+(Y(menuPos.y)>38?' up':'')+'" style="left:'+menuX+'%;top:'+Y(menuPos.y)+'%"><b>'+(ANI[menuAnimal.t]||ANI[0]).n+(menuAnimal.baby?' (baby)':'')+'</b>'+(menuDiet.length?'Eats: '+menuDiet.map((d,i)=>{const m=MATS[d]||{};return (i===0?'\u2605 ':'')+icon(m.ic||d,m.col)+foodLabel(d)}).join(', '):'')+babyInfo+(menuAnimal.sick?'<br>\u{1F912} Sick: drop a Healing Herb on it':'')+'<div class="row"><button class="btn alt" data-sanctuary-act="pet">\u2665 Pet</button><button class="btn alt" data-sanctuary-act="breed">\u{1F423} Breed</button><button class="btn alt" data-sanctuary-act="sell">\u{1F4B0} Sell '+Math.floor((ANI[menuAnimal.t]||ANI[0]).cost*.5)+'</button></div></div>':'';
    const acceptedFoods=new Set(meta.species.flatMap(sp=>(api.diets&&api.diets[sp])||[]));
    const pantryItems=[...new Set(['hay','clover','corn','meat'].filter(k=>acceptedFoods.has(k)).concat([...acceptedFoods].filter(k=>api.feed.foods[k]&&inv(k)>0),api.feed.medicine))];
    const pantry='<div class="sanctuary-pantry"><b>Warehouse <span title="Drag food onto the trough, or a Healing Herb onto a sick animal" style="display:inline-block;width:15px;height:15px;line-height:15px;text-align:center;border-radius:50%;background:#ffffff24;cursor:help;font-size:10px;margin-left:4px">?</span></b>'+pantryItems.map(item=>{const m=MATS[item]||{};return '<button class="pantry-chip" data-item="'+item+'" data-n="'+inv(item)+'">'+icon(m.ic||item,m.col)+'<span>'+foodLabel(item)+' \u00d7'+inv(item)+'</span></button>'}).join('')+'</div>';
    const breeding=zone.animals.filter(p=>p.breedUntil&&p.breedUntil>Date.now());
    const breedBox=breeding.length?'<div class="sanctuary-breed-box">\u{1F423} Breeding: '+breeding.map(p=>(ANI[p.t]||ANI[0]).n+' '+Math.ceil((p.breedUntil-Date.now())/1000)+'s').join(', ')+'</div>':'';
    const walkPos=window.__sanctuaryWalk||(window.__sanctuaryWalk={});
    host.html='<div id="sanctuary-scene" class="'+id+(ui.pet?' pet-mode':'')+'" aria-label="'+meta.name+' sanctuary">'+((readyN>=2||zone.animals.length>=1)?'<div class="sanctuary-bar">'+(readyN>=2?'<button class="btn alt" data-sanctuary-collect-all>Collect ready \u00b7 '+readyN+'</button>':'')+(zone.animals.length>=1?'<button class="btn alt'+(ui.pet?' pet-on':'')+'" data-sanctuary-pet-mode>\u270B Pet'+(ui.pet?' \u00b7 on':'')+'</button>':'')+'</div>':'')+meta.positions.slice(0,api.capacity(id)).map((pos,slot)=>{const p=animalAt(zone,slot);if(!p)return '<span class="sanctuary-empty" style="left:'+pos.x+'%;top:'+Y(pos.y)+'%" aria-hidden="true"></span>';const a=ANI[p.t]||ANI[0],ready=aProg(p)>=1,chosen=selected.zone===id&&selected.slot===slot,f=feedOf(p),m=p.m==null?50:p.m,w=p.w==null?80:p.w,rem=Math.max(0,Math.ceil(((p.at||Date.now())+(p.d||30)*1000-Date.now())/1000)),bub=p.sick?'\u{1F912}':f<=0?'\u{1F33E}':ready?'\u2728':m<25?'\u{1F494}':p.baby?'\u{1F423}':'';return '<button class="sanctuary-animal '+(chosen?'on':'')+(p.baby?' baby':'')+(isEating(p,id+'-'+slot,Date.now())?' eating':'')+'" data-animal-id="'+id+'-'+slot+'" data-slot="'+slot+'" data-species="'+a.id+'" style="left:'+pos.x+'%;top:'+Y(pos.y)+'%" aria-label="'+a.n+'">'+(bub?'<span class="sanctuary-bubble">'+bub+'</span>':'')+(['chicken', 'cow', 'duck', 'goat', 'horse', 'donkey', 'rabbit', 'sheep'].includes(a.id)?'<span class="ic wk-i"></span><span class="ic wk-a"></span><span class="ic wk-bi"></span><span class="ic wk-ba"></span><span class="ic wk-be"></span><span class="ic wk-ae"></span>':'')+mon(ANIART[a.id]||ANIART.chicken,'ic')+'<small>'+a.n+(p.baby?' \u00b7 Baby \u00b7 '+(p.growAt?Math.max(0,Math.ceil((p.growAt-Date.now())/1000)):60)+'s':(ready?' \u00b7 Collect':' \u00b7 '+rem+'s'))+(f<=0?' \u00b7 Hungry':'')+(p.sick?' \u{1F912}':'')+'</small><span class="sanctuary-stats"><span class="sanctuary-stat">\u2665<span class="sanctuary-hp'+(m<25?' low':'')+'"><i style="width:'+Math.round(m)+'%"></i></span><span>'+Math.round(m)+'%</span></span><span class="sanctuary-stat">\u{1F33E}<span class="sanctuary-fed'+(f<=0?' low':'')+'"><i style="width:'+Math.round(f)+'%"></i></span><span>'+Math.round(f)+'%</span></span><span class="sanctuary-stat">\u{1F4A7}<span class="sanctuary-wat'+(w<25?' low':'')+'"><i style="width:'+Math.round(w)+'%"></i></span><span>'+Math.round(w)+'%</span></span></span></button>'}).join('')+menuHtml+breedBox+'<div class="sanctuary-feeder" data-feeder="'+id+'" style="position:absolute;left:10px;bottom:10px;top:auto;right:auto;transform:none;width:190px;height:auto;padding:7px 10px;border:3px solid #241a35;border-radius:12px;background:linear-gradient(180deg,#9c6231,#6b3f1b);color:#fff7e6;box-shadow:inset 0 3px 0 #c6864288,0 4px 10px #0005;z-index:5"><b style="display:block;font-size:12px;margin-bottom:2px">\u{1F963} Feed trough \u00b7 '+trN+'/'+api.feed.troughCap+'</b><span style="font-size:11px;opacity:.92">'+(trN?Object.keys(tr).map(k=>nm(k)+' \u00d7'+tr[k]).join(', '):'Drop food here')+'</span></div><button class="sanctuary-water" data-sanctuary-water="'+id+'" style="position:absolute;left:208px;bottom:10px;top:auto;right:auto;transform:none;width:auto;z-index:4">\u{1F4A7} Water '+(zone.water||0)+'/8</button>'+pantry+'</div>';
    zone.animals.forEach(p=>{const wk=walkPos[id+'-'+p.slot];if(!wk)return;const el=document.querySelector('[data-animal-id="'+id+'-'+p.slot+'"]');if(el){el.style.left=wk.x.toFixed(2)+'%';el.style.top=Y(wk.y)+'%';if(wk.mv)el.classList.add('moving');if(wk.fl)el.classList.add('face-l')}});placeMenu();
    const full=openSlot(zone)<0;
    const BUY_ICONS={"cow": "{{BLOB:b0600.webp}}", "pig": "{{BLOB:b0601.webp}}", "sheep": "{{BLOB:b0602.webp}}", "goat": "{{BLOB:b0603.webp}}", "horse": "{{BLOB:b0604.webp}}", "donkey": "{{BLOB:b0605.webp}}", "duck": "{{BLOB:b0606.webp}}", "chicken": "{{BLOB:b0607.webp}}", "rabbit": "{{BLOB:b0608.webp}}","horse":"{{BLOB:b0609.webp}}","donkey":"{{BLOB:b0610.webp}}"};const buyIcon=a=>BUY_ICONS[a.id]?'<img class="ic" src="'+BUY_ICONS[a.id]+'" alt="'+a.n+'">':mon(ANIART[a.id]||ANIART.chicken,'ic');
    $('aseeds').innerHTML=meta.species.map(animalId=>{const index=ANI.findIndex(a=>a.id===animalId),a=ANI[index];return '<button class="seed sanctuary-buy" data-sanctuary-buy="'+index+'" '+(full?'disabled':'')+'>'+buyIcon(a)+'<div>'+a.n+'</div><span>'+icon('coin')+S.coins+' / '+a.cost+'</span></button>'}).join('');
  }
  const baseRender=render;render=function(){baseRender();if(S.tab==='barn')renderSanctuaryScene()};
  $('barn').addEventListener('click',event=>{
    const shopBtn=event.target.closest('[data-sanctuary-shop-toggle]');if(shopBtn){const as=$('aseeds');as.style.top=(shopBtn.offsetTop+shopBtn.offsetHeight+4)+'px';as.style.left=shopBtn.offsetLeft+'px';as.classList.toggle('open');return}
    if(event.target.closest('[data-sanctuary-water]')){addWater(event.target.closest('[data-sanctuary-water]').dataset.sanctuaryWater);return}
    if(event.target.closest('[data-sanctuary-build]')){buildSanctuary();return}
    const tab=event.target.closest('[data-sanctuary]');
    if(tab){const id=tab.dataset.sanctuary;if(!api.isUnlocked(id)){say(zoneFor(id).name+' unlocks at Husbandry level '+zoneFor(id).unlockLevel+'.');SFX.err();return}api.migrate().active=id;api.migrate().selected=null;save();render();return}
    const buy=event.target.closest('[data-sanctuary-buy]');if(buy){buySanctuaryAnimal(Number(buy.dataset.sanctuaryBuy));$('aseeds').classList.remove('open');return}
    const act=event.target.closest('[data-sanctuary-act]');if(act){sanctuaryAction(act.dataset.sanctuaryAct);return}
    if(event.target.closest('[data-sanctuary-collect-all]')){collectAllSanctuary();return}if(event.target.closest('[data-sanctuary-pet-mode]')){setPetMode(!ui.pet);return}
    const button=event.target.closest('[data-animal-id]');if(ui.pet&&button)return;
    if(!button){if(event.target.closest('.sanctuary-menu'))return;const s0=api.migrate();if(ui.menu||s0.selected){ui.menu=null;s0.selected=null;render()}return}
    const zone=activeZone(),slot=Number(button.dataset.slot);if(!selectSanctuary(zone,slot))return;
    const animal=animalAt(zone,slot);
    if(aProg(animal)>=1){ui.menu=null;collectSanctuaryAnimal(zone.id,slot)}
    else{ui.menu=ui.menu&&ui.menu.zone===zone.id&&ui.menu.slot===slot?null:{zone:zone.id,slot};save();render()}
  });
  /* Drag and drop: food from the Feed store onto the trough, a Healing Herb onto a sick animal (tap a food chip = one portion). */
  let drag=null;
  const under=(x,y,sel)=>{const el=document.elementFromPoint(x,y);return el&&el.closest?el.closest(sel):null};
  host.addEventListener('pointerdown',e=>{
    const chip=e.target.closest('.pantry-chip');if(!chip||(e.button||0)!==0)return;
    const item=chip.dataset.item;
    if(inv(item)<1){say('You have no '+foodLabel(item)+'.');SFX.err();return}
    e.preventDefault();
    const ghost=document.createElement('div');ghost.className='pantry-ghost';const ic=chip.querySelector('.ic,img,svg');if(ic){const c=ic.cloneNode(true);c.style.width='32px';c.style.height='32px';c.style.display='block';ghost.appendChild(c);}else{ghost.textContent=foodLabel(item);}
    ghost.style.left=e.clientX+'px';ghost.style.top=e.clientY+'px';document.body.appendChild(ghost);
    drag={item,ghost,x:e.clientX,y:e.clientY,moved:false};
  });
  document.addEventListener('pointermove',e=>{
    if(!drag)return;
    drag.ghost.style.left=e.clientX+'px';drag.ghost.style.top=e.clientY+'px';
    if(Math.abs(e.clientX-drag.x)+Math.abs(e.clientY-drag.y)>6)drag.moved=true;
    document.querySelectorAll('.sanctuary-feeder.over').forEach(n=>n.classList.remove('over'));
    const f=under(e.clientX,e.clientY,'[data-feeder]');if(f&&drag.item!==api.feed.medicine)f.classList.add('over');
  });
  const endDrag=e=>{
    if(!drag)return;const d=drag;drag=null;d.ghost.remove();
    document.querySelectorAll('.sanctuary-feeder.over').forEach(n=>n.classList.remove('over'));
    if(e.type==='pointercancel')return;
    const isMed=d.item===api.feed.medicine;
    if(!d.moved){if(isMed)say('Drag the Healing Herb onto a sick animal.');else dropFood(api.migrate().active,d.item);return}
    const feeder=under(e.clientX,e.clientY,'[data-feeder]'),animalEl=under(e.clientX,e.clientY,'[data-animal-id]');
    if(feeder&&(!isMed||api.feed.foods[d.item])){dropFood(feeder.dataset.feeder,d.item);return}
    if(animalEl){const sl=Number(animalEl.dataset.slot),an=animalAt(activeZone(),sl);if(isMed&&an&&an.sick){cureAnimal(api.migrate().active,sl);return}if(api.feed.foods[d.item]){feedAnimal(api.migrate().active,sl,d.item);return}if(isMed){cureAnimal(api.migrate().active,sl);return}}
    say(isMed?'Drop the Healing Herb on a sick animal.':'Drop food on the feed trough.');SFX.err();
  };
  document.addEventListener('click',e=>{const as=$('aseeds');if(as&&as.classList.contains('open')&&!e.target.closest('#aseeds')&&!e.target.closest('[data-sanctuary-shop-toggle]'))as.classList.remove('open')});
  document.addEventListener('click',e=>{if(e.target.closest&&e.target.closest('#barn'))return;try{const s0=api.migrate();if(s0&&s0.selected)s0.selected=null}catch(_){}});document.addEventListener('pointerup',endDrag);document.addEventListener('pointercancel',endDrag);
  api.select=selectSanctuary;api.build=buildSanctuary;api.buy=buySanctuaryAnimal;api.collect=collectSanctuaryAnimal;api.breed=breedSanctuaryAnimals;api.dropFood=dropFood;api.addWater=addWater;api.cure=cureAnimal;api.sell=sellSanctuaryAnimal;api.collectAll=collectAllSanctuary;api.menu=()=>ui.menu;api.tick=tickSanctuaries;api.activeZone=activeZone;api.render=renderSanctuaryScene;
  setInterval(tickSanctuaries,1000);
  setInterval(()=>{
    if(S.tab!=='barn'||!$('intro').hidden||document.hidden)return;
    const s=api.migrate();if(!s.built)return;
    const id=s.active,zone=s.zones[id],meta=zoneFor(id),walkPos=window.__sanctuaryWalk||(window.__sanctuaryWalk={}),tr=zone.trough||{},now=Date.now();
    zone.animals.forEach(p=>{
      const key=id+'-'+p.slot,pos=meta.positions[p.slot];if(!pos)return;
      const wk=walkPos[key]||(walkPos[key]={x:pos.x,y:pos.y,tx:Math.max(12,Math.min(88,pos.x+(Math.random()<.5?-1:1)*(4+Math.random()*4))),ty:Math.max(18,Math.min(72,pos.y+(Math.random()<.5?-1:1)*(3+Math.random()*3))),hx:pos.x,hy:pos.y,pauseUntil:0});
      {const eat=isEating(p,key,now),e2=document.querySelector('[data-animal-id="'+key+'"]');if(e2)e2.classList.toggle('eating',eat);if(eat){wk.mv=false;if(e2)e2.classList.remove('moving');return}}if(wk.pauseUntil&&now<wk.pauseUntil)return;
      const diet=(api.diets&&api.diets[(ANI[p.t]||ANI[0]).id])||[];
      const hasFood=diet.some(k=>tr[k]>0);
      if((p.f==null?60:p.f)<api.feed.eatBelow&&hasFood){wk.tx=50;wk.ty=76}
      else if(Math.hypot(wk.tx-wk.x,wk.ty-wk.y)<1.2){{const base=2000+Math.random()*3000;wk.eatFrom=wk.eatTo=0;if(Math.random()<.55){const em=p.baby?EAT_MS:AEAT_MS,lead=Math.random()<.5?0:500+Math.random()*1000;wk.eatFrom=now+lead;wk.eatTo=wk.eatFrom+em;wk.pauseUntil=Math.max(now+base,wk.eatTo+300+Math.random()*1200)}else wk.pauseUntil=now+base}wk.mv=false;{const e0=document.querySelector('[data-animal-id="'+key+'"]');if(e0)e0.classList.remove('moving')}wk.tx=Math.max(12,Math.min(88,wk.hx+(Math.random()-.5)*14));wk.ty=Math.max(18,Math.min(72,wk.hy+(Math.random()-.5)*12));return}
      const prevX=wk.x,prevY=wk.y,dx=wk.tx-wk.x,dy=wk.ty-wk.y,dist=Math.hypot(dx,dy);
      if(dist>.2){const step=Math.min(dist,1.5);wk.x+=dx/dist*step;wk.y+=dy/dist*step}
      zone.animals.forEach(o=>{if(o.slot===p.slot)return;const ok=walkPos[id+'-'+o.slot];if(!ok)return;const sx=wk.x-ok.x,sy=wk.y-ok.y,sd=Math.hypot(sx,sy);if(sd>0&&sd<9){const push=(9-sd)*.5;wk.x=Math.max(12,Math.min(88,wk.x+sx/sd*push));wk.y=Math.max(18,Math.min(72,wk.y+sy/sd*push))}});
      const moved=Math.hypot(wk.x-prevX,wk.y-prevY);
      if(dist>.2&&moved<.25){wk.mv=false;wk.pauseUntil=now+800+Math.random()*800;wk.tx=Math.max(12,Math.min(88,wk.hx+(Math.random()-.5)*14));wk.ty=Math.max(18,Math.min(72,wk.hy+(Math.random()-.5)*12))}else{wk.mv=moved>=.25}
      const el=document.querySelector('[data-animal-id="'+key+'"]');
      if(el){el.style.left=wk.x.toFixed(2)+'%';el.style.top=(wk.y*.76).toFixed(1)+'%';el.classList.toggle('moving',wk.mv);if(dx<-.4)wk.fl=true;else if(dx>.4)wk.fl=false;el.classList.toggle('face-l',!!wk.fl);placeMenu()}
    });
  },400);
})();
