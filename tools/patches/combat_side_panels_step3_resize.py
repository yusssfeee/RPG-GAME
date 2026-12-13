#!/usr/bin/env python3
"""Combat side panels, step 3: shrink the centre column (#pane) so both side panels fit in the margins.

Also fixes step 1, which looked for #rsk-rail instead of the right rail #rsk-right.
Adds ONE new <script id="rpg-combat-fit-v1"> block. On the Adventuring tab, desktop only, #pane is scaled with
CSS zoom (uniform, so nothing inside moves) by just enough to leave 306px per side; never below 0.8.
Needs step 1. Usage (repo root):
  python tools/patches/combat_side_panels_step3_resize.py "Project X.html"
  python tools/add_new_blocks.py "Project X.html"
"""
import shutil, sys
from pathlib import Path

ID = 'rpg-combat-fit-v1'
JS = r'''/*rcf-v1: shrink #pane on Adventuring so the side panels fit.*/
(function(){
  if(window.__RCF_V1)return;window.__RCF_V1=1;
  var SIDE=306,BASE=940,MIN=.8,DESK=901;
  function edge(id,prop,def){var e=document.getElementById(id);if(!e)return def;var r=e.getBoundingClientRect();return r.width<2?def:r[prop]}
  function fit(){
    var p=document.getElementById('pane');if(!p||!window.RCP)return;
    var cw=document.documentElement.clientWidth,z=1;
    if(cw>=DESK&&RCP.mode()&&!document.body.classList.contains('rpg-pregame')){
      var room=edge('rsk-right','left',cw)-edge('rsk-left','right',0)-2*SIDE;
      z=Math.max(MIN,Math.min(1,room/BASE));
    }
    var v=z<.999?String(Math.floor(z*100)/100):'';
    if((p.style.zoom||'')!==v){
      p.style.zoom=v;
      [['width',BASE+'px'],['max-width',BASE+'px'],['margin-left','auto'],['margin-right','auto'],['justify-self','center'],['align-self','start']].forEach(function(a){
        if(v)p.style.setProperty(a[0],a[1],'important');else p.style.removeProperty(a[0])});
      RCP.layout();
    }
  }
  window.addEventListener('resize',fit);
  document.addEventListener('click',function(){setTimeout(fit,0)});
  setInterval(fit,300);
})();
'''

def main():
    if len(sys.argv) < 2: sys.exit(__doc__)
    p = Path(sys.argv[1])
    if not p.is_file(): sys.exit(f"File not found: {p}")
    with open(p, encoding="utf-8", newline="") as f: s = f.read()
    crlf = "\r\n" in s
    block = '<script id="' + ID + '">\n' + JS.strip('\n') + '\n</script>\n'
    if crlf: block = block.replace("\n", "\r\n")
    if block in s: print("OK: already applied; nothing changed."); return
    if ('id="' + ID + '"') in s: sys.exit("REFUSED: block exists but differs. Nothing changed.")
    if 'id="rpg-combat-panels-v1"' not in s: sys.exit("REFUSED: apply step 1 first. Nothing changed.")
    if not s.rstrip().endswith('</script>'): sys.exit("REFUSED: page does not end with </script>. Nothing changed.")
    shutil.copy2(p, p.with_name(p.name + ".bak-panels3"))
    sep = '' if s.endswith('\n') else ('\r\n' if crlf else '\n')
    s = s.replace("vis('rsk-rail')", "vis('rsk-right')")
    with open(p, "w", encoding="utf-8", newline="") as f: f.write(s + sep + block)
    print("OK: patched -> now run: python tools/add_new_blocks.py \"" + p.name + "\"")

if __name__ == "__main__": main()
