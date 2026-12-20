# Patch 76 - Smelter quantity queue (apply on top of patch 75)
#  - the xN button stays while crafting; pressing it again ADDS N to the running batch
#  - a separate Stop button appears on the active row
#  - xN is disabled when you lack resources for N (Max is disabled only if 0 can be made)
#  - resource chips show the total needed for the selected quantity (also for Max)
#  - numbers >= 1000 are shown as K / M / B in the smelter screen
# Run from the repository root:  python tools\patches\patch76.py
import os, sys, shutil

P = 'Project X.html'
MARK = '/* p76 */'

HELPERS_AND_CHIPS = r'''const fmtNum=v=>{v=Math.floor(+v||0);const a=Math.abs(v);if(a<1000)return ''+v;const u=[[1e9,'B'],[1e6,'M'],[1e3,'K']];for(const [d,sf] of u)if(a>=d){let x=v/d;x=x>=100?Math.floor(x):Math.floor(x*10)/10;return (x%1?x.toFixed(1):''+x)+sf}return ''+v};
const pend=r=>{const j=S.smJob;return j&&j.id===r[0]?Math.max(0,j.left-(j.on?1:0)):0};
const avail=r=>Math.max(0,maxN(r)-pend(r));
const chipsFor=r=>{const q=QS[cqi()],n=q==='max'?Math.max(1,avail(r)):q,pd=pend(r);
 const rq=(ic,h,nd,t)=>'<span class="rq '+hvCls(h,nd)+'" title="'+t+': have '+h+', need '+nd+'">'+ic+'<b>'+fmtNum(h)+'/'+fmtNum(nd)+'</b></span>';
 let ci='';try{ci=icon('coin')}catch(e){ci='\u{1FA99}'}
 try{return '<span class="reqs">'+r[4].map(x=>rq(gIcon(x[0]),inv(x[0])-pd*x[1],x[1]*n,nm(x[0]))).join('')+rq(ci,S.coins-pd*r[3],r[3]*n,'Coins')+'</span>'}
 catch(e){console.error('p76 chips:',e);return '<small>'+reqText(r[4])+', '+coinText(r[3])+'</small>'}};/* p76 */'''

SMV2 = r'''const smV2=()=>{const j=S.smJob,q=QS[cqi()];
 return skillBar('smith')+'<div class="btns">'+[['bar','Smelter'],['w','Weapons'],['a','Armor'],['p','Tools']].map(c=>'<button class="btn '+(c[0]===forgeCat?'':'alt')+'" data-a="cat" data-i="'+c[0]+'">'+c[1]+'</button>').join('')+'</div><p class="h">Smelt ore into bars using coal from the Mine. All weapons, armor and tools are forged from bars (1 bar = 2 ore).</p><div class="col">'
 +RB.map(r=>{const act=!!(j&&j.id===r[0]),p=act&&j.on?Math.min(100,100*(1-leftSec(j)/j.dur)):0,av=avail(r),dis=!!(L('smith')<r[2]||(j&&!act)||(q==='max'?av<1:av<q));
  return '<div class="smelt-row'+(act?' act':'')+'" data-sr="'+r[0]+'" style="--p:'+p+'%"><button class="rec'+(L('smith')>=r[2]?'':' dim')+'" data-x="sx" data-i="'+r[0]+'" data-n="1">'+gIcon(r[0])+'<div><b>'+nm(r[0])+' \u00d7'+fmtNum(inv(r[0]))+'</b><span class="p74l"><small>Smithing '+r[2]+'</small>'+chipsFor(r)+'</span></div><span class="smt">'+(act&&j.on?lbl(j):'')+'</span></button>'
  +'<button class="btn alt" data-x="sx" data-i="'+r[0]+'" data-n="q"'+(dis?' disabled':'')+' title="Adds to the queue">'+(q==='max'?'Max ('+fmtNum(av)+')':'\u00d7'+q)+'</button>'
  +(act?'<button class="btn alt stp" data-x="sx" data-i="'+r[0]+'" data-stop="1">Stop</button>':'')
  +'<button class="btn alt cyc" data-x="sq" title="Change batch size (5 / 10 / 50 / 100 / max)">\u21c4</button></div>'}).join('')+'</div>'};
'''

