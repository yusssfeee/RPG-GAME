
(()=>{
  const SVG='<svg viewBox="0 0 36 36" xmlns="http://www.w3.org/2000/svg"><text x="1" y="29" font-size="29" font-family="Apple Color Emoji,Segoe UI Emoji,Noto Color Emoji,sans-serif">\u{1F52A}</text></svg>';
  let el=null,raf=0,px=0,py=0,timer=0;
  const scene=()=>document.getElementById('sanctuary-scene');
  const on=()=>{const s=scene();return !!s&&s.classList.contains('slaughter-mode')};
  const inside=(x,y)=>{const s=scene();if(!s)return false;const r=s.getBoundingClientRect();return x>=r.left&&x<=r.right&&y>=r.top&&y<=r.bottom};
  function hand(){if(!el){el=document.createElement('div');el.id='knife-hand';el.innerHTML='<div class="k">'+SVG+'</div>';document.body.appendChild(el)}return el}
  function hide(){if(el)el.style.display='none'}
  function put(){raf=0;if(!el)return;el.style.transform='translate('+(px-3)+'px,'+(py-27)+'px)'}
  function move(x,y){px=x;py=y;const h=hand();h.style.display='block';if(!raf)raf=requestAnimationFrame(put)}
  document.addEventListener('pointermove',e=>{if(on()&&inside(e.clientX,e.clientY))move(e.clientX,e.clientY);else hide()},{passive:true,capture:true});
  document.addEventListener('pointerleave',hide,true);
  document.addEventListener('pointerdown',e=>{
    if(!on()||!inside(e.clientX,e.clientY)||(e.button||0)!==0)return;
    move(e.clientX,e.clientY);put();
    const h=hand();h.classList.remove('swing');void h.offsetWidth;h.classList.add('swing');
    const s=document.createElement('div');s.className='knife-slash';s.style.left=e.clientX+'px';s.style.top=e.clientY+'px';document.body.appendChild(s);setTimeout(()=>s.remove(),340);
    clearTimeout(timer);timer=setTimeout(()=>{h.classList.remove('swing');if(e.pointerType==='touch')hide()},420);
  },true);
  document.addEventListener('click',()=>setTimeout(()=>{if(!on())hide()},0),true);
  document.addEventListener('keydown',e=>{if(e.key==='Escape')setTimeout(()=>{if(!on())hide()},0)},true);
})();
