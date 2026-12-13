#!/usr/bin/env python3
"""Combat side panels, step 4: stable sizes, scroll to top on entering a dungeon, icons in the battle log.
Needs steps 2 and 3. Edits existing blocks only, so sync with sync_src.py (not add_new_blocks.py).

  python tools/patches/combat_side_panels_step4_fix.py "Project X.html"
  python tools/sync_src.py "Project X.html"
"""
import shutil, sys
from pathlib import Path

EDITS = [
 # size depends only on the window width, not on the scrollbar or on the rail content (drop notices widen it)
 ("""      var room=edge('rsk-right','left',cw)-edge('rsk-left','right',0)-2*SIDE;""",
  """      var room=window.innerWidth-17-224-210-2*SIDE;"""),
 ("""  window.addEventListener('resize',fit);
""",
  """  var gut=document.createElement('style');gut.textContent='html{scrollbar-gutter:stable}';document.head.appendChild(gut);
  var last=null;
  function top(){var m=window.RCP&&RCP.mode();if(last==='A'&&m&&m!=='A')window.scrollTo(0,0);last=m}
  function tick(){fit();top()}
  var pn=document.getElementById('pane');if(pn)new MutationObserver(tick).observe(pn,{childList:true});
  window.addEventListener('resize',fit);
"""),
 ("""  setInterval(fit,300);""", """  setInterval(tick,200);"""),
 # right panel width: fixed reserve for the right rail instead of its live rectangle
 ("""    var freeR=((rr&&rr.left>=pr.right)?rr.left-8:cw-8)-(pr.right+GAP+HND);""",
  """    var freeR=(rr?window.innerWidth-17-210-8:cw-8)-(pr.right+GAP+HND);"""),
 # icons in the battle log
 ("""  function num(n){""",
  """  function ico(id){try{var it=IT.find(function(x){return x.id===id});return '<i class="rcl-ic">'+(it?iIcon(it):gIcon(id))+'</i>'}catch(e){try{return '<i class="rcl-ic">'+icon('chest','#d6ad62')+'</i>'}catch(x){return ''}}}
  function num(n){"""),
 ("""'<div class="rcl-row"><span>'+esc(name(id))+'</span>""",
  """'<div class="rcl-row"><span>'+ico(id)+esc(name(id))+'</span>"""),
 ("""return esc(name(d[0]))+' \\u00d7'+d[1]}).join(', ')""",
  """return '<span class="rcl-d">'+ico(d[0])+esc(name(d[0]))+' \\u00d7'+d[1]+'</span>'}).join('')"""),
 (""".rcl-row{display:flex;""",
  """.rcl-ic{display:inline-flex;width:20px;height:20px;vertical-align:middle;margin-right:5px}.rcl-ic>*{width:100%!important;height:100%!important;object-fit:contain}.rcl-d{display:flex;align-items:center}.rcl-row{align-items:center;display:flex;"""),
]

def main():
    if len(sys.argv) < 2: sys.exit(__doc__)
    p = Path(sys.argv[1])
    if not p.is_file(): sys.exit(f"File not found: {p}")
    with open(p, encoding="utf-8", newline="") as f: s = f.read()
    nl = "\r\n" if "\r\n" in s else "\n"
    edits = [(a.replace("\n", nl), b.replace("\n", nl)) for a, b in EDITS]
    if all(b in s for a, b in edits): print("OK: already applied; nothing changed."); return
    for a, b in edits:
        if s.count(a) != 1: sys.exit("REFUSED: expected code not found once: %r. Nothing changed." % a[:60])
        s = s.replace(a, b)
    shutil.copy2(p, p.with_name(p.name + ".bak-panels4"))
    with open(p, "w", encoding="utf-8", newline="") as f: f.write(s)
    print('OK: patched -> now run: python tools/sync_src.py "%s"' % p.name)

if __name__ == "__main__": main()
