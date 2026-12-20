#!/usr/bin/env python3
r"""Step 63: axes (needs step 62 applied first). Axe = its own equipment class 'x' (default Stone Axe), used by the hit system.
 Axe stats: damage (grows ~x1.47 per tier), swing delay (slow at start, faster per tier), sharpness (% chance of a x2 hit)
   Stone    dmg 1.0  700ms  0%   (starting axe)
   Copper   dmg 1.5  600ms  4%   Smith 1   : 6 copper bars + 3 Wooden Planks (12 coins)
   Iron     dmg 2.3  520ms  8%   Smith 3   : 8 iron bars + 4 planks (48 coins)
   Silver   dmg 3.4  450ms 12%   Smith 6   : 10 silver bars + 6 planks (120 coins)
   Gold     dmg 5.0  390ms 16%   Smith 7   : 12 gold bars + 8 planks (150 coins)
   Mithril  dmg 7.2  330ms 20%   Smith 10  : 12 mithril bars + 1 core + 10 planks (480 coins)
 Woodcutting level adds +2% damage and -1% delay per level above 1 (delay bonus capped at -20%).
 A tree can never fall in fewer than 2 hits (single hit damage is capped at half of the tree's health).
 Axes are forged in the Forge > Tools tab. The equipped axe can be changed inside the forest scene ("Your axe" row).
 Handles (step 5 of the plan) and axe perks (step 4) come later.
Usage (repo root): python tools/patches/wood_axes_step63.py "Project X.html"
Then: python tools/sync_src.py "Project X.html"   and   python tools/sync_src.py "Project X.html" --check
Refuses unless every anchor occurs exactly once; makes .bak-wood63; idempotent."""
import shutil, sys
from pathlib import Path

DONE = "/*rsk-wood-axes-v63*/"
NEED = "/*rsk-plank-tiers-v62*/"

AXES = r'''X('x_stone','Stone Axe',0,1,700,0),
 X('x_copper','Copper Axe',1,1.5,600,4,1,12,[['copper',6],['plank',3]]),
 X('x_iron','Iron Axe',2,2.3,520,8,3,48,[['iron',8],['plank',4]]),
 X('x_silver','Silver Axe',4,3.4,450,12,6,120,[['silver',10],['plank',6]]),
 X('x_gold','Gold Axe',3,5,390,16,7,150,[['gold',12],['plank',8]]),
 X('x_mithril','Mithril Axe',5,7.2,330,20,10,480,[['mithril',12],['core',1],['plank',10]])'''

WOOD_FN = r'''const w5Ax=()=>item('x');
const w5Lv=()=>Math.max(0,L('wood')-1);
const wDmg=()=>w5Ax().dm*(1+.02*w5Lv());
/*rsk-wood-axes-v63*/
function w5Delay(){return Math.round(w5Ax().dl*(1-Math.min(.2,.01*w5Lv())))}
function w5Dmg(T){let d=wDmg();W5.crit=Math.random()*100<(w5Ax().sg||0);if(W5.crit)d*=2;return Math.min(d,T.max/2)}
function w5AxeInner(){
  const cur=w5Ax(),own=IT.filter(i=>i.c==='x'&&(i.id==='x_stone'||cnt(i.id)>0));
  return '<div class="info"><b>'+cur.n+'</b><br>Damage '+wDmg().toFixed(1)+' · '+(1000/w5Delay()).toFixed(1)+' swings/s · Sharpness '+(cur.sg||0)+'%</div>'
   +'<div class="btns">'+own.map(i=>'<button class="btn '+(i.id===cur.id?'':'alt')+'" data-w5="axe" data-i="'+i.id+'">'+i.n+'</button>').join('')+'</div>';
}
function w5AxeHTML(){return '<div class="ttl">Your axe</div><div id="w5axebox">'+w5AxeInner()+'</div>'}
function w5Equip(id){
  const it=IT.find(x=>x.id===id);
  if(!it||it.c!=='x'||(id!=='x_stone'&&cnt(id)<1))return;
  S.eq.x=id;save();
  const bx=document.getElementById('w5axebox');if(bx)bx.innerHTML=w5AxeInner();
}'''

