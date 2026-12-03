  /* Put new environments into the same background mechanism used by the existing views. */
  const oldBg=bg;
  bg=function(key,boss){
    if(key==='road')return '<div class="bgs rpg-art-bg rpg-road-bg" style="background-image:linear-gradient(180deg,#0615240a,#07142238),url(\''+RPG_ENV_ART.road+'\')"></div>';
    if(key==='fish')return '<div class="bgs rpg-art-bg rpg-water-bg" style="background-image:linear-gradient(180deg,#08233213,#061c2b29),url(\''+RPG_ENV_ART.fish+'\')"></div>';
    if(key==='mine')return '<div class="bgs rpg-art-bg rpg-mine-bg" style="background-image:linear-gradient(180deg,#06152310,#07142230),url(\''+RPG_ENV_ART.mine+'\')"></div>';
    return oldBg(key,boss);
  };

  /* Make Farm compact: six columns gives twelve plots in two short rows. */
  /* Six caves, each with its own unlock level, mineral mix and rarity profile. */
  const caveDefs=[
    {id:'copper',tier:0,n:'Copperlight Quarry',l:1,special:'coal',color:'#a47c50',hue:0,tint:'#cf995044',desc:'Surface seams · common copper and coal',weights:[.91,.09,0,0,0],ore:.30,sp:.18,gem:.003,alt:null,metals:['copper','coal']},
    {id:'coalseam',tier:.5,n:'Coalseam Burrows',l:3,special:'coal',color:'#6d6258',hue:330,tint:'#8a7a6a44',desc:'Black seams · coal-rich with copper and iron',weights:[.62,.38,0,0,0],ore:.30,sp:.30,gem:.004,alt:null,metals:['coal','copper','iron']},
    {id:'iron',tier:1,n:'Ironheart Deep Mine',l:5,special:'coal',color:'#586776',hue:12,tint:'#8597a844',desc:'Deep veins · iron-rich with copper by-products',weights:[.24,.68,.08,0,0],ore:.34,sp:.16,gem:.006,alt:null,metals:['copper','iron','coal']},
    {id:'silverfall',tier:1.6,n:'Silverfall Tunnel',l:8,special:'coal',color:'#7a8aa0',hue:20,tint:'#b5c8e044',desc:'Glittering veins · silver and iron',weights:[.08,.35,.55,.02,0],ore:.35,sp:.15,gem:.01,alt:'crystal',metals:['iron','silver','coal']},
    {id:'moon',tier:2,n:'Moonstone Gallery',l:10,special:'crystal',color:'#685b98',hue:42,tint:'#9b7edc44',desc:'Silver seams · crystals and rare gold',weights:[.05,.25,.62,.08,0],ore:.36,sp:.15,gem:.014,alt:'coal',metals:['iron','silver','gold','crystal']},
    {id:'goldrush',tier:2.5,n:'Goldrush Gulch',l:13,special:'coal',color:'#a8873a',hue:55,tint:'#f2c85044',desc:'Golden seams · gold and silver nuggets',weights:[.05,.12,.33,.5,0],ore:.37,sp:.14,gem:.016,alt:'crystal',metals:['silver','gold','coal','crystal']},
    {id:'crystal',tier:3,n:'Crystal Veil Cavern',l:16,special:'crystal',color:'#345d9c',hue:82,tint:'#5dbbff38',desc:'Gold and silver · mithril traces',weights:[.02,.16,.43,.34,.05],ore:.39,sp:.16,gem:.025,alt:'coal',metals:['silver','gold','mithril','crystal']},
    {id:'frostvein',tier:3.5,n:'Frostvein Grotto',l:19,special:'crystal',color:'#5aa0c8',hue:110,tint:'#8fe0ff3a',desc:'Icy caverns · mithril and crystal',weights:[0,.08,.27,.38,.27],ore:.39,sp:.18,gem:.022,alt:'coal',metals:['gold','mithril','crystal']},
    {id:'magma',tier:4,n:'Magma Vault',l:22,special:'obsidian',color:'#9b4b37',hue:164,tint:'#fb743c3d',desc:'Volcanic minerals · gold, mithril and obsidian',weights:[0,.06,.18,.38,.38],ore:.41,sp:.17,gem:.03,alt:'crystal',metals:['gold','mithril','obsidian','crystal']},
    {id:'abyss',tier:5,n:'Obsidian Abyss',l:26,special:'starstone',color:'#623e8c',hue:220,tint:'#cf79ff35',desc:'Legendary depths · mithril, obsidian and starstone',weights:[0,.02,.12,.28,.58],ore:.43,sp:.13,gem:.035,alt:'obsidian',star:.008,metals:['mithril','gold','obsidian','starstone']},
    {id:'starfall',tier:5.5,n:'Starfall Crater',l:30,special:'obsidian',color:'#4a3f8a',hue:250,tint:'#a58cff3a',desc:'Meteor ruins · mithril and starstone',weights:[0,0,.08,.3,.62],ore:.44,sp:.13,gem:.04,alt:'crystal',star:.014,metals:['mithril','obsidian','starstone']},
    {id:'dragon',tier:6,n:'Dragon\u2019s Hoard',l:26,special:'obsidian',color:'#8a3a3a',hue:190,tint:'#ff5a4a3a',desc:'Treasure lair · gold, mithril and gems',weights:[0,0,.05,.4,.55],ore:.46,sp:.13,gem:.05,alt:'crystal',star:.006,metals:['gold','mithril','obsidian','agem']}
  ];
  ZN.splice(0,ZN.length,...caveDefs.map(c=>[c.n,c.l,c.special,c.color,c.id,c.tier]));
  {const legacy=['copper','iron','moon','crystal','magma','abyss'];
   if(!S.mzId)S.mzId=legacy[S.mz]||'copper';
   S.mz=Math.max(0,caveDefs.findIndex(c=>c.id===S.mzId));S.mzId=caveDefs[S.mz].id;}
  const mineLevelOK=i=>L('mine')>=ZN[i][1];
  function weightedOre(weights){
    let entries=weights.map((w,i)=>({i,w:(L('mine')>=ORE_L[i]?w:0)})).filter(x=>x.w>0);
    if(!entries.length)entries=[{i:0,w:1}];
    const total=entries.reduce((a,x)=>a+x.w,0);let r=Math.random()*total;
    for(const x of entries){r-=x.w;if(r<=0)return x.i}
    return entries[entries.length-1].i;
  }
  newGrid=function(){
    const z=Math.min(Math.max(0,S.mz||0),caveDefs.length-1),c=caveDefs[z],floor=Math.max(1,S.mf||1);
    const oreChance=Math.min(.57,c.ore+Math.min(.12,(floor-1)*.012));
    const gemChance=Math.min(.09,c.gem+Math.min(.04,(floor-1)*.002));
    mgrid=Array.from({length:MG_N},()=>{
      const r=Math.random();let kind='stone',rarity='common';
      if(c.star&&r<c.star){kind='starstone';rarity='legendary'}
      else if(r<oreChance){const oi=weightedOre(c.weights);kind='ore'+oi;rarity=oi>=3?'rare':oi===2?'uncommon':'common'}
      else if(r<oreChance+c.sp){kind=c.special;rarity=['crystal','obsidian','starstone'].includes(kind)?'rare':'common'}
      else if(r<oreChance+c.sp+gemChance){kind='gem';rarity='epic'}
      else if(c.alt&&r<oreChance+c.sp+gemChance+.035){kind=c.alt;rarity='uncommon'}
      const ore=kind.startsWith('ore');
      const base=2+c.tier*2+Math.floor((floor-1)/3);
      const hp=Math.max(1,Math.round(base*(ore?1.5:['gem','starstone'].includes(kind)?2.15:kind==='stone'?1:1.25)*(1-Math.min(.4,.005*L('mine'))-.08*S.up.gloves)));
      const vein=ore&&Math.random()<.14+.004*L('mine');const hv=vein?hp*3:hp;return {c:kind,hp:hv,max:hv,rarity,vein};
    });
  };
