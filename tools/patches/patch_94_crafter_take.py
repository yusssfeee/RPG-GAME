#!/usr/bin/env python3
"""Patch 94: finished Crafter items wait in a tray until the player presses Take."""
import datetime, os, shutil, sys

JS = r"""/*patch94-crafter-take*/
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
})()}catch(e){console.error('patch94 take:',e)}"""

EDITS = [  # (old, new): each old text must appear exactly once
    ("if(r.item)S.items[r.item]=cnt(r.item)+1;else (r.out",
     "if(r.deliver)r.deliver();else if(r.item)S.items[r.item]=cnt(r.item)+1;else (r.out"),
    ("after:()=>{CC.award(rec,1);if(sc(i)>sc(item(i.c)))S.eq[i.c]=i.id}}};",
     "deliver:()=>{const t=S.ctray||(S.ctray={});t[i.id]=(t[i.id]||0)+1},\n   after:()=>{CC.award(rec,1)}}};"),
]
ANCHOR = "}catch(e){console.error('patch93 anim:',e)}"

def main():
    path = sys.argv[1] if len(sys.argv) > 1 else 'Project X.html'
    if not os.path.isfile(path):
        print('ERROR: file not found:', path); return 1
    with open(path, 'r', encoding='utf-8', newline='') as f:
        s = f.read()
    if '/*patch94-crafter-take*/' in s:
        print('Already applied. Nothing changed.'); return 0
    nl = '\r\n' if '\r\n' in s else '\n'
    for old, _ in EDITS + [(ANCHOR, '')]:
        if s.count(old) != 1:
            print('ERROR: anchor found %d times (expected 1): %s. Nothing changed.' % (s.count(old), old[:50])); return 1
    for old, new in EDITS:
        s = s.replace(old, new.replace('\n', nl))
    s = s.replace(ANCHOR, ANCHOR + nl + JS.replace('\n', nl))
    bdir = os.path.join(os.path.dirname(os.path.abspath(path)), '..', 'RPG-GAME-backups')
    os.makedirs(bdir, exist_ok=True)
    bk = os.path.join(bdir, 'Project X.before94.%s.html' % datetime.datetime.now().strftime('%Y%m%d-%H%M%S'))
    shutil.copy2(path, bk)
    with open(path, 'w', encoding='utf-8', newline='') as f:
        f.write(s)
    print('Patch 94 applied. Backup: %s' % os.path.normpath(bk))
    return 0

if __name__ == '__main__':
    sys.exit(main())
