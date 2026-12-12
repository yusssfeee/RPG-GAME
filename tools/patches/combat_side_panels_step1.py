#!/usr/bin/env python3
"""Combat side panels, step 1: the frame (no data yet).

Adds ONE new <script id="rpg-combat-panels-v1"> block at the end of the page. It builds two panels on the
outer edges of #pane, in the side margins, ONLY on the Adventuring tab (S.tab==='fight') and only on desktop
(viewport >= 901px). Left = "Battle log" (tabs Log / Monster), right = "Character" (tabs Gear / Stats / Class).
Each has a handle that slides the panel open or closed; the open/closed state and the active tab are remembered
(localStorage key rpg-combat-panels-v1). Panels start CLOSED. The width follows the free margin (max 260px); if the
margin is too narrow the open panel slides over the neighbouring side rail (z-index 85: above the rails 80, below
the top bar 90); if there is no room at all the panel hides and the game is untouched. Nothing is placed over the
play area. Tabs are empty placeholders for now ("coming soon").

Exposes window.RCP = {st, mode, layout, paint}; mode() returns 'A' (outside combat), 'B' (between rooms) or 'C' (fighting).

Usage (from the repo root):
  python tools/patches/combat_side_panels_step1.py "Project X.html"
  python tools/add_new_blocks.py "Project X.html"          (registers the new block in src/ and verifies)
Safe: refuses if the block already exists in a different form, makes a .bak-panels (never `git add` it),
keeps line endings, running it twice changes nothing.
"""
import shutil, sys
from pathlib import Path

