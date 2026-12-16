#!/usr/bin/env python3
"""Step 32 v2 (desktop dungeon combat), one patch for everything:
 1. monster entrance rework (= step 31): no shake, magic bubbles, faster, attacks locked until it ends.
    Skipped automatically if step 31 was already applied. Needs step 30.
 2. monster body centre (middle of its visible pixels) sits on the magic-circle centre (edits the step 29 block).
 3. screen B door becomes a glowing rune pillar (rune stone on a short pillar); click behaviour is unchanged.
 4. hero icon + its 4 bars (side by side) at the left, ability buttons in one row at the right, both on the
    same level just above the Battle log; the Battle log window is made taller (its top edge goes up).
    HUD nodes are not moved in the DOM (position:fixed), so the #pane click handler and V4 effects keep working.
    Windows narrower than 901px or a Battle log narrower than 560px: nothing moves (old HUD place).
 5. dungeon fights on desktop: stage border/shadow/background/clip removed; red damage flash (.v4red),
    heavy-attack pulse (.v4tele) and .ouch disabled. Mobile and screen A are untouched.
Needs step 29 and step 30. If the OLD step 32 (v1) was applied, restore Project X.html.bak-hud first.
Usage (repo root): python tools/patches/combat_hud_left_step32.py "Project X.html"
Refuses unless each anchor occurs exactly once; makes .bak-hud2; idempotent.
"""
import shutil, sys
from pathlib import Path

TAG_E1 = "/*rsk-entrance-v1*/"
TAG_E2 = "/*rsk-entrance-v2*/"
TAG_OLD = "/*rsk-hud-v1*/"
TAG = "/*rsk-hud-v2*/"
A_JS = "      function statsHtml(){"
A_CALL = "moveLog(true);place();aim();"
A_CSS = "/*rsk-frame-v1:"
S1 = "function strike(mult,heavy){"
P1 = "function power(){if(!fight)return false;"
GATE = "if(window.__rskSumm&&performance.now()<window.__rskSumm)return false;"

# (old, new) edits inside the step 29 block: body centre instead of feet, rune() before measuring
R1 = ("feet[src]=((side-h)/2+y+1)/side;aim();",
      "var y0,k0,n0;for(y0=0;y0<h-1;y0++){for(k0=0,n0=0;k0<w;k0++)if(d[(y0*w+k0)*4+3]>60)n0++;if(n0>w*.04)break}"
      "feet[src]=((side-h)/2+y+1)/side;mids[src]=(((side-h)/2+y0)/side+feet[src])/2;aim();")
R2 = ("var feet={},aimObs=null;",
      "var feet={},mids={},aimObs=null;"
      "function midFrac(el){var im=el.querySelector('image,img'),src=im&&(im.getAttribute('href')||im.getAttribute('src'));"
      "footFrac(el);return(src&&mids[src]!==undefined)?mids[src]:.5}")
R3 = ("var dx=cx-(left+el.offsetWidth/2),dy=cy-(top+el.offsetHeight*footFrac(el));",
      "var dx=cx-(left+el.offsetWidth/2),dy=cy-(top+el.offsetHeight*midFrac(el));")
R4 = ("function aim(){", "function aim(){rune();")

# ---- entrance rework (same as step 31) ----
ENTR_JS = TAG_E2 + r"""
      var lastFoe=null,SUMMON_MS=700,BUB='140,225,255';
      function bubbles(cx,cy,w){
        for(var i=0;i<12;i++){
          var b=document.createElement('div'),sz=5+Math.random()*9,
              x0=(Math.random()-.5)*w*.09,dx=(Math.random()-.5)*w*.05,rise=w*(.06+Math.random()*.07);
          b.style.cssText='position:absolute;pointer-events:none;border-radius:50%;z-index:2;mix-blend-mode:screen;'+
            'left:'+(cx+x0-sz/2)+'px;top:'+(cy-sz/2)+'px;width:'+sz+'px;height:'+sz+'px;opacity:0;'+
            'background:radial-gradient(circle at 35% 30%,#fff 0,rgba('+BUB+',.9) 35%,rgba('+BUB+',.25) 70%,rgba('+BUB+',0) 100%);'+
            'box-shadow:0 0 '+(sz*.8)+'px rgba('+BUB+',.7)';
          bgEl.appendChild(b);
          (function(b,dx,rise){
            b.animate([{opacity:0,transform:'translate(0,0) scale(.4)'},
              {opacity:1,transform:'translate(0,'+(-rise*.4)+'px) scale(1)',offset:.25},
              {opacity:0,transform:'translate('+dx+'px,'+(-rise)+'px) scale(.7)'}],
              {delay:150+Math.random()*450,duration:600+Math.random()*400,easing:'ease-out',fill:'both'}).onfinish=function(){b.remove()};
          })(b,dx,rise);
        }
      }
      function entrance(el,cx,cy,w){
        if(typeof fight==='undefined'||!fight||fight===lastFoe)return;
        lastFoe=fight;
        if(!el.animate||(window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches))return;
        window.__rskSumm=performance.now()+SUMMON_MS;
        var g=document.createElement('div'),gw=w*.34,gh=w*.09;
        g.style.cssText='position:absolute;pointer-events:none;border-radius:50%;z-index:1;mix-blend-mode:screen;'+
          'left:'+(cx-gw/2)+'px;top:'+(cy-gh/2)+'px;width:'+gw+'px;height:'+gh+'px;'+
          'background:radial-gradient(closest-side,#fff 0,rgba(150,235,255,.95) 30%,rgba(60,160,255,.55) 65%,rgba(60,160,255,0) 100%)';
        bgEl.appendChild(g);
        g.animate([{opacity:0,transform:'scale(.35)'},{opacity:1,transform:'scale(1)',offset:.4},
          {opacity:.85,transform:'scale(1.08)',offset:.65},{opacity:0,transform:'scale(1.2)'}],
          {duration:900,easing:'ease-out',fill:'forwards'}).onfinish=function(){g.remove()};
        el.animate([{opacity:0,scale:'.55',filter:'brightness(4)'},{opacity:1,scale:'1.06',filter:'brightness(2)',offset:.65},
          {opacity:1,scale:'1',filter:'brightness(1)'}],{delay:300,duration:400,easing:'ease-out',fill:'backwards'});
        bubbles(cx,cy,w);
      }
"""

