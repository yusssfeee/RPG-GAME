#!/usr/bin/env python3
r"""Step 69: Axe slot moved to the Adventurer window + handles (rest of plan step 5). Needs step 68 applied first.
 A) Adventuring tab > Character panel (Gear): the Axe square is removed and the panel is back to its pre-step-64 layout.
    This also fixes the broken hover/click: that panel re-tags its cells by position when it holds exactly 12 cells,
    and the extra Axe square made it 12, so slots got the wrong commands (and a Mana Wand could end up on a Rogue).
 B) Adventurer window: a new Axe slot sits right next to the Tool slot (bottom-left of the figure). Click it to list your axes
    in the equipment bag and equip one (it can't be unequipped; the Stone Axe is the fallback). Axes also stay in the Tools tab.
    "Sort by slot" now puts axes right after tools.
 C) Carpenter makes handles (2 planks each); the old unused "Tool Handle" (1 birch log = 2) becomes the plank-based Wooden Handle: Wooden Handle (Carpentry 1, 2 Wooden Planks), Hardwood Handle (6, 2 Hardwood Planks),
    Heartwood Handle (11, 2 Heartwood Planks).
 D) Every pickaxe and axe recipe now also needs 1 handle (Stone Pick/Axe stay free):
    Wooden Handle: Copper/Iron pick and axe | Hardwood Handle: Silver/Gold/Steel pick, Silver/Gold axe
    Heartwood Handle: Mithril/Obsidian/Starsteel pick, Mithril axe
Usage (repo root): python tools/patches/wood_slot_handles_step69.py "Project X.html"
Then: python tools/sync_src.py "Project X.html"   and   python tools/sync_src.py "Project X.html" --check
Refuses unless every anchor occurs exactly once; makes .bak-wood69; idempotent."""
import shutil, sys
from pathlib import Path

DONE = "/*rsk-axe-handles-v69*/"
NEED = "/*rsk-axe-perks-v68*/"

CSS = r'''/*rsk-axe-handles-v69*/
(function(){
  if(document.getElementById('w5-axeslot-css'))return;
  const st=document.createElement('style');st.id='w5-axeslot-css';
  st.textContent='.adv-body{position:relative}.adv-body>.adv-slot{position:absolute;left:0;bottom:0;z-index:2}';
  document.head.appendChild(st);
})();
function w5Mix(c,p){'''

HANDLES = r'''{id:'plank_elder',n:'Elderwood Plank',ic:'spr:log',l:21,xp:40,v:120,out:1,r:[['elder',5]]},
 {id:'handle_hard',n:'Hardwood Handle',ic:'spr:log',l:6,xp:10,v:22,out:1,r:[['plank_hard',2]]},
 {id:'handle_heart',n:'Heartwood Handle',ic:'spr:log',l:11,xp:18,v:45,out:1,r:[['plank_heart',2]]},'''