# (name, old, new) single replacements, each old must occur exactly once
REPL = [
 ("ctor", "const K=(id,n,col,pw,l,g,r)=>({id,c:'p',n,a:'pick',col,pw,l,g,r});",
  "const K=(id,n,col,pw,l,g,r)=>({id,c:'p',n,a:'pick',col,pw,l,g,r});\nconst X=(id,n,col,dm,dl,sg,l,g,r)=>({id,c:'x',n,a:'axe',col,dm,dl,sg,l,g,r});"),
 ("items", " K('p_mithril','Mithril Pick',5,3.5,10,400,[['mithril',10],['core',1]])",
  " K('p_mithril','Mithril Pick',5,3.5,10,400,[['mithril',10],['core',1]]),\n "+AXES),
 ("default", "{w:'w_rusty',a:'a_cloth',p:'p_stone'}[k]", "{w:'w_rusty',a:'a_cloth',p:'p_stone',x:'x_stone'}[k]"),
 ("stat", "(it.cr?'  CRIT +'+it.cr+'%':''):'Mining power '+it.pw;",
  "(it.cr?'  CRIT +'+it.cr+'%':''):it.c==='x'?'DMG '+it.dm+'  SPD '+(1000/it.dl).toFixed(1)+'/s  SHARP '+it.sg+'%':'Mining power '+it.pw;"),
 ("score", "it.def*2+it.sh/2+it.hp/2+(it.cr||0)*2:it.pw*10;", "it.def*2+it.sh/2+it.hp/2+(it.cr||0)*2:it.c==='x'?it.dm*10:it.pw*10;"),
 ("forge-list", "IT.filter(i=>i.c===forgeCat&&i.r&&!i.x)", "IT.filter(i=>(i.c===forgeCat||(forgeCat==='p'&&i.c==='x'))&&i.r&&!i.x)"),
 ("info-chip", "}else if(it.c==='p'){chips.push(chip('Mining power','+'+it.pw,colors.special));desc='Mining tool'}",
  "}else if(it.c==='x'){chips.push(chip('Axe damage','+'+it.dm,colors.special));chips.push(chip('Swing delay',it.dl+' ms',colors.special));chips.push(chip('Sharpness',it.sg+'%',colors.crit));desc='Woodcutting tool'}else if(it.c==='p'){chips.push(chip('Mining power','+'+it.pw,colors.special));desc='Mining tool'}"),
 ("char-panel", "eq=[['w','Weapon'],['a','Armor'],['p','Tool']].map(([k,l])=>", "eq=[['w','Weapon'],['a','Armor'],['p','Tool'],['x','Axe']].map(([k,l])=>"),
 ("dmg-fn", "const wDmg=()=>1;", WOOD_FN),
 ("delay", "W5.cd=now+140;", "W5.cd=now+w5Delay();"),
 ("hit-dmg", "const T=W5.tree,dmg=wDmg();if(T.hp<=0)return;", "const T=W5.tree,dmg=w5Dmg(T),crit=W5.crit;if(T.hp<=0)return;"),
 ("hp-sub", "T.hp-=dmg;sfx('chop');", "T.hp=Math.round((T.hp-dmg)*1000)/1000;sfx('chop');"),
 ("dmg-text", "wText(s2,sx-30,sy-40,'-'+dmg,false);", "wText(s2,sx-30,sy-40,'-'+(Math.round(dmg*10)/10)+(crit?'!':''),!!crit);"),
 ("scene-axe", "+'<p class=\"h\">Tap the tree (or the button) to chop. Strong trees take more hits but give 1.5x the logs.</p>'",
  "+'<p class=\"h\">Tap the tree (or the button) to chop. Strong trees take more hits but give 1.5x the logs.</p>'+w5AxeHTML()"),
 ("act-axe", "else if(a==='leave'){W5.st='pick';", "else if(a==='axe'){w5Equip(i)}\n  else if(a==='leave'){W5.st='pick';"),
]

def main():
    if len(sys.argv) < 2:
        print('Usage: python tools/patches/wood_axes_step63.py "Project X.html"'); sys.exit(1)
    p = Path(sys.argv[1])
    with open(p, encoding="utf-8", newline="") as f:
        s = f.read()
    if DONE in s:
        print("OK: already applied; nothing changed."); return
    if NEED not in s:
        print("REFUSED: step 62 (wood_planks_step62.py) is not applied yet. Nothing changed."); sys.exit(1)
    for name, a, b in REPL:
        if s.count(a) != 1:
            print(f"REFUSED: {name} anchor expected once, found {s.count(a)}. Nothing changed."); sys.exit(1)
    for name, a, b in REPL:
        s = s.replace(a, b, 1)
    shutil.copy2(p, p.with_name(p.name + ".bak-wood63"))
    with open(p, "w", encoding="utf-8", newline="") as f:
        f.write(s)
    print("OK: patched. Backup: " + p.name + ".bak-wood63")

if __name__ == "__main__":
    main()
