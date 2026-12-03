  /* Repaint mine view with cave cards, a cinematic cavern, and polished, clickable mineral tiles. */
  const mineWalk=(done)=>{const scene=document.querySelector('#pane');if(!scene){done();return}scene.classList.add('mine-walk-out');try{mineStepSound()}catch(_){}setTimeout(()=>{scene.classList.remove('mine-walk-out');done();},720)};
 window.__mineImpact=(el,breaks)=>{const scene=el.closest('.rpg-mine-scene');if(!scene)return;scene.classList.remove('mine-hit','mine-break');void scene.offsetWidth;scene.classList.add(breaks?'mine-break':'mine-hit');const box=el.getBoundingClientRect();for(let i=0;i<(breaks?18:9);i++){const q=document.createElement('i');q.className='mine-spark';q.style.left=(box.left+box.width/2)+'px';q.style.top=(box.top+box.height*.48)+'px';q.style.setProperty('--sx',(Math.random()*130-65)+'px');q.style.setProperty('--sy',(Math.random()*-100-12)+'px');q.style.setProperty('--h',(35+Math.random()*35)+'deg');document.body.appendChild(q);setTimeout(()=>q.remove(),650)}};
 const mineAudio=()=>RA.ready();
 const mineClink=(broken)=>{const c=mineAudio();if(!c)return;const t=c.currentTime,o=c.createOscillator(),g=c.createGain();o.type='triangle';o.frequency.setValueAtTime(broken?760:390,t);o.frequency.exponentialRampToValueAtTime(broken?190:125,t+.12);g.gain.setValueAtTime(.0001,t);g.gain.exponentialRampToValueAtTime(.12,t+.008);g.gain.exponentialRampToValueAtTime(.0001,t+.19);o.connect(g).connect(RA.out());o.start(t);o.stop(t+.2);const n=c.createBufferSource(),b=c.createBuffer(1,c.sampleRate*.12,c.sampleRate),d=b.getChannelData(0);for(let i=0;i<d.length;i++)d[i]=(Math.random()*2-1)*Math.pow(1-i/d.length,3);n.buffer=b;const f=c.createBiquadFilter(),ng=c.createGain();f.type='highpass';f.frequency.value=broken?1200:650;ng.gain.value=.055;n.connect(f).connect(ng).connect(RA.out());n.start(t)};
 const mineStepSound=()=>{const c=mineAudio();if(!c)return;const t=c.currentTime,o=c.createOscillator(),g=c.createGain();o.type='sine';o.frequency.setValueAtTime(115,t);o.frequency.exponentialRampToValueAtTime(65,t+.18);g.gain.setValueAtTime(.0001,t);g.gain.exponentialRampToValueAtTime(.07,t+.02);g.gain.exponentialRampToValueAtTime(.0001,t+.22);o.connect(g).connect(RA.out());o.start(t);o.stop(t+.23)};
 VIEWS.mine=function(){
    mineEnsure();
    const zi=Math.min(Math.max(0,S.mz||0),caveDefs.length-1),z=caveDefs[zi];
    const caveCards=caveDefs.map((c,i)=>!mineLevelOK(i)?'':'<button class="rpg-cave-card '+(i===zi?'on':'')+'" data-x="mz" data-i="'+i+'" style="--cave-hue:'+c.hue+'deg;--cave-tint:'+c.tint+'" '+(mineLevelOK(i)?'':'disabled')+'><b>'+(mineLevelOK(i)?c.n:'🔒 '+c.n)+'</b><small>'+(mineLevelOK(i)?'Mining Lv '+c.l+'+':'Requires Mining Lv '+c.l)+'</small><span class="rpg-cave-metals">'+caveDefs[i].metals.map(id=>gIcon(id,'ic')).join('')+'</span></button>').join('');
    const tiles=mgrid.map((t,i)=>{
      const mined=t.hp<=0;
      const id=t.c.startsWith('ore')?ORES[+t.c.slice(3)].id:t.c==='stone'?null:t.c==='gem'?'agem':t.c;
      const kind=t.rarity==='epic'||t.rarity==='legendary'?'rare':t.c.startsWith('ore')?'ore':t.c==='stone'?'stone':'special';
      return '<button class="rpg-minetile '+(mined?'rpg-mined':'')+(t.vein?' v4vein':'')+'" data-x="mt" data-i="'+i+'" data-kind="'+kind+'" style="--cr:'+(mined?0:(1-Math.max(0,t.hp)/t.max).toFixed(2))+'" '+(mined?'disabled':'')+' title="'+(id?nm(id):'Rock')+' · '+(mined?'Mined':Math.max(1,t.hp)+' durability')+'">'+(id?gIcon(id,'ic'):icon('stone','#858b97','ic'))+(mined?'':'<span class="rpg-tile-hp"><i style="width:'+Math.max(0,t.hp/t.max*100)+'%"></i></span>')+'</button>';
    }).join('');
    
    return skillBar('mine')+'<div class="ttl">Choose your mine</div><div class="rpg-cave-picker">'+caveCards+'</div>'+(window.V4&&V4.nextMine?V4.nextMine():'')+'<div class="rpg-mine-scene" style="--mine-hue:'+z.hue+'deg;--mine-tint:'+z.tint+'"><div class="rpg-mine-art"></div><div class="rpg-mine-heading"><div><b>⛏ '+z.n+'</b><small>'+z.desc+'</small></div><span class="rpg-mine-floor">FLOOR '+S.mf+'</span></div><div class="rpg-mine-readout"><span>Mining power <b>'+item('p').pw+'</b></span><span>Dig chance <b>'+Math.round(digChance()*100)+'%</b></span><span>Veins: <b>'+z.metals.map(nm).join(' · ')+'</b></span></div><div class="rpg-mine-grid">'+tiles+'</div><div class="rpg-mine-tools"><button class="btn '+(S.mmode==='pick'?'':'alt')+'" data-x="mm" data-i="pick">⛏ Pickaxe</button><button class="btn '+(S.mmode==='blast'?'':'alt')+'" data-x="mm" data-i="blast">💥 Blast · Coal ×'+inv('coal')+'</button></div><p class="rpg-mine-help">Your cave floors are saved: switching shafts never resets them. Every strike has a chance to dig up an extra resource. Break every tile to descend. Harder caves contain less common copper and iron, but increase the chance of silver, gold, mithril, crystals, obsidian and legendary starstone.</p></div>';
  };

  /* Re-render only after the chosen cave/mining mode/tile event has been handled by its original listeners. */
  const oldCatchFish=catchFish;
  catchFish=function(key){
    const fish=school.find(x=>x.id===key);
    if(fish&&fish.el){fish.el.classList.add('rpg-caught');fish.el.setAttribute('aria-label','Caught '+fish.f.n);}
    return oldCatchFish(key);
  };

  if(typeof render==='function')render();
  window.__rpgGameEnhancementsReady=true;
})();
