#!/usr/bin/env python3
"""Patch 100b - TEST MODE (temporary, easy to switch off).
 * Recipe scrolls and Boss Chest drop 100% (chest's +3 scroll also 100%).
 * "Fill Crafter materials" button on the Crafter screen (parts, raw materials, catalysts, coins).
 * New dungeon drops listed in the Monster window.
Turn testing OFF later by changing  window.__TEST_MODE=true  to  false  in Project X.html.
Run from the project folder:  python tools\\patches\\patch_100b_test_mode.py"""
import sys, os, shutil, datetime

MARK = '/*patch100b-test-mode*/'
END100 = "console.error('patch100 chest:',e)}"
EDITS = [
 ("roll(d,.004,.001)", "roll(d,window.__TEST_MODE?.5:.004,window.__TEST_MODE?.5:.001)"),
 ("roll(d,.05,.02)", "roll(d,window.__TEST_MODE?.5:.05,window.__TEST_MODE?.5:.02)"),
 ("Math.random()<.05){boxes()", "Math.random()<(window.__TEST_MODE?1:.05)){boxes()"),
 ("Math.random()<.08){const w=pick(d,['w'])", "Math.random()<(window.__TEST_MODE?1:.08)){const w=pick(d,['w'])"),
 ("rows+=row('pot_hp1',.1,1,1,1);", "rows+=row('pot_hp1',.1,1,1,1);rows+=(window.__dgDropRows?window.__dgDropRows(f):'');"),
]
JS = r'''/*patch100b-test-mode*/
window.__TEST_MODE=true; /* set to false to restore the real drop rates and hide the fill button */
try{(function(){
 /* dungeon drops for the Monster window */
 window.__dgDropRows=f=>{try{
  if(!f||!f.dgf||!S.dg)return '';const d=DG.find(x=>x.id===S.dg.id);if(!d)return '';const T=window.__TEST_MODE;
  const r=(ic,n,ch)=>'<div class="rmp-d"><span class="rmp-di">'+ic+'</span><span class="rmp-dn">'+n+'</span><span class="rmp-dc">'+ch+'%</span><span class="rmp-dq">x1</span></div>';
  const lv='Lv '+Math.max(1,d.l-4)+'\u2013'+(d.l+3)+' weapon';
  let h=r('\uD83D\uDCDC','Recipe scroll +1 ('+lv+')',T?50:0.4)+r('\uD83D\uDCDC','Recipe scroll +2 ('+lv+')',T?50:0.1);
  if(f.fin)h+=r('\uD83E\uDDF0',d.n+' Boss Chest',T?100:5)+r('\uD83D\uDCDC','Dungeon clear: scroll +1 / +2',T?'50 / 50':'5 / 2');
  return h}catch(e){console.error('patch100b drops:',e);return ''}};
 /* test button: top up everything the Crafter can ask for */
 const pane=document.getElementById('pane');
 if(!pane||!VIEWS.craft||!window.__crafterRecipes){console.warn('patch100b: crafter not found, fill button skipped');return}
 const _v=VIEWS.craft;
 VIEWS.craft=()=>{const h=_v();if(!window.__TEST_MODE||typeof h!=='string')return h;
  return '<div class="btns"><button class="btn" data-testfill="1">TEST: Fill Crafter materials</button></div>'+h};
 pane.addEventListener('click',e=>{if(!window.__TEST_MODE||!e.target.closest||!e.target.closest('[data-testfill]'))return;
  const ids=new Set(['mana','rune','essence','starstone']);
  window.__crafterRecipes().forEach(r=>(r.reqs||[]).forEach(q=>ids.add(q[0])));
  ids.forEach(id=>{if(MATS[id])S.inv[id]=Math.max(inv(id),99)});
  S.coins=Math.max(S.coins,1000000);
  say('TEST: Crafter materials filled.');save();render()});
})()}catch(e){console.error('patch100b test mode:',e)}'''

def main():
    path = sys.argv[1] if len(sys.argv) > 1 else 'Project X.html'
    if not os.path.isfile(path):
        print('ERROR: file not found:', path); return 1
    with open(path, 'r', encoding='utf-8', newline='') as f:
        s = f.read()
    if MARK in s:
        print('Already applied (marker found). Nothing changed.'); return 0
    for old, _ in EDITS + [(END100, None)]:
        n = s.count(old)
        if n != 1:
            print('ERROR: anchor found %d times (expected 1): %s... Nothing changed.' % (n, old[:45])); return 1
    out = s
    for old, new in EDITS:
        out = out.replace(old, new, 1)
    idx = out.index(END100) + len(END100)
    nl = '\r\n' if out[idx:idx+2] == '\r\n' else '\n'
    out = out[:idx] + nl + JS.replace('\n', nl) + out[idx:]
    bdir = os.path.join(os.path.dirname(os.path.abspath(path)), '..', 'RPG-GAME-backups')
    os.makedirs(bdir, exist_ok=True)
    bk = os.path.join(bdir, 'Project X.before100b.%s.html' % datetime.datetime.now().strftime('%Y%m%d-%H%M%S'))
    shutil.copy2(path, bk)
    with open(path, 'w', encoding='utf-8', newline='') as f:
        f.write(out)
    print('Patch 100b applied (TEST MODE ON). Backup:', os.path.normpath(bk))
    return 0

if __name__ == '__main__':
    sys.exit(main())
