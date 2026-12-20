#!/usr/bin/env python3
r"""Step 72: recipe screens with resource icons like the Cooking screen (needs step 71).
Every ingredient is a small chip: icon + have/need count (green when you have enough, red when not) + the resource
name and "Have / Need" when you hover it. Coins are a chip too. Applied to:
  Blacksmith: Smelter, Weapons, Armor, Tools | Carpenter: workshop goods + weapons | Arcana, Tailor, Leather: materials + gear
  Alchemy: potions + fertilizers (the Cooking screen is already in this style and is not touched).
Shared helper: w5/w6 style function w6Ings(reqs, qFn, coins). Chip look reuses the Cooking classes (cook-ings / cook-ing / cook-tip).
Usage (repo root): python tools/patches/recipe_ui_step72.py "Project X.html"
Then: python tools/sync_src.py "Project X.html"   and   python tools/sync_src.py "Project X.html" --check
Refuses unless every anchor occurs exactly once; makes .bak-recipe72; idempotent."""
import shutil, sys
from pathlib import Path

DONE = "/*rsk-recipe-ui-v72*/"
NEED = "/*rsk-card-fix-v71*/"

HELPER = r'''/*rsk-recipe-ui-v72*/
function w6Ings(reqs,q,coins){
  const chip=function(ic,h,n,name,extra){const ok=h>=n;return '<span class="cook-ing '+(ok?'yes':'no')+'">'+ic+'<em>'+h+'/'+n+'</em><span class="cook-tip"><b>'+name+'</b><small>Have '+h+' \u00b7 Need '+n+(extra||'')+'</small></span></span>'};
  let h=(reqs||[]).map(function(x){const n=Math.ceil(q?q(x[1]):x[1]);let ic='';try{ic=gIcon(x[0])}catch(_){}return chip(ic,inv(x[0]),n,nm(x[0]))}).join('');
  if(coins!=null&&coins>0)h+=chip(icon('coin'),S.coins,coins,'Coins');
  return '<span class="cook-ings">'+h+'</span>';
}
window.w6Ings=w6Ings;
(function(){
  if(document.getElementById('w6-recipe-css'))return;
  const st=document.createElement('style');st.id='w6-recipe-css';
  st.textContent='.cook-ings .ic,.cook-ings svg,.cook-ings img{width:20px;height:20px;margin:0;flex:none}.cook-ing em{font-style:normal;font-size:11px}.cook-ing.yes em{color:#8ff0b0}.cook-ing.no em{color:#ff8a7a}.cook-ing .cook-tip{z-index:60}';
  document.head.appendChild(st);
})();
const needHtml=it=>'''

# (name, old, new) single replacements, each old must occur exactly once
REPL = [
 ("helper", "const needHtml=it=>", HELPER),
 ("smith", "<small>'+needHtml(i)+'</small></div><span class=\"tag\">'+ownTag(cnt(i.id))+'</span></button>').join('');\n  return skillBar('smith')+stage('s-forge'",
  "<small>Smithing '+i.l+' '+w6Ings(i.r,qEff,i.g)+'</small></div><span class=\"tag\">'+ownTag(cnt(i.id))+'</span></button>').join('');\n  return skillBar('smith')+stage('s-forge'"),
 ("smelt", "<small>Smithing '+r[2]+': '+reqText(r[4])+', '+coinText(r[3])+'</small>",
  "<small>Smithing '+r[2]+' '+w6Ings(r[4],null,r[3])+'</small>"),
 ("rq", "const rq=(r,g,l)=>SKT[k]+' '+l+': '+reqText(r)+', '+coinText(g);",
  "const rq=(r,g,l)=>SKT[k]+' '+l+' '+w6Ings(r,null,g);"),
 ("carp_g", "(ok?needTxt(g.r):'Requires Carpentry '+g.l)", "(ok?w6Ings(g.r):'Requires Carpentry '+g.l)"),
 ("carp_w", "(ok?needTxt(i.r)+' \u00b7 <span class=\"'+(S.coins>=i.g?'yes':'no')+'\">'+i.g+' coins <em>(have '+S.coins+')</em></span>':'Requires Carpentry '+i.l)",
  "(ok?w6Ings(i.r,null,i.g):'Requires Carpentry '+i.l)"),
 ("alch", "<small>Alchemy '+p.l+': '+fmt(p)+'</small>", "<small>Alchemy '+p.l+' '+w6Ings(p.r)+'</small>"),
]

def main():
    if len(sys.argv) < 2:
        print('Usage: python tools/patches/recipe_ui_step72.py "Project X.html"'); sys.exit(1)
    p = Path(sys.argv[1])
    with open(p, encoding="utf-8", newline="") as f:
        s = f.read()
    if DONE in s:
        print("OK: already applied; nothing changed."); return
    if NEED not in s:
        print("REFUSED: step 71 is not applied yet. Nothing changed."); sys.exit(1)
    eol = "\r\n" if "\r\n" in s else "\n"
    # the smith anchor spans a line break: match the file's own line ending
    fixed = []
    for name, a, b in REPL:
        fixed.append((name, a.replace("\n", eol), b.replace("\n", eol)))
    for name, a, b in fixed:
        if s.count(a) != 1:
            print(f"REFUSED: {name} anchor expected once, found {s.count(a)}. Nothing changed."); sys.exit(1)
    for name, a, b in fixed:
        s = s.replace(a, b, 1)
    shutil.copy2(p, p.with_name(p.name + ".bak-recipe72"))
    with open(p, "w", encoding="utf-8", newline="") as f:
        f.write(s)
    print("OK: patched. Backup: " + p.name + ".bak-recipe72")

if __name__ == "__main__":
    main()
