/* ---------- smithing: smelter and deeper tiers ---------- */
const RB=[['cbar',1,2,[['copper',2]]],['ibar',3,5,[['iron',2],['coal',1]]],['sbar',6,10,[['silver',2],['coal',1]]],['gbar',7,20,[['gold',2],['coal',2]]],['mbar',10,40,[['mithril',2],['coal',2]]],['steel',12,60,[['ibar',2],['coal',3]]],['obsal',15,90,[['obsidian',3],['mbar',1]]],['starsteel',19,200,[['starstone',1],['mbar',2],['essence',1]]]].map(r=>[r[0],0,r[1],r[2],r[3]]);
IT.push(W('w_steel','Steel Sword','sword',2,30,.8,22,12,500,[['steel',6]]),A('a_steel','Steel Plate','plate',2,34,66,44,12,600,[['steel',10],['hide',4]]),K('p_steel','Steel Pick',2,4,12,300,[['steel',5],['handle_hard',1]]),
 W('w_obs','Obsidian Cleaver','great',10,48,.85,26,15,900,[['obsal',6],['coal',6]]),A('a_obs','Obsidian Armor','plate',10,42,84,56,15,1200,[['obsal',10],['hide',5]]),K('p_obs','Obsidian Pick',10,4.5,15,800,[['obsal',5],['handle_heart',1]]),
 W('w_star','Starsteel Edge','katana',3,68,.7,30,19,2200,[['starsteel',6],['scale',4]]),A('a_star','Starsteel Aegis','plate',3,54,110,80,19,2600,[['starsteel',10],['scale',6]]),K('p_star','Starsteel Pick',3,5,19,1500,[['starsteel',6],['handle_heart',1]]));
const craftSec=lv=>Math.min(120,Math.round(10*Math.pow(1.18,(lv||1)-1)));
const smV=()=>skillBar('smith')+'<div class="btns">'+[['bar','Smelter'],['w','Weapons'],['a','Armor'],['p','Tools']].map(c=>'<button class="btn '+(c[0]===forgeCat?'':'alt')+'" data-a="cat" data-i="'+c[0]+'">'+c[1]+'</button>').join('')+'</div><p class="h">Smelt ore into bars using coal from the Mine. All weapons, armor and tools are forged from bars (1 bar = 2 ore).</p><div class="col">'+RB.map(r=>'<div class="smelt-row"><button class="rec'+(L('smith')>=r[2]?'':' dim')+'" data-x="sm" data-i="'+r[0]+'">'+gIcon(r[0])+'<div><b>'+nm(r[0])+' ×'+inv(r[0])+'</b><small>Smithing '+r[2]+' '+w6Ings(r[4],null,r[3])+'</small></div></button><button class="btn alt" data-x="sm" data-n="5" data-i="'+r[0]+'">×5</button></div>').join('')+'</div>';
const _sm=VIEWS.smith;VIEWS.smith=()=>forgeCat==='bar'?smV():_sm();
$('pane').addEventListener('click',e=>{const b=e.target.closest('[data-x="sm"]');if(!b)return;const r=RB.find(x=>x[0]===b.dataset.i),n=+(b.dataset.n||1);let done=0;
 const wait=Math.ceil(((S.smeltCd||0)-Date.now())/1000);
 if(wait>0){say('The forge is still hot — '+wait+'s left before the next bar.');SFX.err();return}
 for(let k=0;k<n;k++){
  if(L('smith')<r[2]||S.coins<r[3]||!r[4].every(x=>inv(x[0])>=x[1])){if(!done){say(missMsg('Smithing','smith',r[2],r[4],r[3]));SFX.err()}break}
  r[4].forEach(x=>S.inv[x[0]]-=x[1]);S.coins-=r[3];S.inv[r[0]]=inv(r[0])+1;addXp('smith',4+r[2]*2);done++}
 if(done){SFX.forge();S.smeltCd=Date.now()+craftSec(r[2])*1000;say('Smelted '+done+' '+nm(r[0])+'. Next bar in '+craftSec(r[2])+'s.')}save();render()});
