#!/usr/bin/env python3
r"""Step 68: axe perks (needs step 67 applied first) + walk animation of about 0.6 s.
 Perks (rolled per event, shown in the item card, the "Your axe" row and as a pop-up text when they trigger):
   Lumberjack  - chance per hit to fell the tree instantly (logs and XP as normal)
   Wisdom      - chance on felling for 1.5x XP
   Bounty      - chance on felling for +1 log
   Swift Strike- chance after a swing that the next swing has no cooldown
   Stone: none | Copper: Wisdom 6% | Iron: Bounty 8% | Silver: Lumberjack 2%, Wisdom 6%
   Gold: Swift Strike 8%, Bounty 10% | Mithril: Lumberjack 4%, Wisdom 10%, Bounty 10%
 Numbers live in W5_PERKS (one line per axe). Walk speed: W5_WALK_SCALE .27 (about 0.6 s).
Usage (repo root): python tools/patches/wood_axe_perks_step68.py "Project X.html"
Then: python tools/sync_src.py "Project X.html"   and   python tools/sync_src.py "Project X.html" --check
Refuses unless every anchor occurs exactly once; makes .bak-wood68; idempotent."""
import shutil, sys
from pathlib import Path

DONE = "/*rsk-axe-perks-v68*/"
NEED = "/*rsk-wood-fx-v67*/"

PERKS = r'''/*rsk-axe-perks-v68*/
var W5_PERKS={x_copper:{wis:6},x_iron:{bon:8},x_silver:{tim:2,wis:6},x_gold:{fast:8,bon:10},x_mithril:{tim:4,wis:10,bon:10}};
var W5_PN={tim:['Lumberjack','fells the tree instantly'],wis:['Wisdom','1.5x XP on felling'],bon:['Bounty','+1 log on felling'],fast:['Swift Strike','next swing has no cooldown']};
(function(){
  if(document.getElementById('w5-perk-css'))return;
  const st=document.createElement('style');st.id='w5-perk-css';
  st.textContent='.w5-perk{position:absolute;left:50%;top:112px;font-weight:800;font-size:15px;text-shadow:0 1px 3px #000,0 0 6px #000;z-index:9;pointer-events:none;white-space:nowrap}';
  document.head.appendChild(st);
})();
function w5Perk(k){const a=w5Ax();return((W5_PERKS[a&&a.id]||{})[k])||0}
function w5Roll(k){const p=w5Perk(k);return p>0&&Math.random()*100<p}
function w5PerkList(id){const o=W5_PERKS[id]||{};return Object.keys(o).map(function(k){return[W5_PN[k][0],o[k],W5_PN[k][1]]})}
function w5PerkLine(id){const l=w5PerkList(id);return l.length?'<br>'+l.map(function(p){return p[0]+' '+p[1]+'%'}).join(' \u00b7 '):''}
function w5PerkDesc(id){const l=w5PerkList(id);return l.length?'. '+l.map(function(p){return p[0]+': '+p[2]}).join('; '):''}
function w5Pop(txt,col){
  const s=$s();if(!s)return;
  const e=document.createElement('div');e.className='w5-perk';e.textContent=txt;e.style.color=col||'#ffe27a';
  e.style.marginLeft=(Math.random()*70-35)+'px';s.appendChild(e);
  if(e.animate)e.animate([{transform:'translate(-50%,10px) scale(.8)',opacity:0},{transform:'translate(-50%,-6px) scale(1.06)',opacity:1,offset:.25},{transform:'translate(-50%,-36px) scale(1)',opacity:0}],{duration:1200,easing:'ease-out'});
  setTimeout(function(){e.remove()},1250);
}
function w5SetCd(now){
  const d=w5Delay();
  if(w5Roll('fast')){W5.cd=now;w5CdRing(40);w5Pop('Swift Strike!','#6ff09a')}
  else{W5.cd=now+d;w5CdRing(d)}
}
function w5Mix(c,p){'''

# (name, old, new) single replacements, each old must occur exactly once
REPL = [
 ("perks-code", "function w5Mix(c,p){", PERKS),
 ("walk-scale", "var W5_WALK_SCALE=.45;", "var W5_WALK_SCALE=.27;"),
 ("cd-perk", "W5.cd=now+w5Delay();w5CdRing(w5Delay());", "w5SetCd(now);"),
 ("timber-perk", "T.hp=Math.round((T.hp-dmg)*1000)/1000;sfx('chop');",
  "T.hp=Math.round((T.hp-dmg)*1000)/1000;sfx('chop');if(T.hp>0&&w5Roll('tim')){T.hp=0;w5Pop('Lumberjack! Instant fell','#ffd35a')}"),
 ("bounty-wisdom", "if(Math.random()<f.bonus+.03*w8Tier(f.id))q++;if(f.extra&&Math.random()<f.extra)q++;",
  "if(Math.random()<f.bonus+.03*w8Tier(f.id))q++;if(f.extra&&Math.random()<f.extra)q++;\n  const wisP=w5Roll('wis'),bonP=w5Roll('bon');if(bonP){q++;w5Pop('Bounty! +1 log','#9be37a')}if(wisP)w5Pop('Wisdom! x1.5 XP','#8fd0ff');"),
 ("wisdom-xp", "t.xp*f.xp*(T.strong?1.5:1)*(1+.04*w8Tier(f.id))", "t.xp*f.xp*(T.strong?1.5:1)*(wisP?1.5:1)*(1+.04*w8Tier(f.id))"),
 ("chips", "chips.push(chip('Sharpness',it.sg+'%',colors.crit));desc='Woodcutting tool'",
  "chips.push(chip('Sharpness',it.sg+'%',colors.crit));w5PerkList(it.id).forEach(function(p){chips.push(chip(p[0],p[1]+'%',colors.special))});desc='Woodcutting tool'+w5PerkDesc(it.id)"),
 ("axe-row", " swings/s \u00b7 Sharpness '+(cur.sg||0)+'%</div>'", " swings/s \u00b7 Sharpness '+(cur.sg||0)+'%'+w5PerkLine(cur.id)+'</div>'"),
]

def main():
    if len(sys.argv) < 2:
        print('Usage: python tools/patches/wood_axe_perks_step68.py "Project X.html"'); sys.exit(1)
    p = Path(sys.argv[1])
    with open(p, encoding="utf-8", newline="") as f:
        s = f.read()
    if DONE in s:
        print("OK: already applied; nothing changed."); return
    if NEED not in s:
        print("REFUSED: step 67 (wood_fx_step67.py) is not applied yet. Nothing changed."); sys.exit(1)
    for name, a, b in REPL:
        if s.count(a) != 1:
            print(f"REFUSED: {name} anchor expected once, found {s.count(a)}. Nothing changed."); sys.exit(1)
    eol = "\r\n" if "\r\n" in s else "\n"
    for name, a, b in REPL:
        s = s.replace(a, b.replace("\n", eol), 1)
    shutil.copy2(p, p.with_name(p.name + ".bak-wood68"))
    with open(p, "w", encoding="utf-8", newline="") as f:
        f.write(s)
    print("OK: patched. Backup: " + p.name + ".bak-wood68")

if __name__ == "__main__":
    main()
