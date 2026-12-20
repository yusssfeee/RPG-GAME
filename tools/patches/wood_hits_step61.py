#!/usr/bin/env python3
r"""Step 61: woodcutting becomes HIT-BASED. One tap = one hit (1 damage, axe hook wDmg() for later steps).
 - removes the timing ring, perfect/streak/Frenzy and the random events (bird nests, falling branches)
 - normal tree = 8 hits for oak (current hp x1.6); STRONG tree (20% chance) = x1.5 hits, golden glow, x1.5 logs and XP
 - logs per tree: 4 normal / 6 strong; Sawmill upgrade adds +1 log per level (max +2) -> up to 6 normal / 9 strong
 - forests, tree types, forest bonuses and upgrades (axeup lowers hits) are kept
Usage (repo root): python tools/patches/wood_hits_step61.py "Project X.html"
Then: python tools/sync_src.py "Project X.html"   and   python tools/sync_src.py "Project X.html" --check
Refuses unless every anchor occurs exactly once; makes .bak-wood61; idempotent."""
import shutil, sys
from pathlib import Path

DONE = "/*rsk-wood-hits-v61*/"

NEW_TREE = r'''/*rsk-wood-hits-v61*/
function newTree5(){
  const list=pool5();let r=Math.random()*list.reduce((a,x)=>a+x[1],0),t=list[0][0];
  for(const[tt,w]of list){r-=w;if(r<=0){t=tt;break}}
  const f=foAt(W5.fo),strong=Math.random()<.2;
  let hp=t.hp*1.6*(strong?1.5:1)*(f.giant?1.5:1)*(f.tough?1.1:1)*(1-.08*S.up.axeup);
  hp=Math.max(2,Math.round(hp));
  W5.tree={t,hp,max:hp,hits:0,perf:0,strong};W5.ring=null;W5.ev=null;
}
const w5Nm=T=>(T.strong?'Strong ':'')+T.t.n+' tree';
const wDmg=()=>1;
'''

NEW_SCENE = r'''function sceneHTML(){
  const f=foAt(W5.fo);if(!W5.tree)newTree5();const T=W5.tree,t=T.t;W5.ev=null;
  const spn=W5.sp==='any'?'Any tree':(TR2.find(x=>x.id===W5.sp)||{n:'Any tree'}).n;
  return '<div id="w5skill">'+skillBar('wood')+'</div>'
   +'<div class="w5-bar"><button class="btn alt" data-w5="leave">◀ Leave forest</button><div class="info"><b>'+f.n+'</b> · '+f.type+'<br>Target: '+spn+'</div></div>'
   +'<div class="w5-stage" id="w5s" data-w5="tap"><div class="w5-bg w5-'+f.bg+'" style="'+(f.f?'filter:'+f.f:'')+'"></div><div class="w5-rays"></div><div class="w5-amb" id="w5amb"></div>'
   +'<div class="w5-hpbar"><i id="w5hp" style="width:'+(T.hp/T.max*100)+'%"></i></div><div class="w5-name" id="w5nm">'+w5Nm(T)+'</div>'
   +'<div class="w5-tree" id="w5tree"'+(T.strong?' style="filter:drop-shadow(0 0 8px #ffd35a)"':'')+'>'+treeSvg(t)+'<div class="w5-notches" id="w5notch"></div></div>'
   +'<div class="w5-axe" id="w5axe">'+icon('spr:axe')+'</div>'
   +'<div class="w5-msg" id="w5msg">Tap the tree to swing your axe. Every tap is one hit.</div></div>'
   +'<button class="btn full" data-w5="swing" style="margin-top:8px">Swing axe</button>'
   +'<div class="w5-stats"><div><b id="w5s1">'+W5.fells+'</b>trees felled</div><div><b id="w5s2">'+W5.logs+'</b>logs</div></div>'
   +'<p class="h">Tap the tree (or the button) to chop. Strong trees take more hits but give 1.5x the logs.</p>'
   +'<div class="ttl">Your logs</div>'+logsRow();
}
'''

