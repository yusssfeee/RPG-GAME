  /* Replace the old road glyph with a clickable adventure panorama, preserving all dungeon flows. */
  const oldFightView=VIEWS.fight;
  VIEWS.fight=function(){
    if(fight)return oldFightView();
    if(S.dg)return oldFightView();
    const list=DG.filter(d=>L('combat')>=d.l).map(d=>'<button class="rec rpg-dungeon-row" data-a="dgin" data-i="'+d.id+'">'+mon((FOES.find(f=>f.n===d.final)||FOES[0]).a,'ic')+'<div><b>'+d.n+'</b><small>Recommended combat level '+d.l+'+. '+DGR.length+' rooms, elite foes, a boss and a treasure chest.</small><small>Cleared ×'+(S.clears[d.id]||0)+'</small></div><span class="tag">Enter</span></button>').join('');
    return skillBar('combat')+'<div class="stage s-road rpg-road-stage" id="stg">'+bg('road')+'<div class="rpg-road-shade"></div><div class="rpg-road-badge">✦ EXPLORE · FIGHT · GROW ✦</div><div class="rpg-road-content"><div class="rpg-road-kicker">The world is calling</div><h2>Beyond the Old Road</h2><p>Follow the winding trail through wild valleys, forgotten ruins and dangerous places. Every step can reveal treasure — or a monster.</p><button class="btn" data-a="explore">Begin the journey ↗</button></div></div><div class="ttl">Choose a dungeon</div>'+(list?'<div class="col">'+list+'</div>':'<p class="h">Wander the road to grow stronger. Dungeons unlock as your Combat level rises.</p>')+hud(false);
  };

  /* Fishing becomes a proper riverside minigame with specific fish silhouettes and natural bobbing. */
  VIEWS.fish=function(){
    school=[];combo=0;spawnT=0;
    const idx=Math.min(Math.max(0,S.fz||0),ZF.length-1),z=ZF[idx];
    const labels=['Pond','Mountain River','Open Sea','Abyssal Trench'];
    const desc=['Small fish gather near the reeds.','Fast river fish dart around the dock.','Heavier sea fish swim in broader arcs.','Rare deepwater creatures glow below the surface.'];
    const zones='<div class="rpg-water-zones">'+ZF.map((q,i)=>'<button class="rpg-water-zone '+(idx===i?'on':'')+'" data-x="fz" data-i="'+i+'" '+(L('fish')>=q[1]?'':'disabled')+'>'+icon(['fish','river','shark','kraken'][i],['#8fd9ec','#5ab8d1','#8cb5e6','#b28bff'][i])+'<b>'+labels[i]+'</b><small>'+(L('fish')>=q[1]?'Fish Lv '+q[1]+'+':'Unlock at Lv '+q[1])+'</small></button>').join('')+'</div>';
    const names=poolFish().slice(0,4).map(f=>'<span class="rpg-fish-loot">'+fIcon(f,'ic')+' '+f.n+'</span>').join('');
    return '<div id="fskill">'+skillBar('fish')+'</div>'+zones+'<div class="stage s-fish rpg-fish-stage rpg-water-'+idx+'" id="stg" style="--rpg-water-hue:'+z[3]+'deg;--rpg-water-bright:'+z[4]+'">'+bg('fish').replace('rpg-water-bg','rpg-water-bg rpg-biome-'+idx)+'<div class="rpg-fish-atmosphere"></div><div class="rpg-fish-title"><span>🎣 '+labels[idx]+' fishing grounds</span><span>Fishing Lv '+L('fish')+'</span></div><div id="lake"></div><div class="rpg-fish-hint"><b>Watch the water</b><br>Tap a fish while it swims through the lake. Chain quick catches to build a combo.<br>'+names+'</div><div id="combo">Combo ×0</div></div>';
  };
  spawnFish=function(){
    const lk=$('lake');if(!lk||S.tab!=='fish')return;
    const available=poolFish();if(!available.length)return;
    const f=available[Math.floor(Math.pow(Math.random(),.62/(1+.25*S.up.lure))*available.length)];
    const w=lk.clientWidth||360,dir=Math.random()<.5?1:-1;
    const b=document.createElement('button');b.className='swim rpg-swimmer';b.dataset.a='catch';b.dataset.i=f.id+':'+Math.random().toString(36).slice(2,7);
    const sz=Math.min(94,68+S.up.rod*3.5+Math.max(0,f.l-1)*.65);b.style.width=b.style.height=sz+'px';
    const top=52+Math.random()*24;b.style.top=top+'%';b.style.animationDelay=(-Math.random()*1.2)+'s';b.setAttribute('aria-label','Catch '+f.n);b.title=f.n;
    b.innerHTML=fIcon(f,'fish-art');
    const s={f,id:b.dataset.i,x:dir>0?-sz-16:w+16,v:dir*(54+f.l*7+Math.random()*28),el:b,dir,baseTop:top,phase:Math.random()*Math.PI*2,sz,amp:1.8+Math.random()*2.4};
    lk.appendChild(b);school.push(s);startFishMotion();
  };
  /* Separate animation layer gives fish a smooth swimming bob while the existing game loop handles horizontal travel. */
  let fishRaf=0;
  function startFishMotion(){if(!fishRaf&&school.length&&!document.hidden&&S.tab==='fish')fishRaf=requestAnimationFrame(fishMotion)}
  function fishMotion(t){
    if(!school.length||document.hidden||S.tab!=='fish'){fishRaf=0;return}
    for(const f of school){if(f.el&&f.el.isConnected){f.el.style.top=(f.baseTop+Math.sin(t*.0023+f.phase)*f.amp+Math.sin(t*.0041+f.phase)*.7)+'%';f.el.style.setProperty('--rpg-swim-tilt',(Math.sin(t*.002+f.phase)*2)+'deg');}}
    fishRaf=requestAnimationFrame(fishMotion);
  }
  document.addEventListener('visibilitychange',()=>{if(!document.hidden)startFishMotion()});

  const digChance=()=>Math.min(.4,.07+.004*L('mine')+.02*S.up.lantern);
  window.__mineDig=function(){
    if(Math.random()>digChance())return;
    const c=caveDefs[S.mz],r=Math.random();let id;
    if(r<.6)id=ORES[weightedOre(c.weights)].id;
    else if(r<.93)id=c.special==='starstone'?'obsidian':c.special;
    else id=(r<.97&&c.gem>=.014)?'agem':'coal';
    const q=Math.random()<.004*L('mine')+.06*S.up.lantern?2:1;
    S.inv[id]=inv(id)+q;addXp('mine',3);
    toast('Dug up <b>'+q+' '+nm(id)+'</b>','bonus',rar(id)[1]);say('Your strike dug up '+q+' '+nm(id)+'!');
  };