ID = 'rpg-combat-panels-v1'
JS = r'''/*rcp-v1: combat side panels, step 1 (frame, slide, handles, empty tabs). Adventuring tab only, desktop only.*/
(function(){
  if(window.__RCP_V1)return;window.__RCP_V1=1;
  var KEY='rpg-combat-panels-v1',GAP=10,HND=28,MAXW=260,MINW=140,DESK=901;
  var DEF={
    l:{title:'Battle log',tabs:[['log','Log'],['foe','Monster']]},
    r:{title:'Character',tabs:[['gear','Gear'],['stats','Stats'],['class','Class']]}
  };
  var st={l:{open:false,tab:'log'},r:{open:false,tab:'gear'}};
  try{var sv=JSON.parse(localStorage.getItem(KEY)||'null');if(sv)['l','r'].forEach(function(k){var o=sv[k];if(!o)return;if(typeof o.open==='boolean')st[k].open=o.open;if(typeof o.tab==='string'&&DEF[k].tabs.some(function(t){return t[0]===o.tab}))st[k].tab=o.tab})}catch(e){}
  function save(){try{localStorage.setItem(KEY,JSON.stringify(st))}catch(e){}}
  function gS(){try{return S}catch(e){return null}}
  function gF(){try{return fight}catch(e){return null}}
  function mode(){var s=gS();if(!s||s.tab!=='fight')return null;return gF()?'C':(s.dg?'B':'A')}

  var css=[
    '.rcp{position:fixed;z-index:85;display:flex;align-items:flex-start;pointer-events:none;font:12px/1.35 system-ui,"Segoe UI",Arial,sans-serif;color:#e8f3ff}',
    '.rcp-l{flex-direction:row}.rcp-r{flex-direction:row-reverse}',
    '.rcp-clip{width:var(--rcp-w,240px);height:100%;overflow:hidden;pointer-events:none}',
    '.rcp.open .rcp-clip{pointer-events:auto}',
    '.rcp-body{height:100%;box-sizing:border-box;display:flex;flex-direction:column;background:rgba(10,18,28,.95);border:2px solid #8a7049;border-radius:14px;box-shadow:0 10px 28px #0008,inset 0 0 0 1px #f8d99b30;transition:transform .28s ease,opacity .28s ease;opacity:0}',
    '.rcp-l .rcp-body{transform:translateX(100%)}.rcp-r .rcp-body{transform:translateX(-100%)}',
    '.rcp.open .rcp-body{transform:none;opacity:1}',
    '.rcp-head{padding:8px 12px 4px;font:700 13px Georgia,serif;color:#fff7df;letter-spacing:.3px}',
    '.rcp-tabs{display:flex;gap:4px;padding:0 8px 6px;border-bottom:1px solid #8a704966}',
    '.rcp-tab{flex:1;min-width:0;padding:5px 4px;border:1px solid #8a704988;border-radius:8px;background:#132238;color:#cfe3f5;font:600 11px system-ui,Arial,sans-serif;cursor:pointer}',
    '.rcp-tab.on{background:#2a4a6e;color:#fff;border-color:#d7b169}',
    '.rcp-panes{flex:1;min-height:0;overflow:auto;padding:10px}',
    '.rcp-pane{display:none}.rcp-pane.on{display:block}',
    '.rcp-soon{margin:0;color:#9fb6cc;font-size:11px}',
    '.rcp-h{pointer-events:auto;flex:0 0 '+HND+'px;width:'+HND+'px;height:112px;margin-top:14px;padding:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px;border:2px solid #8a7049;border-radius:10px;background:rgba(10,18,28,.95);color:#f8d99b;cursor:pointer;box-shadow:0 6px 18px #0007}',
    '.rcp-h:hover{background:#1c3350;color:#fff}',
    '.rcp-ht{writing-mode:vertical-rl;font:700 11px system-ui,Arial,sans-serif;letter-spacing:.5px}',
    '.rcp-hi{font:700 14px/1 Arial,sans-serif}',
    '.rcp-l .rcp-hi:before{content:"\\2039"}.rcp-l.open .rcp-hi:before{content:"\\203a"}',
    '.rcp-r .rcp-hi:before{content:"\\203a"}.rcp-r.open .rcp-hi:before{content:"\\2039"}'
  ].join('\n');
  var tag=document.createElement('style');tag.id='rcp-v1-css';tag.textContent=css;document.head.appendChild(tag);

  var roots={};
  function paint(k){
    var r=roots[k];if(!r)return;
    r.classList.toggle('open',st[k].open);
    r.querySelector('.rcp-h').setAttribute('aria-expanded',st[k].open?'true':'false');
    [].forEach.call(r.querySelectorAll('.rcp-tab,.rcp-pane'),function(e){e.classList.toggle('on',e.getAttribute('data-t')===st[k].tab)});
  }
  function build(k){
    var d=DEF[k],r=document.createElement('div');
    r.id='rcp-'+k;r.className='rcp rcp-'+k;r.style.display='none';
    r.innerHTML='<div class="rcp-clip"><div class="rcp-body"><div class="rcp-head">'+d.title+'</div><div class="rcp-tabs">'+
      d.tabs.map(function(t){return '<button type="button" class="rcp-tab" data-t="'+t[0]+'">'+t[1]+'</button>'}).join('')+
      '</div><div class="rcp-panes">'+
      d.tabs.map(function(t){return '<div class="rcp-pane" data-t="'+t[0]+'"><p class="rcp-soon">'+t[1]+' \u2014 coming soon</p></div>'}).join('')+
      '</div></div></div><button type="button" class="rcp-h" title="'+d.title+'"><span class="rcp-hi"></span><span class="rcp-ht">'+d.title+'</span></button>';
    r.querySelector('.rcp-h').addEventListener('click',function(){st[k].open=!st[k].open;save();paint(k)});
    [].forEach.call(r.querySelectorAll('.rcp-tab'),function(b){b.addEventListener('click',function(){st[k].tab=b.getAttribute('data-t');save();paint(k)})});
    document.body.appendChild(r);roots[k]=r;paint(k);
  }
  function vis(id){
    var e=document.getElementById(id);if(!e)return null;
    var cs=getComputedStyle(e);if(cs.display==='none'||cs.visibility==='hidden')return null;
    var r=e.getBoundingClientRect();return(r.width<2||r.height<2)?null:r;
  }
  function layout(){
    if(!roots.l)return;
    var pane=document.getElementById('pane'),m=mode(),cw=document.documentElement.clientWidth;
    var on=!!(pane&&m&&cw>=DESK);
    if(!on){roots.l.style.display='none';roots.r.style.display='none';return}
    var pr=pane.getBoundingClientRect(),tb=vis('rsk-top'),top=(tb?tb.bottom:0)+10;
    var lr=vis('rsk-left'),rr=vis('rsk-rail');
    var spaceL=pr.left-GAP-HND-4,spaceR=cw-pr.right-GAP-HND-4;
    var freeL=pr.left-GAP-HND-((lr&&lr.right<=pr.left)?lr.right+8:8);
    var freeR=((rr&&rr.left>=pr.right)?rr.left-8:cw-8)-(pr.right+GAP+HND);
    var H=Math.max(200,Math.min(560,window.innerHeight-top-14));
    [['l',spaceL,freeL],['r',spaceR,freeR]].forEach(function(a){
      var k=a[0],space=a[1],free=a[2],r=roots[k];
      if(space<MINW){r.style.display='none';return}
      var w=Math.min(free>=200?Math.min(MAXW,free):240,space);
      r.style.display='';r.style.setProperty('--rcp-w',Math.round(w)+'px');
      r.style.top=top+'px';r.style.height=H+'px';
      if(k==='l'){r.style.right=Math.round(cw-(pr.left-GAP))+'px';r.style.left='auto'}
      else{r.style.left=Math.round(pr.right+GAP)+'px';r.style.right='auto'}
      r.setAttribute('data-st',m);
    });
  }
  var q=0;function soon(){if(q)return;q=requestAnimationFrame(function(){q=0;try{layout()}catch(e){}})}

  function init(){
    var pane=document.getElementById('pane');
    if(!pane||!document.body){setTimeout(init,300);return}
    build('l');build('r');
    try{new MutationObserver(soon).observe(pane,{childList:true})}catch(e){}
    try{new ResizeObserver(soon).observe(pane)}catch(e){}
    window.addEventListener('resize',soon);
    setInterval(soon,1000);soon();
  }
  window.RCP={st:st,mode:mode,layout:layout,paint:paint};
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init);else init();
})();
'''

def main():
    if len(sys.argv) < 2:
        print('Usage: python tools/patches/combat_side_panels_step1.py "Project X.html"'); sys.exit(1)
    p = Path(sys.argv[1])
    if not p.is_file():
        print(f"File not found: {p}"); sys.exit(1)
    with open(p, encoding="utf-8", newline="") as f:
        s = f.read()
    crlf = "\r\n" in s
    block = '<script id="' + ID + '">\n' + JS.strip('\n') + '\n</script>\n'
    if crlf: block = block.replace("\n", "\r\n")
    if block in s:
        print("OK: already applied; nothing changed."); return
    if ('id="' + ID + '"') in s:
        print("REFUSED: a block with this id already exists but differs. Nothing changed."); sys.exit(1)
    if not s.rstrip().endswith('</script>'):
        print("REFUSED: the page does not end with a </script> block as expected. Nothing changed."); sys.exit(1)
    shutil.copy2(p, p.with_name(p.name + ".bak-panels"))
    sep = '' if s.endswith('\n') else ('\r\n' if crlf else '\n')
    with open(p, "w", encoding="utf-8", newline="") as f:
        f.write(s + sep + block)
    print("OK: patched. Backup: " + p.name + ".bak-panels  -> now run: python tools/add_new_blocks.py \"" + p.name + "\"")

if __name__ == "__main__":
    main()
