#!/usr/bin/env python3
"""Patch 100: dungeon boss chest (5%), opened from the bag. Adds +3 scrolls (cost x3)."""
import datetime, os, shutil, sys

JS = r"""/*patch100-boss-chest*/
try{(function(){
 const pane=document.getElementById('pane'),H=window.__RPG_HOOKS;
 if(!VIEWS.pack||!pane||!H){console.warn('patch100: prerequisites missing, skipped');return}
 const boxes=()=>S.boxes||(S.boxes={});let last='';
 H.add('foeDown','100-boss-chest',function(next){const f=fight,run=S.dg,d=run&&f&&f.dgf&&f.fin&&DG.find(x=>x.id===run.id);
  const res=next();if(res&&d&&Math.random()<.05){boxes()[d.id]=(boxes()[d.id]||0)+1;say(d.n+' Boss Chest dropped! It is in your bag.');save()}return res});
 const pick=(d,cats)=>{const all=IT.filter(i=>cats.includes(i.c)&&i.r&&i.r.length&&i.id.indexOf('_start_')<0&&i.l<=d.l+3),near=all.filter(i=>i.l>=d.l-4),p=near.length?near:all;
  return p.length?p[Math.floor(Math.random()*p.length)]:null};
 function open(id){const d=DG.find(x=>x.id===id);if(!d||!(boxes()[id]>0))return;boxes()[id]-=1;
  const got=[];(DROPS[d.final]||DROPS[d.boss]||[]).forEach(x=>{const q=(x[2]+Math.floor(Math.random()*(x[3]-x[2]+1)))*2;S.inv[x[0]]=inv(x[0])+q;got.push(q+' '+nm(x[0]))});
  const coins=50*d.l;S.coins+=coins;got.push(coins+' coins');
  if(Math.random()<.15){const g=pick(d,['w','a']);if(g){S.items[g.id]=cnt(g.id)+1;got.push(g.n)}}
  if(Math.random()<.08){const w=pick(d,['w']);if(w){const k=w.id+':3';(S.scrolls||(S.scrolls={}))[k]=(S.scrolls[k]||0)+1;got.push(w.n+' +3 scroll')}}
  last=d.n+' chest: '+got.join(', ');say(last);save();render()}
 const v=VIEWS.pack;
 VIEWS.pack=()=>{const h=String(v());try{
  const ids=Object.keys(boxes()).filter(k=>boxes()[k]>0);
  if(!ids.length&&!last)return h;
  return '<div class="ttl">Boss chests</div>'+ids.map(id=>{const d=DG.find(x=>x.id===id);return d?'<button class="rec" data-boxopen="'+id+'"><div><b>'+d.n+' chest \u00d7'+boxes()[id]+'</b><small>Open 1 \u00b7 boss materials and coins, 15% gear, 8% +3 scroll</small></div></button>':''}).join('')
   +(last?'<p class="h">'+last+'</p>':'')+h}catch(e){console.error('patch100 view:',e);return h}};
 pane.addEventListener('click',e=>{const b=e.target&&e.target.closest?e.target.closest('[data-boxopen]'):null;if(b)open(b.dataset.boxopen)});
})()}catch(e){console.error('patch100 chest:',e)}"""

ANCHOR = "}catch(e){console.error('patch99 scrolls:',e)}"
EDITS = [("const MULT={1:1.5,2:2};", "const MULT={1:1.5,2:2,3:3};"),
         ("const gs=[1,2].filter(", "const gs=[1,2,3].filter(")]

def main():
    path = sys.argv[1] if len(sys.argv) > 1 else 'Project X.html'
    if not os.path.isfile(path):
        print('ERROR: file not found:', path); return 1
    with open(path, 'r', encoding='utf-8', newline='') as f:
        s = f.read()
    if '/*patch100-boss-chest*/' in s:
        print('Already applied. Nothing changed.'); return 0
    if any(s.count(a) != 1 for a in [ANCHOR] + [e[0] for e in EDITS]):
        print('ERROR: apply patch 99 first. Nothing changed.'); return 1
    nl = '\r\n' if '\r\n' in s else '\n'
    for a, b in EDITS:
        s = s.replace(a, b)
    s = s.replace(ANCHOR, ANCHOR + nl + JS.replace('\n', nl))
    bdir = os.path.join(os.path.dirname(os.path.abspath(path)), '..', 'RPG-GAME-backups')
    os.makedirs(bdir, exist_ok=True)
    bk = os.path.join(bdir, 'Project X.before100.%s.html' % datetime.datetime.now().strftime('%Y%m%d-%H%M%S'))
    shutil.copy2(path, bk)
    with open(path, 'w', encoding='utf-8', newline='') as f:
        f.write(s)
    print('Patch 100 applied. Backup: %s' % os.path.normpath(bk))
    return 0

if __name__ == '__main__':
    sys.exit(main())
