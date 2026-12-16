#!/usr/bin/env python3
"""Step 50 (run after step 49): Battle log new-event marker and unseen counter. Display only.
 - New events get a short gold side bar that fades out.
 - Scrolled up: a "N new" button beside Clear log jumps to the newest; the view does not move.
 - Window closed: the count shows on the Battle log tab button.
Usage (repo root): python tools/patches/combat_log_unseen_step50.py "Project X.html"
Then: python tools/sync_src.py "Project X.html"
Refuses unless each anchor occurs exactly once; makes .bak-logunseen; idempotent. Undo: restore that backup."""
import shutil, sys
from pathlib import Path

TAG = "/*rsk-logunseen-v1*/"

JS = TAG + r'''
  var known=new WeakSet(),born=new WeakMap(),unseen=new Set(),arr=null,rows=[],atEnd=true,jb=null,bd=null,GT=1600;
  var us=document.createElement('style');
  us.textContent='#rcp-blog .rcp-panes{overflow-anchor:none}#rcp-blog .rce{padding-left:7px}'+
    '.rce-glow{animation:rceGlow 1.6s ease-out both}@keyframes rceGlow{0%,45%{box-shadow:inset 3px 0 0 #ffd36a,inset 14px 0 12px -10px #ffd36a}100%{box-shadow:inset 3px 0 0 rgba(255,211,106,0),inset 14px 0 12px -10px rgba(255,211,106,0)}}'+
    '.rce-jump{position:absolute;top:6px;z-index:5;padding:2px 8px;font:700 10px system-ui,Arial,sans-serif;border:1px solid #d7b169;border-radius:999px;background:#2a4a6e;color:#fff;cursor:pointer;white-space:nowrap}.rce-jump:hover{box-shadow:0 0 9px rgba(215,177,105,.6)}.rce-jump[hidden],.rce-bd[hidden]{display:none}'+
    '.rcp-h[aria-controls="rcp-blog"]{position:relative}.rce-bd{position:absolute;top:-7px;left:50%;transform:translateX(-50%);min-width:18px;padding:0 4px;box-sizing:border-box;font:700 10px/16px system-ui,Arial,sans-serif;border-radius:999px;background:#b3262e;border:1px solid #ff9a9a;color:#fff;text-align:center}';
  document.head.appendChild(us);
  function scr(){return document.querySelector('#rcp-blog .rcp-panes')}
  function shown(sc){var w=document.getElementById('rcp-blog');return !!(w&&sc&&w.classList.contains('open')&&sc.offsetParent!==null&&sc.clientHeight>20)}
  function toEnd(){var sc=scr();atEnd=true;if(sc)sc.scrollTop=sc.scrollHeight;sync2()}
  function glow(e){var t=born.get(e),a=t?Date.now()-t:GT;return a<GT?' rce-glow" style="animation-delay:-'+a+'ms':''}
  function before(l){
    var sc=scr(),keep=null,first=arr!==l,i,els,top;arr=l;
    if(first)unseen.clear();
    l.forEach(function(e){if(known.has(e))return;known.add(e);if(first)return;born.set(e,Date.now());if(e[0]!=='sep'&&!(atEnd&&shown(sc)))unseen.add(e)});
    if(!atEnd&&shown(sc)){els=sc.querySelectorAll('.rce');top=sc.getBoundingClientRect().top;
      for(i=0;i<els.length;i++){var r=els[i].getBoundingClientRect();if(r.bottom>top){keep={e:rows[i],y:r.top};break}}}
    return keep;
  }
  function after(l,keep){
    rows=l.slice().reverse();var sc=scr();if(!sc)return;
    if(atEnd){sc.scrollTop=sc.scrollHeight}
    else if(keep){var el=sc.querySelectorAll('.rce')[rows.indexOf(keep.e)];if(el)sc.scrollTop+=el.getBoundingClientRect().top-keep.y}
    sync2();
  }
  function sync2(){
    var sc=scr(),w=document.getElementById('rcp-blog'),h=document.querySelector('.rcp-h[aria-controls="rcp-blog"]');if(!sc||!w||!h)return;
    var on=shown(sc),l=log();
    unseen.forEach(function(e){if(l.indexOf(e)<0)unseen.delete(e)});
    if(on){
      if(atEnd){if(sc.scrollHeight-sc.scrollTop-sc.clientHeight>1)sc.scrollTop=sc.scrollHeight;unseen.clear()}
      else{var els=sc.querySelectorAll('.rce'),bot=sc.getBoundingClientRect().bottom;for(var i=0;i<els.length;i++)if(els[i].getBoundingClientRect().bottom<=bot+2)unseen.delete(rows[i])}
    }
    var n=unseen.size,body=w.querySelector('.rcp-body'),x=body.querySelector('.rce-x');
    if(!jb){jb=document.createElement('button');jb.type='button';jb.className='rce-jump';jb.addEventListener('click',toEnd);body.appendChild(jb)}
    if(!bd){bd=document.createElement('span');bd.className='rce-bd';h.appendChild(bd)}
    jb.hidden=!(n&&on);bd.hidden=!(n&&!on);
    var t='\u2193 '+n+' new';if(jb.textContent!==t)jb.textContent=t;
    t=n>99?'99+':String(n);if(bd.textContent!==t)bd.textContent=t;
    jb.style.right=(x?x.offsetWidth+16:10)+'px';
  }
  document.addEventListener('scroll',function(e){var sc=e.target;if(sc!==scr()||!shown(sc))return;atEnd=sc.scrollHeight-sc.scrollTop-sc.clientHeight<30;safe(sync2)},true);
  setInterval(function(){safe(sync2)},250);
  '''

EDITS = [
 ("state", "var seen=null,was=false,cnt=-1;", JS + "var seen=null,was=false,cnt=-1;"),
 ("scroll logic", "var sc=el.parentNode,stick=cnt<0||!sc||sc.scrollHeight-sc.scrollTop-sc.clientHeight<30;cnt=l.length;setTimeout(function(){if(stick&&sc)sc.scrollTop=sc.scrollHeight},0);el.innerHTML=", "var keep=before(l);el.innerHTML="),
 ("row class", """'<div class="rce rce-'+e[0]+'">'""", """'<div class="rce rce-'+e[0]+glow(e)+'">'"""),
 ("after render", """:'<p class="rcp-soon">No fights yet.</p>';""", """:'<p class="rcp-soon">No fights yet.</p>';after(l,keep);"""),
]

def main():
    if len(sys.argv) < 2:
        print('Usage: python tools/patches/combat_log_unseen_step50.py "Project X.html"'); sys.exit(1)
    p = Path(sys.argv[1])
    with open(p, encoding="utf-8", newline="") as f:
        s = f.read()
    if TAG in s:
        print("OK: already applied; nothing changed."); return
    for name, old, new in EDITS:
        if s.count(old) != 1:
            print(f"REFUSED: {name} anchor expected once, found {s.count(old)}. Nothing changed."); sys.exit(1)
    for name, old, new in EDITS:
        s = s.replace(old, new, 1)
    shutil.copy2(p, p.with_name(p.name + ".bak-logunseen"))
    with open(p, "w", encoding="utf-8", newline="") as f:
        f.write(s)
    print("OK: patched. Backup: " + p.name + ".bak-logunseen")

if __name__ == "__main__":
    main()
