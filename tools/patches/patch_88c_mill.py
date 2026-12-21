#!/usr/bin/env python3
"""Patch 88c - Mill (grinder) tab + Ground Salt.
 * New side-bar slot "Mill" (no level, no XP). First recipe: 1 Salt Stone -> 3 Ground Salt. More recipes later.
 * The mined/fished salt is now "Salt Stone"; leather tanning uses Ground Salt.
Needs Patch 87, 88b and the final Patch 88. Run from the project folder:
  python tools\\patches\\patch_88c_mill.py
Every anchor must be found the expected number of times, otherwise nothing changes; backup outside the repo."""
import sys, os, shutil, datetime

MARK = '/*patch88c-mill*/'
NEW88 = '/*patch88-leather-sizes*/'
MARK88B = '/*patch88b-salt*/'
END87 = "})()}catch(e){console.error('patch87 carp parts:',e)}"

PILE = r"""/*patch88b-salt*/if(id==='ground_salt'){return '<svg viewBox="0 0 140 120" aria-label="ground salt"><defs><linearGradient id="oreSpecgroundsalt" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#ffffff"/><stop offset=".6" stop-color="#efe7e0"/><stop offset="1" stop-color="#c9b4af"/></linearGradient></defs><ellipse cx="70" cy="105" rx="52" ry="8" fill="#0008"/><path d="M22 100 Q34 60 62 44 Q70 40 78 44 Q106 60 118 100 Z" fill="url(#oreSpecgroundsalt)" stroke="#fff8" stroke-width="3" stroke-linejoin="round"/><path d="M52 74 Q62 62 70 60" stroke="#e8a8a0" stroke-width="2.5" fill="none" stroke-linecap="round"/><circle cx="44" cy="92" r="2.4" fill="#fff"/><circle cx="96" cy="88" r="2.4" fill="#fff"/><circle cx="78" cy="96" r="2" fill="#fff"/><circle cx="60" cy="98" r="2" fill="#fff"/><path d="M104 28l3 8 8 3-8 3-3 8-3-8-8-3 8-3z" fill="#fff"/></svg>'}if(id==='salt'){"""

# (old, new, expected_count)  -- counts are what must be found right now
EDITS = [
 ("addMat('salt','Rock Salt','ore','#f4f1ea',6)", "addMat('salt','Salt Stone','ore','#f4f1ea',6)", 2),
 ('<b style="color:#f2f0ea">Rock Salt</b>', '<b style="color:#f2f0ea">Salt Stone</b>', 1),
 ("reqs:[[t[0],2],['salt',t[5]]]", "reqs:[[t[0],2],['ground_salt',t[5]]]", 1),
 ("Tan hides with Rock Salt.", "Tan hides with Ground Salt (grind Salt Stone at the Mill).", 1),
 ("/*patch88b-salt*/if(id==='salt'){", PILE, 1),
 ("agem:1,stone:1,tin:1,salt:1}", "agem:1,stone:1,tin:1,salt:1,ground_salt:1}", 1),
 ("['alch','flask','Brew']];", "['alch','flask','Brew'],['mill','spr:wheat','Mill']];", 1),
 ("['alch','flask','Alchemy'],", "['alch','flask','Alchemy'],['mill','spr:wheat','Mill'],", 2),
]