/* ---------- patch 79: generic crafting engine (CraftEngine) ---------- */
(()=>{
const QS=[1,5,10,50,100,'max'],STK=.005,STKMAX=.35,CAP=99999;
const CE=window.CraftEngine=window.CraftEngine||{st:{}};
const cq=()=>S.cq||(S.cq={}),cjs=()=>S.cj||(S.cj={});
const job=k=>{if(k==='smith'&&S.smJob){cjs().smith=S.smJob;delete S.smJob}return cjs()[k]||null};
const setJob=(k,j)=>{if(j)cjs()[k]=j;else delete cjs()[k]};
const mi=k=>QS[cq()[k]]!=null?cq()[k]:0;
const cust=k=>(cq()[k+'C']|0);
const fmtNum=v=>{v=Math.floor(+v||0);const a=Math.abs(v);if(a<1000)return ''+v;const u=[[1e9,'B'],[1e6,'M'],[1e3,'K']];for(const [d,sf] of u)if(a>=d){let x=v/d;x=x>=100?Math.floor(x):Math.floor(x*10)/10;return (x%1?x.toFixed(1):''+x)+sf}return ''+v};
const fmtT=s=>{s=Math.ceil(Math.max(0,s));return Math.floor(s/60)+':'+String(s%60).padStart(2,'0')};
const leftSec=j=>Math.max(0,(j.t0+j.dur*1000-Date.now())/1000);
const lbl=j=>fmtT(leftSec(j))+(j.left>1?' \u00b7 '+j.left+' left':'');
CE.fmt=fmtNum;
const rec=(c,id)=>c.recipes().find(x=>x.id===id);
const speed=c=>{try{return c.speed?c.speed():1}catch(_){return 1}};
const pieceSec=(c,r,k)=>Math.max(1,r.sec*speed(c)*(1-Math.min(STKMAX,STK*k)));
const lvl=c=>c.lv?c.lv():L(c.skill);
const okL=(c,r)=>r.gate?r.gate():lvl(c)>=r.lvl;
const canMake=(c,r)=>okL(c,r)&&S.coins>=r.coins&&r.reqs.every(x=>inv(x[0])>=x[1]);
const maxN=(c,r)=>{if(!okL(c,r))return 0;let n=1e9;r.reqs.forEach(x=>{n=Math.min(n,Math.floor(inv(x[0])/x[1]))});if(r.coins>0)n=Math.min(n,Math.floor(S.coins/r.coins));return n>=1e9?100:Math.max(0,n)};
const pend=(c,r)=>{const j=job(c.key);return j&&j.id===r.id?Math.max(0,j.left-(j.on?1:0)):0};
const avail=(c,r)=>Math.max(0,maxN(c,r)-pend(c,r));
const eq=(c,r)=>{const u=cust(c.key);if(u>0)return u;const q=QS[mi(c.key)];return q==='max'?Math.max(1,avail(c,r)):q};
const rr=()=>{const a=document.activeElement,id=a&&a.id&&a.id.indexOf('cftqty-')===0?a.id:'',v=id?a.value:'',ss=id?a.selectionStart:0;render();if(id){const i=document.getElementById(id);if(i){i.value=v;i.focus();try{i.setSelectionRange(ss,ss)}catch(_){}}}};
const chips=(c,r)=>{const n=eq(c,r),pd=pend(c,r);
 const rq=(ic,h,d,t)=>{const nd=d*n;return '<span class="rq '+hvCls(h,nd)+'" title="'+t+': have '+h+', need '+nd+' (\u00d7'+n+')">'+ic+'<b>'+fmtNum(h)+'/'+fmtNum(nd)+'</b></span>'};
 let ci='';try{ci=icon('coin')}catch(e){ci='\u{1FA99}'}
 try{return '<span class="reqs">'+r.reqs.map(x=>rq(gIcon(x[0]),inv(x[0])-pd*x[1],x[1],nm(x[0]))).join('')+(r.coins>0?rq(ci,S.coins-pd*r.coins,r.coins,'Coins'):'')+'</span>'}
 catch(e){console.error('craft chips:',e);return '<small>'+reqText(r.reqs)+(r.coins>0?', '+coinText(r.coins):'')+'</small>'}};
const stepJob=c=>{let ch=0,g=0;const k=c.key;
 while(job(k)&&g++<500){const j=job(k),r=rec(c,j.id);
  if(!r){setJob(k,null);ch=1;break}
  if(!j.on){
   if(!canMake(c,r)){const d=j.done;setJob(k,null);ch=1;say((d?c.verb+' '+d+' '+r.name+'. ':'')+'Stopped: '+missMsg(c.missName,c.skill,r.lvl,r.reqs,r.coins));try{SFX.err()}catch(_){}break}
   r.reqs.forEach(x=>S.inv[x[0]]-=x[1]);S.coins-=r.coins;j.dur=pieceSec(c,r,j.k);j.on=1;ch=1}
  if(Date.now()<j.t0+j.dur*1000)break;
  if(r.deliver)r.deliver();else if(r.item)S.items[r.item]=cnt(r.item)+1;else (r.out||[[r.id,1]]).forEach(o=>S.inv[o[0]]=inv(o[0])+o[1]);if(r.after)try{r.after()}catch(_){}addXp(c.skill,r.xp);j.done++;j.left--;j.k++;j.t0+=j.dur*1000;j.on=0;ch=1;try{SFX[c.sfx||'forge']()}catch(_){}
  if(j.left<=0){setJob(k,null);say(c.verb+' '+j.done+' '+r.name+'.');break}
 }
 if(ch){save();if(S.tab===c.view)rr()}};
const updRow=c=>{const j=job(c.key);if(!j||!j.on)return;
 const row=document.querySelector('.cft-row[data-st="'+c.key+'"][data-sr="'+j.id+'"]');if(!row)return;
 row.style.setProperty('--p',Math.min(100,100*(1-leftSec(j)/j.dur))+'%');
 const t=row.querySelector('.smt'),s=lbl(j);if(t&&t.textContent!==s)t.textContent=s};
const cancel=c=>{const j=job(c.key);if(!j)return;const r=rec(c,j.id);
 if(j.on&&r){r.reqs.forEach(x=>S.inv[x[0]]=inv(x[0])+x[1]);S.coins+=r.coins}
 const d=j.done;setJob(c.key,null);say(d?'Stopped. '+c.verb+' '+d+' '+(r?r.name:'')+'.':'Cancelled. Materials returned.');save();render()};
const row=(c,r,j,q,u)=>{const act=!!(j&&j.id===r.id),p=act&&j.on?Math.min(100,100*(1-leftSec(j)/j.dur)):0,
  lab=u>0?'\u00d7'+fmtNum(u):(q==='max'?'Max ('+fmtNum(avail(c,r))+')':'\u00d7'+q),have=r.have!=null?r.have:inv(r.id);
 return '<div class="'+(c.rowCls?c.rowCls+' ':'')+'cft-row'+(act?' act':'')+'" data-st="'+c.key+'" data-sr="'+r.id+'" style="--p:'+p+'%"><button class="rec'+(okL(c,r)?'':' dim')+'" data-cx="go" data-st="'+c.key+'" data-i="'+r.id+'">'+(r.icon||gIcon(r.id))+'<div><b>'+r.name+' \u00d7'+fmtNum(have)+'</b><span class="cft-sub"><small>'+c.missName+' '+r.lvl+'</small>'+(r.note?'<small>'+r.note+'</small>':'')+chips(c,r)+'</span></div><span class="smt">'+(act&&j.on?lbl(j):'')+'</span></button>'
  +(act?'<button class="btn alt stp" data-cx="stop" data-st="'+c.key+'">Stop</button>':'')
  +'<button class="btn alt cyc" data-cx="mode" data-st="'+c.key+'" title="Click to change the quantity mode">'+lab+'</button></div>'};
const view=c=>{const j=job(c.key),q=QS[mi(c.key)],u=cust(c.key);
 return c.head()+'<div class="cft-q"><label>Custom amount <input id="cftqty-'+c.key+'" type="number" min="1" max="'+CAP+'" step="1" inputmode="numeric" placeholder="e.g. 37" value="'+(u>0?u:'')+'"></label><span>Empty = use the quantity button. Click a recipe to craft.</span></div>'
  +(c.hint?'<p class="h">'+c.hint+'</p>':'')+'<div class="col">'+c.recipes().filter(r=>!r.hidden).map(r=>row(c,r,j,q,u)).join('')+'</div>'};
CE.reg=c=>{CE.st[c.key]=c;const prev=VIEWS[c.view];
 VIEWS[c.view]=()=>{try{if(!c.active||c.active())return view(c)}catch(e){console.error('craft view '+c.key+':',e)}return prev()}};
const css=document.createElement('style');css.id='cftcss';
css.textContent='.cft-row{display:flex;gap:6px;align-items:stretch;position:relative}.cft-row .rec{flex:1;min-width:0;position:relative;overflow:hidden}.cft-row .btn{flex:none;padding:6px 10px;font-size:12px}'
+'.cft-row.act .rec{background-image:linear-gradient(90deg,rgba(72,214,140,.5) var(--p),rgba(72,214,140,.12) var(--p))!important;border-color:#48d68c!important}'
+'.cft-row .smt{position:absolute;right:12px;top:50%;transform:translateY(-50%);font-weight:800;font-size:13px;color:#ffe9a8;white-space:nowrap;text-shadow:0 1px 2px #000}'
+'.cft-row .cyc{min-width:74px;padding-left:10px;padding-right:10px}.cft-row .stp{background:#6b2a2a!important;border-color:#c0504d!important;color:#ffd9d6}'
+'.cft-sub{display:flex;flex-wrap:wrap;align-items:center;gap:6px;margin-top:3px}.cft-sub small{margin:0}.cft-sub .rq{padding:2px 7px;gap:4px}.cft-sub .rq .ic{width:18px;height:18px}.cft-sub .rq b{font-size:12px}'
+'.cft-q{display:flex;align-items:center;gap:12px;margin:6px 0;font-size:12px;color:#9fb3c8}'
+'.cft-q input{width:110px;padding:5px 8px;border-radius:8px;border:1px solid #ffffff33;background:#0b1626;color:#e7f0fa;font-size:13px}';
document.head.appendChild(css);
$('pane').addEventListener('click',e=>{const b=e.target.closest('[data-cx]');if(!b)return;const c=CE.st[b.dataset.st];if(!c)return;
 const a=b.dataset.cx,k=c.key;
 if(a==='mode'){cq()[k+'C']=0;cq()[k]=(mi(k)+1)%QS.length;save();render();return}
 if(a==='stop'){cancel(c);return}
 const r=rec(c,b.dataset.i);if(!r)return;
 const j=job(k);
 if(j&&j.id!==r.id){say('This station is busy with another recipe. Press Stop first.');try{SFX.err()}catch(_){}return}
 const av=avail(c,r);
 if(av<1){say(r.gate&&!r.gate()?'Requires '+r.need+'.':j?'Not enough materials to queue more.':missMsg(c.missName,c.skill,r.lvl,r.reqs,r.coins));try{SFX.err()}catch(_){}return}
 const u=cust(k),q=QS[mi(k)],n=u>0?u:(q==='max'?av:q);
 if(n>av){say('Not enough materials for '+n+'. You can make '+av+'.');try{SFX.err()}catch(_){}return}
 if(j){j.left+=n;save();render();return}
 setJob(k,{id:r.id,left:n,done:0,k:0,t0:Date.now(),dur:0,on:0});
 try{SFX[c.sfx||'forge']()}catch(_){}
 stepJob(c);render()});
$('pane').addEventListener('input',e=>{const t=e.target;if(!t||!t.id||t.id.indexOf('cftqty-')!==0)return;const c=CE.st[t.id.slice(7)];if(!c)return;
 let v=Math.floor(+t.value);if(!(v>0))v=0;cq()[c.key+'C']=Math.min(v,CAP);rr()});
const loop=()=>{try{for(const k in CE.st){if(job(k)){stepJob(CE.st[k]);updRow(CE.st[k])}}}catch(e){console.error('craft loop:',e)}requestAnimationFrame(loop)};requestAnimationFrame(loop);
setInterval(()=>{try{if(document.hidden)for(const k in CE.st){if(job(k))stepJob(CE.st[k])}}catch(e){console.error('craft bg:',e)}},1000);
/* ---- station: Blacksmith > Smelter ---- */
CE.reg({key:'smith',skill:'smith',view:'smith',verb:'Smelted',missName:'Smithing',sfx:'forge',rowCls:'smelt-row',
 hint:'Smelt ore into bars using coal from the Mine. All weapons, armor and tools are forged from bars (1 bar = 2 ore).',
 active:()=>forgeCat==='bar',
 head:()=>skillBar('smith')+'<div class="btns">'+[['bar','Smelter'],['w','Weapons'],['a','Armor'],['p','Tools']].map(x=>'<button class="btn '+(x[0]===forgeCat?'':'alt')+'" data-a="cat" data-i="'+x[0]+'">'+x[1]+'</button>').join('')+'</div>',
 speed:()=>{let m=1;try{m=1-.03*(nl('smeltspeed')||0)}catch(_){}return Math.max(.4,m)},
 recipes:()=>RB.map(r=>({id:r[0],name:nm(r[0]),lvl:r[2],coins:r[3],reqs:r[4],sec:craftSec(r[2]),xp:4+r[2]*2}))});
})();/* p79 */
