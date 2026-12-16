#!/usr/bin/env python3
"""Step 39: dungeon trail bar, shown between rooms (B) AND in combat (C).
No box around it; dungeon name centred; one icon per room (monster, elite, campfire, boss, greater
boss, chest) - hollow while undiscovered, boss icons larger; the green line glides to the new room
(works across re-renders). "Leave dungeon" is a separate button and now also ends the current fight.
Independent of step 38 (new class names).
Usage (repo root): python tools/patches/dungeon_trail_bar_step39.py "Project X.html"
Refuses unless each anchor occurs exactly once; makes .bak-trail; idempotent.
"""
import re, shutil, sys
from pathlib import Path

TAG = "/*rsk-trail-v1*/"
MARK = "/*rsk-frame-v1: Adventuring frames A/B/C share one size (940x430), desktop only*/"
B_RE = re.compile(r"const n=DGR\.length,cl=S\.dg\.chest\?n:S\.dg\.room,.*?<span>Leave dungeon</span></button></div>'\+st;")
B_NEW = "return h+rskTrail()+st;"
C_OLD = "return h+stage('s-fight','atk',S.dg?'dungeon':'arena',"
C_NEW = "return h+(S.dg?rskTrail():'')+stage('s-fight','atk',S.dg?'dungeon':'arena',"
L_OLD = "function dgLeave(){S.dg=null;"
L_NEW = "function dgLeave(){fight=null;S.dg=null;"

FN = TAG + r"""
function rskTrail(){
  var d=dgDef(),n=DGR.length,cl=S.dg.chest?n:S.dg.room,total=n+1,now=Date.now();
  var m=window.__trail;
  if(!m||m.k!==S.dg.id||cl<m.to)m=window.__trail={k:S.dg.id,from:cl,to:cl,t:0};
  else if(cl!==m.to){m.from=m.to;m.to=cl;m.t=now}
  var pct=function(i){return (i+.5)/total*100},age=now-m.t;
  var P={f:'<path d="M5 9 3 3l5 3h8l5-3-2 6c1 2 1 4 0 6-1 3-4 5-7 5s-6-2-7-5c-1-2-1-4 0-6Z"/><path d="M9 11h.01M15 11h.01M9 15l3 1 3-1"/>',
    e:'<path d="M6 10C3 9 2 6 3 2c1 3 3 4 6 4h6c3 0 5-1 6-4 1 4 0 7-3 8 1 2 1 4 0 6-1 3-3 5-6 5s-5-2-6-5c-1-2-1-4 0-6Z"/><path d="m8 11 3 1M16 11l-3 1M9 16h6"/>',
    r:'<path d="M12 3c1 3 5 5 5 9a5 5 0 0 1-10 0c0-2 1-3 2-4 0 2 1 3 2 3-1-3 0-6 1-8ZM4 19l16 3M20 19 4 22"/>',
    b:'<path d="M12 2a8 8 0 0 0-8 8c0 3 1 4 3 6v4h10v-4c2-2 3-3 3-6a8 8 0 0 0-8-8Z"/><path d="M8.5 11h.01M15.5 11h.01M10 20v-2M14 20v-2M12 14v1"/>',
    z:'<path d="M5 7 4 2l4 3 4-4 4 4 4-3-1 5M12 8a7 7 0 0 0-7 7c0 2 1 3 3 4v3h8v-3c2-1 3-2 3-4a7 7 0 0 0-7-7Z"/><path d="M9 15h.01M15 15h.01M12 18v.5"/>',
    x:'<path d="M3 10c0-3 2-5 4-5h10c2 0 4 2 4 5v10H3ZM3 11h18M10 11v4h4v-4"/>'};
  var nodes=DGR.concat('x').map(function(r,i){
    var st=i<cl?' d':(i===cl?' c':''),big=(r==='b'||r==='z')?' big':'';
    var delay=(i===cl&&age<1300)?' style="animation-delay:'+(700-age)+'ms"':'';
    return '<span class="tn'+st+big+(st===' c'&&age<1300?' in':'')+'"'+delay+'><svg viewBox="0 0 24 24">'+P[r]+'</svg></span>'}).join('');
  var fill=age<900?'--a:'+pct(m.from)+'%;width:'+pct(cl)+'%;animation:trailfill .9s ease-in-out '+(-age)+'ms both':'width:'+pct(cl)+'%';
  return '<div class="rsk-trail"><span class="tr-side"></span><div class="tr-main"><div class="tr-name">'+d.n+'</div><div class="tr-sub">'+
    (S.dg.chest?'Treasure room':'Room '+Math.min(S.dg.room+1,n)+' of '+n)+'</div><div class="tr-road"><i class="tr-line"></i><i class="tr-fill" style="'+fill+'"></i>'+
    '<div class="tr-nodes" style="grid-template-columns:repeat('+total+',1fr)">'+nodes+'</div></div></div>'+
    '<div class="tr-side"><button class="tr-leave" data-a="dgout">Leave dungeon</button></div></div>';
}
"""

