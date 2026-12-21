#!/usr/bin/env python3
"""Patch 93 - looping builder animation in the Crafter (CSS/SVG). Needs Patch 92.
Run from the project folder:  python tools\\patches\\patch_93_crafter_anim.py"""
import sys, os, shutil, datetime

NEW = '/*patch93-crafter-anim*/'
ANCHOR = "console.error('patch92 crafter:',e)}"

JS = r'''/*patch93-crafter-anim*/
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
})()}catch(e){console.error('patch93 anim:',e)}'''

def main():
    path = sys.argv[1] if len(sys.argv) > 1 else 'Project X.html'
    if not os.path.isfile(path):
        print('ERROR: file not found:', path); return 1
    with open(path, 'r', encoding='utf-8', newline='') as f:
        s = f.read()
    if NEW in s:
        print('Already applied. Nothing changed.'); return 0
    if s.count(ANCHOR) != 1:
        print('ERROR: Patch 92 anchor found %d times (expected 1). Nothing changed.' % s.count(ANCHOR)); return 1
    nl = '\r\n' if '\r\n' in s else '\n'
    i = s.index(ANCHOR) + len(ANCHOR)
    s = s[:i] + nl + JS.replace('\n', nl) + s[i:]
    bdir = os.path.join(os.path.dirname(os.path.abspath(path)), '..', 'RPG-GAME-backups')
    os.makedirs(bdir, exist_ok=True)
    bk = os.path.join(bdir, 'Project X.before93.%s.html' % datetime.datetime.now().strftime('%Y%m%d-%H%M%S'))
    shutil.copy2(path, bk)
    with open(path, 'w', encoding='utf-8', newline='') as f:
        f.write(s)
    print('Patch 93 applied. Backup: %s' % os.path.normpath(bk))
    return 0

if __name__ == '__main__':
    sys.exit(main())
