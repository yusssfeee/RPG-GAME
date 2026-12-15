#!/usr/bin/env python3
"""Step 20 (needs step 19): new Adventurer screen.
  * Full-body character in the middle, five equipment slots on each side (weapon, body, gloves, legs, tool /
    head, amulet, off-hand, ring, boots). Equipped pieces show on the body in their rarity colour.
    The body is a placeholder figure drawn in code: set window.RPG_BODY_ART = {rogue:'url', ...} to use real art.
  * A dedicated Equipment bag on the right: slot tabs, a sort dropdown, a square grid, and a detail panel with the
    item card, "Compared with" changes and Equip / Unequip / List in Shop buttons.
  * Weapons and gear no longer appear in the general Backpack.

  python tools/patches/gear_step20.py "Project X.html"
  python tools/sync_src.py "Project X.html"

Undo: restore "Project X.html.bak-step20"."""
import shutil, sys
from pathlib import Path

ADV_JS = r"""
    /*s20: Adventurer screen - body figure, equipment slots around it, equipment bag with details*/
    var ASL={w:'Weapon',a:'Body',p:'Tool',head:'Head',amulet:'Amulet',offhand:'Off-hand',gloves:'Gloves',legs:'Legs',ring:'Ring',boots:'Boots'};
    var ALEFT=['w','a','gloves','legs','p'],ARIGHT=['head','amulet','offhand','ring','boots'],AKEEP={w:1,a:1,p:1};
    var ACC={warrior:'#e0724f',tank:'#5b8def',archer:'#5fbf7a',mage:'#a77bf0',rogue:'#e0b341',healer:'#f0d878'};
    var ASORT=[['time','Pickup order'],['new','Newest first'],['alpha','A\u2013Z'],['zeta','Z\u2013A'],['slot','Slot'],['rarity','Rarity'],['value','Value']];
    var AORDER=['w','a','p','head','amulet','offhand','gloves','legs','ring','boots'];
    var ast={tab:'all',id:null,scroll:0};
    function gearOf(id){return safe(function(){return IT.find(function(i){return i.id===id})},null)}
    function eqId(k){var id=S.eq&&S.eq[k];if(id)return id;if(AKEEP[k]){var d=safe(function(){return item(k)},null);return d?d.id:null}return null}
    function rcol(id){return safe(function(){return rar(id)[1]},'#9fb3c8')}
    function rval(id){return safe(function(){return rar(id)[2]},0)}
    function ownedGear(){
      var ids=IT.filter(function(i){return cnt(i.id)>0}).map(function(i){return i.id});
      var ord=(Array.isArray(S.bagOrder)?S.bagOrder:[]).filter(function(k){return k.charAt(0)==='g'}).map(function(k){return k.slice(2)}).filter(function(id){return ids.indexOf(id)>=0});
      ids.forEach(function(id){if(ord.indexOf(id)<0)ord.push(id)});
      var how=S.gearSort||'time',nm_=function(id){return String(gearOf(id).n)};
      if(how==='new')ord.reverse();
      else if(how==='alpha')ord.sort(function(a,b){return nm_(a).localeCompare(nm_(b))});
      else if(how==='zeta')ord.sort(function(a,b){return nm_(b).localeCompare(nm_(a))});
      else if(how==='slot')ord.sort(function(a,b){return AORDER.indexOf(gearOf(a).c)-AORDER.indexOf(gearOf(b).c)});
      else if(how==='rarity')ord.sort(function(a,b){return rval(b)-rval(a)});
      else if(how==='value')ord.sort(function(a,b){return (gearOf(b).v||0)-(gearOf(a).v||0)});
      return ord;
    }
    function bodySvg(){
      var acc=ACC[S.cls]||'#d4af5f',art=window.RPG_BODY_ART&&window.RPG_BODY_ART[S.cls];
      if(art)return '<img class="adv-fig" src="'+esc(art)+'" alt="">';
      var ov=function(k,shape){var id=eqId(k);return id?shape.replace(/@C/g,rcol(id)):''};
      return '<svg class="adv-fig" viewBox="0 0 220 410" role="img" aria-label="Your adventurer">'
       +'<defs><radialGradient id="advAura" cx="50%" cy="46%" r="55%"><stop offset="0" stop-color="'+acc+'" stop-opacity=".36"/><stop offset="1" stop-color="'+acc+'" stop-opacity="0"/></radialGradient>'
       +'<linearGradient id="advSk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#425569"/><stop offset="1" stop-color="#1b2632"/></linearGradient></defs>'
       +'<ellipse cx="110" cy="200" rx="108" ry="196" fill="url(#advAura)"/><ellipse cx="110" cy="394" rx="64" ry="9" fill="#000" opacity=".45"/>'
       +'<g fill="url(#advSk)" stroke="'+acc+'" stroke-opacity=".55" stroke-width="2" stroke-linejoin="round">'
       +'<path d="M80 222h28l-2 140H82z"/><path d="M112 222h28l-2 140h-24z"/><path d="M72 112q38-12 76 0l-6 114H78z"/>'
       +'<path d="M72 114l-20 10-12 90 18 4 18-76z"/><path d="M148 114l20 10 12 90-18 4-18-76z"/>'
       +'<rect x="99" y="96" width="22" height="20" rx="6"/><circle cx="110" cy="72" r="26"/><circle cx="49" cy="224" r="10"/><circle cx="171" cy="224" r="10"/></g>'
       +'<path d="M97 72q13 7 26 0" fill="none" stroke="'+acc+'" stroke-opacity=".55" stroke-width="2.5" stroke-linecap="round"/>'
       +ov('legs','<g fill="@C" fill-opacity=".72" stroke="@C" stroke-width="2"><path d="M80 226h28l-2 120H82z"/><path d="M112 226h28l-2 120h-24z"/></g>')
       +ov('boots','<g fill="@C" fill-opacity=".8" stroke="@C" stroke-width="2"><path d="M76 346h34l4 36H66z"/><path d="M110 346h34l10 36h-48z"/></g>')
       +ov('a','<g fill="@C" fill-opacity=".74" stroke="@C" stroke-width="2"><path d="M68 114q42-14 84 0l-6 114H74z"/><circle cx="70" cy="120" r="12"/><circle cx="150" cy="120" r="12"/></g><path d="M110 122v100" stroke="#0b121b" stroke-opacity=".35" stroke-width="2"/>')
       +ov('gloves','<g fill="@C" fill-opacity=".85" stroke="@C" stroke-width="2"><circle cx="49" cy="224" r="13"/><circle cx="171" cy="224" r="13"/><path d="M38 198l22 4M182 198l-22 4" fill="none" stroke-width="4"/></g>')
       +ov('head','<path d="M83 76q0-40 27-40t27 40v6H83z" fill="@C" fill-opacity=".82" stroke="@C" stroke-width="2"/><path d="M96 76h28" stroke="#0b121b" stroke-width="4" stroke-linecap="round"/>')
       +ov('amulet','<path d="M96 122l14 24 14-24" fill="none" stroke="@C" stroke-width="3"/><circle cx="110" cy="148" r="6" fill="@C"/>')
       +ov('offhand','<circle cx="186" cy="190" r="20" fill="@C" fill-opacity=".82" stroke="#0b121b" stroke-width="2"/><circle cx="186" cy="190" r="7" fill="none" stroke="#0b121b" stroke-opacity=".5" stroke-width="2"/>')
       +ov('ring','<circle cx="42" cy="228" r="4.5" fill="none" stroke="@C" stroke-width="3"/>')
       +ov('w','<path d="M49 214L30 70" stroke="@C" stroke-width="5" stroke-linecap="round"/><path d="M38 202l22-6" stroke="#d4af5f" stroke-width="5" stroke-linecap="round"/>')
       +ov('p','<path d="M171 226L192 148" stroke="#8a6a3f" stroke-width="4" stroke-linecap="round"/><path d="M178 154q14-20 32-6" fill="none" stroke="@C" stroke-width="4" stroke-linecap="round"/>')
       +'</svg>';
    }
    function slotCell(k){
      var id=eqId(k),it=id?gearOf(id):null,col=it?rcol(it.id):'#3c5166';
      var ico=it?safe(function(){return iIcon(it)},''):'<span class="adv-ph">'+window.__slotIcon(k)+'</span>';
      return '<button type="button" class="req-slot adv-slot'+(it?'':' empty')+(ast.tab===k?' sel':'')+'" data-slot="'+k+'" data-aslot="'+k+'" style="--rc:'+col+'"><span class="ico">'+ico+'</span><small>'+ASL[k]+'</small></button>';
    }
    function advCmp(it){
      if(eqId(it.c)===it.id)return '';
      var cur=gearOf(eqId(it.c)),a=read(),b=withGear(it.c,it.id);
      var rows=STATS.map(function(s,i){var d=delta(b[i]-a[i],s[2],s[3]);return d?'<div class="cmp-r"><span><i class="ic">'+window.__statIcon(s[0])+'</i>'+s[0]+'</span>'+d+'</div>':''}).join('');
      return '<div class="cmpsec"><small>Compared with: '+esc(cur?cur.n:'empty slot')+'</small>'+(rows||'<small class="nochg">No change to your stats</small>')+'</div>';
    }
    function detailHtml(){
      var it=ast.id?gearOf(ast.id):null;
      if(!it)return '<p class="adv-empty">Pick a piece of gear from the bag, or tap a slot on the character, to see its details.</p>';
      var worn=eqId(it.c)===it.id,ok=canEquip(it),b='';
      if(worn){b+='<button type="button" class="btn alt" disabled>Equipped</button>';if(!AKEEP[it.c])b+='<button type="button" class="btn alt" data-adv="unequip">Unequip</button>'}
      else b+=ok?'<button type="button" class="btn" data-adv="equip">Equip</button>':'<button type="button" class="btn alt" disabled>Class cannot equip</button>';
      if(cnt(it.id)-(worn?1:0)>0)b+='<button type="button" class="btn alt" data-adv="sell">List in Shop</button>';
      return window.__rpgCardHtml(it.id)+advCmp(it)+'<div class="gbtns">'+b+'</div>';
    }
    window.__rpgAdvScreen=function(pane){
      if(typeof window.__bagSync==='function')safe(window.__bagSync);
      var ids=ownedGear();
      if(ast.id&&ids.indexOf(ast.id)<0&&eqId(gearOf(ast.id)&&gearOf(ast.id).c)!==ast.id)ast.id=null;
      if(!ast.id)ast.id=eqId('w');
      var shown=ast.tab==='all'?ids:ids.filter(function(id){return gearOf(id).c===ast.tab});
      var cells=shown.map(function(id){
        var it=gearOf(id),worn=eqId(it.c)===id,n=cnt(id);
        return '<button type="button" class="sq gq'+(ast.id===id?' on':'')+'" data-a="info" data-gear="1" data-i="'+id+'" aria-label="'+esc(it.n)+'" style="border-color:'+rcol(id)+'">'+safe(function(){return iIcon(it)},'')+'<span class="cnt">'+(worn?'E'+(n>1?' '+n:''):n)+'</span></button>';
      });
      while(cells.length<24||cells.length%6)cells.push('<div class="sq empty"></div>');
      var tabs='<button type="button" class="gtab'+(ast.tab==='all'?' on':'')+'" data-advtab="all">All</button>'+AORDER.map(function(k){return '<button type="button" class="gtab'+(ast.tab===k?' on':'')+'" data-advtab="'+k+'" title="'+ASL[k]+'"><i class="ic">'+window.__slotIcon(k)+'</i></button>'}).join('');
      var cn=safe(function(){return CLS[S.cls].n},S.cls||'Adventurer');
      var sts=[['Attack Power',safe(function(){return atkPow().toFixed(1)},'-')],['Attack Speed',safe(function(){return (1/wInt()).toFixed(1)+'/s'},'-')],['Crit Chance',safe(function(){return critCh().toFixed(1)+'%'},'-')],['Defense',safe(function(){return defn().toFixed(1)},'-')],['Max HP',safe(function(){return maxHp()},'-')],['Max Shield',safe(function(){return maxSh()},'-')]]
        .map(function(r){return '<div class="adv-st"><i class="ic">'+window.__statIcon(r[0])+'</i><span>'+r[0]+'</span><b>'+r[1]+'</b></div>'}).join('');
      pane.innerHTML='<div class="adv2">'
       +'<div class="panel adv-left"><div class="adv-ban"><b>'+esc(cn)+'</b><span>Combat Lv '+safe(function(){return L('combat')},1)+'</span></div>'
       +'<div class="adv-stage"><div class="adv-col">'+ALEFT.map(slotCell).join('')+'</div><div class="adv-body">'+bodySvg()+'</div><div class="adv-col">'+ARIGHT.map(slotCell).join('')+'</div></div>'
       +'<div class="adv-sts">'+sts+'</div></div>'
       +'<div class="panel adv-right"><div class="adv-bh"><h3>Equipment bag</h3><label class="bagsort"><span>Sort</span><select data-advsort="1">'+ASORT.map(function(x){return '<option value="'+x[0]+'"'+(x[0]===(S.gearSort||'time')?' selected':'')+'>'+x[1]+'</option>'}).join('')+'</select></label></div>'
       +'<div class="gtabs">'+tabs+'</div><div class="ggrid">'+cells.join('')+'</div>'
       +'<div class="gdetail">'+detailHtml()+'</div></div></div>';
      var g=pane.querySelector('.ggrid');if(g)g.scrollTop=ast.scroll||0;
    };
    function advAct(kind){
      var it=ast.id?gearOf(ast.id):null;if(!it)return;
      if(kind==='equip'){
        if(!canEquip(it)){safe(function(){say('Your class cannot equip that item.')});return}
        S.eq=S.eq||{};S.eq[it.c]=it.id;safe(function(){say('Equipped '+it.n+'.')});safe(function(){SFX.forge()});
      }else if(kind==='unequip'){if(AKEEP[it.c])return;delete S.eq[it.c];safe(function(){say('Unequipped '+it.n+'.')})}
      else if(kind==='sell'){if(typeof window.__openSellModal==='function')window.__openSellModal(it.id);return}
      safe(function(){save()});render();
    }
    document.addEventListener('click',function(e){
      var t=e.target;if(!t||!t.closest||typeof S==='undefined'||S.tab!=='adv'||!document.querySelector('#pane .adv2'))return;
      var gr=document.querySelector('#pane .ggrid');if(gr)ast.scroll=gr.scrollTop;
      var g=t.closest('#pane .gq');if(g){e.stopImmediatePropagation();e.preventDefault();ast.id=g.getAttribute('data-i');render();return}
      var sl=t.closest('#pane [data-aslot]');if(sl){e.stopImmediatePropagation();e.preventDefault();var k=sl.getAttribute('data-aslot');ast.tab=ast.tab===k?'all':k;ast.id=eqId(k)||ast.id;ast.scroll=0;render();return}
      var tb=t.closest('#pane [data-advtab]');if(tb){e.stopImmediatePropagation();ast.tab=tb.getAttribute('data-advtab');ast.scroll=0;render();return}
      var bt=t.closest('#pane [data-adv]');if(bt){e.stopImmediatePropagation();e.preventDefault();advAct(bt.getAttribute('data-adv'))}
    },true);
    document.addEventListener('change',function(e){
      var s=e.target&&e.target.closest?e.target.closest('[data-advsort]'):null;if(!s||typeof S==='undefined')return;
      S.gearSort=s.value;safe(function(){save()});render();
    },true);
    var st5=document.createElement('style');
    st5.textContent=st4.textContent.split(':is(#rpg-item-tooltip-v2,#cmp-tip)').join('#pane .gdetail')+
      '.adv2{display:grid;grid-template-columns:minmax(0,420px) minmax(0,1fr);gap:14px;align-items:start}@media(max-width:860px){.adv2{grid-template-columns:1fr}}'+
      '.adv2 .panel{background:linear-gradient(#101b27,#0b121b);border:1px solid #3c5166;border-radius:14px;padding:12px}'+
      '.adv-ban{display:flex;justify-content:space-between;align-items:center;margin-bottom:8px;padding:6px 10px;border:1px solid #d4af5f66;border-radius:9px;background:#d4af5f14;color:#ffe49c;letter-spacing:.5px}.adv-ban b{font-size:16px;text-transform:uppercase}.adv-ban span{font-size:12px;color:#cfd9e4}'+
      '.adv-stage{display:grid;grid-template-columns:76px minmax(0,1fr) 76px;gap:8px;align-items:stretch}.adv-col{display:flex;flex-direction:column;gap:8px}.adv-body{display:flex;align-items:center;justify-content:center;min-width:0}.adv-fig{width:100%;height:auto;max-height:412px}'+
      '.adv-slot{width:76px;height:76px;padding:4px;border-radius:10px;border:2px solid var(--rc,#3c5166);background:#0d1620;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2px;cursor:pointer;color:#cfd9e4}'+
      '.adv-slot.empty{border-style:dashed;opacity:.7}.adv-slot:hover,.adv-slot.sel{border-color:#d4af5f;background:#1a2431;opacity:1}.adv-slot .ico{width:38px;height:38px;display:flex;align-items:center;justify-content:center}.adv-slot .ico svg,.adv-slot .ico img{width:36px;height:36px}'+
      '.adv-slot small{font-size:10.5px;color:#9fb3c8;max-width:68px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}.adv-ph{display:inline-flex;color:#6f8399}.adv-ph svg{width:26px;height:26px;fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}'+
      '.adv-sts{display:grid;grid-template-columns:1fr 1fr;gap:4px 14px;margin-top:10px;padding-top:10px;border-top:1px solid #ffffff18}.adv-st{display:flex;align-items:center;gap:7px;font-size:13px;padding:3px 0;border-bottom:1px solid #ffffff0d}.adv-st .ic{color:#d4af5f}.adv-st .ic svg{width:17px;height:17px}.adv-st span{flex:1;color:#aebccb}.adv-st b{color:#f3e8ce}'+
      '.adv-bh{display:flex;align-items:center;justify-content:space-between;gap:8px;margin-bottom:8px}.adv-bh h3{margin:0;font-size:16px;color:#ffe49c}'+
      '.gtabs{display:flex;flex-wrap:nowrap;gap:4px;margin-bottom:8px}.gtab{flex:1 1 0;min-width:0;height:32px;padding:0 4px;border-radius:8px;border:1px solid #3c5166;background:#0d1620;color:#cfd9e4;font-size:12.5px;font-weight:700;cursor:pointer;display:inline-flex;align-items:center;justify-content:center}.gtab .ic svg{width:18px;height:18px}.gtab.on{border-color:#d4af5f;background:#d4af5f22;color:#ffe49c}.gtab[data-advtab="all"]{flex:0 0 40px}'+
      '.gdetail .ic{line-height:0}.gdetail .foot,.gdetail .cmp-r span{line-height:1.2}.gdetail .foot span{position:relative;top:0}'+
      '.ggrid{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:6px;max-height:300px;overflow:auto;padding:2px}.ggrid .sq{aspect-ratio:1;width:100%}.ggrid .sq.on{outline:2px solid #ffe49c;outline-offset:1px}'+
      '.gdetail{margin-top:10px;padding:10px;border:1px solid #ffffff1c;border-radius:12px;background:#0b121b}.gdetail .cmp-r{display:flex;gap:6px;align-items:center;padding:4px 0;border-top:1px solid #ffffff14;font-size:13.5px}.gdetail .cmp-r span{flex:1;display:flex;gap:6px;align-items:center}.gdetail .cmp-r .ic svg{width:16px;height:16px}'+
      '.gdetail .cmpsec{margin-top:9px;padding-top:7px;border-top:1px solid #ffffff18}.gdetail .cmpsec small{display:block;font-size:12px;color:#9fb3c8;margin:0 0 3px}.gbtns{display:flex;flex-wrap:wrap;gap:8px;margin-top:12px}.adv-empty{margin:0;color:#9fb3c8;font-size:13px}';
    document.head.appendChild(st5);
"""

