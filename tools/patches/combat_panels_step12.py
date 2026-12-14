#!/usr/bin/env python3
"""Combat side panels, step 12:
  1) Character window: stats now sit above the gear grid in the Gear tab (Stats tab removed).
  2) Resize: dragging a window's bottom border keeps its top edge still, so the border follows the pointer.

  python tools/patches/combat_panels_step12.py "Project X.html"
  python tools/sync_src.py "Project X.html"

Undo: restore "Project X.html.bak-step12"."""
import shutil, sys
from pathlib import Path

EDITS = [
 # tabs: drop Stats
 ("tabs:[['gear','Gear'],['stats','Stats'],['class','Class']]",
  "tabs:[['gear','Gear'],['class','Class']]/*rcp-s12*/"),
 # stats above gear
 ("return '<div class=\"rch-g\">'+cells+'</div>';",
  "return '<div class=\"rch-st\">'+stats()+'</div><div class=\"rch-g\">'+cells+'</div>';"),
 ("var MAP=[['gear','gear'],['stats','stats'],['class','klass']];",
  "var MAP=[['gear','gear'],['class','klass']];"),
 ("tag.textContent='.rch-g{display:grid;",
  "tag.textContent='.rch-st{display:grid;grid-template-columns:1fr 1fr;column-gap:10px;margin-bottom:8px;padding:0 2px 4px;border-bottom:1px solid #8a704966}.rch-st .rch-r{padding:3px 0;font-size:10px;border-bottom:0}.rch-g{display:grid;"),
 # resize
 ("""  function applyH(w,k){
    if(HS[k]>=MINH){""",
  """  function isOpen(k){var x=document.getElementById('rcp-'+k);return !!x&&x.classList.contains('open')}
  function keyOf(x){return x.id.slice(4)}
  function applyH(w,k){
    var by=HS['by_'+k];/* a height frozen by dragging the window below applies only while that one is open */
    if(HS[k]>=MINH&&(!by||isOpen(by))){"""),
 ("""      var others=[].filter.call(ws.children,function(x){return x!==w&&x.classList.contains('open')});
      var h0=w.getBoundingClientRect().height,y0=e.clientY,max=ws.clientHeight-(others.length?8+MINH:0);
""",
  """      var shown=[].filter.call(ws.children,function(x){return x.classList.contains('open')}),i=shown.indexOf(w);
      var above=shown.slice(0,i),below=shown.slice(i+1);
      var ah=above.map(function(a){return Math.round(a.getBoundingClientRect().height)});
      var r0=w.getBoundingClientRect(),h0=r0.height,y0=e.clientY,off=r0.top-ws.getBoundingClientRect().top;
      var max=ws.clientHeight-off-(below.length?8+MINH:0),frozen=false;
      /* pin the windows above, so this window's top edge does not slide while its bottom is dragged */
      function freeze(){
        if(frozen)return;frozen=true;delete HS['by_'+k];
        above.forEach(function(a,n){var ka=keyOf(a);if(!a.classList.contains('rcp-fx'))HS['by_'+ka]=k;HS[ka]=ah[n];applyH(a,ka)});
      }
"""),
 ("""      function mv(ev){HS[k]=Math.round(Math.max(MINH,Math.min(max,h0+ev.clientY-y0)));applyH(w,k);place()}""",
  """      function mv(ev){
        if(!frozen&&Math.abs(ev.clientY-y0)<2)return;
        freeze();
        HS[k]=Math.round(Math.max(MINH,Math.min(max,h0+ev.clientY-y0)));applyH(w,k);
        below.forEach(function(b){var kb=keyOf(b),room=Math.floor(ws.clientHeight-off-HS[k]-8);
          if(b.classList.contains('rcp-fx')&&HS[kb]>room){HS[kb]=Math.max(MINH,room);applyH(b,kb)}});
        place();
      }"""),
 ("""    g.addEventListener('dblclick',function(){delete HS[k];applyH(w,k);saveH()});""",
  """    g.addEventListener('dblclick',function(){
      delete HS[k];delete HS['by_'+k];applyH(w,k);
      Object.keys(HS).forEach(function(n){if(n.indexOf('by_')===0&&HS[n]===k){var a=n.slice(3);delete HS[a];delete HS[n];
        var x=document.getElementById('rcp-'+a);if(x)applyH(x,a)}});
      saveH();
    });"""),
 ("""        body.appendChild(g);wire(g,w,k);applyH(w,k);
      }""",
  """        body.appendChild(g);wire(g,w,k);
      }
      applyH(w,k);"""),
]

def main():
    if len(sys.argv) < 2: sys.exit(__doc__)
    p = Path(sys.argv[1])
    if not p.is_file(): sys.exit(f"File not found: {p}")
    with open(p, encoding="utf-8", newline="") as f: s = f.read()
    if '/*rcp-s12*/' in s: print("OK: already applied; nothing changed."); return
    nl = "\r\n" if "\r\n" in s else "\n"
    for old, new in EDITS:
        a, b = old, new
        if s.count(a) != 1: a, b = old.replace("\n", nl), new.replace("\n", nl)
        if s.count(a) != 1: sys.exit(f"REFUSED: expected once, found {s.count(a)}: {old[:60]!r}. Nothing changed.")
        s = s.replace(a, b)
    shutil.copy2(p, p.with_name(p.name + ".bak-step12"))
    with open(p, "w", encoding="utf-8", newline="") as f: f.write(s)
    print('OK: patched -> now run: python tools/sync_src.py "Project X.html"')

if __name__ == "__main__": main()
