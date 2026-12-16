#!/usr/bin/env python3
"""Screen B (between rooms / chest / camp), step 25.

- Removes the old cave-name/dots card (.card2) and everything under the door
  (HP/Shield/Energy bars, status + ATK/DEF/CRIT lines, Eat food / Heal potion, old Leave button).
  Only the stage is left; the Battle log side panel is untouched.
- Adds a NEW bar ABOVE the stage: dungeon name + "Room X of N", a continuous progress bar with
  one mark per room (camp rooms tinted, a star for the chest), and beside it a small door icon
  with the words "Leave dungeon" (same data-a="dgout" action).
- Combat screen (C) and screen A are NOT touched (hud(true) / list view unchanged).

Usage (repo root):  python tools/patches/screen_b_roombar_step25.py "Project X.html"
Then:               python tools/sync_src.py "Project X.html"   and   --check
Safe: refuses unless each anchor occurs exactly once; makes .bak-roombar (never `git add` it);
running twice changes nothing.
"""
import shutil, sys
from pathlib import Path

OLD_JS = ("return h+st+'<div class=\"card2\"><b>'+d.n+'</b><span>'+dots+'</span></div>'+hud(false)+"
          "'<div class=\"btns\"><button class=\"btn alt\" data-a=\"dgout\">Leave dungeon</button></div>';")
NEW_JS = (
 "const n=DGR.length,cl=S.dg.chest?n:S.dg.room,"
 "mk=DGR.map((x,i)=>'<b class=\"rm'+(i<cl?' d':(i===cl?' c':''))+(x==='r'?' f':'')+'\"></b>').join('');"
 "return h+'<div class=\"rsk-rbar\"><div class=\"rb-main\"><div class=\"rb-top\"><span>'+d.n+'</span><span>'"
 "+(S.dg.chest?'Treasure room':'Room '+Math.min(S.dg.room+1,n)+' of '+n)+'</span></div>"
 "<div class=\"rb-row\"><div class=\"rb-track\"><i style=\"width:'+(cl/n*100)+'%\"></i>"
 "<div class=\"rb-marks\" style=\"grid-template-columns:repeat('+n+',1fr)\">'+mk+'</div></div>"
 "<b class=\"rm s'+(S.dg.chest?' c':'')+'\"></b></div></div>"
 "<button class=\"rsk-leave\" data-a=\"dgout\"><svg viewBox=\"0 0 16 16\" width=\"16\" height=\"16\" aria-hidden=\"true\">"
 "<path d=\"M3 14V2.5h7V14M1.5 14h13M7.5 8.2h.01\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.6\" "
 "stroke-linecap=\"round\" stroke-linejoin=\"round\"/></svg><span>Leave dungeon</span></button></div>'+st;"
)

MARK = "/*rsk-frame-v1: Adventuring frames A/B/C share one size (940x430), desktop only*/"
CSS = (
 "/*rsk-roombar-v1: screen B room bar above the stage*/\n"
 ".rsk-rbar{display:flex;align-items:center;gap:12px;width:100%;box-sizing:border-box;margin:0 0 8px;padding:8px 12px;"
 "background:var(--card);border:2px solid var(--line);border-radius:12px}\n"
 ".rsk-rbar .rb-main{flex:1;min-width:0;display:flex;flex-direction:column;gap:5px}\n"
 ".rsk-rbar .rb-top{display:flex;justify-content:space-between;gap:8px;font-size:13px;font-weight:700}\n"
 ".rsk-rbar .rb-row{display:flex;align-items:center;gap:8px}\n"
 ".rsk-rbar .rb-track{position:relative;flex:1;height:14px;border-radius:8px;background:#0006;border:1px solid var(--line);overflow:hidden}\n"
 ".rsk-rbar .rb-track>i{position:absolute;left:0;top:0;bottom:0;background:linear-gradient(90deg,#4f9d5d,#7bd88a);transition:width .4s}\n"
 ".rsk-rbar .rb-marks{position:absolute;inset:0;display:grid;align-items:center;justify-items:center}\n"
 ".rsk-rbar .rm{display:block;width:8px;height:8px;border-radius:50%;background:#ffffff40;box-sizing:border-box}\n"
 ".rsk-rbar .rm.d{background:#fff;box-shadow:0 0 0 1px #0006}\n"
 ".rsk-rbar .rm.c{background:#ffd76a;box-shadow:0 0 0 2px #ffd76a66}\n"
 ".rsk-rbar .rm.f:not(.d):not(.c){background:#ff9a4d99}\n"
 ".rsk-rbar .rm.s{width:12px;height:12px;border-radius:2px;clip-path:polygon(50% 0,62% 36%,100% 38%,70% 60%,80% 100%,50% 76%,20% 100%,30% 60%,0 38%,38% 36%);background:#ffffff40}\n"
 ".rsk-rbar .rm.s.c{background:#ffd76a}\n"
 ".rsk-leave{display:inline-flex;align-items:center;gap:6px;flex:none;cursor:pointer;color:inherit;font:inherit;font-size:13px;font-weight:700;"
 "padding:8px 12px;border-radius:10px;background:#00000040;border:2px solid var(--line)}\n"
 ".rsk-leave:hover{background:#ffffff1a}\n"
)

def main():
    if len(sys.argv) < 2:
        print('Usage: python tools/patches/screen_b_roombar_step25.py "Project X.html"'); sys.exit(1)
    p = Path(sys.argv[1])
    if not p.is_file():
        print(f"File not found: {p}"); sys.exit(1)
    with open(p, encoding="utf-8", newline="") as f:
        s = f.read()
    crlf = "\r\n" in s
    nl = (lambda x: x.replace("\n", "\r\n")) if crlf else (lambda x: x)
    if "/*rsk-roombar-v1" in s and OLD_JS not in s:
        print("OK: already applied; nothing changed."); return
    for name, a in (("JS anchor", OLD_JS), ("CSS marker", MARK)):
        n = s.count(a)
        if n != 1:
            print(f"REFUSED: {name} expected once, found {n}. Nothing changed."); sys.exit(1)
    shutil.copy2(p, p.with_name(p.name + ".bak-roombar"))
    s = s.replace(OLD_JS, NEW_JS, 1).replace(MARK, nl(CSS) + MARK, 1)
    with open(p, "w", encoding="utf-8", newline="") as f:
        f.write(s)
    print("OK: patched. Backup: " + p.name + ".bak-roombar")

if __name__ == "__main__":
    main()
