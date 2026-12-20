# Patch 77 - Smelter chips: per-piece requirement by default, total for the selected quantity only while
# hovering the quantity button (xN / Max). Apply on top of patch 76.
# Run from the repository root:  python tools\patches\patch77.py
import os, sys, shutil

P = 'Project X.html'
MARK = '/* p77 */'

NEW_CHIPS = r'''const chipsFor=r=>{const q=QS[cqi()],n=q==='max'?Math.max(1,avail(r)):q,pd=pend(r);
 const rq=(ic,h,d,t)=>{const nq=d*n;return '<span class="rq '+hvCls(h,d)+' '+(h>=nq?'qok':'qno')+'" title="'+t+': have '+h+', need '+d+' each ('+nq+' for \u00d7'+n+')">'+ic+'<b><i class="n1">'+fmtNum(h)+'/'+fmtNum(d)+'</i><i class="nq">'+fmtNum(h)+'/'+fmtNum(nq)+'</i></b></span>'};
 let ci='';try{ci=icon('coin')}catch(e){ci='\u{1FA99}'}
 try{return '<span class="reqs">'+r[4].map(x=>rq(gIcon(x[0]),inv(x[0])-pd*x[1],x[1],nm(x[0]))).join('')+rq(ci,S.coins-pd*r[3],r[3],'Coins')+'</span>'}
 catch(e){console.error('p77 chips:',e);return '<small>'+reqText(r[4])+', '+coinText(r[3])+'</small>'}};/* p77 */'''

OLD_CSS = "+'.smelt-row .stp{background:#6b2a2a!important;border-color:#c0504d!important;color:#ffd9d6}';"
H = ".smelt-row:has(.btn[data-n=\"q\"]:hover)"
NEW_CSS = ("+'.smelt-row .stp{background:#6b2a2a!important;border-color:#c0504d!important;color:#ffd9d6}'\n"
           "+'.p74l .rq i{font-style:normal}.p74l .nq{display:none}'\n"
           "+'" + H + " .n1{display:none}" + H + " .nq{display:inline}'\n"
           "+'" + H + " .rq.qok{border-color:#8fe3a266}" + H + " .rq.qok b{color:#8fe3a2}'\n"
           "+'" + H + " .rq.qno{border-color:#ff8a7a77}" + H + " .rq.qno b{color:#ff8a7a}';")

def main():
    if not os.path.exists(P):
        print('ABORT: run this from the repository root (Project X.html not found).'); sys.exit(1)
    with open(P, 'r', encoding='utf-8', newline='') as f:
        s = f.read()
    if MARK in s:
        print('ABORT: patch 77 is already applied.'); sys.exit(1)
    if '/* p76 */' not in s:
        print('ABORT: patch 76 is not applied.'); sys.exit(1)
    if s.count('const chipsFor=') != 1 or s.count(OLD_CSS) != 1:
        print('ABORT: anchors not found exactly once. Nothing was changed.'); sys.exit(1)
    a = s.index('const chipsFor=')
    b = s.find('/* p76 */', a)
    if b < 0:
        print('ABORT: chipsFor end marker not found.'); sys.exit(1)
    b += len('/* p76 */')
    nl = '\r\n' if '\r\n' in s else '\n'
    fix = lambda t: t.replace('\n', nl)
    bak = os.path.join('..', 'Project-X-before-patch77.html')
    shutil.copyfile(P, bak)
    s = s[:a] + fix(NEW_CHIPS) + s[b:]
    s = s.replace(OLD_CSS, fix(NEW_CSS))
    with open(P, 'w', encoding='utf-8', newline='') as f:
        f.write(s)
    print('OK: patch 77 applied. Backup saved at', os.path.abspath(bak))
    print('Next: python tools\\sync_src.py "Project X.html"  then  --check')

main()
