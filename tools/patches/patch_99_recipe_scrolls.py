#!/usr/bin/env python3
"""Patch 99: single-use weapon recipe scrolls (+1/+2) from dungeons, used on the Crafter table."""
import datetime, os, shutil, sys

JS = r"""/*patch99-recipe-scrolls*/
try{(function(){
 const pane=document.getElementById('pane'),H=window.__RPG_HOOKS;
 if(!window.__gradeId||!window.__crafterRecipes||!VIEWS.craft||!pane||!H){console.warn('patch99: prerequisites missing, skipped');return}
 const MULT={1:1.5,2:2};let use=0,forId='';
 const bag=()=>S.scrolls||(S.scrolls={});
 const roll=(d,p1,p2)=>{const x=Math.random(),g=x<p2?2:x<p1+p2?1:0;if(!g)return '';
  const all=IT.filter(i=>i.c==='w'&&i.r&&i.r.length&&i.id.indexOf('_start_')<0&&i.l<=d.l+3),near=all.filter(i=>i.l>=d.l-4),pool=near.length?near:all;
  if(!pool.length)return '';const w=pool[Math.floor(Math.random()*pool.length)],k=w.id+':'+g;
  bag()[k]=(bag()[k]||0)+1;return w.n+' +'+g+' scroll'};
 H.add('foeDown','099-scrolls',function(next){const f=fight,run=S.dg,d=run&&f&&f.dgf&&DG.find(x=>x.id===run.id);
  const res=next();if(res&&d){const t=roll(d,.004,.001);if(t){say('A monster dropped a '+t+'!');save()}}return res});
 window.__scrollClear=(d,got)=>{const t=roll(d,.05,.02);if(t)got.push(t)};
 const grade=window.__gradeId;
 window.__gradeId=i=>{const j=S.cj&&S.cj.crafter;return j&&j.scroll?i.id+'~g'+j.scroll.g:grade(i)};
 const total=(n,g)=>Math.ceil(n*MULT[g]);
 const rec=id=>window.__crafterRecipes().find(x=>x.id===id);
 const v=VIEWS.craft,MARK='<button class="btn" data-ctgo="1"';
 VIEWS.craft=()=>{const h=String(v());try{
  const owned=Object.keys(bag()).filter(k=>bag()[k]>0).map(k=>{const [id,g]=k.split(':'),i=IT.find(x=>x.id===id);return i?i.n+' +'+g+' \u00d7'+bag()[k]:''}).filter(Boolean);
  const head=owned.length?'<p class="h">Recipe scrolls: '+owned.join(', ')+'</p>':'';
  if(h.indexOf(MARK)<0)return head+h;
  const m=h.match(/class="ct-it on[^"]*" data-ctr="([^"]+)"/),r=m&&rec(m[1]);if(!r)return head+h;
  if(forId!==r.id||!bag()[r.id+':'+use]){use=0;forId=r.id}
  const gs=[1,2].filter(g=>bag()[r.id+':'+g]>0);if(!gs.length)return head+h;
  const btn=g=>'<button class="btn'+(use===g?'':' alt')+'" data-ctscroll="'+g+'">'+(g?'Scroll +'+g:'No scroll')+'</button>';
  const cost=use?'<p><b style="color:#48d68c">Guaranteed +'+use+'</b> (odds and catalyst ignored). Total cost: '
   +r.reqs.map(x=>nm(x[0])+' '+inv(x[0])+'/'+total(x[1],use)).concat(r.coins?['coins '+total(r.coins,use)]:[]).join(', ')+'</p>':'';
  return head+h.replace(MARK,'<div style="display:flex;gap:4px;justify-content:center;margin:6px 0">'+[0].concat(gs).map(btn).join('')+'</div>'+cost+MARK)
 }catch(e){console.error('patch99 view:',e);return h}};
 pane.addEventListener('click',e=>{const t=e.target&&e.target.closest?e.target:null;if(!t)return;
  if(t.closest('[data-cx="stop"][data-st="crafter"]')){const j=S.cj&&S.cj.crafter,s=j&&j.scroll;if(!s)return;
   s.extra.forEach(x=>S.inv[x[0]]=inv(x[0])+x[1]);S.coins+=s.coins;const k=j.id+':'+s.g;bag()[k]=(bag()[k]||0)+1;delete j.scroll;return}
  if(t.closest('[data-ctgo]')&&use){const r=rec(forId);
   if(!r||!r.reqs.every(x=>inv(x[0])>=total(x[1],use))||S.coins<total(r.coins,use)){e.stopPropagation();say('Not enough materials for the scroll recipe.');try{SFX.err()}catch(_){}}}},true);
 pane.addEventListener('click',e=>{const t=e.target&&e.target.closest?e.target:null;if(!t)return;
  const b=t.closest('[data-ctscroll]');if(b){use=+b.dataset.ctscroll;render();return}
  if(!t.closest('[data-ctgo]')||!use)return;
  const j=S.cj&&S.cj.crafter,r=j&&rec(j.id),k=j&&j.id+':'+use;if(!r||j.scroll||j.id!==forId||!(bag()[k]>0))return;
  if(j.cat){S.inv[j.cat]=inv(j.cat)+1;delete j.cat}
  const extra=r.reqs.map(x=>[x[0],total(x[1],use)-x[1]]),coins=total(r.coins,use)-r.coins;
  extra.forEach(x=>S.inv[x[0]]-=x[1]);S.coins-=coins;bag()[k]-=1;j.scroll={g:use,extra,coins};use=0;save();render()});
})()}catch(e){console.error('patch99 scrolls:',e)}"""

ANCHOR = "}catch(e){console.error('patch98 catalysts:',e)}"
CLEAR = "S.clears[d.id]=(S.clears[d.id]||0)+1;"

def main():
    path = sys.argv[1] if len(sys.argv) > 1 else 'Project X.html'
    if not os.path.isfile(path):
        print('ERROR: file not found:', path); return 1
    with open(path, 'r', encoding='utf-8', newline='') as f:
        s = f.read()
    if '/*patch99-recipe-scrolls*/' in s:
        print('Already applied. Nothing changed.'); return 0
    if s.count(ANCHOR) != 1 or s.count(CLEAR) != 1:
        print('ERROR: apply patch 98 first. Nothing changed.'); return 1
    nl = '\r\n' if '\r\n' in s else '\n'
    s = s.replace(CLEAR, CLEAR + 'if(window.__scrollClear)window.__scrollClear(d,got);')
    s = s.replace(ANCHOR, ANCHOR + nl + JS.replace('\n', nl))
    bdir = os.path.join(os.path.dirname(os.path.abspath(path)), '..', 'RPG-GAME-backups')
    os.makedirs(bdir, exist_ok=True)
    bk = os.path.join(bdir, 'Project X.before99.%s.html' % datetime.datetime.now().strftime('%Y%m%d-%H%M%S'))
    shutil.copy2(path, bk)
    with open(path, 'w', encoding='utf-8', newline='') as f:
        f.write(s)
    print('Patch 99 applied. Backup: %s' % os.path.normpath(bk))
    return 0

if __name__ == '__main__':
    sys.exit(main())
