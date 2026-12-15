#!/usr/bin/env python3
"""Step 21 (needs steps 19 and 20):
  1) New item-card layout everywhere (tooltips, slot picker, Adventurer detail panel):
       header = icon, name, owned | class badge + rarity badge, price under them
       then the stats (with the change vs the worn item on the right of each stat)
       then the other details (description, small slot / level pills, notes).
  2) Hovering gear in the Equipment bag now shows its stats (helm, amulet, ring, boots ... too)
     and the comparison with the worn piece. The detail panel uses the same inline comparison.
  3) Double-click a piece in the bag = equip it.
  4) Bag tab icons and cell spacing tuned.

  python tools/patches/gear_step21.py "Project X.html"
  python tools/sync_src.py "Project X.html"

Undo: restore "Project X.html.bak-step21"."""
import shutil, sys
from pathlib import Path

JS21 = r"""    /*s21*/
    window.__gearDesc=function(id){
      var it=gearOf(id);if(!it)return '';
      try{if(typeof desc==='function'){var t=desc(it);if(t)return t}}catch(e){}
      var P=[['ATK',['atk','attack','dmg','damage']],['DEF',['def','defense','armor']],['HP',['hp','health']],['SH',['sh','shield']],['CRIT',['crit']]],o=[];
      P.forEach(function(p){for(var i=0;i<p[1].length;i++){var v=it[p[1][i]];if(typeof v==='number'&&v){o.push(p[0]+' +'+(p[0]==='CRIT'&&v<1?Math.round(v*100):v)+(p[0]==='CRIT'?'%':''));break}}});
      return o.join(' \u00B7 ');
    };
    window.__gearCmpRows=function(id){
      var it=gearOf(id);if(!it||eqId(it.c)===id)return '';
      var a=read(),b=withGear(it.c,id);
      return STATS.map(function(s,i){var d=delta(b[i]-a[i],s[2],s[3]);return d?'<div class="cmp-r"><span>'+s[0]+'</span>'+d+'</div>':''}).join('');
    };
    (function(){
      var m0=window.__rpgMerge;
      if(!m0||m0.__s21)return;
      var f=function(card,rows){
        var h=m0(card,rows),a=document.createElement('div');a.innerHTML=h;
        var st=a.querySelector('.stats'),mo=a.querySelector('.more');
        if(st&&mo&&(st.compareDocumentPosition(mo)&2)){a.insertBefore(st,mo);return a.innerHTML}
        return h;
      };
      f.__s21=1;window.__rpgMerge=f;
    })();
    document.addEventListener('dblclick',function(e){
      var t=e.target;if(!t||!t.closest||typeof S==='undefined'||S.tab!=='adv'||!document.querySelector('#pane .adv2'))return;
      var g=t.closest('#pane .gq');if(!g)return;
      var id=g.getAttribute('data-i');if(!id)return;
      var it=gearOf(id);if(!it||eqId(it.c)===id)return;
      e.preventDefault();ast.id=id;advAct('equip');
    },true);
    (function(){
      var T=':is(#rpg-item-tooltip-v2,#cmp-tip)',G=':is(#pane .gdetail)';
      [].slice.call(document.head.querySelectorAll('style')).forEach(function(s){
        var x=s.textContent||'';
        if(x.indexOf('html body:not(.s18x) '+T)<0||x.indexOf('.gdetail')>=0)return;
        var c=document.createElement('style');c.textContent=x.split(T).join(G);document.head.appendChild(c);
      });
      var K='html body:not(.s18x) :is(#rpg-item-tooltip-v2,#cmp-tip,#pane .gdetail)';
      var st7=document.createElement('style');
      st7.textContent=
        K+' .head{align-items:flex-start}'+
        K+' .hr{display:flex;flex-direction:column;align-items:flex-end;gap:5px;flex:0 0 auto}'+
        K+' .bd{display:flex;gap:5px;align-items:center;flex-wrap:wrap;justify-content:flex-end}'+
        K+' .cls{font-size:12px;font-weight:700;border:1px solid #ffffff44;border-radius:6px;padding:2px 8px;color:#d7e3ef;white-space:nowrap}'+
        K+' .cls.bad{color:#ff8a7a;border-color:#ff7468aa}'+
        K+' .pr{display:flex;align-items:center;gap:5px;color:#d7bd82;font-size:12.5px;white-space:nowrap}'+K+' .pr .ic svg{width:15px;height:15px}'+
        K+' .more{margin-top:9px;padding-top:7px;border-top:1px solid #ffffff18}'+
        K+' .more .desc{margin:0;font-size:12.5px;color:#cdbf9f}'+
        K+' .mini{display:flex;flex-wrap:wrap;gap:6px;margin-top:7px}'+
        K+' .mi{display:inline-flex;align-items:center;gap:5px;padding:2px 8px;border:1px solid #ffffff22;border-radius:999px;font-size:12px;color:#d4af5f;background:#ffffff08}'+
        K+' .mi .ic{line-height:0}'+K+' .mi .ic svg{width:14px;height:14px}'+
        K+' .more .note{margin-top:7px}'+
        '#pane .gtabs{gap:5px;margin-bottom:10px}'+
        '#pane .gtab{height:36px;border-radius:9px}'+
        '#pane .gtab .ic{display:inline-flex;align-items:center;justify-content:center;width:22px;height:22px;line-height:0}'+
        '#pane .gtab .ic svg{width:20px;height:20px}'+
        '#pane .gtab[data-advtab="all"]{flex:0 0 46px}'+
        '#pane .ggrid{gap:8px;padding:4px;max-height:330px}'+
        '#pane .ggrid .sq{border-radius:10px}';
      document.head.appendChild(st7);
    })();
"""

