#!/usr/bin/env python3
"""Combat side panels, step 6 (phase 1.5-a): four separate windows.
Right: Character, Monster under it. Left: Battle log, Loot history under it. Each opens/closes on its own.

  python tools/patches/combat_side_panels_step6_four.py "Project X.html"
  python tools/sync_src.py "Project X.html"

Undo: restore "Project X.html.bak-step6", then run sync_src.py again."""
import shutil, sys
from pathlib import Path

JS = r'''
/*rcp-v2: combat side panels, four separate windows. Adventuring tab only, desktop only.*/
(function(){
  if(window.__RCP_V1)return;window.__RCP_V1=1;
  var KEY='rpg-combat-panels-v1',GAP=10,HND=28,MAXW=260,MINW=140,DESK=901;
  var SIDES={l:['blog','loot'],r:['char','mon']};
  var DEF={
    blog:{title:'Battle log',pane:'events',soon:'Fight details are coming in the next update.'},
    loot:{title:'Loot history',pane:'log',soon:'No victories yet.'},
    char:{title:'Character',tabs:[['gear','Gear'],['stats','Stats'],['class','Class']]},
    mon:{title:'Monster',pane:'foe',soon:'Monster details are coming soon.'}
  };
  var st={blog:{open:false},loot:{open:false},char:{open:false,tab:'gear'},mon:{open:false}};
  try{
    var sv=JSON.parse(localStorage.getItem(KEY)||'null');
    if(sv){
      if(sv.l||sv.r)sv={loot:sv.l,char:sv.r};/* migrate the two-panel save */
      Object.keys(st).forEach(function(k){
        var o=sv[k];if(!o)return;
        if(typeof o.open==='boolean')st[k].open=o.open;
        if(DEF[k].tabs&&DEF[k].tabs.some(function(t){return t[0]===o.tab}))st[k].tab=o.tab;
      });
    }
  }catch(e){}
  function save(){try{localStorage.setItem(KEY,JSON.stringify(st))}catch(e){}}
  function gS(){try{return S}catch(e){return null}}
  function gF(){try{return fight}catch(e){return null}}
  function mode(){var s=gS();if(!s||s.tab!=='fight')return null;return gF()?'C':(s.dg?'B':'A')}

  var css=[
    '.rcp{position:fixed;z-index:85;display:flex;align-items:flex-start;pointer-events:none;font:12px/1.35 system-ui,"Segoe UI",Arial,sans-serif;color:#e8f3ff}',
    '.rcp-l{flex-direction:row}.rcp-r{flex-direction:row-reverse}',
    '.rcp-wins{width:var(--rcp-w,240px);height:100%;display:flex;flex-direction:column}',
    '.rcp-win{flex:0 1 0px;min-height:0;overflow:hidden;visibility:hidden;transition:flex-grow .25s,visibility 0s .25s}',
    '.rcp-win.open{flex-grow:1;visibility:visible;pointer-events:auto;transition:flex-grow .25s}',
    '.rcp-win.open~.rcp-win.open{margin-top:8px}',
    '.rcp-body{height:100%;box-sizing:border-box;display:flex;flex-direction:column;background:rgba(10,18,28,.95);border:2px solid #8a7049;border-radius:14px;box-shadow:inset 0 0 0 1px #f8d99b30;transition:transform .25s,opacity .25s;opacity:0}',
    '.rcp-l .rcp-body{transform:translateX(100%)}.rcp-r .rcp-body{transform:translateX(-100%)}',
    '.rcp .rcp-win.open .rcp-body{transform:none;opacity:1}',
    '.rcp-head{padding:8px 12px 4px;font:700 13px Georgia,serif;color:#fff7df;letter-spacing:.3px}',
    '.rcp-tabs{display:flex;gap:4px;padding:0 8px 6px;border-bottom:1px solid #8a704966}',
    '.rcp-tab{flex:1;min-width:0;padding:5px 4px;border:1px solid #8a704988;border-radius:8px;background:#132238;color:#cfe3f5;font:600 11px system-ui,Arial,sans-serif;cursor:pointer}',
    '.rcp-tab.on{background:#2a4a6e;color:#fff;border-color:#d7b169}',
    '.rcp-panes{flex:1;min-height:0;overflow:auto;padding:10px}',
    '.rcp-pane{display:none}.rcp-pane.on{display:block}',
    '.rcp-soon{margin:0;color:#9fb6cc;font-size:11px}',
    '.rcp-hs{display:flex;flex-direction:column;gap:8px;margin-top:14px}',
    '.rcp-h{pointer-events:auto;flex:0 0 112px;width:'+HND+'px;height:112px;padding:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px;border:2px solid #8a7049;border-radius:8px;background:#132238;color:#cfe3f5;cursor:pointer}',
    '.rcp-h:hover{background:#1c3350;color:#fff}',
    '.rcp-h[aria-expanded="true"]{background:#2a4a6e;color:#fff;border-color:#d7b169}',
    '.rcp-ht{writing-mode:vertical-rl;font:700 11px system-ui,Arial,sans-serif;letter-spacing:.5px}',
    '.rcp-hi{font:700 14px/1 Arial,sans-serif}',
    '.rcp-l .rcp-hi:before{content:"\\2039"}.rcp-l .rcp-h[aria-expanded="true"] .rcp-hi:before{content:"\\203a"}',
    '.rcp-r .rcp-hi:before{content:"\\203a"}.rcp-r .rcp-h[aria-expanded="true"] .rcp-hi:before{content:"\\2039"}',
    '@media (prefers-reduced-motion:reduce){.rcp-win,.rcp-body{transition:none!important}}'
  ].join('\n');
  var tag=document.createElement('style');tag.id='rcp-v1-css';tag.textContent=css;document.head.appendChild(tag);

  var roots={},wins={},hnds={};
  function paint(k){
    var w=wins[k];if(!w)return;
    w.classList.toggle('open',st[k].open);
    hnds[k].setAttribute('aria-expanded',st[k].open?'true':'false');
    if(DEF[k].tabs)[].forEach.call(w.querySelectorAll('.rcp-tab,.rcp-pane'),function(e){e.classList.toggle('on',e.getAttribute('data-t')===st[k].tab)});
  }
  function build(side){
    var r=document.createElement('div'),ws=document.createElement('div'),hs=document.createElement('div');
    r.id='rcp-'+side;r.className='rcp rcp-'+side;r.style.display='none';
    ws.className='rcp-wins';hs.className='rcp-hs';
    SIDES[side].forEach(function(k){
      var d=DEF[k],w=document.createElement('div'),h=document.createElement('button');
      w.id='rcp-'+k;w.className='rcp-win';
      w.innerHTML='<div class="rcp-body"><div class="rcp-head">'+d.title+'</div>'+
        (d.tabs?'<div class="rcp-tabs">'+d.tabs.map(function(t){return '<button type="button" class="rcp-tab" data-t="'+t[0]+'">'+t[1]+'</button>'}).join('')+'</div>':'')+
        '<div class="rcp-panes">'+
        (d.tabs?d.tabs.map(function(t){return '<div class="rcp-pane" data-t="'+t[0]+'"><p class="rcp-soon">'+t[1]+' is coming soon.</p></div>'}).join('')
               :'<div class="rcp-pane on" data-t="'+d.pane+'"><p class="rcp-soon">'+d.soon+'</p></div>')+
        '</div></div>';
      h.type='button';h.className='rcp-h';h.title=d.title;h.setAttribute('aria-controls',w.id);
      h.innerHTML='<span class="rcp-hi"></span><span class="rcp-ht">'+d.title+'</span>';
      h.addEventListener('click',function(){st[k].open=!st[k].open;save();paint(k)});
      [].forEach.call(w.querySelectorAll('.rcp-tab'),function(b){b.addEventListener('click',function(){st[k].tab=b.getAttribute('data-t');save();paint(k)})});
      ws.appendChild(w);hs.appendChild(h);wins[k]=w;hnds[k]=h;paint(k);
    });
    r.appendChild(ws);r.appendChild(hs);document.body.appendChild(r);roots[side]=r;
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
    var lr=vis('rsk-left'),rr=vis('rsk-right');
    var spaceL=pr.left-GAP-HND-4,spaceR=cw-pr.right-GAP-HND-4;
    var freeL=pr.left-GAP-HND-((lr&&lr.right<=pr.left)?lr.right+8:8);
    var freeR=(rr?window.innerWidth-17-210-8:cw-8)-(pr.right+GAP+HND);
    var H=Math.max(260,Math.min(560,window.innerHeight-top-14));
    [['l',spaceL,freeL],['r',spaceR,freeR]].forEach(function(a){
      var k=a[0],space=a[1],free=a[2],r=roots[k];
      if(space<MINW){r.style.display='none';return}
      var w=Math.min(free>=200?Math.min(MAXW,free):240,space);
      r.style.display='';r.style.setProperty('--rcp-w',Math.round(w)+'px');
      r.style.top=top+'px';r.style.height=H+'px';
      r.style.left=Math.round(k==='l'?pr.left-GAP-HND-w:pr.right+GAP)+'px';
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
    if len(sys.argv) < 2: sys.exit(__doc__)
    p = Path(sys.argv[1])
    if not p.is_file(): sys.exit(f"File not found: {p}")
    with open(p, encoding="utf-8", newline="") as f: s = f.read()
    if "/*rcp-v2:" in s: print("OK: already applied; nothing changed."); return
    crlf = "\r\n" in s
    head = '<script id="rpg-combat-panels-v1">'
    if s.count(head) != 1: sys.exit("REFUSED: panels block not found exactly once. Nothing changed.")
    a = s.index(head) + len(head); b = s.index("</script>", a)
    if "/*rcp-v1:" not in s[a:b]: sys.exit("REFUSED: panels block is not the expected version. Nothing changed.")
    edits = [("'#rcp-l .rcp-pane[data-t=\"log\"]'", "'#rcp-loot .rcp-pane[data-t=\"log\"]'"),
             ("#rcp-l .rcl-reset{", "#rcp-loot .rcl-reset{")]
    for old, _ in edits:
        if s.count(old) != 1: sys.exit(f"REFUSED: expected 1 match for: {old}\nNothing changed.")
    js = JS.replace("\n", "\r\n") if crlf else JS
    s = s[:a] + js + s[b:]
    for old, new in edits: s = s.replace(old, new, 1)
    shutil.copy2(p, p.with_name(p.name + ".bak-step6"))
    with open(p, "w", encoding="utf-8", newline="") as f: f.write(s)
    print('OK: patched -> now run: python tools/sync_src.py "%s"' % p.name)

if __name__ == "__main__": main()
