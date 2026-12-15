#!/usr/bin/env python3
"""Step 23 (needs step 22):
  Small marks on the icons in the Equipment bag:
    - red round "x" (top-right)  = your class cannot equip this piece
    - amber "Lv N" pill (top-left) = your Combat level is below the piece's minimum level
  Hover a mark for a one-line reason.

  python tools/patches/gear_step23.py "Project X.html"
  python tools/sync_src.py "Project X.html"

Undo: restore "Project X.html.bak-step23"."""
import shutil, sys
from pathlib import Path

JS23 = r"""    /*s23*/
    window.__reqMarks=function(id){
      try{
        var r=window.__rpgGearReq&&window.__rpgGearReq(id);if(!r)return '';
        var cn=safe(function(){return CLS[S.cls].n},''),cl=String(r.classes||'');
        var badC=r.bad||(cl&&!/all/i.test(cl)&&cn&&cl.toLowerCase().indexOf(cn.toLowerCase())<0);
        var lv=safe(function(){return L('combat')},0),badL=lv>0&&r.lvl>lv;
        return (badC?'<span class="rq rq-c" title="Your class cannot equip this">\u00D7</span>':'')
          +(badL?'<span class="rq rq-l" title="Requires level '+r.lvl+'">Lv '+r.lvl+'</span>':'');
      }catch(e){return ''}
    };
    (function(){
      var st9=document.createElement('style');
      st9.textContent=
        '#pane .ggrid .sq{position:relative}'+
        '#pane .gq .rq{position:absolute;z-index:2;line-height:1;font-weight:800;border-radius:999px;color:#fff;box-shadow:0 0 0 1px #0008}'+
        '#pane .gq .rq-c{top:3px;right:3px;width:16px;height:16px;display:flex;align-items:center;justify-content:center;font-size:13px;background:#c0392be6}'+
        '#pane .gq .rq-l{top:3px;left:3px;padding:2px 5px;font-size:10px;background:#b9770ee6}';
      document.head.appendChild(st9);
    })();
"""
CELL_OLD = """'<span class="cnt">'+(worn?'E'+(n>1?' '+n:''):n)+'</span></button>';"""
CELL_NEW = """'<span class="cnt">'+(worn?'E'+(n>1?' '+n:''):n)+'</span>'+(window.__reqMarks?window.__reqMarks(id):'')+'</button>';"""
CARD_OLD = "window.__rpgCardHtml=function(id,o){"
CARD_NEW = ("window.__rpgGearReq=function(id){var d=getDetails(id);return d&&d.equip?{bad:!!d.equip.bad,classes:d.equip.classes,lvl:Number(d.equip.lvl)||0}:null};"
            "window.__rpgCardHtml=function(id,o){")

def main():
    if len(sys.argv) < 2: sys.exit(__doc__)
    p = Path(sys.argv[1])
    if not p.is_file(): sys.exit(f"File not found: {p}")
    with open(p, encoding="utf-8", newline="") as f: s = f.read()
    if '/*s23*/' in s: print("OK: already applied; nothing changed."); return
    if '/*s22*/' not in s: sys.exit("REFUSED: step22 is not applied. Nothing changed.")
    nl = "\r\n" if "\r\n" in s else "\n"
    anchor = "        q.push(document.body);tm=setTimeout(run,300);" + nl + "      }catch(e){}" + nl + "    })();" + nl
    for old in (anchor, CELL_OLD, CARD_OLD):
        if s.count(old) != 1: sys.exit(f"REFUSED: expected once, found {s.count(old)}: {old[:80]!r}. Nothing changed.")
    s = s.replace(CELL_OLD, CELL_NEW).replace(CARD_OLD, CARD_NEW)
    s = s.replace(anchor, anchor + JS23.replace("\n", nl))
    shutil.copy2(p, p.with_name(p.name + ".bak-step23"))
    with open(p, "w", encoding="utf-8", newline="") as f: f.write(s)
    print('OK: patched -> now run: python tools/sync_src.py "Project X.html"')

if __name__ == "__main__": main()
