#!/usr/bin/env python3
"""Step 19 (needs step 18):
  1) The "Compared with ..." section is removed. The difference now appears at the far right of the SAME stat row
     (green up arrow / red down arrow). A stat that exists only in the old item gets its own row with 0.
  2) Slots that showed no stats (helm, amulet, ring, boots, gloves, legs, offhand ...) now show them in the card:
     the stats are read from the same short line the picker already prints (ATK +6 - DEF +6 - HP +32 - SH +20 - CRIT +7%).
  3) Small fix: "Min level" box no longer cut off.

  python tools/patches/gear_step19.py "Project X.html"
  python tools/sync_src.py "Project X.html"

Undo: restore "Project X.html.bak-step19"."""
import shutil, sys
from pathlib import Path

JS19 = r"""    /*s19*/
    (function(){
      var key=function(t){
        t=String(t||'').toLowerCase();
        if(/speed/.test(t))return 'spd';
        if(/crit/.test(t))return /dmg|damage|mult/.test(t)?'cdmg':'crit';
        if(/shield|\bsh\b/.test(t))return 'sh';
        if(/health|\bhp\b/.test(t))return 'hp';
        if(/def|armou?r/.test(t))return 'def';
        if(/attack|damage|power|\batk\b|phys/.test(t))return 'atk';
        return t;
      };
      window.__rpgMerge=function(card,rows){
        if(!rows)return card;
        var a=document.createElement('div'),b=document.createElement('div');
        a.innerHTML=card;b.innerHTML=rows;
        var chips={};
        [].forEach.call(a.querySelectorAll('.st'),function(c){
          var e=c.querySelector('em');var k=key(e?e.textContent:c.textContent);
          if(!chips[k])chips[k]=c;
        });
        [].forEach.call(b.querySelectorAll('.cmp-r'),function(r){
          var txt=r.textContent.replace(/\s+/g,' ').trim();
          var m=/^(.*?)\s*([\u25B2\u25BC\u25B3\u25BD\u2191\u2193][\s\S]*)$/.exec(txt);
          var up;
          if(m){up=/[\u25B2\u25B3\u2191]/.test(m[2].charAt(0));}
          else{m=/^(.*?)\s*([+\-\u2212]\s*[\d.][\s\S]*)$/.exec(txt);if(!m)return;up=m[2].charAt(0)==='+';}
          var k=key(m[1]),c=chips[k];
          if(!c){
            var box=a.querySelector('.stats');
            if(!box){box=document.createElement('div');box.className='stats';a.appendChild(box);}
            c=document.createElement('div');c.className='st';c.style.setProperty('--c','#9fb3c8');
            var ic=document.createElement('i');ic.className='ic';ic.innerHTML=window.__statIcon?window.__statIcon(m[1]):'';
            var tx=document.createElement('div');tx.className='tx';
            var em=document.createElement('em');em.textContent=m[1];
            var bb=document.createElement('b');bb.textContent='0';
            tx.appendChild(em);tx.appendChild(bb);c.appendChild(ic);c.appendChild(tx);
            box.appendChild(c);chips[k]=c;
          }
          var s=document.createElement('span');s.className='dlt '+(up?'up':'dn');s.textContent=m[2];
          c.appendChild(s);
        });
        return a.innerHTML;
      };
      var st6=document.createElement('style');
      var K='html body:not(.s18x) :is(#rpg-item-tooltip-v2,#cmp-tip)';
      st6.textContent=
        K+' .eqrow{grid-template-columns:1.1fr 1fr 1fr}'+
        K+' .st .dlt{margin-left:auto;padding-left:10px;font-size:14px;font-weight:700;white-space:nowrap}'+
        K+' .st .dlt.up{color:#5fe08a}'+K+' .st .dlt.dn{color:#ff7a6a}';
      document.head.appendChild(st6);
    })();
"""

CHIPS_FN = r"""function chipsFromDesc(t){
 if(!t)return [];
 var M={ATK:['Attack Power','#ffb35a'],DEF:['Defense','#6fb8ff'],HP:['Max HP','#ff7a7a'],SH:['Max Shield','#7fe0ff'],CRIT:['Crit Chance','#ff9a4a']};
 var out=[];
 String(t).split(/\s*[\u00B7|,]\s*/).forEach(function(p){
  var m=/^([A-Za-z]+)\s*([+\-\u2212]?)\s*([\d.]+)(%?)/.exec(p.trim());
  if(!m)return;
  var k=M[m[1].toUpperCase()];if(!k)return;
  out.push('<div class="st" style="--c:'+k[1]+'"><i class="ic">'+(window.__statIcon?window.__statIcon(k[0]):'')+'</i><div class="tx"><em>'+k[0]+'</em><b>'+((m[2]==='-'||m[2]==='\u2212')?'-':'+')+m[3]+m[4]+'</b></div></div>');
 });
 return out;
}
"""

OLD_CMP = """card+(same?'':'<div class="cmpsec"><small>Compared with: '+esc(cur?cur.n:'empty slot')+'</small>'+(rows||'<small class="nochg">No change to your stats</small>')+'</div>'):"""
NEW_CMP = """window.__rpgMerge(card,same?'':rows):"""
OLD_CALL = "window.__rpgCardHtml(it.id,{noFoot:true})"
NEW_CALL = "window.__rpgCardHtml(it.id,{noFoot:true,fb:desc(it)})"
OLD_CHIPS = """(d.chips.length?'<div class="stats">'+d.chips.join('')+'</div>':'')"""
NEW_CHIPS = """(function(ch){return ch.length?'<div class="stats">'+ch.join('')+'</div>':''})(d.chips.length?d.chips:chipsFromDesc(o.fb))"""
OLD_FN = "function cardHtml(d,c,o){"

def main():
    if len(sys.argv) < 2: sys.exit(__doc__)
    p = Path(sys.argv[1])
    if not p.is_file(): sys.exit(f"File not found: {p}")
    with open(p, encoding="utf-8", newline="") as f: s = f.read()
    if '/*s19*/' in s: print("OK: already applied; nothing changed."); return
    if '/*s18*/' not in s: sys.exit("REFUSED: step18 is not applied. Nothing changed.")
    nl = "\r\n" if "\r\n" in s else "\n"
    def once(old):
        if s.count(old) != 1: sys.exit(f"REFUSED: expected once, found {s.count(old)}: {old[:80]!r}. Nothing changed.")

    anchor = "    document.head.appendChild(st5);" + nl + "    })();" + nl
    for old in (anchor, OLD_CMP, OLD_CALL, OLD_CHIPS, OLD_FN): once(old)

    s = s.replace(anchor, anchor + JS19.replace("\n", nl))
    s = s.replace(OLD_CMP, NEW_CMP)
    s = s.replace(OLD_CALL, NEW_CALL)
    s = s.replace(OLD_CHIPS, NEW_CHIPS)
    s = s.replace(OLD_FN, CHIPS_FN.replace("\n", nl) + OLD_FN)
    if s.count("armou?r|defen|resist/") == 1:  # shield icon (step18 matcher)
        s = s.replace("armou?r|defen|resist/", "armou?r|defen|resist|shield/")

    shutil.copy2(p, p.with_name(p.name + ".bak-step19"))
    with open(p, "w", encoding="utf-8", newline="") as f: f.write(s)
    print('OK: patched -> now run: python tools/sync_src.py "Project X.html"')

if __name__ == "__main__": main()
