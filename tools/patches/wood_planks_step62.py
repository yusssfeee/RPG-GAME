#!/usr/bin/env python3
r"""Step 62: wood economy - shared plank types + logs per tree (needs step 61 applied first).
 Plank types (one per pair of trees, 5 levels apart; the last one is made by a single tree):
   Wooden Plank   (Carpentry 1)  : 2 Oak logs OR 1 Birch log  -> 1 plank   (id 'plank' kept for old saves/recipes)
   Hardwood Plank (Carpentry 6)  : 2 Maple logs OR 1 Pine log -> 1 plank
   Heartwood Plank(Carpentry 11) : 2 Willow logs OR 1 Cedar log -> 1 plank
   Ironheart Plank(Carpentry 16) : 2 Ironwood logs OR 1 Redwood log -> 1 plank
   Elderwood Plank(Carpentry 21) : 5 Elderwood logs -> 1 plank (strongest)
 Logs per tree: 4 for oak/birch, x0.75 every two tiers (maple/pine 3, willow/cedar 2.25, ironwood/redwood 1.69, elder 1.27);
   fractions are rolled by chance, minimum 1; Sawmill bonus (+1/level, max +2) and Strong tree x1.5 still apply
 Sanctuary (barn) build now needs 250 Wooden Planks instead of 200 oak logs (will be tiered later)
Usage (repo root): python tools/patches/wood_planks_step62.py "Project X.html"
Then: python tools/sync_src.py "Project X.html"   and   python tools/sync_src.py "Project X.html" --check
Refuses unless every anchor occurs exactly once; makes .bak-wood62; idempotent."""
import shutil, sys
from pathlib import Path

DONE = "/*rsk-plank-tiers-v62*/"
NEED = "/*rsk-wood-hits-v61*/"

# (recipe id, plank id, plank name, recipe name, carpentry lvl, xp, sell value, log id, logs needed)
RECIPES = [
 ("plank","plank","Wooden Plank","Wooden Plank",1,4,5,"oak",2),
 ("plank_b","plank","Wooden Plank","Wooden Plank (Birch)",1,4,5,"birch",1),
 ("plank_hard","plank_hard","Hardwood Plank","Hardwood Plank",6,8,14,"maple",2),
 ("plank_hard_b","plank_hard","Hardwood Plank","Hardwood Plank (Pine)",6,8,14,"pine",1),
 ("plank_heart","plank_heart","Heartwood Plank","Heartwood Plank",11,14,28,"willow",2),
 ("plank_heart_b","plank_heart","Heartwood Plank","Heartwood Plank (Cedar)",11,14,28,"cedar",1),
 ("plank_iron","plank_iron","Ironheart Plank","Ironheart Plank",16,22,50,"ironwood",2),
 ("plank_iron_b","plank_iron","Ironheart Plank","Ironheart Plank (Redwood)",16,22,50,"redwood",1),
 ("plank_elder","plank_elder","Elderwood Plank","Elderwood Plank",21,40,120,"elder",5),
]
def goods_line(r):
    rid,pid,pn,rn,l,xp,v,log,n = r
    give = "" if rid==pid else ",give:'%s'"%pid
    return "{id:'%s',n:'%s',ic:'spr:log',l:%d,xp:%d,v:%d,out:1,r:[['%s',%d]]%s},"%(rid,rn if rid!=pid else pn,l,xp,v,log,n,give)
GOODS_NEW = "\n ".join(goods_line(r) for r in RECIPES)

LOGS_FN = r'''const wDmg=()=>1;
/*rsk-plank-tiers-v62*/
function w5Logs(t,T){
  const i=Math.max(0,TR2.findIndex(x=>x.id===t.id)),base=4*Math.pow(.75,Math.floor(i/2));
  const x=(base+Math.min(2,S.up.sawup||0))*(T.strong?1.5:1);
  let q=Math.floor(x);if(Math.random()<x-q)q++;
  return Math.max(1,q);
}'''

# (name, old, new) single replacements, each old must occur exactly once
REPL = [
 ("plank-goods", "{id:'plank',n:'Plank',ic:'spr:log',l:1,xp:4,v:5,out:2,r:[['oak',1]]},", GOODS_NEW),
 ("addmat", "GOODS.forEach(g=>addMat(g.id,g.n,g.ic,g.col||null,g.v));", "GOODS.forEach(g=>{if(!g.give)addMat(g.id,g.n,g.ic,g.col||null,g.v)});"),
 ("own-count", "own \u00d7'+inv(g.id)+'", "own \u00d7'+inv(g.give||g.id)+'"),
 ("job-give", "startJob('carp',{k:'carp',t:'gd',id:g.id,", "startJob('carp',{k:'carp',t:'gd',id:g.give||g.id,"),
 ("timed-give", "S.inv[g.id]=inv(g.id)+g.out;", "S.inv[g.give||g.id]=inv(g.give||g.id)+g.out;"),
 ("logs-fn", "const wDmg=()=>1;", LOGS_FN),
 ("fell-q", "let q=Math.round((4+Math.min(2,S.up.sawup||0))*(T.strong?1.5:1));", "let q=w5Logs(t,T);"),
 ("sanct-cost", "const SANCTUARY_BUILD={coins:800,farmLevel:5,wood:{oak:200}};", "const SANCTUARY_BUILD={coins:800,farmLevel:5,wood:{plank:250}};"),
 ("sanct-hint", "need:b.wood[id],hint:'Chop trees in the Wood tab'}", "need:b.wood[id],hint:id==='plank'?'Craft planks at the Carpentry bench (2 Oak logs or 1 Birch log = 1 Wooden Plank)':'Chop trees in the Wood tab'}"),
]

def main():
    if len(sys.argv) < 2:
        print('Usage: python tools/patches/wood_planks_step62.py "Project X.html"'); sys.exit(1)
    p = Path(sys.argv[1])
    with open(p, encoding="utf-8", newline="") as f:
        s = f.read()
    if DONE in s:
        print("OK: already applied; nothing changed."); return
    if NEED not in s:
        print("REFUSED: step 61 (wood_hits_step61.py) is not applied yet. Nothing changed."); sys.exit(1)
    for name, a, b in REPL:
        if s.count(a) != 1:
            print(f"REFUSED: {name} anchor expected once, found {s.count(a)}. Nothing changed."); sys.exit(1)
    for name, a, b in REPL:
        s = s.replace(a, b, 1)
    shutil.copy2(p, p.with_name(p.name + ".bak-wood62"))
    with open(p, "w", encoding="utf-8", newline="") as f:
        f.write(s)
    print("OK: patched. Backup: " + p.name + ".bak-wood62")

if __name__ == "__main__":
    main()
