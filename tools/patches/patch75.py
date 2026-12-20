# Patch 75 - Smelter resource chips without chip() (apply on top of patch 74b)
# Builds the icon chips with the same .rq markup the game already styles (icon + have/need),
# and keeps the small text size in the fallback.
# Run from the repository root:  python tools\patches\patch75.py
import os, sys, shutil

P = 'Project X.html'
MARK = '/* p75 */'

OLD_CHIPS = ("const chipsFor=r=>{try{return r[4].map(x=>chip(gIcon(x[0]),inv(x[0]),x[1],nm(x[0]))).join('')+chip(icon('coin'),S.coins,r[3],'Coins')}"
             "catch(e){console.error('p74 chips:',e);return reqText(r[4])+', '+coinText(r[3])}};")
NEW_CHIPS = ("const chipsFor=r=>{const rq=(ic,h,n,t)=>'<span class=\"rq '+hvCls(h,n)+'\" title=\"'+t+': have '+h+', need '+n+'\">'+ic+'<b>'+h+'/'+n+'</b></span>';"
             "let ci='';try{ci=icon('coin')}catch(e){ci='\U0001FA99'}"
             "try{return '<span class=\"reqs\">'+r[4].map(x=>rq(gIcon(x[0]),inv(x[0]),x[1],nm(x[0]))).join('')+rq(ci,S.coins,r[3],'Coins')+'</span>'}"
             "catch(e){console.error('p75 chips:',e);return '<small>'+reqText(r[4])+', '+coinText(r[3])+'</small>'}};" + MARK)

OLD_CSS = ".p74l small{margin:0}';"
NEW_CSS = ".p74l small{margin:0}.p74l .rq{padding:2px 7px;gap:4px}.p74l .rq .ic{width:18px;height:18px}.p74l .rq b{font-size:12px}';"

REPL = [(OLD_CHIPS, NEW_CHIPS), (OLD_CSS, NEW_CSS)]

def main():
    if not os.path.exists(P):
        print('ABORT: run this from the repository root (Project X.html not found).'); sys.exit(1)
    with open(P, 'r', encoding='utf-8', newline='') as f:
        s = f.read()
    if MARK in s:
        print('ABORT: patch 75 is already applied.'); sys.exit(1)
    if '/* p74 */' not in s:
        print('ABORT: patch 74b is not applied.'); sys.exit(1)
    for i, (old, new) in enumerate(REPL, 1):
        c = s.count(old)
        if c != 1:
            print('ABORT: replacement #%d found %d times (expected 1). Nothing was changed.' % (i, c)); sys.exit(1)
    bak = os.path.join('..', 'Project-X-before-patch75.html')
    shutil.copyfile(P, bak)
    for old, new in REPL:
        s = s.replace(old, new)
    with open(P, 'w', encoding='utf-8', newline='') as f:
        f.write(s)
    print('OK: patch 75 applied. Backup saved at', os.path.abspath(bak))
    print('Next: python tools\\sync_src.py "Project X.html"  then  --check')

main()