# ---- rune pillar + HUD dock ----
JS = TAG + r"""
      var RUNE='<svg class="rsk-rune" viewBox="0 0 120 170" width="104" height="147" xmlns="http://www.w3.org/2000/svg">'+
        '<defs><linearGradient id="rskst" x1="0" x2="1"><stop offset="0" stop-color="#5d667c"/><stop offset=".5" stop-color="#8c96ad"/><stop offset="1" stop-color="#4c546a"/></linearGradient>'+
        '<radialGradient id="rskrg" cx="50%" cy="45%" r="60%"><stop offset="0" stop-color="#bff3ff" stop-opacity=".65"/><stop offset="1" stop-color="#3a9bff" stop-opacity="0"/></radialGradient></defs>'+
        '<ellipse cx="60" cy="154" rx="52" ry="11" fill="rgba(5,14,30,.55)"/>'+
        '<rect x="20" y="136" width="80" height="18" rx="3" fill="#464d62" stroke="#2b3142" stroke-width="2"/>'+
        '<path d="M33 136 L40 94 H80 L87 136 Z" fill="url(#rskst)" stroke="#2b3142" stroke-width="2"/>'+
        '<rect x="24" y="8" width="72" height="90" rx="16" fill="url(#rskst)" stroke="#2b3142" stroke-width="3"/>'+
        '<ellipse class="rsk-gl" cx="60" cy="53" rx="44" ry="52" fill="url(#rskrg)"/>'+
        '<g class="rsk-gl" stroke="#9eeeff" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round" fill="none">'+
        '<path d="M60 22 V84"/><path d="M60 36 L44 50"/><path d="M60 36 L76 50"/><path d="M44 66 L60 78 L76 66"/><path d="M46 24 H74"/></g></svg>';
      function rune(){
        var st=document.getElementById('stg');
        if(!st||st.getAttribute('data-a')!=='dgdoor')return;
        var eo=document.getElementById('eo');
        if(!eo||eo.getAttribute('data-rune'))return;
        eo.setAttribute('data-rune','1');eo.innerHTML=RUNE;
      }
      var RAISE=56;
      function dock(){
        var de=document.documentElement,hero=document.querySelector('.v4hero'),bar=document.querySelector('.v4abar'),
            bot=document.getElementById('rcp-bottom'),on=false;
        if(bot&&document.body.classList.contains('rpg-bf')&&innerWidth>=901){
          bot.style.height=Math.round(Math.min(160,innerHeight*.2)+RAISE)+'px';
          if(hero&&bar){
            var r=bot.getBoundingClientRect();
            if(r.width>=560&&r.height>0){
              on=true;
              var set=function(k,v){if(de.style.getPropertyValue(k)!==v)de.style.setProperty(k,v)};
              set('--rsk-hl',Math.round(r.left)+'px');set('--rsk-hr',Math.round(innerWidth-r.right)+'px');
              set('--rsk-hb',Math.round(innerHeight-r.top+8)+'px');
              set('--rsk-bs',Math.max(38,Math.min(56,Math.floor((r.width-262-36)/7)))+'px');
            }
          }
        }
        if(de.classList.contains('rsk-hud-dock')!==on)de.classList.toggle('rsk-hud-dock',on);
      }
"""

