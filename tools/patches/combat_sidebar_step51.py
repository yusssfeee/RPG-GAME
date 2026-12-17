#!/usr/bin/env python3
"""Step 51: right sidebar as one column (top-right), Monster bubble left of
Character (floating over the arena edge), item feed bottom-right rising up.

Safe to re-run: every anchor must appear exactly once, all files are checked
before anything is written, a .bak51 copy is made once, and a marker stops a
second application.
Edits "Project X.html" (the canonical file); sync_src.py then rebuilds src/ from it.
Run from the repo root:  python tools/patches/combat_sidebar_step51.py
"""
import pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
HTML = ROOT / "Project X.html"
MARK = "sb51"

# ---------------------------------------------------------------- 115 ----
JS_115 = r"""
/*sb51*/
function rrOrder(){
  var W=['chronicle','progress','shop','skill tree','adventurer','rebirth','backpack'];
  var ch=[].slice.call(grid.children);
  function rk(c){var n=c.querySelector('.rt-nm'),t=((n?n.textContent:c.textContent)||'').trim().toLowerCase(),i=W.indexOf(t);return i<0?99:i;}
  var so=ch.map(function(c,i){return{c:c,i:i,k:rk(c)};}).sort(function(a,b){return a.k-b.k||a.i-b.i;});
  var diff=so.some(function(o,j){return o.c!==ch[j];});
  if(diff)so.forEach(function(o){grid.appendChild(o.c);});
}
(function(){
  var s=document.createElement('style');s.id='rsk-sb51-css';
  s.textContent='@media '+MIN+'{'+[
    'html body #rsk-top{right:112px!important}',
    'html body #rsk-right{top:0!important;right:0!important;width:112px!important;padding:6px!important;gap:6px!important;border-radius:0 0 0 14px!important;border-width:0 0 1px 1px!important;max-height:100vh!important;z-index:91!important}',
    'html body #rsk-right .rr-grid{grid-template-columns:1fr!important;gap:6px!important}',
    'html body #rsk-right .rt-chip{height:64px}',
    'html body #rsk-coin{flex-direction:column;gap:3px;padding:6px 4px;text-align:center}',
    'html body #rsk-coin span{align-items:center}',
    'html body #rsk-coin b{font-size:17px}',
    'html body #rsk-coin i{flex:0 0 22px;width:22px;height:22px}',
    'html body #rsk-gear{height:34px;font-size:12px;gap:5px}',
    'html body #rsk-feed{position:fixed;right:12px;bottom:12px;width:250px;max-height:max(60px,min(300px,calc(100vh - 760px)));overflow:hidden;justify-content:flex-end;margin:0;z-index:82;pointer-events:none}',
    'html body #rsk-feed .rf-i{margin-top:4px;animation-name:rfUp;background:rgba(8,14,24,.88)}',
    'html body #rsk-feed .rf-i.out{transform:translateY(-12px)}',
    '@keyframes rfUp{from{opacity:0;transform:translateY(18px) scale(.96)}to{opacity:1;transform:none}}'
  ].join('')+'}';
  (document.head||document.documentElement).appendChild(s);
})();
"""

EDITS_115 = [
    ("right.appendChild(coin);right.appendChild(grid);right.appendChild(gear);",
     "right.appendChild(gear);right.appendChild(coin);right.appendChild(grid);"),
    ("var feed=mkDiv('rsk-feed');right.appendChild(feed);",
     "var feed=mkDiv('rsk-feed');right.appendChild(feed);" + JS_115),
    ("grid.appendChild(rchips[s.k]);});",
     "grid.appendChild(rchips[s.k]);});try{rrOrder()}catch(e){}"),
]

# ---------------------------------------------------------------- 116 ----
CSS_116 = (
    "'@media (prefers-reduced-motion:reduce){.rcp-win,.rcp-body{transition:none!important}}'"
)
CSS_116_NEW = CSS_116 + """,
    /*sb51*/'#rcp-mon .rcp-body{height:auto;background:rgba(10,18,28,.38);border:0;border-radius:18px;box-shadow:none;-webkit-backdrop-filter:blur(6px);backdrop-filter:blur(6px);text-shadow:0 1px 3px rgba(0,0,0,.85)}'"""

MONPLACE = r"""/*sb51*/
  function monPlace(k,r,w,top,H){
    if(k!=='r')return;
    var m=document.getElementById('rcp-mon');if(!m)return;
    var has=!!gF();
    if(st.mon.open!==has){st.mon.open=has;paint('mon');}
    if(hnds.mon)hnds.mon.style.display='none';
    var bw=210,rl=parseFloat(r.style.left)||0;
    m.style.cssText='position:fixed;top:'+top+'px;left:'+Math.max(8,Math.round(rl-4-bw))+'px;width:'+bw+'px;height:auto;max-height:'+Math.round(H*.85)+'px;flex:none;pointer-events:none';
  }
  """

EDITS_116 = [
    (CSS_116, CSS_116_NEW),
    ("var freeR=(rr?window.innerWidth-17-210-8:cw-8)-(pr.right+GAP+HND);",
     "var freeR=(rr?rr.left-8:cw-8)-(pr.right+GAP+HND);"),
    ("r.setAttribute('data-st',m);",
     "r.setAttribute('data-st',m);try{monPlace(k,r,w,top,H)}catch(e){}"),
    ("var q=0;function soon(){",
     MONPLACE + "var q=0;function soon(){"),
]


def plan(path, edits):
    text = path.read_bytes().decode("utf-8")
    if "/*" + MARK + "*/" in text:
        return text, None, "already patched"
    nl = "\r\n" if "\r\n" in text else "\n"
    out = text
    for old, new in edits:
        n = out.count(old)
        if n != 1:
            return text, None, f"anchor found {n} times (need 1): {old[:60]}..."
        out = out.replace(old, new.replace("\r\n", "\n").replace("\n", nl))
    return text, out, None


def main():
    if not HTML.exists():
        sys.exit(f"missing file: {HTML}")
    old, new, err = plan(HTML, EDITS_115 + EDITS_116)
    if err == "already patched":
        print("skip: already patched")
        return
    if err:
        print(f"ABORT: {err}")
        sys.exit(1)
    bak = HTML.with_suffix(HTML.suffix + ".bak51")
    if not bak.exists():
        bak.write_bytes(old.encode("utf-8"))
    HTML.write_bytes(new.encode("utf-8"))
    print(f"patched {HTML.name} (backup: {bak.name})")


if __name__ == "__main__":
    main()
