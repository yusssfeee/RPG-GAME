#!/usr/bin/env python3
"""Step 17 (needs step 16):
  1) The item card is now one shared function (window.__rpgCardHtml) in 081.
  2) Adventurer slots, the Character panel gear, the slot picker and the equip dialog show that SAME card
     (icons, slot / classes / level boxes, stat grid) followed by "Compared with ..." and only the changes.
  3) Tuning: card 350px wide (it rendered at 290 because the old stylesheet sits later in the page and won),
     label "Min level", bigger readable text, tidy price line. Selectors are stronger so they always win.

  python tools/patches/gear_step17.py "Project X.html"
  python tools/sync_src.py "Project X.html"

Undo: restore "Project X.html.bak-step17"."""
import shutil, sys
from pathlib import Path

CARD_FN = r"""function cardHtml(d,c,o){
 o=o||{};
 var E=d.equip,ico=function(n){return window.__statIcon?window.__statIcon(n):''};
 var eqHtml=E?'<div class="eqrow"><div class="eq"><i class="ic">'+(window.__slotIcon?window.__slotIcon(E.slot):'')+'</i><div class="tx"><small>Equips in</small><b>'+esc(window.__slotLabel?window.__slotLabel(E.slot):E.slot)+'</b></div></div>'
  +'<div class="eq'+(E.bad?' bad':'')+'"><i class="ic">'+ico('class')+'</i><div class="tx"><small>Classes</small><b>'+esc(E.classes)+'</b></div></div>'
  +'<div class="eq"><i class="ic">'+ico('level')+'</i><div class="tx"><small>Min level</small><b>'+E.lvl+'</b></div></div></div>'
  +(E.bad?'<div class="note bad">Your class cannot equip this</div>':E.worn?'<div class="note ok">Currently equipped</div>':''):'';
 return '<div class="head"><span class="ico">'+d.ico+'</span><div class="hn"><b style="color:'+esc(c)+'">'+esc(d.name)+'</b><small>Owned \u00D7'+d.qty+'</small></div><span class="rar" style="color:'+esc(c)+';border-color:'+esc(c)+'88">'+(d.rarity?esc(d.rarity[0]):'Item')+'</span></div><div class="desc">'+esc(d.desc)+'</div>'+eqHtml+(d.chips.length?'<div class="stats">'+d.chips.join('')+'</div>':'')+(o.noFoot?'':'<div class="foot"><i class="ic">'+ico('coin')+'</i><span>'+(d.price?'Sells for '+d.price+' coins each':'No direct sell value')+'</span></div>');
}
window.__rpgCardHtml=function(id,o){var d=getDetails(id);return cardHtml(d,d.rarity&&d.rarity[1]||'#c6a56a',o)};
"""

CMP_NEW = r"""      var card=it&&window.__rpgCardHtml?window.__rpgCardHtml(it.id,{noFoot:true}):'';
      tip.innerHTML=card?card+(same?'':'<div class="cmpsec"><small>Compared with: '+esc(cur?cur.n:'empty slot')+'</small>'+(rows||'<small class="nochg">No change to your stats</small>')+'</div>'):
        '<b>'+esc(it?it.n:'Empty slot')+'</b>'+(it?'<small class="own">'+esc(desc(it))+'</small>':'')+
        (same?'<small>Currently equipped</small>':'<small>Compared with: '+esc(cur?cur.n:'empty slot')+'</small>'+(rows||'<small class="nochg">No change to your stats</small>'))+
        (it&&!canEquip(it)?'<small class="bad">Your class cannot equip this</small>':'');"""

