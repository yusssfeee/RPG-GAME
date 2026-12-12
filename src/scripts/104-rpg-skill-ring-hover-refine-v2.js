
(()=>{
 'use strict';
 const enhance=root=>{
  const rows=[];
  if(root&&root.matches&&root.matches('.sk'))rows.push(root);
  if(root&&root.querySelectorAll)root.querySelectorAll('.sk').forEach(x=>rows.push(x));
  rows.forEach(row=>{
   const label=row.querySelector(':scope > span');
   if(!label)return;
   let ring=label.querySelector('.rpg-skill-ring');
   if(!ring){
    const art=label.querySelector('.ic');
    if(!art)return;
    ring=document.createElement('span');ring.className='rpg-skill-ring';
    art.parentNode.insertBefore(ring,art);ring.appendChild(art);
    const overlay=document.createElement('span');overlay.className='rpg-skill-ring-overlay';overlay.setAttribute('aria-hidden','true');
    overlay.innerHTML='<b></b><small></small>';ring.appendChild(overlay);
   }
   const xp=row.querySelector(':scope > small');
   const raw=xp?xp.textContent.trim():'';
   const m=raw.match(/([\d,.]+)\s*\/\s*([\d,.]+)/);
   const cur=m?Number(m[1].replace(/,/g,'')):0;
   const total=m?Number(m[2].replace(/,/g,'')):0;
   const pct=total>0?Math.max(0,Math.min(100,cur/total*100)):0;
   ring.style.setProperty('--skill-pct',pct.toFixed(2)+'%');
   const text=label.textContent.replace(/\s+/g,' ').trim();
   const level=text.match(/(?:Lv\.?\s*|level\s*)(\d+)/i)||text.match(/\s(\d+)$/);
   const lv=level?level[1]:'1';
   const ov=ring.querySelector('.rpg-skill-ring-overlay');
   if(ov){ov.querySelector('b').textContent='Lv '+lv;ov.querySelector('small').textContent=m?cur+'/'+total+' XP':Math.round(pct)+'%';}
   ring.setAttribute('title','Level '+lv+' · '+(m?cur+' / '+total+' XP':Math.round(pct)+'% to next level'));
  });
 };
 const start=()=>{
  enhance(document);
  const target=document.getElementById('pane')||document.body;
  if(!target||target.__rpgSkillRingObserver)return;
  const observer=new MutationObserver(records=>records.forEach(r=>{
   r.addedNodes&&r.addedNodes.forEach(n=>{if(n.nodeType===1)enhance(n)});
   if(r.type==='characterData'&&r.target.parentElement)enhance(r.target.parentElement.closest('.sk')||r.target.parentElement);
  }));
  observer.observe(target,{childList:true,subtree:true,characterData:true});
  target.__rpgSkillRingObserver=observer;
 };
 if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',start,{once:true});else start();
})();
