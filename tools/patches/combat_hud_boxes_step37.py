#!/usr/bin/env python3
"""Step 37: (1) hero strip (portrait + HP/Energy bars) sits in a box above the Battle log's LEFT edge,
(2) ability buttons fill a box above its RIGHT edge, (3) monster name/HP/armor bars float right above the
monster's head with a size that follows the monster.
Root cause of the old offset: #pane has CSS zoom (~0.91), so fixed children were scaled; dock() now divides by that zoom.
Usage (repo root): python tools/patches/combat_hud_boxes_step37.py "Project X.html"
Refuses unless every anchor occurs exactly once; makes .bak-hudboxes; idempotent.
"""
import shutil, sys
from pathlib import Path

TAG = "rsk-hudpos-v1"
MARK = "/*rsk-frame-v1: Adventuring frames A/B/C share one size (940x430), desktop only*/"

J1 = "set('--rsk-hl',Math.round(r.left)+'px');set('--rsk-hr',Math.round(document.documentElement.clientWidth-r.right)+'px');"
J1N = ("var pz=parseFloat(getComputedStyle(document.getElementById('pane')||document.body).zoom)||1,"
       "av=r.width-19,hw=Math.min(283,Math.round(av*.4)),aw=Math.min(407,Math.round(av-hw)),"
       "nb=document.querySelectorAll('.v4abar .v4ab').length||6,"
       "bsz=Math.max(38,Math.min(64,Math.floor((aw-(nb-1)*6*pz)/nb))),abw=nb*bsz+(nb-1)*6*pz;"
       "set('--rsk-hl',Math.round(r.left/pz)+'px');"
       "set('--rsk-hr',Math.round((document.documentElement.clientWidth-r.right+7)/pz)+'px');"
       "set('--rsk-al',Math.round((r.right-7-abw)/pz)+'px');set('--rsk-hw',Math.round(hw/pz)+'px');set('--rsk-hh',Math.round(74/pz)+'px');")
J2 = "set('--rsk-hb',Math.round(document.documentElement.clientHeight-r.top+8)+'px');"
J2N = "set('--rsk-hb',Math.round((document.documentElement.clientHeight-r.top+9)/pz)+'px');"
J3 = "set('--rsk-bs',Math.max(38,Math.min(56,Math.floor((r.width-262-36)/7)))+'px');"
J3N = "set('--rsk-bs',Math.round(bsz/pz)+'px');"
J4 = "dy=Math.max(dy,b.getBoundingClientRect().bottom+(window.scrollY||0)+4-top)}"
J4N = "}"
J5 = "if(!hp)[].forEach.call(st.querySelectorAll('.tip'),function(q){if(q.style.translate!==t)q.style.translate=t});"
J5N = J5 + "rskBars();"
J6 = "function aim(){rune();dock();"
BARS = (
    "/*" + TAG + "*/function rskBars(){"
    "var st=document.getElementById('stg'),el=document.getElementById('eo'),pn=document.getElementById('pane');"
    "if(!st||!el||!pn)return;var sty=st.style,"
    "on=document.body.classList.contains('rpg-bf')&&innerWidth>=901&&st.querySelector('#ehp');"
    "if(!on){if(sty.getPropertyValue('--rsk-mx')){sty.removeProperty('--rsk-mx');sty.removeProperty('--rsk-mt');sty.removeProperty('--rsk-mw')}return}"
    "var z=parseFloat(getComputedStyle(pn).zoom)||1,sr=st.getBoundingClientRect(),er=el.getBoundingClientRect();"
    "if(!er.width)return;"
    "var tf=Math.max(0,Math.min(.7,2*midFrac(el)-footFrac(el))),"
    "mx=Math.round((er.left+er.width/2-sr.left)/z)+'px',"
    "mt=Math.round((er.top+er.height*tf-sr.top)/z)+'px',"
    "mw=Math.round(Math.max(150,Math.min(260,er.width/z*1.25)))+'px';"
    "if(sty.getPropertyValue('--rsk-mx')!==mx)sty.setProperty('--rsk-mx',mx);"
    "if(sty.getPropertyValue('--rsk-mt')!==mt)sty.setProperty('--rsk-mt',mt);"
    "if(sty.getPropertyValue('--rsk-mw')!==mw)sty.setProperty('--rsk-mw',mw)}"
    "setInterval(rskBars,200);"
)
J6N = BARS + J6

D = 'html:not([data-device="mobile"]) body.rpg-bf #pane.v4fighting #stg'
CSS = (
    "/*" + TAG + ": hero box left, abilities box right, monster bars above the monster (desktop only)*/\n"
    "@media (min-width:901px){\n"
    "html.rsk-hud-dock #pane .v4hero{width:var(--rsk-hw)!important;height:var(--rsk-hh)!important;gap:10px!important}\n"
    "html.rsk-hud-dock #pane .v4av{width:var(--rsk-hh)!important;height:var(--rsk-hh)!important;flex:0 0 var(--rsk-hh)!important}\n"
    "html.rsk-hud-dock #pane .v4hb{width:auto!important;flex:1 1 0!important;min-width:0!important}\n"
    "html.rsk-hud-dock #pane .v4abar{left:var(--rsk-al)!important;right:auto!important}\n"
    + D + "{position:relative}\n"
    + D + " #etxt{position:absolute!important;left:var(--rsk-mx,50%)!important;top:calc(var(--rsk-mt,120px) - 48px)!important;"
    "width:max-content!important;min-width:var(--rsk-mw,210px)!important;margin:0!important;transform:translateX(-50%)!important;"
    "text-align:center!important;white-space:nowrap!important;font-size:13px!important;line-height:16px!important;text-shadow:0 1px 3px #000c!important}\n"
    + D + " #etxt~.mbar{position:absolute!important;left:var(--rsk-mx,50%)!important;top:calc(var(--rsk-mt,120px) - 28px)!important;"
    "width:var(--rsk-mw,210px)!important;height:9px!important;margin:0!important;transform:translateX(-50%)!important;padding:0!important}\n"
    + D + " #etxt~.mbar~.mbar{top:calc(var(--rsk-mt,120px) - 16px)!important}\n"
    + D + " .mbar .bar2{height:100%!important}\n"
    "}\n"
)

def main():
    if len(sys.argv) < 2:
        print('Usage: python tools/patches/combat_hud_boxes_step37.py "Project X.html"'); sys.exit(1)
    p = Path(sys.argv[1])
    with open(p, encoding="utf-8", newline="") as f:
        s = f.read()
    if TAG in s:
        print("OK: already applied; nothing changed."); return
    anchors = [J1, J2, J3, J4, J5, J6, MARK]
    for a in anchors:
        n = s.count(a)
        if n != 1:
            print(f"REFUSED: anchor expected once, found {n}: {a[:60]}... Nothing changed."); sys.exit(1)
    crlf = "\r\n" in s
    css = CSS.replace("\n", "\r\n") if crlf else CSS
    shutil.copy2(p, p.with_name(p.name + ".bak-hudboxes"))
    for a, b in ((J1, J1N), (J2, J2N), (J3, J3N), (J4, J4N), (J5, J5N), (J6, J6N)):
        s = s.replace(a, b, 1)
    s = s.replace(MARK, css + MARK, 1)
    with open(p, "w", encoding="utf-8", newline="") as f:
        f.write(s)
    print("OK: patched. Backup: " + p.name + ".bak-hudboxes")

if __name__ == "__main__":
    main()