CSS = r"""/*rsk-hud-css-v2: hero strip + abilities above the Battle log; rune pillar; frameless dungeon battlefield (desktop only)*/
@keyframes rskrune{0%,100%{filter:drop-shadow(0 0 3px #6fdcff) brightness(1)}50%{filter:drop-shadow(0 0 11px #a8f2ff) brightness(1.55)}}
.rsk-rune .rsk-gl{animation:rskrune 2.2s ease-in-out infinite}
@media (prefers-reduced-motion:reduce){.rsk-rune .rsk-gl{animation:none}}
@media (min-width:901px){
html body.rpg-bf #pane{padding-bottom:231px}
html.rsk-hud-dock #pane .v4hero{position:fixed!important;left:var(--rsk-hl)!important;bottom:var(--rsk-hb)!important;top:auto!important;right:auto!important;width:auto!important;max-width:none!important;display:flex!important;flex-direction:row!important;align-items:center!important;gap:8px!important;z-index:90!important}
html.rsk-hud-dock #pane .v4av{width:60px!important;height:60px!important;flex:0 0 60px!important}
html.rsk-hud-dock #pane .v4hb{width:170px!important;flex:0 0 170px!important}
html.rsk-hud-dock #pane .v4abar{position:fixed!important;right:var(--rsk-hr)!important;bottom:var(--rsk-hb)!important;left:auto!important;top:auto!important;width:auto!important;max-width:none!important;display:flex!important;flex-direction:row!important;align-items:flex-end!important;gap:6px!important;z-index:90!important}
html.rsk-hud-dock #pane .v4ab{width:var(--rsk-bs)!important;height:var(--rsk-bs)!important;max-width:none!important;flex:none!important}
html.rsk-hud-dock #pane .v4ab em{font-size:8px!important}
html.rsk-hud-dock #pane #stg.v4shk{animation:none!important}
html:not([data-device="mobile"]) body.rpg-bf #pane #stg{border-color:transparent!important;box-shadow:none!important;background:transparent!important;overflow:visible!important;border-radius:0!important}
html:not([data-device="mobile"]) body.rpg-bf #pane #stg .v4fxl{overflow:visible!important}
html:not([data-device="mobile"]) body.rpg-bf #pane #stg.v4red:after,html:not([data-device="mobile"]) body.rpg-bf #pane #stg.v4tele:after{content:none!important;display:none!important;animation:none!important}
html:not([data-device="mobile"]) body.rpg-bf #pane #stg.ouch{animation:none!important}
}
"""


def need_once(s, items):
    for name, a in items:
        if s.count(a) != 1:
            print(f"REFUSED: {name} expected once, found {s.count(a)}. Nothing changed.")
            sys.exit(1)


def main():
    if len(sys.argv) < 2:
        print('Usage: python tools/patches/combat_hud_left_step32.py "Project X.html"'); sys.exit(1)
    p = Path(sys.argv[1])
    with open(p, encoding="utf-8", newline="") as f:
        s = f.read()
    if TAG in s:
        print("OK: already applied; nothing changed."); return
    if TAG_OLD in s:
        print('REFUSED: the old step 32 (v1) is applied. Run: Copy-Item "Project X.html.bak-hud" "Project X.html" -Force, then sync_src, then re-run.')
        sys.exit(1)
    crlf = "\r\n" in s
    fix = (lambda t: t.replace("\n", "\r\n")) if crlf else (lambda t: t)

    need_once(s, [("statsHtml anchor", A_JS), ("step 29 tick anchor", A_CALL), ("frame css anchor", A_CSS)]
              + [("step 29 edit " + o[0][:28], o[0]) for o in (R1, R2, R3, R4)])

    do_entrance = TAG_E2 not in s
    if do_entrance:
        need_once(s, [("step 30 block", TAG_E1), ("strike anchor", S1), ("power anchor", P1)])
        if s.index(TAG_E1) > s.index(A_JS):
            print("REFUSED: step 30 block is not before the statsHtml anchor. Nothing changed."); sys.exit(1)

    shutil.copy2(p, p.with_name(p.name + ".bak-hud2"))
    out = s
    if do_entrance:
        i, j = out.index(TAG_E1), out.index(A_JS)
        out = out[:i] + fix(ENTR_JS) + out[j:]
        out = out.replace(S1, S1 + GATE, 1).replace(P1, P1 + GATE, 1)
    for old, new in (R1, R2, R3, R4):
        out = out.replace(old, new, 1)
    out = out.replace(A_CALL, A_CALL + "dock();", 1)
    out = out.replace(A_JS, "      " + fix(JS) + A_JS, 1)
    out = out.replace(A_CSS, fix(CSS) + A_CSS, 1)
    with open(p, "w", encoding="utf-8", newline="") as f:
        f.write(out)
    print("OK: patched. Backup: " + p.name + ".bak-hud2" + ("" if do_entrance else " (step 31 already present, entrance part skipped)"))


if __name__ == "__main__":
    main()