NEW_SWING = r'''function wSwing(e,viaBtn){
  const now=performance.now(),s=$s(),tr=document.getElementById('w5tree');
  if(!s||!tr||W5.busy||!W5.tree||now<(W5.cd||0))return;
  W5.cd=now+140;
  const T=W5.tree,dmg=wDmg();if(T.hp<=0)return;
  T.hits++;W5.hits++;
  const rx=78+Math.random()*60,ry=70+Math.random()*130;W5.side=rx<105?-1:1;
  const ax=document.getElementById('w5axe');
  if(ax)ani(ax,[{transform:'scaleX(-1) rotate(-12deg)'},{transform:'scaleX(-1) translate(-20px,-30px) rotate(-70deg)',offset:.35},{transform:'scaleX(-1) translate(60px,10px) rotate(28deg)',offset:.6},{transform:'scaleX(-1) rotate(-12deg)'}],{duration:300,easing:'cubic-bezier(.4,0,.2,1)'});
  setTimeout(()=>{
    const s2=$s(),t2=document.getElementById('w5tree');if(!s2||!t2||W5.tree!==T||T.hp<=0)return;
    T.hp-=dmg;sfx('chop');
    ani(t2,[{transform:'rotate(0)'},{transform:'rotate(-3.5deg)',offset:.3},{transform:'rotate(2.5deg)',offset:.7},{transform:'rotate(0)'}],{duration:220,easing:'ease-out'});
    const sx=t2.offsetLeft+rx,sy=t2.offsetTop+ry;
    for(let i=0;i<6;i++)wFly(s2,'w5-chip',{left:sx+'px',top:sy+'px',background:T.t.trunk},[{transform:'translate(0,0) rotate(0)',opacity:1},{transform:'translate('+(Math.random()*140-70)+'px,'+(Math.random()*-90-10)+'px) rotate(280deg)',opacity:0}],600);
    for(let i=0;i<3;i++)wFly(s2,'w5-leaf',{left:(t2.offsetLeft+50+Math.random()*110)+'px',top:(t2.offsetTop+20+Math.random()*60)+'px',background:T.t.leaf},[{transform:'translate(0,0) rotate(0)',opacity:1},{transform:'translate('+(Math.random()*80-40)+'px,150px) rotate(300deg)',opacity:0}],1400,'ease-in');
    const nb=document.getElementById('w5notch');if(nb){const n=document.createElement('i');n.className='w5-notch';n.style.left=(rx-19)+'px';n.style.top=(ry-4)+'px';n.style.width=(26+Math.min(30,dmg*4))+'px';n.style.transform='rotate('+(Math.random()*24-12)+'deg)';nb.appendChild(n)}
    wText(s2,sx-30,sy-40,'-'+dmg,false);
    const hp=document.getElementById('w5hp');if(hp)hp.style.width=Math.max(0,T.hp/T.max*100)+'%';
    wStatsUI();
    if(T.hp<=0){wFell(s2,t2,T)}
    else if(T.hp<=T.max*.3){wmsg('The trunk is creaking...');sfx('creak')}
  },170);
}
'''

NEW_LOOP = r'''/* ---------- ambient loop (hit-based chopping, step 61) ---------- */
function wEndEv(){W5.ev=null}
function w5Loop(){
  const s=$s();
  if(!s||S.tab!=='wood'||W5.st!=='scene'){W5.raf=0;return}
  const now=performance.now(),dt=Math.min(.1,(now-(W5.last||now))/1000);W5.last=now;
  if(!W5.tree)newTree5();
  W5.ambT-=dt;const am=document.getElementById('w5amb');
  if(am&&W5.ambT<=0&&am.children.length<9){W5.ambT=.7+Math.random()*.8;const l=document.createElement('i');l.className='w5-leaf';l.style.left=(Math.random()*100)+'%';l.style.background=(W5.tree?W5.tree.t.leaf:'#6fbf5a');l.style.opacity='.8';am.appendChild(l);
    ani(l,[{transform:'translate(0,0) rotate(0)'},{transform:'translate('+(Math.random()*120-40)+'px,'+(s.clientHeight+30)+'px) rotate('+(Math.random()*540)+'deg)'}],{duration:5000+Math.random()*3000,easing:'ease-in-out',fill:'forwards'});setTimeout(()=>l.remove(),8200)}
  W5.raf=requestAnimationFrame(w5Loop);
}
/* ---------- input ---------- */
'''

