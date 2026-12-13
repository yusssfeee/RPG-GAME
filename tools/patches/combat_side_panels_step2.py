#!/usr/bin/env python3
"""Combat side panels, step 2: battle log in the left panel (tab "Log"). Needs step 1.

Adds ONE new <script id="rpg-combat-log-v1"> block at the end of the page. It wraps foeDown through
__RPG_HOOKS (registered last = outermost, so it sees every drop added by the other hooks), diffs S.inv,
S.items, S.coins and S.xp.combat, and keeps totals + the last 20 fights in S.blog (saved per save slot).

Usage (from the repo root):
  python tools/patches/combat_side_panels_step2.py "Project X.html"
  python tools/add_new_blocks.py "Project X.html"
"""
import shutil, sys
from pathlib import Path

ID = 'rpg-combat-log-v1'
JS = r'''/*rcl-v1: combat side panels, step 2 (battle log).*/
(function(){
  if(window.__RCL_V1||!window.__RPG_HOOKS)return;window.__RCL_V1=1;
  var MAX=20,shown=null,armed=0;
  function get(){
    var b=S.blog;
    if(!b||typeof b!=='object')b=S.blog={n:0,xp:0,coins:0,items:{},last:[]};
    return b;
  }
  function gained(now,before){
    var out=[];Object.keys(now||{}).forEach(function(id){var q=(now[id]||0)-(before[id]||0);if(q>0)out.push([id,q])});return out;
  }
  window.__RPG_HOOKS.add('foeDown','119-combat-log',function(next){
    var f=fight;
    if(!f||f.dead||f.hp>0)return next();
    var inv0=Object.assign({},S.inv),it0=Object.assign({},S.items),c0=S.coins,x0=S.xp.combat;
    var res=next();
    if(!res)return res;
    try{
      var b=get(),xp=Math.max(0,S.xp.combat-x0),coins=Math.max(0,S.coins-c0),drops=gained(S.inv,inv0).concat(gained(S.items,it0));
      b.n++;b.xp+=xp;b.coins+=coins;
      drops.forEach(function(d){b.items[d[0]]=(b.items[d[0]]||0)+d[1]});
      b.last.unshift({f:f.n,xp:xp,c:coins,d:drops});b.last.length=Math.min(b.last.length,MAX);
      save();draw();
    }catch(e){console.error('combat log',e)}
    return res;
  });

  function esc(s){return String(s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
  function name(id){try{var it=IT.find(function(x){return x.id===id});return it?it.n:nm(id)}catch(e){return id}}
  function num(n){return Math.round(n).toLocaleString('en-US')}
  function html(b){
    if(!b.n)return '<p class="rcp-soon">No victories yet.</p>';
    var ids=Object.keys(b.items).sort(function(a,c){return b.items[c]-b.items[a]});
    return '<div class="rcl-sum"><span>Wins <b>'+num(b.n)+'</b></span><span>XP <b>'+num(b.xp)+'</b></span><span>Coins <b>'+num(b.coins)+'</b></span></div>'+
      '<div class="rcl-h">Total drops</div>'+(ids.length?ids.map(function(id){return '<div class="rcl-row"><span>'+esc(name(id))+'</span><b>\u00d7'+num(b.items[id])+'</b></div>'}).join(''):'<p class="rcp-soon">No drops yet.</p>')+
      '<div class="rcl-h">Last fights</div>'+b.last.map(function(e){return '<div class="rcl-f"><b>'+esc(e.f)+'</b><small>+'+num(e.xp)+' XP \u00b7 +'+num(e.c)+' coins</small>'+
        (e.d.length?'<small>'+e.d.map(function(d){return esc(name(d[0]))+' \u00d7'+d[1]}).join(', ')+'</small>':'')+'</div>'}).join('')+
      '<button type="button" class="rcl-reset">'+(armed>Date.now()?'Click again to clear':'Reset log')+'</button>';
  }
  function draw(){
    var el=document.querySelector('#rcp-l .rcp-pane[data-t="log"]');if(!el)return;
    var h=html(S.blog&&S.blog.items?S.blog:{n:0});
    if(h===shown&&el.firstChild&&!el.querySelector('.rcp-soon:only-child'))return;
    el.innerHTML=shown=h;
  }
  var tag=document.createElement('style');tag.id='rcl-v1-css';
  tag.textContent='body.rpg-pregame .rcp{display:none!important}.rcl-sum{display:flex;flex-wrap:wrap;gap:4px 10px;color:#9fb6cc}.rcl-sum b{color:#f8d99b}'+
    '.rcl-h{margin:10px 0 4px;font:700 11px system-ui,Arial,sans-serif;color:#d7b169}'+
    '.rcl-row{display:flex;justify-content:space-between;gap:8px;padding:2px 0}'+
    '.rcl-f{padding:5px 0;border-top:1px solid #8a704944}.rcl-f small{display:block;color:#9fb6cc}'+
    '.rcl-reset{width:100%;margin-top:8px;padding:6px;border:1px solid #8a704988;border-radius:8px;background:#132238;color:#cfe3f5;cursor:pointer}';
  document.head.appendChild(tag);
  document.addEventListener('click',function(ev){
    if(!ev.target.closest||!ev.target.closest('.rcl-reset'))return;
    if(armed>Date.now()){armed=0;delete S.blog;save()}else armed=Date.now()+3000;
    draw();
  });
  setInterval(function(){try{draw()}catch(e){}},1000);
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
    shutil.copy2(p, p.with_name(p.name + ".bak-panels2"))
    sep = '' if s.endswith('\n') else ('\r\n' if crlf else '\n')
    with open(p, "w", encoding="utf-8", newline="") as f: f.write(s + sep + block)
    print("OK: patched -> now run: python tools/add_new_blocks.py \"" + p.name + "\"")

if __name__ == "__main__": main()
