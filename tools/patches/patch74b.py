# Patch 74b - SAFE version of patch 74 (apply on top of patch 73 only).
# Same three fixes (icon chips, "Max (N)" label, smooth progress fill) but every risky part
# is wrapped so an error can never break the game load; errors are printed to the browser console.
# Run from the repository root:  python tools\patches\patch74b.py
import os, sys, shutil

P = 'Project X.html'
MARK = '/* p74 */'

REPL = [
 ("const leftSec=j=>Math.max(0,(j.t0+j.dur*1000-Date.now())/1000);",
  "const leftSec=j=>Math.max(0,(j.t0+j.dur*1000-Date.now())/1000);" + MARK +
  "\nconst chipsFor=r=>{try{return r[4].map(x=>chip(gIcon(x[0]),inv(x[0]),x[1],nm(x[0]))).join('')+chip(icon('coin'),S.coins,r[3],'Coins')}catch(e){console.error('p74 chips:',e);return reqText(r[4])+', '+coinText(r[3])}};"),
 ("<small>Smithing '+r[2]+': '+reqText(r[4])+', '+coinText(r[3])+'</small></div><span class=\"smt\">",
  "<span class=\"p74l\"><small>Smithing '+r[2]+'</small>'+chipsFor(r)+'</span></div><span class=\"smt\">"),
 ("(q==='max'?'\u00d7max':'\u00d7'+q)",
  "(q==='max'?'Max ('+maxN(r)+')':'\u00d7'+q)"),
 ("+'.smelt-row .cyc{min-width:0;padding-left:9px;padding-right:9px}';",
  "+'.smelt-row .cyc{min-width:0;padding-left:9px;padding-right:9px}'\n+'.p74l{display:flex;flex-wrap:wrap;align-items:center;gap:6px;margin-top:3px}.p74l small{margin:0}';"),
 ("const t=row.querySelector('.smt');if(t)t.textContent=lbl(j)};",
  "const t=row.querySelector('.smt'),s=lbl(j);if(t&&t.textContent!==s)t.textContent=s};"),
 ("setInterval(()=>{if(!S.smJob)return;stepJob();updRow()},100);",
  "const p74loop=()=>{try{if(S.smJob){stepJob();updRow()}}catch(e){console.error('p74 loop:',e)}requestAnimationFrame(p74loop)};requestAnimationFrame(p74loop);\n"
  "setInterval(()=>{try{if(S.smJob&&document.hidden)stepJob()}catch(e){console.error('p74 bg:',e)}},1000);"),
 ("const _sm3=VIEWS.smith;VIEWS.smith=()=>forgeCat==='bar'?smV2():_sm3();",
  "const _sm3=VIEWS.smith;VIEWS.smith=()=>{try{return forgeCat==='bar'?smV2():_sm3()}catch(e){console.error('p74 smelter view:',e);return forgeCat==='bar'?smV():_sm3()}};"),
]

def main():
    if not os.path.exists(P):
        print('ABORT: run this from the repository root (Project X.html not found).'); sys.exit(1)
    with open(P, 'r', encoding='utf-8', newline='') as f:
        s = f.read()
    if MARK in s:
        print('ABORT: patch 74 / 74b is already applied.'); sys.exit(1)
    if 'patch 73: smelter progress' not in s:
        print('ABORT: patch 73 is not applied.'); sys.exit(1)
    nl = '\r\n' if '\r\n' in s else '\n'
    for i, (old, new) in enumerate(REPL, 1):
        c = s.count(old)
        if c != 1:
            print('ABORT: replacement #%d found %d times (expected 1). Nothing was changed.' % (i, c)); sys.exit(1)
    bak = os.path.join('..', 'Project-X-before-patch74b.html')
    shutil.copyfile(P, bak)
    for old, new in REPL:
        s = s.replace(old, new.replace('\n', nl))
    with open(P, 'w', encoding='utf-8', newline='') as f:
        f.write(s)
    print('OK: patch 74b applied. Backup saved at', os.path.abspath(bak))
    print('Next: python tools\\sync_src.py "Project X.html"  then  --check')

main()
