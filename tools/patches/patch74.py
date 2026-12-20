# Patch 74 - Smelter fixes on top of patch 73:
#   1) resource icon chips restored (uses the existing chip() helper, same look as the Cooking screen)
#   2) "xmax" button renamed to "Max (N)" with the number of bars you can make now
#   3) smoother progress fill (updated every animation frame instead of every 100 ms)
# Run from the repository root:  python tools\patches\patch74.py
import os, sys, shutil

P = 'Project X.html'
MARK = '/* p74 */'

REPL = [
 # (old, new)
 ("const leftSec=j=>Math.max(0,(j.t0+j.dur*1000-Date.now())/1000);",
  "const leftSec=j=>Math.max(0,(j.t0+j.dur*1000-Date.now())/1000);" + MARK +
  "\nconst chipsFor=r=>r[4].map(x=>chip(gIcon(x[0]),inv(x[0]),x[1],nm(x[0]))).join('')+chip(icon('coin'),S.coins,r[3],'Coins');"),
 ("<small>Smithing '+r[2]+': '+reqText(r[4])+', '+coinText(r[3])+'</small></div><span class=\"smt\">",
  "<span class=\"p74l\"><small>Smithing '+r[2]+'</small>'+chipsFor(r)+'</span></div><span class=\"smt\">"),
 ("(q==='max'?'\u00d7max':'\u00d7'+q)",
  "(q==='max'?'Max ('+maxN(r)+')':'\u00d7'+q)"),
 ("+'.smelt-row .cyc{min-width:0;padding-left:9px;padding-right:9px}';",
  "+'.smelt-row .cyc{min-width:0;padding-left:9px;padding-right:9px}'\n+'.p74l{display:flex;flex-wrap:wrap;align-items:center;gap:6px;margin-top:3px}.p74l small{margin:0}';"),
 ("const t=row.querySelector('.smt');if(t)t.textContent=lbl(j)};",
  "const t=row.querySelector('.smt'),s=lbl(j);if(t&&t.textContent!==s)t.textContent=s};"),
 ("setInterval(()=>{if(!S.smJob)return;stepJob();updRow()},100);",
  "const p74loop=()=>{if(S.smJob){stepJob();updRow()}requestAnimationFrame(p74loop)};requestAnimationFrame(p74loop);\n"
  "setInterval(()=>{if(S.smJob&&document.hidden)stepJob()},1000);"),
]

def main():
    if not os.path.exists(P):
        print('ABORT: run this from the repository root (Project X.html not found).'); sys.exit(1)
    with open(P, 'r', encoding='utf-8', newline='') as f:
        s = f.read()
    if MARK in s:
        print('ABORT: patch 74 is already applied.'); sys.exit(1)
    if 'patch 73: smelter progress' not in s:
        print('ABORT: patch 73 is not applied.'); sys.exit(1)
    nl = '\r\n' if '\r\n' in s else '\n'
    for i, (old, new) in enumerate(REPL, 1):
        c = s.count(old)
        if c != 1:
            print('ABORT: replacement #%d found %d times (expected 1). Nothing was changed.' % (i, c)); sys.exit(1)
    bak = os.path.join('..', 'Project-X-before-patch74.html')
    shutil.copyfile(P, bak)
    for old, new in REPL:
        s = s.replace(old, new.replace('\n', nl))
    with open(P, 'w', encoding='utf-8', newline='') as f:
        f.write(s)
    print('OK: patch 74 applied. Backup saved at', os.path.abspath(bak))
    print('Next: python tools\\sync_src.py "Project X.html"  then  --check')

main()