CSS17 = r"""    var st4=document.createElement('style');
    var K='html body :is(#rpg-item-tooltip-v2,#cmp-tip)';
    st4.textContent='html body #rpg-item-tooltip-v2,html body #cmp-tip{width:min(350px,calc(100vw - 24px));box-sizing:border-box;padding:12px}'+
      K+' .head{display:flex;align-items:center;gap:10px}'+K+' .hn{flex:1;min-width:0}'+
      K+' .hn b{display:block;font-size:16px;line-height:1.2}'+K+' .hn small{display:block;font-size:12px;color:#9fb3c8;margin-top:2px}'+
      K+' .rar{align-self:flex-start;font-size:12px;font-weight:700;border:1px solid;border-radius:6px;padding:2px 8px;white-space:nowrap}'+
      K+' .desc{font-size:14px;margin-top:9px;color:#f3e8ce}'+
      K+' .eqrow{display:grid;grid-template-columns:1.2fr 1fr .8fr;gap:6px;margin-top:10px}'+
      K+' .eq{display:flex;align-items:center;gap:6px;padding:7px;border:1px solid #ffffff22;border-radius:8px;background:#ffffff0a;color:#d4af5f;min-width:0;overflow:hidden}'+
      K+' .eq.bad{border-color:#ff7468aa;color:#ff8a7a}'+K+' .eq .ic svg{width:18px;height:18px}'+K+' .eq .tx{min-width:0}'+
      K+' .eq small{display:block;font-size:11px;color:#9fb3c8;white-space:nowrap;margin:0}'+
      K+' .eq b{display:block;font-size:13px;line-height:1.2;color:#f3e8ce;overflow-wrap:anywhere}'+
      K+' .note{margin-top:7px;font-size:12.5px;font-weight:700}'+K+' .note.bad{color:#ff8a7a}'+K+' .note.ok{color:#72d6a0}'+
      K+' .stats{display:grid;grid-template-columns:1fr 1fr;gap:6px;margin-top:9px}'+
      K+' .st{display:flex;align-items:center;gap:8px;padding:7px 9px;border:1px solid color-mix(in srgb,var(--c) 45%,transparent);border-radius:8px;background:#ffffff0a;color:var(--c);min-width:0}'+
      K+' .st.wide{grid-column:1/-1}'+K+' .st .tx{min-width:0}'+
      K+' .st em{display:block;font-style:normal;font-size:11.5px;color:#aebccb}'+K+' .st b{display:block;font-size:15px;line-height:1.2;color:var(--c)}'+
      K+' .foot{display:flex;align-items:center;gap:8px;margin-top:10px;padding-top:8px;border-top:1px solid #ffffff18;color:#d7bd82}'+
      K+' .foot span{font-size:12.5px}'+K+' .foot .ic svg{width:18px;height:18px}'+
      'html body #cmp-tip .cmpsec{margin-top:9px;padding-top:7px;border-top:1px solid #ffffff18}'+
      'html body #cmp-tip .cmpsec small{display:block;font-size:12px;color:#9fb3c8;margin:0 0 3px}'+
      'html body #cmp-tip .cmp-r{font-size:13.5px}';
    document.head.appendChild(st4);
"""

def main():
    if len(sys.argv) < 2: sys.exit(__doc__)
    p = Path(sys.argv[1])
    if not p.is_file(): sys.exit(f"File not found: {p}")
    with open(p, encoding="utf-8", newline="") as f: s = f.read()
    if '/*s17*/' in s: print("OK: already applied; nothing changed."); return
    if '/*s16:' not in s: sys.exit("REFUSED: step16 is not applied. Nothing changed.")
    nl = "\r\n" if "\r\n" in s else "\n"
    def fx(t): return t.replace("\n", nl)
    def once(old):
        if s.count(old) != 1: sys.exit(f"REFUSED: expected once, found {s.count(old)}: {old[:80]!r}. Nothing changed.")

    # 081: card text becomes a shared function; wider placement box
    show0 = "function show(b){if(!b?.isConnected||!b.dataset.i)return;active=b;const d=getDetails(b.dataset.i)"
    once(show0)
    i = s.index(show0)
    j = s.rfind("function place(anchor){", 0, i)
    if j < 0 or i - j > 900: sys.exit("REFUSED: place() not found next to show(). Nothing changed.")
    seg = s[j:i]
    if "Math.min(320,innerWidth-24)" not in seg: sys.exit("REFUSED: place() width not as expected. Nothing changed.")
    seg = seg.replace("Math.min(320,innerWidth-24)", "Math.min(350,innerWidth-24)")
    s = s[:j] + "/*s17*/" + fx(CARD_FN) + seg + s[i:]

    a0 = "const E=d.equip,ico=function(n){return window.__statIcon?window.__statIcon(n):''};"
    a1 = "'No direct sell value')+'</span></div>';"
    once(a0)
    a = s.index(a0); b = s.index(a1, a) + len(a1)
    if b - a > 2500 or a < s.index("/*s17*/"): sys.exit("REFUSED: item-card block looks different from step16. Nothing changed.")
    s = s[:a] + "tip.innerHTML=cardHtml(d,c);" + s[b:]

    # 127: comparison box uses the same card
    c0 = "      tip.innerHTML='<b>'+esc(it?it.n:'Empty slot')+'</b>'+"
    c1 = """'<small class="bad">Your class cannot equip this</small>':'');"""
    once(fx(c0))
    a = s.index(fx(c0)); b = s.index(c1, a) + len(c1)
    if b - a > 1200: sys.exit("REFUSED: comparison block looks different from step16. Nothing changed.")
    s = s[:a] + fx(CMP_NEW) + s[b:]

    old = fx("    document.head.appendChild(st3);\n")
    once(old); s = s.replace(old, old + fx(CSS17))

    shutil.copy2(p, p.with_name(p.name + ".bak-step17"))
    with open(p, "w", encoding="utf-8", newline="") as f: f.write(s)
    print('OK: patched -> now run: python tools/sync_src.py "Project X.html"')

if __name__ == "__main__": main()
