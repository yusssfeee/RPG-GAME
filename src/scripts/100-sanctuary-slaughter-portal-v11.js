
(()=>{
  let current=null, portal=null, raf=0;
  const scene=()=>document.getElementById('sanctuary-scene');
  function hideSlaughterYieldPortal(){
    current=null;
    if(raf){cancelAnimationFrame(raf);raf=0;}
    if(portal){portal.remove();portal=null;}
  }
  window.hideSlaughterYieldPortal=hideSlaughterYieldPortal;
  function place(){
    raf=0;if(!current||!portal||!current.isConnected||!scene()?.classList.contains('slaughter-mode')){hideSlaughterYieldPortal();return;}
    /* v12: the tray opens to the SIDE of the animal (toward the middle of the scene), centred vertically. */
    const a=current.getBoundingClientRect(),w=portal.offsetWidth,h=portal.offsetHeight,sc=scene().getBoundingClientRect();
    const nav=document.querySelector('nav'),bar=document.querySelector('#sanctuary-scene .sanctuary-bar');
    const botLimit=Math.min(innerHeight,nav?nav.getBoundingClientRect().top:innerHeight)-8;
    let x=(a.left+a.width/2<sc.left+sc.width/2)?a.right+8:a.left-w-8;
    if(x+w>innerWidth-8)x=a.left-w-8;
    if(x<8)x=Math.min(innerWidth-w-8,a.right+8);
    let y=a.top+a.height/2-h/2;
    y=Math.max(8,Math.min(botLimit-h,y));
    if(bar){const b=bar.getBoundingClientRect();if(x<b.right&&x+w>b.left&&y<b.bottom+7&&y+h>b.top)y=Math.min(botLimit-h,b.bottom+7)}
    portal.style.left=Math.round(x)+'px';portal.style.top=Math.round(y)+'px';
    /* Track the animal continuously, including CSS movement and layout animation,
       even when the pointer is no longer moving. */
    if(current&&!raf)raf=requestAnimationFrame(place);
  }
  function show(animal){
    if(!animal||!scene()?.classList.contains('slaughter-mode'))return;
    const preview=animal.querySelector('.sanctuary-animal-yields');
    if(!preview||!preview.innerHTML.trim())return hideSlaughterYieldPortal();
    if(!portal){portal=document.createElement('div');portal.id='sanctuary-slaughter-yield-portal';document.body.appendChild(portal);}
    current=animal;portal.innerHTML=preview.innerHTML;
    portal.style.visibility='hidden';portal.style.display='flex';
    place();portal.style.visibility='visible';
  }
  document.addEventListener('pointerover',e=>{
    const a=e.target.closest?.('#sanctuary-scene.slaughter-mode .sanctuary-animal');
    if(a&&a!==current)show(a);
  },true);
  document.addEventListener('pointerout',e=>{
    if(!current)return;
    const a=e.target.closest?.('#sanctuary-scene.slaughter-mode .sanctuary-animal');
    if(a&&(!e.relatedTarget||!a.contains(e.relatedTarget)))hideSlaughterYieldPortal();
  },true);
  document.addEventListener('pointermove',()=>{if(current&&!raf)raf=requestAnimationFrame(place);},{passive:true});
  addEventListener('scroll',()=>{if(current&&!raf)raf=requestAnimationFrame(place);},true);
  addEventListener('resize',()=>{if(current&&!raf)raf=requestAnimationFrame(place);});
  document.addEventListener('click',e=>{
    if(e.target.closest?.('[data-sanctuary-slaughter]')){hideSlaughterYieldPortal();return;}
    if(e.target.closest?.('[data-sanctuary]'))hideSlaughterYieldPortal();
  },true);
  const observer=new MutationObserver(()=>{if(current&&(!scene()?.classList.contains('slaughter-mode')||!current.isConnected))hideSlaughterYieldPortal();});
  observer.observe(document.documentElement,{subtree:true,childList:true,attributes:true,attributeFilter:['class']});
})();
