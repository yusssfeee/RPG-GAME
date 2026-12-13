#!/usr/bin/env python3
"""Combat side panels, step 7: detailed Battle log. Observes combat; does not change combat rules.

  python tools/patches/combat_log_step7_events.py "Project X.html"
  python tools/add_new_blocks.py "Project X.html"
  python tools/sync_src.py "Project X.html"

Undo: restore "Project X.html.bak-step7"."""
import shutil, sys
from pathlib import Path

BLOCK = r'''<script id="rpg-combat-events-v1">
/*rce-v1: detailed battle log.*/
(function(){
  if(window.__RCE_V1)return;window.__RCE_V1=1;
  var MAX=200,move=null,src=null,mute=0,foe=null,sh0=0,st0=null,heavy=false,rage=false,wind=false,regen=0,armed=0,dirty=true;
  function log(){return S.clog||(S.clog=[])}
  function add(c,t){var l=log();l.unshift([c,String(t)]);if(l.length>MAX)l.length=MAX;dirty=true}
  function sync(){
    if(fight&&fight!==foe){foe=fight;rage=false;wind=false;regen=0;
      add('sep',(foe.b?'Boss: ':foe.elite?'Elite: ':'')+foe.n+' ('+Math.ceil(foe.hp)+' HP'+(foe.def?', armor '+foe.def:'')+')')}
    return foe;
  }
  function type(k){return k==='phys'?'physical':k}
  function end(c,t){if(regen>=1)add('info',foe.n+' regenerated about '+Math.round(regen)+' HP during the fight');regen=0;add(c,t);try{save()}catch(e){}}
  function safe(f){try{f()}catch(e){console.error('battle log',e)}}

  function onFx(v,kind,side,crit){
    if(!fight)return;sync();
    var s=String(v);
    if(side==='foe'&&/^\d+$/.test(s)){
      var who=src||move||'Attack';
      add(crit?'crit':'you',who+': '+s+' '+type(kind)+' damage'+(crit?' (CRIT)':''));
    }else if(s==='Miss')add('info',(move||'Attack')+': missed');
    else if(kind==='heal'&&!mute&&/^\+\d+$/.test(s))add('heal',(src||move||'Heal')+': '+s+' HP');
    else if(kind==='info'&&s!=='Block!'&&s!=='Dodge!')add('info',s);
  }

  function install(){
    function wrap(name,fn){var o=window[name];if(typeof o==='function')window[name]=fn(o)}
    function cab(name,fn){var o=CAB[name];if(typeof o==='function')CAB[name]=fn(o)}
    wrap('fx',function(o){return function(v,k,side,crit){safe(function(){onFx(v,k,side,crit)});return o.apply(this,arguments)}});
    wrap('power',function(o){return function(){safe(sync);var p=move;move='Power Strike';try{return o.apply(this,arguments)}finally{move=p}}});
    wrap('guardAct',function(o){return function(){if(fight&&en>=20)safe(function(){sync();add('info','Guard raised')});return o.apply(this,arguments)}});
    wrap('focusAct',function(o){return function(){if(fight&&en>=40)safe(function(){sync();add('info','Focus: next hit will be critical')});return o.apply(this,arguments)}});
    cab('use',function(o){return function(){
      var n='Class ability',e0=en,p=move;
      safe(function(){sync();var l=CAB.lines(S.cls)[0]||'';var m=l.match(/^\W*(.+?) \(/);if(m)n=m[1]});
      move=n;var at=log().length?log()[0]:null;
      try{return o.apply(this,arguments)}finally{move=p;if(en<e0)safe(function(){var l=log(),i=at?l.indexOf(at):l.length;l.splice(i<0?l.length:i,0,['info','You used '+n]);dirty=true})}
    }});
    function item(name,label){wrap(name,function(o){return function(){
      var h=S.hp,p=move,a=arguments,n=label(a);mute++;move=n;
      try{return o.apply(this,a)}finally{mute--;move=p;if(fight&&S.hp>h)safe(function(){sync();add('heal',n+': +'+Math.round(S.hp-h)+' HP')})}
    }})}
    item('eat',function(){return 'Ate food'});
    wrap('useHeal',function(o){return function(){mute++;try{return o.apply(this,arguments)}finally{mute--}}});
    item('drink',function(a){var p=POTS.find(function(x){return x.id===a[0]});return p?p.n:'Potion'});

    cab('dodge',function(o){return function(f,h){
      safe(function(){sync();sh0=S.sh;heavy=!!h;st0={slow:slowT,dot:dot.t,k:dot.k}});
      src='Guard counter';var r=o.apply(this,arguments);
      if(r){src=null;safe(function(){add('info','You dodged '+f.n+(h?'’s heavy attack':'’s attack'))})}
      return r;
    }});
    cab('hurt',function(o){return function(d,f){
      var blocked=guardT>0,p;
      safe(function(){var abs=Math.max(0,Math.round(sh0-S.sh));
        add('foe',f.n+(heavy?' HEAVY attack: ':' attack: ')+d+' damage to you'+(blocked?' (blocked)':'')+(abs?', shield took '+abs:''))});
      p=src;src='Thorns';var r;try{r=o.apply(this,arguments)}finally{src=null}
      var hp=f.hp,was=st0;
      queueMicrotask(function(){safe(function(){
        if(!was||fight!==f)return;
        if(slowT>was.slow)add('foe','You are slowed');
        if(dot.t>was.dot||(dot.t>0&&dot.k!==was.k))add('foe','You are '+dot.k.toLowerCase());
        if(f.hp>hp)add('foe',f.n+' drained '+Math.round(f.hp-hp)+' HP');
      })});
      return r;
    }});
    cab('hit',function(o){return function(d,crit,dt,h,f){
      var p=src,hp=f.hp;src='Bonus arrow';
      queueMicrotask(function(){safe(function(){if(fight===f&&f.ab==='drain'&&f.hp>hp)add('foe',f.n+' drained '+Math.round(f.hp-hp)+' HP')})});
      try{return o.apply(this,arguments)}finally{src=p}
    }});
    cab('tick',function(o){return function(){var p=src;src='Burn / regen effect';try{return o.apply(this,arguments)}finally{src=p}}});
    cab('kill',function(o){return function(f){safe(function(){sync();end('end',f.n+' was defeated')});return o.apply(this,arguments)}});

    wrap('combatTick',function(o){return function(dt){
      var f=fight,tickDmg=0,kind='';
      safe(function(){if(!f||f.dead||f.hp<=0)return;sync();
        if(dot.t>0){var a=dotAcc+dot.dps*dt;if(a>=1){tickDmg=Math.floor(a);kind=dot.k}}
        if(f.reg&&f.hp<f.max)regen+=Math.min(f.max-f.hp,f.max*f.reg*dt)});
      if(tickDmg)add('foe',kind+': '+tickDmg+' damage to you');
      var r=o.apply(this,arguments);
      safe(function(){if(!f||fight!==f)return;
        if(tele>0&&!wind)add('foe',f.n+' is preparing a HEAVY attack');wind=tele>0;
        if(f.rage&&!rage){rage=true;add('foe',f.n+' is enraged')}});
      return r;
    }});
    wrap('playerDown',function(o){return function(){if(fight)safe(function(){sync();end('end','You were knocked out by '+fight.n)});return o.apply(this,arguments)}});
    function leave(name){wrap(name,function(o){return function(){var f=fight,r=o.apply(this,arguments);if(f&&!fight&&!f.dead)safe(function(){end('end','You left the fight with '+f.n)});return r}})}
    leave('flee');leave('dgLeave');

    var tag=document.createElement('style');
    tag.textContent='.rce{padding:3px 0;border-top:1px solid #8a704933;font-size:11px;overflow-wrap:anywhere}.rce-sep{margin-top:8px;color:#f8d99b;font-weight:700;border-color:#d7b169}.rce-you{color:#cfe3f5}.rce-crit{color:#ffd23f;font-weight:700}.rce-foe{color:#ff9b9b}.rce-heal{color:#86e59a}.rce-info{color:#9fb6cc}.rce-end{color:#f8d99b;font-weight:700}.rce-x{position:sticky;bottom:0;width:100%;margin-top:8px;padding:6px;border:1px solid #8a7049;border-radius:8px;background:#132238;color:#cfe3f5;cursor:pointer}';
    document.head.appendChild(tag);
    document.addEventListener('click',function(e){
      if(!e.target.closest||!e.target.closest('.rce-x'))return;
      if(armed>Date.now()){armed=0;S.clog=[];try{save()}catch(x){}}else armed=Date.now()+3000;
      dirty=true;draw();
    });
    setInterval(function(){safe(draw)},250);
  }
  function esc(s){return s.replace(/[&<>]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;'}[c]})}
  var seen=null,was=false;
  function draw(){
    var el=document.querySelector('#rcp-blog .rcp-pane');if(!el)return;
    var l=log(),arm=armed>Date.now();
    if(!dirty&&seen===l&&was===arm)return;dirty=false;seen=l;was=arm;
    el.innerHTML=l.length?l.map(function(e){return '<div class="rce rce-'+e[0]+'">'+esc(e[1])+'</div>'}).join('')+'<button type="button" class="rce-x">'+(arm?'Click again to clear':'Clear log')+'</button>':'<p class="rcp-soon">No fights yet.</p>';
  }
  function start(){setTimeout(function(){safe(install)},500)}
  if(document.readyState==='complete')start();else window.addEventListener('load',start);
})();
</script>
'''