HANDLER = r'''if(e.target.closest('[data-x="sq"]')){S.cq.smith=(cqi()+1)%QS.length;save();render();return}
 const b=e.target.closest('[data-x="sx"]');if(!b)return;
 if(b.dataset.stop){cancelJob();return}
 const r=rec(b.dataset.i);if(!r)return;
 const j=S.smJob;
 if(j&&j.id!==r[0]){say('The forge is busy with another recipe. Press Stop first.');try{SFX.err()}catch(_){}return}
 const av=avail(r);
 if(av<1){say(j?'Not enough materials to queue more.':missMsg('Smithing','smith',r[2],r[4],r[3]));try{SFX.err()}catch(_){}return}
 const q=QS[cqi()];let n=b.dataset.n==='q'?(q==='max'?av:q):+b.dataset.n;
 if(n>av){say('Not enough materials for '+n+'.');try{SFX.err()}catch(_){}return}
 if(j){j.left+=n;save();render();return}
 S.smJob={id:r[0],left:n,done:0,k:0,t0:Date.now(),dur:0,on:0};
 try{SFX.forge()}catch(_){}
 stepJob();render()});'''

OLD_CSS = ".p74l .rq b{font-size:12px}';"
NEW_CSS = (".p74l .rq b{font-size:12px}'\n"
           "+'.smelt-row .stp{background:#6b2a2a!important;border-color:#c0504d!important;color:#ffd9d6}';")

def region(s, start_marker, end_marker, end_inclusive):
    if s.count(start_marker) != 1:
        return None
    a = s.index(start_marker)
    b = s.find(end_marker, a)
    if b < 0:
        return None
    return a, (b + len(end_marker) if end_inclusive else b)

def main():
    if not os.path.exists(P):
        print('ABORT: run this from the repository root (Project X.html not found).'); sys.exit(1)
    with open(P, 'r', encoding='utf-8', newline='') as f:
        s = f.read()
    if MARK in s:
        print('ABORT: patch 76 is already applied.'); sys.exit(1)
    if '/* p75 */' not in s:
        print('ABORT: patch 75 is not applied. Apply patch 75 first.'); sys.exit(1)
    nl = '\r\n' if '\r\n' in s else '\n'
    fix = lambda t: t.replace('\n', nl)

    specs = [
        ('const chipsFor=', '/* p75 */', True, HELPERS_AND_CHIPS),
        ('const smV2=()=>{', 'const _sm3=VIEWS.smith;', False, SMV2),
        ('''if(e.target.closest('[data-x="sq"]'))''', 'stepJob();render()});', True, HANDLER),
    ]
    spans = []
    for sm, em, inc, new in specs:
        r = region(s, sm, em, inc)
        if r is None:
            print('ABORT: could not locate the block starting with: ' + sm); sys.exit(1)
        spans.append((r[0], r[1], new))
    if s.count(OLD_CSS) != 1:
        print('ABORT: CSS anchor not found exactly once.'); sys.exit(1)
    if not (spans[0][1] <= spans[1][0] or spans[1][1] <= spans[0][0]):
        print('ABORT: blocks overlap unexpectedly.'); sys.exit(1)

    bak = os.path.join('..', 'Project-X-before-patch76.html')
    shutil.copyfile(P, bak)
    for a, b, new in sorted(spans, key=lambda x: -x[0]):
        s = s[:a] + fix(new) + s[b:]
    s = s.replace(OLD_CSS, fix(NEW_CSS))
    with open(P, 'w', encoding='utf-8', newline='') as f:
        f.write(s)
    print('OK: patch 76 applied. Backup saved at', os.path.abspath(bak))
    print('Next: python tools\\sync_src.py "Project X.html"  then  --check')

main()
