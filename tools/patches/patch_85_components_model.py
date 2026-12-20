#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Patch 85 - Components model + XP rules (data layer only, no visible change).
Adds window.CraftComponents:
  reg(def)      register a component {id,n,ic,col,skill,lvl,v} (also added to MATS so inventory/name/icon work)
  isComp/isRaw  raw = anything NOT registered as a component (ores, logs, hides, fish ...) -> gives NO xp
  xpFor(id)     component xp = max(XP_MIN, round(XP_PER_LVL * component level))
  plan/award    xp split: each processed component -> its source skill, + recipe.xp -> 'craft'
  canCraft(rec) checks craft level, each component's source-skill level, and inventory
  selfTest()    run from the console:  CraftComponents.selfTest()
Nothing calls award() yet (that is patch 94).
Usage: python tools\\patches\\patch_85_components_model.py [--dry] [--file "Project X.html"]
"""
import os, sys, shutil, datetime

args = sys.argv[1:]
dry = '--dry' in args
path = args[args.index('--file') + 1] if '--file' in args else 'Project X.html'

with open(path, 'r', encoding='utf-8', newline='') as f:
    src = f.read()
nl = '\r\n' if '\r\n' in src else '\n'

ANCHOR = "catch(e){console.error('patch80 crafter shell:',e)}"
c = src.count(ANCHOR)
print('anchor count (end of patch 80 block) = %d' % c)
if c != 1:
    print('STOP: patch 80 block not found exactly once. Nothing was changed.')
    sys.exit(1)
if 'patch85-components' in src:
    print('STOP: patch 85 already applied. Nothing was changed.')
    sys.exit(1)

JS = r"""/*patch85-components*/
try{(function(){
 const XP_PER_LVL=2,XP_MIN=2;           /* tuning: component xp = 2 x component level (min 2) */
 const D={};
 const CC=window.CraftComponents={defs:D,XP_PER_LVL,XP_MIN};
 CC.reg=d=>{
  if(!d||!d.id||!d.skill||!(d.lvl>=1)){console.error('CraftComponents.reg: invalid definition',d);return false}
  const x=D[d.id]=Object.assign({n:d.id,ic:'core',v:0},d);
  if(typeof MATS!=='undefined'&&!MATS[x.id])MATS[x.id]={n:x.n,ic:x.ic,col:x.col,v:x.v,comp:1};
  if(typeof VAL!=='undefined'&&VAL[x.id]==null)VAL[x.id]=x.v;
  return true};
 CC.isComp=id=>!!D[id];
 CC.isRaw=id=>!D[id];
 CC.xpFor=id=>D[id]?Math.max(XP_MIN,Math.round(XP_PER_LVL*D[id].lvl)):0;
 CC.plan=(rec,qty)=>{qty=Math.max(1,(qty|0)||1);const sk={};
  (rec.comps||[]).forEach(c=>{const d=D[c.id];if(!d)return;const k=d.skill;sk[k]=(sk[k]||0)+CC.xpFor(c.id)*(c.n||1)*qty});
  return{skills:sk,craft:Math.max(0,Math.round((rec.xp||0)*qty))}};
 CC.award=(rec,qty)=>{const p=CC.plan(rec,qty);
  Object.keys(p.skills).forEach(k=>{if(p.skills[k]>0)addXp(k,p.skills[k])});
  if(p.craft>0)addXp('craft',p.craft);return p};
 CC.canCraft=(rec,qty)=>{qty=Math.max(1,(qty|0)||1);const miss=[];
  if((rec.craftLvl||1)>L('craft'))miss.push({type:'craftLvl',skill:'craft',need:rec.craftLvl});
  (rec.comps||[]).forEach(c=>{
   const sk=c.skill||(D[c.id]&&D[c.id].skill),need=c.lvl||(D[c.id]&&D[c.id].lvl)||1;
   if(sk&&need>L(sk))miss.push({type:'skillLvl',skill:sk,need:need,id:c.id});
   const want=(c.n||1)*qty;if(inv(c.id)<want)miss.push({type:'item',id:c.id,need:want,have:inv(c.id)})});
  return{ok:miss.length===0,missing:miss}};
 CC.selfTest=()=>{const r=[],t=(n,ok)=>{r.push((ok?'PASS ':'FAIL ')+n)};
  const tid='__t_comp';const had=!!(typeof MATS!=='undefined'&&MATS[tid]);
  CC.reg({id:tid,n:'Test part',skill:'wood',lvl:5,v:1});
  t('component registered',CC.isComp(tid)&&!CC.isRaw(tid));
  t('raw ore is raw',CC.isRaw('iron'));
  t('xp = 2 x lvl',CC.xpFor(tid)===10);
  const p=CC.plan({comps:[{id:tid,n:1},{id:'iron',n:2}],xp:3},1);
  t('raw gives no xp',p.skills.mine==null&&p.skills.wood===10);
  t('craft xp added',p.craft===3);
  t('qty scales',CC.plan({comps:[{id:tid,n:1}],xp:3},4).skills.wood===40);
  t('canCraft reports missing',CC.canCraft({craftLvl:999,comps:[{id:tid,n:1}]}).ok===false);
  delete D[tid];if(!had&&typeof MATS!=='undefined')delete MATS[tid];if(typeof VAL!=='undefined')delete VAL[tid];
  console.log(r.join('\n'));return r.every(x=>x.indexOf('PASS')===0)};
 })()}catch(e){console.error('patch85 components:',e)}"""

out = src.replace(ANCHOR, ANCHOR + nl + JS.replace('\n', nl), 1)

if dry:
    print('DRY RUN OK: anchor verified, nothing written.')
    sys.exit(0)

bdir = os.path.join(os.path.dirname(os.path.abspath(path)), '..', 'RPG-GAME-backups')
os.makedirs(bdir, exist_ok=True)
bak = os.path.join(bdir, 'Project X.html.patch85.' + datetime.datetime.now().strftime('%Y%m%d-%H%M%S') + '.bak')
shutil.copy2(path, bak)
tmp = path + '.tmp85'
with open(tmp, 'w', encoding='utf-8', newline='') as f:
    f.write(out)
os.replace(tmp, path)
print('DONE. Backup: ' + os.path.abspath(bak))
print('Next: sync_src, --check, reload, then in the console (F12) run:  CraftComponents.selfTest()  -> should print all PASS and return true')