def main():
    if len(sys.argv) < 2: sys.exit(__doc__)
    p = Path(sys.argv[1])
    if not p.is_file(): sys.exit(f"File not found: {p}")
    with open(p, encoding="utf-8", newline="") as f: s = f.read()
    if 'id="rpg-combat-events-v1"' in s: print("OK: already applied; nothing changed."); return
    if "/*rcp-v2:" not in s: sys.exit("REFUSED: run step 6 first. Nothing changed.")
    nl = "\r\n" if "\r\n" in s else "\n"
    s2 = s + ("" if s.endswith("\n") else nl) + BLOCK.replace("\n", nl)
    shutil.copy2(p, p.with_name(p.name + ".bak-step7"))
    with open(p, "w", encoding="utf-8", newline="") as f: f.write(s2)
    doc = p.parent / "docs" / "combat-side-panels-roadmap.md"
    if doc.is_file():
        with open(doc, encoding="utf-8", newline="") as f: d = f.read()
        a = d.find("### أ) الأزرار"); b = d.find("**معيار الإنجاز:**", a)
        if a >= 0 and b > a:
            d = d[:a] + d[a:b].replace("- [ ] اختبار على", "- [ ] TESTKEEP").replace("- [ ] ", "- [x] ✅ ").replace("- [x] ✅ TESTKEEP", "- [ ] اختبار على").replace("TESTKEEP", "اختبار على") + d[b:]
            with open(doc, "w", encoding="utf-8", newline="") as f: f.write(d)
    print('OK: patched -> now run add_new_blocks.py then sync_src.py')

if __name__ == "__main__": main()
