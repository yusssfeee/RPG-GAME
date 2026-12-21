#!/usr/bin/env python3
"""Patch 92 - Crafter assembles all weapons, armor and tools from components.
Stations no longer offer gear. Needs Patch 91.
Run from the project folder:  python tools\\patches\\patch_92_crafter_assembly.py"""
import sys, os, shutil, datetime

NEW = '/*patch92-crafter-assembly*/'
ANCHOR = "console.error('patch91 workshop:',e)}"

EDITS = [
 ("const lvl=c=>c.lv?c.lv():L(c.skill);", "const lvl=c=>c.lv?c.lv():L(c.skill);\nconst okL=(c,r)=>r.gate?r.gate():lvl(c)>=r.lvl;"),
 ("lvl(c)>=r.lvl&&S.coins>=r.coins&&", "okL(c,r)&&S.coins>=r.coins&&"),
 ("if(lvl(c)<r.lvl)return 0;", "if(!okL(c,r))return 0;"),
 ("(lvl(c)>=r.lvl?'':' dim')", "(okL(c,r)?'':' dim')"),
 ("say(j?'Not enough materials to queue more.':", "say(r.gate&&!r.gate()?'Requires '+r.need+'.':j?'Not enough materials to queue more.':"),
 ("+c.recipes().map(r=>row(c,r,j,q,u)).join('')", "+c.recipes().filter(r=>!r.hidden).map(r=>row(c,r,j,q,u)).join('')"),
 # hidden (not removed) so that gear already queued in a workshop still finishes
 ("const gear=(i,lv)=>({id:i.id,", "const gear=(i,lv)=>({hidden:1,id:i.id,"),
]