CSS = ("/*rsk-trail-css-v1*/\n"
".rsk-trail{display:flex;align-items:center;gap:6px;width:100%;box-sizing:border-box;margin:0 0 8px;color:#fff;"
"background:radial-gradient(closest-side,#07101fa6,#07101f66 65%,#07101f00);text-shadow:0 1px 3px #000,0 0 6px #000}\n"
".rsk-trail .tr-side{width:128px;flex:none;display:flex;justify-content:flex-end}\n"
".rsk-trail .tr-main{flex:1;min-width:0;text-align:center}\n"
".rsk-trail .tr-name{font-size:17px;font-weight:800;line-height:1.2}\n"
".rsk-trail .tr-sub{font-size:11px;opacity:.85;line-height:1.3}\n"
".rsk-trail .tr-road{position:relative;height:38px;margin-top:2px}\n"
".rsk-trail .tr-line,.rsk-trail .tr-fill{position:absolute;left:0;top:17px;height:4px;border-radius:4px}\n"
".rsk-trail .tr-line{left:6%;right:6%;background:#ffffff40}\n"
".rsk-trail .tr-fill{background:linear-gradient(90deg,#4f9d5d00,#4f9d5d 8%,#7bd88a);box-shadow:0 0 8px #7bd88a99}\n"
"@keyframes trailfill{from{width:var(--a)}}\n"
"@keyframes trailpop{0%{scale:1}50%{scale:1.3}100%{scale:1}}\n"
".rsk-trail .tr-nodes{position:absolute;inset:0;display:grid;align-items:center;justify-items:center}\n"
".rsk-trail .tn{display:grid;place-items:center;width:28px;height:28px;border-radius:50%;box-sizing:border-box;"
"background:#0b1424e6;border:2px dashed #ffffff66;color:#ffffff80}\n"
".rsk-trail .tn svg{width:17px;height:17px;fill:none;stroke:currentColor;stroke-width:1.6;stroke-linecap:round;stroke-linejoin:round}\n"
".rsk-trail .tn.big{width:36px;height:36px}\n"
".rsk-trail .tn.big svg{width:23px;height:23px}\n"
".rsk-trail .tn.d{border:2px solid #d9ffe0;background:#4f9d5d;color:#fff}\n"
".rsk-trail .tn.c{border:2px solid #ffd76a;color:#ffd76a;box-shadow:0 0 10px #ffd76acc}\n"
".rsk-trail .tn.in{animation:trailpop .5s both}\n"
".rsk-trail .tr-leave{cursor:pointer;font:inherit;font-size:12px;font-weight:700;color:#fff;background:#07101fa6;"
"border:1px solid #ffffff40;border-radius:999px;padding:8px 12px;white-space:nowrap;text-shadow:none}\n"
".rsk-trail .tr-leave:hover{background:#8a2f2fcc}\n"
"@media (min-width:901px){.rsk-trail{position:relative;z-index:6;top:8px;height:90px;width:calc(100% - 16px);margin:0 auto -98px;pointer-events:none}"
".rsk-trail .tr-leave{pointer-events:auto}}\n"
"@media (max-width:900px){.rsk-trail{flex-wrap:wrap;justify-content:center}.rsk-trail .tr-side:first-child{display:none}"
".rsk-trail .tr-main{flex:1 0 100%}.rsk-trail .tn{width:22px;height:22px}.rsk-trail .tn.big{width:28px;height:28px}"
".rsk-trail .tn svg{width:13px;height:13px}}\n"
"@media (prefers-reduced-motion:reduce){.rsk-trail .tr-fill,.rsk-trail .tn{animation:none!important}}\n")

def main():
    if len(sys.argv) < 2:
        print('Usage: python tools/patches/dungeon_trail_bar_step39.py "Project X.html"'); sys.exit(1)
    p = Path(sys.argv[1])
    with open(p, encoding="utf-8", newline="") as f:
        s = f.read()
    if TAG in s:
        print("OK: already applied; nothing changed."); return
    for name, c in (("screen B", len(B_RE.findall(s))), ("screen C", s.count(C_OLD)),
                    ("dgLeave", s.count(L_OLD)), ("css marker", s.count(MARK))):
        if c != 1:
            print(f"REFUSED: {name} anchor expected once, found {c}. Nothing changed."); sys.exit(1)
    nl = (lambda x: x.replace("\n", "\r\n")) if "\r\n" in s else (lambda x: x)
    shutil.copy2(p, p.with_name(p.name + ".bak-trail"))
    s = B_RE.sub(lambda m: B_NEW, s, 1).replace(C_OLD, C_NEW, 1)
    s = s.replace(L_OLD, nl(FN.lstrip()) + L_NEW, 1)
    end = s.index("</style>", s.index(MARK))
    s = s[:end] + nl(CSS) + s[end:]
    with open(p, "w", encoding="utf-8", newline="") as f:
        f.write(s)
    print("OK: patched. Backup: " + p.name + ".bak-trail")

if __name__ == "__main__":
    main()