PACK_FIXES = [
    # gear leaves the general backpack
    ("  const tab=window.__bagTab||'all',sort=S.bagSort||'time';",
     "  const tab=(window.__bagTab&&window.__bagTab!=='gear')?window.__bagTab:'all',sort=S.bagSort||'time';"),
    ("  }).filter(Boolean).filter(e=>tab==='all'||(tab==='gear'?e.g:!e.g&&kind(e.id)===tab));",
     "  }).filter(Boolean).filter(e=>!e.g).filter(e=>tab==='all'||kind(e.id)===tab);"),
    ("[['all','All'],['use','Consumables'],['mat','Materials'],['gear','Equipment'],['other','Others']]",
     "[['all','All'],['use','Consumables'],['mat','Materials'],['other','Others']]"),
    ("'+S.bagOrder.length+' item types", "'+S.bagOrder.filter(k=>k.charAt(0)!=='g').length+' item types"),
    ("Equip gear from the Adventurer screen.", "Weapons and gear are kept on the Adventurer screen."),
]

def main():
    if len(sys.argv) < 2: sys.exit(__doc__)
    p = Path(sys.argv[1])
    if not p.is_file(): sys.exit(f"File not found: {p}")
    with open(p, encoding="utf-8", newline="") as f: s = f.read()
    if '/*s20:' in s: print("OK: already applied; nothing changed."); return
    if '/*s19*/' not in s: sys.exit("REFUSED: step19 is not applied. Nothing changed.")
    nl = "\r\n" if "\r\n" in s else "\n"
    def fx(t): return t.replace("\n", nl)
    def once(old):
        if s.count(old) != 1: sys.exit(f"REFUSED: expected once, found {s.count(old)}: {old[:80]!r}. Nothing changed.")

    # 093: new screen replaces the old one (old one stays as a fallback), sell dialog reachable from outside
    old = "      if(pane)renderAdventurerEquipment(pane);"
    once(old)
    s = s.replace(old, "      if(pane){let done=false;if(window.__rpgAdvScreen){try{window.__rpgAdvScreen(pane);done=true}catch(err){console.error('adventurer screen',err)}}if(!done)renderAdventurerEquipment(pane)}")
    old = fx("  function openSellModal(id){\n    const have=ownedCount(id);")
    once(old)
    s = s.replace(old, fx("  window.__openSellModal=function(id){return openSellModal(id)};\n" + old))

    # 016/00: bag order helper visible to the new screen, gear removed from the backpack
    old = "if(!window.__bagWatch)window.__bagWatch=setInterval(bagSync,300);"
    once(old)
    s = s.replace(old, "window.__bagSync=bagSync;" + old)
    for a, b in PACK_FIXES:
        once(a); s = s.replace(a, b)

    # 127: the screen lives next to the comparison code (it reuses read/withGear/delta/canEquip)
    old = fx("    document.head.appendChild(st4);\n")
    once(old)
    s = s.replace(old, old + fx(ADV_JS))


    # card tuning: shorter level label so the three boxes always fit
    for a, b in [("<small>Min level</small><b>'+E.lvl+'</b>", "<small>Level</small><b>Lv '+E.lvl+'</b>"),
                 ("grid-template-columns:1.2fr 1fr .8fr;gap:6px;margin-top:10px", "grid-template-columns:minmax(0,1.25fr) minmax(0,1fr) minmax(0,.75fr);gap:6px;margin-top:10px")]:
        once(a); s = s.replace(a, b)

    shutil.copy2(p, p.with_name(p.name + ".bak-step20"))
    with open(p, "w", encoding="utf-8", newline="") as f: f.write(s)
    print('OK: patched -> now run: python tools/sync_src.py "Project X.html"')

if __name__ == "__main__": main()
