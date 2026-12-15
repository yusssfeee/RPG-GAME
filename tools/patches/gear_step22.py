#!/usr/bin/env python3
"""Step 22 (needs step 21):
  1) Adventurer screen: the details card sits BESIDE the bag (right side) instead of under it.
     The screen is widened, the bag grid has 7 columns, the card stays in view. On narrow windows it stacks again.
  2) Double-click on a piece in the bag now equips it (works by timing two clicks, not the browser dblclick event,
     because the screen redraws after each click).
  3) Gear names are coloured by rarity everywhere they appear as a name (slot labels, pickers, lists, tooltips...).
  4) Equipped pieces always come first in the bag (with the "Slot" sort: first inside their own slot group).

  python tools/patches/gear_step22.py "Project X.html"
  python tools/sync_src.py "Project X.html"

Undo: restore "Project X.html.bak-step22"."""
import shutil, sys
from pathlib import Path

JS22 = r"""    /*s22*/
    (function(){
      var st8=document.createElement('style');
      st8.textContent=
        '#pane .adv2{width:min(1380px,calc(100vw - 470px));max-width:none;position:relative;left:50%;transform:translateX(-50%);grid-template-columns:minmax(0,430px) minmax(0,1fr)}'+
        '#pane .adv-right{display:grid;grid-template-columns:minmax(0,1fr) 340px;grid-template-areas:"bh dt" "tabs dt" "grid dt";column-gap:14px;align-items:start}'+
        '#pane .adv-right .adv-bh{grid-area:bh}#pane .adv-right .gtabs{grid-area:tabs}#pane .adv-right .ggrid{grid-area:grid}'+
        '#pane .adv-right .gdetail{grid-area:dt;margin:0;position:sticky;top:12px;align-self:start}'+
        '#pane .ggrid{grid-template-columns:repeat(7,minmax(0,1fr));max-height:min(520px,calc(100vh - 320px))}'+
        '#pane .gdetail .gbtns .btn{flex:1 1 auto}'+
        '@media(max-width:1250px){#pane .adv2{width:auto;left:0;transform:none;grid-template-columns:minmax(0,420px) minmax(0,1fr)}'+
          '#pane .adv-right{display:block}#pane .adv-right .gdetail{margin-top:10px;position:static}#pane .ggrid{grid-template-columns:repeat(6,minmax(0,1fr));max-height:300px}}'+
        '@media(max-width:860px){#pane .adv2{grid-template-columns:1fr}}';
      document.head.appendChild(st8);
    })();
    (function(){
      var map=null,q=[],tm=0;
      function build(){map={};IT.forEach(function(i){try{var c=rcol(i.id);if(i.n&&c)map[String(i.n).trim()]=c}catch(e){}})}
      function paint(root){
        if(!root||root.nodeType!==1||!root.querySelectorAll)return;
        if(!map)build();
        var els=[root].concat([].slice.call(root.querySelectorAll('*')));
        for(var i=0;i<els.length;i++){
          var e=els[i];
          if(e.children.length)continue;
          var t=e.textContent;if(!t||t.length>40)continue;
          var c=map[t.trim()];
          if(c&&e.__rc!==c){e.style.color=c;e.__rc=c}
        }
      }
      function run(){
        tm=0;var a=q;q=[];
        try{a.forEach(paint)}catch(e){}
      }
      try{
        new MutationObserver(function(ms){
          ms.forEach(function(m){[].forEach.call(m.addedNodes,function(n){
            if(n.nodeType===1)q.push(n);else if(n.nodeType===3&&n.parentNode&&n.parentNode.nodeType===1)q.push(n.parentNode);
          })});
          if(q.length&&!tm)tm=setTimeout(run,80);
        }).observe(document.body,{childList:true,subtree:true});
        q.push(document.body);tm=setTimeout(run,300);
      }catch(e){}
    })();
"""

CLICK_OLD = "var g=t.closest('#pane .gq');if(g){e.stopImmediatePropagation();e.preventDefault();ast.id=g.getAttribute('data-i');render();return}"
CLICK_NEW = ("var g=t.closest('#pane .gq');if(g){e.stopImmediatePropagation();e.preventDefault();"
             "var nid=g.getAttribute('data-i'),now=Date.now(),lc=window.__x22;"
             "if(lc&&lc.id===nid&&now-lc.t<500){window.__x22=null;var it22=gearOf(nid);if(it22&&eqId(it22.c)!==nid){ast.id=nid;advAct('equip');return}}"
             "window.__x22={id:nid,t:now};ast.id=nid;render();return}")
SORT_OLD = "else if(how==='value')ord.sort(function(a,b){return (gearOf(b).v||0)-(gearOf(a).v||0)});"
SORT_NEW = (SORT_OLD + "var w22=function(id){return eqId(gearOf(id).c)===id?0:1};"
            "if(how==='slot')ord.sort(function(a,b){return AORDER.indexOf(gearOf(a).c)-AORDER.indexOf(gearOf(b).c)||w22(a)-w22(b)});"
            "else ord=ord.filter(function(id){return w22(id)===0}).concat(ord.filter(function(id){return w22(id)===1}));")
CELLS_OLD = "while(cells.length<24||cells.length%6)cells.push("
CELLS_NEW = "while(cells.length<35||cells.length%7)cells.push("

def main():
    if len(sys.argv) < 2: sys.exit(__doc__)
    p = Path(sys.argv[1])
    if not p.is_file(): sys.exit(f"File not found: {p}")
    with open(p, encoding="utf-8", newline="") as f: s = f.read()
    if '/*s22*/' in s: print("OK: already applied; nothing changed."); return
    if '/*s21*/' not in s: sys.exit("REFUSED: step21 is not applied. Nothing changed.")
    nl = "\r\n" if "\r\n" in s else "\n"
    def once(old):
        if s.count(old) != 1: sys.exit(f"REFUSED: expected once, found {s.count(old)}: {old[:80]!r}. Nothing changed.")

    anchor = "      document.head.appendChild(st7);" + nl + "    })();" + nl
    for old in (anchor, CLICK_OLD, SORT_OLD, CELLS_OLD): once(old)

    s = s.replace(CLICK_OLD, CLICK_NEW).replace(SORT_OLD, SORT_NEW).replace(CELLS_OLD, CELLS_NEW)
    s = s.replace(anchor, anchor + JS22.replace("\n", nl))

    shutil.copy2(p, p.with_name(p.name + ".bak-step22"))
    with open(p, "w", encoding="utf-8", newline="") as f: f.write(s)
    print('OK: patched -> now run: python tools/sync_src.py "Project X.html"')

if __name__ == "__main__": main()
