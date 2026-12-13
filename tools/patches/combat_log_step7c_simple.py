#!/usr/bin/env python3
"""Combat side panels, step 7c: simple Battle log. REPLACES the whole step-7 block (includes the 7b cleanup).
- Short lines. No monster info, no drops.
- Damage-over-time (Burning / Poisoned / Bleeding) is ONE line that grows while the effect lasts.
- Colors follow the game's own status colors.
Observes combat; does not change combat rules.

  python tools/patches/combat_log_step7c_simple.py "Project X.html"
  python tools/sync_src.py "Project X.html"

Undo: restore "Project X.html.bak-step7c"."""
import shutil, sys
from pathlib import Path

BLOCK = r'''<script id="rpg-combat-events-v1">
/*rce-v2: simple battle log. Observes combat; does not change combat rules.*/
(function(){
  if(window.__RCE_V2)return;window.__RCE_V2=1;
  var MAX=200,move=null,src=null,mute=0,foe=null,sh0=0,st0=null,heavy=false,rage=false,dl=null,armed=0,dirty=true;
  function log(){return S.clog||(S.clog=[])}
  function add(c,t){var l=log(),e=[c,String(t)];l.unshift(e);if(l.length>MAX)l.length=MAX;dirty=true;return e}
  function sync(){if(fight&&fight!==foe){foe=fight;rage=false;dl=null;add('sep','New fight')}return foe}
  function end(c,t){dl=null;add(c,t);try{save()}catch(e){}}
  function safe(f){try{f()}catch(e){console.error('battle log',e)}}
  /* one growing line per damage-over-time effect */
  function dotLine(kind,n){
    var now=Date.now(),l=log();
    if(dl&&dl.k===kind&&now-dl.t<4000&&l.indexOf(dl.e)>=0){dl.n+=n;dl.t=now;dl.e[1]=kind+': '+dl.n+' damage';dirty=true;return}
    var cls=kind==='Poisoned'?'psn':kind==='Burning'?'burn':'bleed';
    dl={k:kind,n:n,t:now,e:add(cls,kind+': '+n+' damage')};
  }

  function onFx(v,kind,side,crit){
    if(!fight)return;sync();
    var s=String(v);
    if(side==='foe'&&/^\d+$/.test(s))add(crit?'crit':'you',(src||move||'Hit')+' '+s+(kind&&kind!=='phys'?' '+kind:'')+(crit?' (crit)':''));
    else if(s==='Miss')add('info','Missed');
    else if(kind==='heal'&&!mute&&/^\+\d+$/.test(s))add('heal',(src||move||'Heal')+' '+s+' HP');
  }

  var installed=0;
  function install(){
    if(installed)return;installed=1;
    function wrap(name,fn){var o=window[name];if(typeof o==='function')window[name]=fn(o)}
    function cab(name,fn){var o=CAB[name];if(typeof o==='function')CAB[name]=fn(o)}
    wrap('fx',function(o){return function(v,k,side,crit){safe(function(){onFx(v,k,side,crit)});return o.apply(this,arguments)}});
    wrap('power',function(o){return function(){safe(sync);var p=move;move='Power Strike';try{return o.apply(this,arguments)}finally{move=p}}});
    wrap('guardAct',function(o){return function(){if(fight&&en>=20)safe(function(){sync();add('guard','Guard')});return o.apply(this,arguments)}});
    wrap('focusAct',function(o){return function(){if(fight&&en>=40)safe(function(){sync();add('focus','Focus')});return o.apply(this,arguments)}});
    cab('use',function(o){return function(){
      var n='Class ability',e0=en,p=move;
      safe(function(){sync();var l=CAB.lines(S.cls)[0]||'';var m=l.match(/^\W*(.+?) \(/);if(m)n=m[1]});
      move=n;var at=log().length?log()[0]:null;
      try{return o.apply(this,arguments)}finally{move=p;if(en<e0)safe(function(){var l=log(),i=at?l.indexOf(at):l.length;l.splice(i<0?l.length:i,0,['info','Used '+n]);dirty=true})}
    }});
    function item(name,label){wrap(name,function(o){return function(){
      var h=S.hp,p=move,a=arguments,n=label(a);mute++;move=n;
      try{return o.apply(this,a)}finally{mute--;move=p;if(fight&&S.hp>h)safe(function(){sync();add('heal',n+' +'+Math.round(S.hp-h)+' HP')})}
    }})}
    item('eat',function(){return 'Food'});
    wrap('useHeal',function(o){return function(){mute++;try{return o.apply(this,arguments)}finally{mute--}}});
    item('drink',function(a){var p=POTS.find(function(x){return x.id===a[0]});return p?p.n:'Potion'});

    cab('dodge',function(o){return function(f,h){
      safe(function(){sync();sh0=S.sh;heavy=!!h;st0={slow:slowT}});
      src='Guard counter';var r=o.apply(this,arguments);
      if(r){src=null;safe(function(){add('info','Dodged'+(h?' (heavy)':''))})}
      return r;
    }});
    cab('hurt',function(o){return function(d,f){
      var blocked=guardT>0;
      safe(function(){var abs=Math.max(0,Math.round(sh0-S.sh));
        add('foe',f.n+(heavy?' heavy hit ':' hit ')+d+(blocked?' (blocked)':'')+(abs?', shield '+abs:''))});
      src='Thorns';var r;try{r=o.apply(this,arguments)}finally{src=null}
      var was=st0;
      queueMicrotask(function(){safe(function(){if(was&&fight===f&&slowT>was.slow)add('slow','Slowed')})});
      return r;
    }});
    cab('hit',function(o){return function(){var p=src;src='Bonus arrow';try{return o.apply(this,arguments)}finally{src=p}}});
    cab('tick',function(o){return function(){var p=src;src='Burn / regen effect';try{return o.apply(this,arguments)}finally{src=p}}});
    cab('kill',function(o){return function(f){safe(function(){sync();end('end','Enemy defeated')});return o.apply(this,arguments)}});

    wrap('combatTick',function(o){return function(dt){
      var f=fight,tickDmg=0,kind='';
      safe(function(){if(!f||f.dead||f.hp<=0)return;sync();
        if(dot.t>0){var a=dotAcc+dot.dps*dt;if(a>=1){tickDmg=Math.floor(a);kind=dot.k}}});
      if(tickDmg)safe(function(){dotLine(kind,tickDmg)});
      var r=o.apply(this,arguments);
      safe(function(){if(f&&fight===f&&f.rage&&!rage){rage=true;add('foe','Enraged')}});
      return r;
    }});
    wrap('playerDown',function(o){return function(){if(fight)safe(function(){sync();end('end','You were knocked out')});return o.apply(this,arguments)}});
    function leave(name){wrap(name,function(o){return function(){var f=fight,r=o.apply(this,arguments);if(f&&!fight&&!f.dead)safe(function(){end('end','You left the fight')});return r}})}
    leave('flee');leave('dgLeave');

    var tag=document.createElement('style');
    tag.textContent='.rce{padding:2px 0;border-top:1px solid #8a704933;font-size:11px;overflow-wrap:anywhere}.rce-sep{margin-top:6px;color:#f8d99b;font-weight:700;border-color:#d7b169}.rce-you{color:#e8f3ff}.rce-crit{color:#ffd84d;font-weight:700}.rce-foe{color:#ff6b6b}.rce-heal{color:#7dffa0}.rce-info{color:#9fb6cc}.rce-guard{color:#6ec1ff}.rce-focus{color:#ffd84d}.rce-slow{color:#9fe6ff}.rce-burn{color:#ffb02a;font-weight:700}.rce-psn{color:#7dff6a;font-weight:700}.rce-bleed{color:#ff6a6a;font-weight:700}.rce-end{color:#f8d99b;font-weight:700}.rce-x{position:sticky;bottom:0;width:100%;margin-top:8px;padding:6px;border:1px solid #8a7049;border-radius:8px;background:#132238;color:#cfe3f5;cursor:pointer}';
    document.head.appendChild(tag);
    document.addEventListener('click',function(e){
      if(!e.target.closest||!e.target.closest('.rce-x'))return;
      if(armed>Date.now()){armed=0;S.clog=[];dl=null;try{save()}catch(x){}}else armed=Date.now()+3000;
      dirty=true;draw();
    });
    setInterval(function(){safe(draw)},250);
  }
  function esc(s){return s.replace(/[&<>]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;'}[c]})}
  var seen=null,was=false,cnt=-1;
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
    head = '<script id="rpg-combat-events-v1">'
    if s.count(head) != 1: sys.exit("REFUSED: step-7 block not found exactly once (run step 7 first). Nothing changed.")
    a = s.index(head); b = s.index("</script>", a) + len("</script>")
    if "/*rce-v2:" in s[a:b]: print("OK: already applied; nothing changed."); return
    if "/*rce-v1:" not in s[a:b]: sys.exit("REFUSED: step-7 block is not the expected version. Nothing changed.")
    nl = "\r\n" if "\r\n" in s else "\n"
    new = BLOCK.rstrip("\n").replace("\n", nl)
    shutil.copy2(p, p.with_name(p.name + ".bak-step7c"))
    with open(p, "w", encoding="utf-8", newline="") as f: f.write(s[:a] + new + s[b:])
    print('OK: patched -> now run: python tools/sync_src.py "%s"' % p.name)

if __name__ == "__main__": main()