CARD21 = r"""function cardHtml(d,c,o){
 o=o||{};
 var E=d.equip,ico=function(n){return window.__statIcon?window.__statIcon(n):''};
 var fb=o.fb;
 if(!fb&&!d.chips.length&&o.id&&window.__gearDesc){try{fb=window.__gearDesc(o.id)}catch(e){}}
 var ch=d.chips.length?d.chips:chipsFromDesc(fb);
 var badges=(E?'<span class="cls'+(E.bad?' bad':'')+'">'+esc(E.classes)+'</span>':'')+'<span class="rar" style="color:'+esc(c)+';border-color:'+esc(c)+'88">'+(d.rarity?esc(d.rarity[0]):'Item')+'</span>';
 var price=d.price?'<div class="pr" title="Sells for '+d.price+' coins each"><i class="ic">'+ico('coin')+'</i><span>'+d.price+' coins</span></div>':'';
 var mini=E?'<div class="mini"><span class="mi"><i class="ic">'+(window.__slotIcon?window.__slotIcon(E.slot):'')+'</i>'+esc(window.__slotLabel?window.__slotLabel(E.slot):E.slot)+'</span><span class="mi"><i class="ic">'+ico('level')+'</i>Lv '+E.lvl+'</span></div>':'';
 var note=E?(E.bad?'<div class="note bad">Your class cannot equip this</div>':E.worn?'<div class="note ok">Currently equipped</div>':''):'';
 return '<div class="head"><span class="ico">'+d.ico+'</span><div class="hn"><b style="color:'+esc(c)+'">'+esc(d.name)+'</b><small>Owned \u00D7'+d.qty+'</small></div><div class="hr"><div class="bd">'+badges+'</div>'+price+'</div></div>'
  +(ch.length?'<div class="stats">'+ch.join('')+'</div>':'')
  +'<div class="more">'+(d.desc?'<div class="desc">'+esc(d.desc)+'</div>':'')+mini+note+'</div>';
}
window.__rpgCardHtml=function(id,o){
 o=o||{};o.id=id;
 var d=getDetails(id),h=cardHtml(d,d.rarity&&d.rarity[1]||'#c6a56a',o);
 if(o.cmp&&window.__gearCmpRows&&window.__rpgMerge){try{var r=window.__gearCmpRows(id);if(r)h=window.__rpgMerge(h,r)}catch(e){}}
 return h;
};"""

def main():
    if len(sys.argv) < 2: sys.exit(__doc__)
    p = Path(sys.argv[1])
    if not p.is_file(): sys.exit(f"File not found: {p}")
    with open(p, encoding="utf-8", newline="") as f: s = f.read()
    if '/*s21*/' in s: print("OK: already applied; nothing changed."); return
    for m, n in (('/*s19*/', 19), ('/*s20:', 20)):
        if m not in s: sys.exit(f"REFUSED: step{n} is not applied. Nothing changed.")
    nl = "\r\n" if "\r\n" in s else "\n"
    def once(old):
        if s.count(old) != 1: sys.exit(f"REFUSED: expected once, found {s.count(old)}: {old[:80]!r}. Nothing changed.")

    anchor = "      document.head.appendChild(st6);" + nl + "    })();" + nl
    show_old = "tip.innerHTML=cardHtml(d,c);"
    det_old = "window.__rpgCardHtml(it.id)+advCmp(it)+"
    fn0 = "function cardHtml(d,c,o){"
    fn1 = "window.__rpgCardHtml=function(id,o){var d=getDetails(id);return cardHtml(d,d.rarity&&d.rarity[1]||'#c6a56a',o)};"
    for old in (anchor, show_old, det_old, fn0, fn1): once(old)
    a = s.index(fn0); b = s.index(fn1) + len(fn1)
    if b <= a or b - a > 5000 or "d.equip" not in s[a:b]: sys.exit("REFUSED: item-card function looks different from step17-20. Nothing changed.")

    s = s[:a] + CARD21.replace("\n", nl) + s[b:]
    s = s.replace(show_old, "tip.innerHTML=window.__rpgCardHtml?window.__rpgCardHtml(b.dataset.i,{cmp:true}):cardHtml(d,c);")
    s = s.replace(det_old, "window.__rpgCardHtml(it.id,{cmp:true})+")
    s = s.replace(anchor, anchor + JS21.replace("\n", nl))

    shutil.copy2(p, p.with_name(p.name + ".bak-step21"))
    with open(p, "w", encoding="utf-8", newline="") as f: f.write(s)
    print('OK: patched -> now run: python tools/sync_src.py "Project X.html"')

if __name__ == "__main__": main()