NEW_FELL = r'''let q=Math.round((4+Math.min(2,S.up.sawup||0))*(T.strong?1.5:1));
  if(f.giant)q++;
  if(Math.random()<f.bonus+.03*w8Tier(f.id))q++;if(f.extra&&Math.random()<f.extra)q++;
  '''

NEW_MSG = r'''wmsg((T.strong?'Strong tree! ':'Timber! ')+'+'+q+' '+t.n+' log'+(q>1?'s':''));
    '''

# (name, start anchor, end anchor or None, replacement). With an end anchor the span [start, end) is replaced and end is kept.
SPANS = [
 ("tree",  "function newTree5(){", "function pickHTML(){", NEW_TREE),
 ("scene", "function sceneHTML(){", "VIEWS.wood=()=>{", NEW_SCENE),
 ("swing", "function wSwing(e,viaBtn){", "function wFell(s,tr,T){", NEW_SWING),
 ("events", "/* ---------- random events: nests and falling branches ---------- */", "const WFAST=new Set(", NEW_LOOP),
 ("fell-q", "const ratio=T.hits?T.perf/T.hits:0,stars=ratio>=.7?3:ratio>=.4?2:1;", "wBanner(s,'TIMBER!','24%');sfx('timber');", NEW_FELL),
 ("fell-msg", "wmsg('Clean cut '+", "const sk=document.getElementById('w5skill');if(sk)", NEW_MSG),
]
# (name, old, new) plain single replacements
REPL = [
 ("xp", "t.xp*f.xp*(.9+.1*stars)*", "t.xp*f.xp*(T.strong?1.5:1)*"),
 ("respawn-name", "if(nm2)nm2.textContent=W5.tree.t.n+' tree';", "if(nm2)nm2.textContent=w5Nm(W5.tree);t2.style.filter=W5.tree.strong?'drop-shadow(0 0 8px #ffd35a)':'';"),
 ("act-events", "else if(a==='nest'||a==='dodge')wDoEv(a);", ""),
 ("enter-ring", ";if(!W5.ring)w5NewRing(0)", ""),
]

def main():
    if len(sys.argv) < 2:
        print('Usage: python tools/patches/wood_hits_step61.py "Project X.html"'); sys.exit(1)
    p = Path(sys.argv[1])
    with open(p, encoding="utf-8", newline="") as f:
        s = f.read()
    if DONE in s:
        print("OK: already applied; nothing changed."); return
    # check every anchor before touching anything (end anchor = first occurrence AFTER its start anchor)
    for name, a, b, _ in SPANS:
        if s.count(a) != 1:
            print(f"REFUSED: {name} start anchor expected once, found {s.count(a)}. Nothing changed."); sys.exit(1)
        if s.find(b, s.index(a)) < 0:
            print(f"REFUSED: {name} end anchor not found after start anchor. Nothing changed."); sys.exit(1)
    for name, a, b, new in SPANS:
        i = s.index(a); j = s.index(b, i)
        s = s[:i] + new + s[j:]
    for name, a, b in REPL:
        if s.count(a) != 1:
            print(f"REFUSED: {name} anchor expected once, found {s.count(a)}. Nothing changed."); sys.exit(1)
        s = s.replace(a, b, 1)
    shutil.copy2(p, p.with_name(p.name + ".bak-wood61"))
    with open(p, "w", encoding="utf-8", newline="") as f:
        f.write(s)
    print("OK: patched. Backup: " + p.name + ".bak-wood61")

if __name__ == "__main__":
    main()