# (name, old, new) single replacements, each old must occur exactly once
REPL = [
 ("rch-cells", "var cells=LCOL.map(function(k,i){return slot2(k,1,i+1)}).join('')+slot2('x',1,6)", "var cells=LCOL.map(function(k,i){return slot2(k,1,i+1)}).join('')"),
 ("rch-rows", "grid-template-rows:repeat(6,48px)", "grid-template-rows:repeat(5,48px)"),
 ("asl", "var ASL={w:'Weapon',a:'Body',p:'Tool',", "var ASL={w:'Weapon',a:'Body',p:'Tool',x:'Axe',"),
 ("adv-body", '<div class="adv-body">\'+bodySvg()+\'</div>', '<div class="adv-body">\'+bodySvg()+slotCell(\'x\')+\'</div>'),
 ("sort-slot", "AORDER.indexOf(gearOf(a).c)-AORDER.indexOf(gearOf(b).c)||w22(a)-w22(b)", "so(a)-so(b)||w22(a)-w22(b)"),
 ("css", "function w5Mix(c,p){", CSS),
 ("goods", "{id:'plank_elder',n:'Elderwood Plank',ic:'spr:log',l:21,xp:40,v:120,out:1,r:[['elder',5]]},", HANDLES),
 ("handle-old", "{id:'handle',n:'Tool Handle',ic:'spr:log',col:null,l:2,xp:5,v:8,out:2,r:[['birch',1]]},",
  "{id:'handle',n:'Wooden Handle',ic:'spr:log',col:null,l:1,xp:5,v:8,out:1,r:[['plank',2]]},"),
 ("ax-copper", "X('x_copper','Copper Axe',1,1.5,600,4,1,12,[['copper',6],['plank',3]])", "X('x_copper','Copper Axe',1,1.5,600,4,1,12,[['copper',6],['plank',3],['handle',1]])"),
 ("ax-iron", "X('x_iron','Iron Axe',2,2.3,520,8,3,48,[['iron',8],['plank',4]])", "X('x_iron','Iron Axe',2,2.3,520,8,3,48,[['iron',8],['plank',4],['handle',1]])"),
 ("ax-silver", "X('x_silver','Silver Axe',4,3.4,450,12,6,120,[['silver',10],['plank',6]])", "X('x_silver','Silver Axe',4,3.4,450,12,6,120,[['silver',10],['plank',6],['handle_hard',1]])"),
 ("ax-gold", "X('x_gold','Gold Axe',3,5,390,16,7,150,[['gold',12],['plank',8]])", "X('x_gold','Gold Axe',3,5,390,16,7,150,[['gold',12],['plank',8],['handle_hard',1]])"),
 ("ax-mithril", "X('x_mithril','Mithril Axe',5,7.2,330,20,10,480,[['mithril',12],['core',1],['plank',10]])", "X('x_mithril','Mithril Axe',5,7.2,330,20,10,480,[['mithril',12],['core',1],['plank',10],['handle_heart',1]])"),
 ("pk-copper", "K('p_copper','Copper Pick',1,1.5,1,10,[['copper',5]])", "K('p_copper','Copper Pick',1,1.5,1,10,[['copper',5],['handle',1]])"),
 ("pk-iron", "K('p_iron','Iron Pick',2,2,3,40,[['iron',7]])", "K('p_iron','Iron Pick',2,2,3,40,[['iron',7],['handle',1]])"),
 ("pk-silver", "K('p_silver','Silver Pick',4,2.5,6,100,[['silver',8]])", "K('p_silver','Silver Pick',4,2.5,6,100,[['silver',8],['handle_hard',1]])"),
 ("pk-gold", "K('p_gold','Gold Pick',3,3,7,120,[['gold',10]])", "K('p_gold','Gold Pick',3,3,7,120,[['gold',10],['handle_hard',1]])"),
 ("pk-mithril", "K('p_mithril','Mithril Pick',5,3.5,10,400,[['mithril',10],['core',1]])", "K('p_mithril','Mithril Pick',5,3.5,10,400,[['mithril',10],['core',1],['handle_heart',1]])"),
 ("pk-steel", "K('p_steel','Steel Pick',2,4,12,300,[['steel',5]])", "K('p_steel','Steel Pick',2,4,12,300,[['steel',5],['handle_hard',1]])"),
 ("pk-obs", "K('p_obs','Obsidian Pick',10,4.5,15,800,[['obsal',5]])", "K('p_obs','Obsidian Pick',10,4.5,15,800,[['obsal',5],['handle_heart',1]])"),
 ("pk-star", "K('p_star','Starsteel Pick',3,5,19,1500,[['starsteel',6]])", "K('p_star','Starsteel Pick',3,5,19,1500,[['starsteel',6],['handle_heart',1]])"),
]

def main():
    if len(sys.argv) < 2:
        print('Usage: python tools/patches/wood_slot_handles_step69.py "Project X.html"'); sys.exit(1)
    p = Path(sys.argv[1])
    with open(p, encoding="utf-8", newline="") as f:
        s = f.read()
    if DONE in s:
        print("OK: already applied; nothing changed."); return
    if NEED not in s:
        print("REFUSED: step 68 (wood_axe_perks_step68.py) is not applied yet. Nothing changed."); sys.exit(1)
    for name, a, b in REPL:
        if s.count(a) != 1:
            print(f"REFUSED: {name} anchor expected once, found {s.count(a)}. Nothing changed."); sys.exit(1)
    eol = "\r\n" if "\r\n" in s else "\n"
    for name, a, b in REPL:
        s = s.replace(a, b.replace("\n", eol), 1)
    shutil.copy2(p, p.with_name(p.name + ".bak-wood69"))
    with open(p, "w", encoding="utf-8", newline="") as f:
        f.write(s)
    print("OK: patched. Backup: " + p.name + ".bak-wood69")

if __name__ == "__main__":
    main()