JS = r'''/*patch88c-mill*/
try{(function(){
 if(typeof VIEWS==='undefined'||typeof addMat!=='function'||typeof gIcon!=='function'||typeof inv!=='function'){console.warn('patch88c: prerequisites missing, skipped');return}
 addMat('salt','Salt Stone','ore','#f4f1ea',6);
 addMat('ground_salt','Ground Salt','ore','#ffffff',4);
 /* [input id, input amount, output id, output amount] - later patches push more recipes into window.__millRecipes */
 const MR=window.__millRecipes=window.__millRecipes||[['salt',1,'ground_salt',3]];
 const nmOf=id=>(typeof MATS!=='undefined'&&MATS[id]&&MATS[id].n)||id;
 const maxOf=r=>Math.max(0,Math.floor(inv(r[0])/r[1]));
 const box='width:44px;height:44px;display:flex;align-items:center;justify-content:center';
 VIEWS.mill=()=>{
  const rows=MR.map((r,i)=>{const mx=maxOf(r);
   const b=(q,l)=>'<button class="btn'+(mx<(q==='max'?1:q)?' alt':'')+'" data-mill="grind" data-i="'+i+'" data-q="'+q+'">'+l+'</button>';
   return '<div style="display:flex;align-items:center;gap:12px;flex-wrap:wrap;padding:9px 11px;margin:7px 0;border:1px solid rgba(255,255,255,.14);border-radius:11px;background:rgba(255,255,255,.04)">'
    +'<span style="'+box+'">'+gIcon(r[0])+'</span>'
    +'<div style="flex:1;min-width:170px"><b>'+nmOf(r[0])+' \u00d7'+r[1]+' \u2192 '+nmOf(r[2])+' \u00d7'+r[3]+'</b><div style="font-size:12px;opacity:.8">You have '+inv(r[0])+' '+nmOf(r[0])+' \u00b7 '+inv(r[2])+' '+nmOf(r[2])+'</div></div>'
    +'<span style="'+box+'">'+gIcon(r[2])+'</span>'
    +'<div style="display:flex;gap:6px;flex-wrap:wrap">'+b(1,'Grind \u00d71')+b(10,'\u00d710')+b('max','All ('+mx+')')+'</div></div>'}).join('');
  return '<div class="ttl">Mill</div><p class="h">Grind raw materials into ground materials. No level and no XP. More recipes will be added later.</p>'+rows};
 const pane=document.getElementById('pane');
 if(pane)pane.addEventListener('click',e=>{const b=e.target&&e.target.closest?e.target.closest('[data-mill="grind"]'):null;if(!b)return;
  const r=MR[+b.getAttribute('data-i')];if(!r)return;
  const q=b.getAttribute('data-q'),mx=maxOf(r),n=q==='max'?mx:Math.min(+q||1,mx);
  if(n<1){try{say('Not enough '+nmOf(r[0])+' to grind.');SFX.err()}catch(_){}return}
  S.inv[r[0]]=inv(r[0])-n*r[1];S.inv[r[2]]=inv(r[2])+n*r[3];
  try{say('Ground '+n*r[1]+' '+nmOf(r[0])+' into '+n*r[3]+' '+nmOf(r[2])+'.');SFX.forge()}catch(_){}
  render()});
})()}catch(e){console.error('patch88c mill:',e)}'''

def main():
    path = sys.argv[1] if len(sys.argv) > 1 else 'Project X.html'
    if not os.path.isfile(path):
        print('ERROR: file not found:', path); return 1
    with open(path, 'r', encoding='utf-8', newline='') as f:
        s = f.read()
    if MARK in s:
        print('Already applied (marker found). Nothing changed.'); return 0
    for m, name in ((MARK88B, 'Patch 88b'), (NEW88, 'the final Patch 88')):
        if m not in s:
            print('ERROR: %s is not applied. Apply it first. Nothing changed.' % name); return 1
    out = s
    for old, new, cnt in EDITS:
        n = out.count(old)
        if n != cnt:
            print('ERROR: anchor found %d times (expected %d): %s... Nothing changed.' % (n, cnt, old[:55])); return 1
    for old, new, cnt in EDITS:
        out = out.replace(old, new)
    if out.count(END87) != 1:
        print('ERROR: Patch 87 end anchor not unique. Nothing changed.'); return 1
    idx = out.index(END87) + len(END87)
    nl = '\r\n' if out[idx:idx+2] == '\r\n' else '\n'
    out = out[:idx] + nl + JS.replace('\n', nl) + out[idx:]
    bdir = os.path.join(os.path.dirname(os.path.abspath(path)), '..', 'RPG-GAME-backups')
    os.makedirs(bdir, exist_ok=True)
    bk = os.path.join(bdir, 'Project X.before88c.%s.html' % datetime.datetime.now().strftime('%Y%m%d-%H%M%S'))
    shutil.copy2(path, bk)
    with open(path, 'w', encoding='utf-8', newline='') as f:
        f.write(out)
    with open(path, 'r', encoding='utf-8', newline='') as f:
        chk = f.read()
    if chk.count(MARK) != 1 or "'ground_salt'" not in chk or chk.count("['mill','spr:wheat','Mill']") != 3:
        shutil.copy2(bk, path); print('ERROR: verification failed, restored backup.'); return 1
    print('Patch 88c applied. Backup:', os.path.normpath(bk))
    return 0

if __name__ == '__main__':
    sys.exit(main())