JS = r'''/*patch92-crafter-assembly*/
try{(function(){
 const CC=window.CraftComponents,CE=window.CraftEngine,pane=document.getElementById('pane');
 if(!CC||!CE||!CE.reg||!pane||!VIEWS.craft||!VIEWS.smith){console.warn('patch92: prerequisites missing, skipped');return}
 const METAL={cbar:'copper',ibar:'iron',sbar:'silver',gbar:'gold',mbar:'mithril'};
 const PER={blade:2,pickhead:2,axehead:2,plate:3};
 const handle=l=>l<6?'handle':l<11?'handle_hard':'handle_heart';
 const grip=l=>l<4?'lgrip_leather':'lgrip_cured';
 const strap=l=>l<4?'lstrap_leather':'lstrap_cured';
 /* [components, raw materials they replace] for gear whose parts are not metal-based */
 const SET={
  w_oakbow:[[['limb_oak',2],['bowstring',1]],['oak','silk']],
  w_pinebow:[[['limb_pine',2],['bowstring',1]],['pine']],
  w_elderbow:[[['limb_elder',2],['bowstring',2]],['elder']],
  w_oakstaff:[[['shaft_oak',1],['lgrip_leather',1]],['oak']],
  w_birchstaff:[[['shaft_birch',1],['lgrip_cured',1]],['birch']],
  w_elderstaff:[[['shaft_elder',1],['lgrip_cured',1]],['elder']],
  w_birchdag:[[['blade_iron',1],['hilt_birch',1]],['birch','ibar']],
  w_ebon:[[['blade_silver',1],['hilt_ironwood',1]],['ironwood']],
  k_wand:[[['core_rune',1],['shaft_oak',1]],['rune','oak']],
  k_scepter:[[['core_essence',1],['shaft_elder',1]],['essence','elder']],
  k_storm:[[['core_storm',1],['shaft_elder',1]],['essence','starstone']],
  t_robe:[[['cloth_lining',2]],['cloth']],
  t_silk:[[['silk_panel',2],['cloth_lining',1]],['silkcloth']],
  t_arch:[[['silk_panel',3],['core_essence',1]],['silkcloth','essence']],
  l_vest:[[['lpanel_leather',2],['lstrap_leather',1]],['leather']],
  l_stud:[[['lpanel_heavy',1],['lstrap_cured',1]],['cured']],
  l_cloak:[[['lpanel_beast',1],['llining',1],['lstrap_cured',1]],['cured']]
 };
 const build=i=>{
  if(SET[i.id]){const [c,drop]=SET[i.id];return{comps:c,raw:i.r.filter(x=>!drop.includes(x[0]))}}
  const comps=[],raw=[];let metal=false,h=null;
  const kind=i.c==='w'?'blade':i.c==='p'?'pickhead':i.c==='x'?'axehead':'plate';
  i.r.forEach(([id,n])=>{
   if(METAL[id]){metal=true;comps.push([kind+'_'+METAL[id],Math.max(1,Math.round(n/PER[kind]))])}
   else if(id.indexOf('handle')===0)h=id;
   else if(!(i.c==='a'&&id==='hide'))raw.push([id,n])});
  if(i.c==='w')comps.push([handle(i.l),1],[grip(i.l),1]);
  else if(i.c==='a'){
   if(!metal)comps.push([i.l<2?'lpanel_leather':i.l<5?'lpanel_cured':i.l<8?'lpanel_heavy':'lpanel_beast',1]);
   comps.push([strap(i.l),1]);if(metal)comps.push(['llining',1])}
  else comps.push([h||handle(i.l),1]);
  return{comps,raw}};
 const skillOf=i=>i.x==='wood'?'carp':i.x||'smith';
 const have=k=>k==='carp'?cLv():L(k);
 const recipe=i=>{const b=build(i),need={};
  need[skillOf(i)]=i.l;
  b.comps.forEach(([id])=>{const d=CC.defs[id];need[d.skill]=Math.max(need[d.skill]||1,d.lvl)});
  const txt=Object.keys(need).map(k=>(SKN[k]||(k==='arcane'?'Arcana':k==='tailor'?'Tailoring':'Leatherworking'))+' '+need[k]).join(', ');
  const rec={comps:b.comps.map(([id,n])=>({id,n})),xp:6+i.l*3};
  return{id:i.id,item:i.id,name:i.n,icon:iIcon(i),have:cnt(i.id),lvl:1,coins:i.g||0,reqs:b.comps.concat(b.raw),sec:craftSec(i.l),xp:0,
   need:txt,note:stat(i)+' \u00b7 Needs '+txt,gate:()=>Object.keys(need).every(k=>have(k)>=need[k]),
   after:()=>{CC.award(rec,1);if(sc(i)>sc(item(i.c)))S.eq[i.c]=i.id}}};
 const CATS=[['w','Weapons'],['a','Armor'],['p','Tools']];let cat='w';
 const list=()=>IT.filter(i=>i.r&&i.r.length&&['w','a','p','x'].includes(i.c)&&i.id.indexOf('_start_')<0);
 CE.reg({key:'crafter',skill:'craft',view:'craft',verb:'Assembled',missName:'Crafter',sfx:'forge',
  hint:'Assemble parts from the crafting stations into finished gear. Each part gives XP to its own skill.',
  head:()=>skillBar('craft')+'<div class="btns">'+CATS.map(x=>'<button class="btn '+(x[0]===cat?'':'alt')+'" data-crcat="'+x[0]+'">'+x[1]+'</button>').join('')+'</div>',
  speed:()=>1,
  /* current category is visible; the rest stay resolvable so a running job continues */
  recipes:()=>list().map(i=>Object.assign(recipe(i),{hidden:(i.c==='x'?'p':i.c)!==cat})).sort((a,b)=>a.sec-b.sec)});
 pane.addEventListener('click',e=>{const b=e.target&&e.target.closest?e.target.closest('[data-crcat]'):null;if(!b)return;cat=b.dataset.crcat;render()});
 /* Blacksmith keeps Smelter and Parts only */
 const sm=VIEWS.smith;
 VIEWS.smith=()=>{if(forgeCat!=='bar'&&forgeCat!=='parts')forgeCat='bar';
  return String(sm()).replace(/<button[^>]*data-a="cat"[^>]*data-i="[wap]"[^>]*>[^<]*<\/button>/g,'')};
 window.__crafterRecipes=()=>list().map(recipe);
})()}catch(e){console.error('patch92 crafter:',e)}'''

def main():
    path = sys.argv[1] if len(sys.argv) > 1 else 'Project X.html'
    if not os.path.isfile(path):
        print('ERROR: file not found:', path); return 1
    with open(path, 'r', encoding='utf-8', newline='') as f:
        s = f.read()
    if NEW in s:
        print('Already applied. Nothing changed.'); return 0
    for old in [e[0] for e in EDITS] + [ANCHOR]:
        if s.count(old) != 1:
            print('ERROR: anchor found %d times (expected 1): %s. Nothing changed.' % (s.count(old), old[:50])); return 1
    nl = '\r\n' if '\r\n' in s else '\n'
    for old, new in EDITS:
        s = s.replace(old, new.replace('\n', nl))
    i = s.index(ANCHOR) + len(ANCHOR)
    s = s[:i] + nl + JS.replace('\n', nl) + s[i:]
    bdir = os.path.join(os.path.dirname(os.path.abspath(path)), '..', 'RPG-GAME-backups')
    os.makedirs(bdir, exist_ok=True)
    bk = os.path.join(bdir, 'Project X.before92.%s.html' % datetime.datetime.now().strftime('%Y%m%d-%H%M%S'))
    shutil.copy2(path, bk)
    with open(path, 'w', encoding='utf-8', newline='') as f:
        f.write(s)
    print('Patch 92 applied. Backup: %s' % os.path.normpath(bk))
    return 0

if __name__ == '__main__':
    sys.exit(main())
