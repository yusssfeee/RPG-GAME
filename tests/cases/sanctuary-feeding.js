'use strict';
const H = require('../lib/harness');
// H1 (sanctuary lab): feeding by drag and drop. Food goes from the Feed store onto a trough; animals eat from the trough when
// they are peckish; hunger pauses production but never blocks collecting; a Healing Herb dropped on a sick animal cures it.
const prepare = () => {
  document.getElementById('intro').hidden = true;
  S.sanctuaries.built = true; S.coins = 9999; S.tab = 'barn'; render();
  RPGSanctuaries.buy(0);                       // one animal in the Sunny Meadow
  render();
};
const centre = async (page, sel) => {
  let b = null;
  for (let i = 0; i < 8 && !b; i++) { b = await page.locator(sel).first().boundingBox().catch(() => null); if (!b) await page.waitForTimeout(150); }
  if (!b) throw new Error('nothing visible to point at: ' + sel);
  return { x: b.x + b.width / 2, y: b.y + b.height / 2 };
};
async function drag(page, fromSel, toSel) {
  const a = await centre(page, fromSel), b = await centre(page, toSel);
  await page.mouse.move(a.x, a.y); await page.mouse.down();
  await page.mouse.move((a.x + b.x) / 2, (a.y + b.y) / 2, { steps: 4 }); await page.mouse.move(b.x, b.y, { steps: 4 });
  await page.mouse.up(); await page.waitForTimeout(250);
}
const clickAt = async (page, sel) => { const c = await centre(page, sel); await page.mouse.click(c.x, c.y); await page.waitForTimeout(250); };
// A tall window keeps the trough and the Feed store on screen together (a real mouse cannot point outside the window).
const open = async t => { const g = await H.openGame(t.browser, t.game); await g.page.setViewportSize({ width: 1280, height: 1500 }); await g.page.evaluate(prepare); await g.page.waitForTimeout(400); return g; };
module.exports = () => [
  { name: 'sanctuary.feed.old-buttons-are-gone-and-the-feed-store-shows', run: async t => {
      const g = await open(t);
      const r = await g.page.evaluate(() => {
        const shown = id => { const e = document.getElementById(id); return !!e && getComputedStyle(e).display !== 'none'; };
        return { bx: shown('bx'), card: shown('v4bi'), bar: shown('v4bbar'), breed: !!document.querySelector('[data-sanctuary-breed]'),
          chips: [...document.querySelectorAll('.pantry-chip')].map(c => c.dataset.item).join(','), feeder: !!document.querySelector('.sanctuary-feeder'),
          petFeed: [...document.querySelectorAll('#barn button')].filter(b => b.offsetParent && /^(Pet|Feed)$/.test(b.textContent.trim())).length,
          menu: !!document.querySelector('.sanctuary-menu') };
      });
      H.assert(!r.bx && !r.card && !r.bar, 'old Pet/Feed buttons, animal card or Collect all bar are still visible');
      H.assert(!r.breed && r.petFeed === 0 && !r.menu, 'a Pet/Feed/Breed button is on screen before an animal is selected');
      H.assert(r.chips === 'hay,clover,corn,herb', 'feed store chips: ' + r.chips);
      H.assert(r.feeder, 'the feed trough is missing');
      H.assert(g.errors.length === 0, 'page errors: ' + g.errors[0]);
      await g.ctx.close(); } },
  { name: 'sanctuary.feed.dragging-food-fills-the-trough-and-respects-limits', run: async t => {
      const g = await open(t); const p = g.page;
      const st = () => p.evaluate(() => ({ hay: inv('hay'), corn: inv('corn'), trough: JSON.stringify(S.sanctuaries.zones.meadow.trough || {}) }));
      await p.evaluate(() => { S.inv.corn = 3; S.inv.hay = 0; render(); });
      await drag(p, '.pantry-chip[data-item="corn"]', '.sanctuary-feeder');
      let s = await st(); H.assert(s.corn === 2 && s.trough === '{"corn":1}', 'after one drag: corn ' + s.corn + ', trough ' + s.trough);
      await drag(p, '.pantry-chip[data-item="corn"]', '.sanctuary-pantry > b');
      s = await st(); H.assert(s.corn === 2 && s.trough === '{"corn":1}', 'dropping food outside the trough must change nothing (' + s.corn + ', ' + s.trough + ')');
      await drag(p, '.pantry-chip[data-item="hay"]', '.sanctuary-feeder');
      s = await st(); H.assert(s.hay === 0 && s.trough === '{"corn":1}', 'food you do not have must not reach the trough (' + s.trough + ')');
      await p.evaluate(() => { RPGSanctuaries.feed.troughCap = 2; });
      await drag(p, '.pantry-chip[data-item="corn"]', '.sanctuary-feeder');
      await drag(p, '.pantry-chip[data-item="corn"]', '.sanctuary-feeder');
      s = await st(); H.assert(s.corn === 1 && s.trough === '{"corn":2}', 'a full trough accepted more food (corn ' + s.corn + ', ' + s.trough + ')');
      await p.evaluate(() => { RPGSanctuaries.feed.troughCap = 8; });
      await clickAt(p, '.pantry-chip[data-item="corn"]');
      s = await st(); H.assert(s.corn === 0 && s.trough === '{"corn":3}', 'a plain tap on a food chip should add one portion (corn ' + s.corn + ', ' + s.trough + ')');
      H.assert(g.errors.length === 0, 'page errors: ' + g.errors[0]);
      await g.ctx.close(); } },
  { name: 'sanctuary.feed.animals-eat-when-peckish-and-hunger-only-pauses-production', run: async t => {
      const g = await open(t);
      const r = await g.page.evaluate(() => {
        const api = RPGSanctuaries, A = () => S.sanctuaries.zones.meadow.animals[0], out = {};
        let a = A(); a.f = 0; a.ea = 0; a.at = Date.now(); const at0 = a.at;
        for (let i = 0; i < 3; i++) api.tick();
        a = A(); out.pausedBy = a.at - at0; out.progressWhileHungry = aProg(a);
        S.inv.clover = 2; api.dropFood('meadow', 'clover'); api.dropFood('meadow', 'clover');
        a = A(); a.f = 10; a.ea = 0; api.tick(); a = A();
        out.afterEat = Math.round(a.f * 10) / 10; out.troughAfterOne = JSON.stringify(S.sanctuaries.zones.meadow.trough);
        a.f = 10; api.tick(); a = A(); out.cooldownHolds = Math.round(a.f * 10) / 10;
        a.f = 80; a.ea = 0; const before = JSON.stringify(S.sanctuaries.zones.meadow.trough); api.tick();
        out.fullDoesNotEat = before === JSON.stringify(S.sanctuaries.zones.meadow.trough);
        return out;
      });
      H.assert(r.pausedBy >= 2900 && r.pausedBy <= 3100, 'a hungry animal did not pause its production (moved by ' + r.pausedBy + ' ms)');
      H.assert(r.progressWhileHungry < 0.01, 'a hungry animal kept producing: ' + r.progressWhileHungry);
      H.assert(r.afterEat > 55 && r.afterEat < 61 && r.troughAfterOne === '{"clover":1}', 'peckish animal did not eat one portion (f ' + r.afterEat + ', trough ' + r.troughAfterOne + ')');
      H.assert(r.cooldownHolds < 10, 'the animal ate twice without waiting (f ' + r.cooldownHolds + ')');
      H.assert(r.fullDoesNotEat, 'a well-fed animal ate from the trough');
      H.assert(g.errors.length === 0, 'page errors: ' + g.errors[0]);
      await g.ctx.close(); } },
  { name: 'sanctuary.feed.hungry-animals-can-still-be-collected', run: async t => {
      const g = await open(t);
      const r = await g.page.evaluate(() => {
        const a = S.sanctuaries.zones.meadow.animals[0]; a.f = 0; a.at = Date.now() - 1e9;
        const give = ANI[a.t].give, before = give.map(id => inv(id)), ready = aProg(a) >= 1;
        RPGSanctuaries.tick();
        const ok = RPGSanctuaries.collect('meadow', a.slot);
        return { ready, ok, gained: give.every((id, i) => inv(id) > before[i]) };
      });
      H.assert(r.ready && r.ok && r.gained, 'a hungry but ready animal could not be collected (' + JSON.stringify(r) + ')');
      H.assert(g.errors.length === 0, 'page errors: ' + g.errors[0]);
      await g.ctx.close(); } },
  { name: 'sanctuary.feed.each-zone-has-its-own-trough', run: async t => {
      const g = await open(t);
      const r = await g.page.evaluate(() => {
        S.xp.barn = 490; const api = RPGSanctuaries, grove = SANCTUARY_ZONES.grove;
        S.sanctuaries.active = 'grove'; api.buy(ANI.findIndex(a => a.id === grove.species[0]));
        const ga = () => S.sanctuaries.zones.grove.animals[0];
        S.inv.clover = 1; S.sanctuaries.active = 'meadow'; api.dropFood('meadow', 'clover');
        ga().f = 10; ga().ea = 0; api.tick();
        const ignoredOtherZone = ga().f < 10;
        S.inv.hay = 1; api.dropFood('grove', 'hay'); ga().f = 10; ga().ea = 0; api.tick();
        return { ignoredOtherZone, ateOwn: ga().f > 40, meadowKept: JSON.stringify(S.sanctuaries.zones.meadow.trough) };
      });
      H.assert(r.ignoredOtherZone, 'a Grove animal ate from the Meadow trough');
      H.assert(r.ateOwn, 'a Grove animal did not eat from its own trough');
      H.assert(r.meadowKept === '{"clover":1}', 'the Meadow trough changed: ' + r.meadowKept);
      H.assert(g.errors.length === 0, 'page errors: ' + g.errors[0]);
      await g.ctx.close(); } },
  { name: 'sanctuary.feed.herb-dropped-on-a-sick-animal-cures-it', run: async t => {
      const g = await open(t); const p = g.page;
      await p.evaluate(() => { S.inv.herb = 2; render(); });
      await drag(p, '.pantry-chip[data-item="herb"]', '.sanctuary-animal');
      let s = await p.evaluate(() => ({ herb: inv('herb'), sick: !!S.sanctuaries.zones.meadow.animals[0].sick }));
      H.assert(s.herb === 2 && !s.sick, 'a herb was used on a healthy animal (herb ' + s.herb + ')');
      await p.evaluate(() => { S.sanctuaries.zones.meadow.animals[0].sick = true; S.sanctuaries.zones.meadow.animals[0].m = 20; render(); });
      await drag(p, '.pantry-chip[data-item="herb"]', '.sanctuary-animal');
      s = await p.evaluate(() => ({ herb: inv('herb'), sick: !!S.sanctuaries.zones.meadow.animals[0].sick, mood: S.sanctuaries.zones.meadow.animals[0].m }));
      H.assert(s.herb === 1 && !s.sick && s.mood > 34 && s.mood <= 35, 'the herb did not cure the sick animal (herb ' + s.herb + ', sick ' + s.sick + ', mood ' + s.mood + ')');
      H.assert(g.errors.length === 0, 'page errors: ' + g.errors[0]);
      await g.ctx.close(); } },
  { name: 'sanctuary.feed.animal-menu-offers-pet-breed-and-sell', run: async t => {
      const g = await open(t); const p = g.page;
      await clickAt(p, '.sanctuary-animal');
      const m = await p.evaluate(() => ({ menu: !!document.querySelector('.sanctuary-menu'), acts: [...document.querySelectorAll('.sanctuary-menu [data-sanctuary-act]')].map(b => b.dataset.sanctuaryAct).join(','), mood: S.sanctuaries.zones.meadow.animals[0].m, coins: S.coins }));
      H.assert(m.menu && m.acts === 'pet,breed,sell', 'clicking an animal should open a Pet/Breed/Sell menu (' + m.acts + ')');
      await p.locator('.sanctuary-menu [data-sanctuary-act="pet"]').click({ force: true }); await p.waitForTimeout(250);
      const afterPet = await p.evaluate(() => S.sanctuaries.zones.meadow.animals[0].m);
      H.assert(afterPet > m.mood, 'Pet did not raise the mood (' + m.mood + ' -> ' + afterPet + ')');
      if (!(await p.locator('.sanctuary-menu').count())) await clickAt(p, '.sanctuary-animal');
      await p.locator('.sanctuary-menu [data-sanctuary-act="sell"]').click({ force: true }); await p.waitForTimeout(250);
      const sold = await p.evaluate(() => ({ n: S.sanctuaries.zones.meadow.animals.length, coins: S.coins, menu: !!document.querySelector('.sanctuary-menu'), price: Math.floor(ANI[0].cost * .5) }));
      H.assert(sold.n === 0 && sold.coins === m.coins + sold.price && !sold.menu, 'Sell did not remove the animal or pay ' + sold.price + ' (' + JSON.stringify(sold) + ')');
      H.assert(g.errors.length === 0, 'page errors: ' + g.errors[0]);
      await g.ctx.close(); } },
  { name: 'sanctuary.feed.state-keeps-identity-and-the-trough-is-saved', run: async t => {
      const g = await open(t); const p = g.page;
      const r = await p.evaluate(() => {
        const z = S.sanctuaries.zones.meadow, arr = z.animals, a0 = arr[0];
        RPGSanctuaries.migrate(); RPGSanctuaries.buildStatus(); RPGSanctuaries.migrate();
        S.inv.clover = 1; RPGSanctuaries.dropFood('meadow', 'clover'); saveNow();
        const saved = JSON.parse(localStorage.getItem(slotKey(activeSaveSlot))).sanctuaries.zones.meadow;
        return { sameArray: z.animals === arr, sameAnimal: z.animals[0] === a0, trough: JSON.stringify(saved.trough), fed: typeof saved.animals[0].f };
      });
      H.assert(r.sameArray && r.sameAnimal, 'migrating again replaced the animal objects (old references go stale)');
      H.assert(r.trough === '{"clover":1}' && r.fed === 'number', 'the trough or the animal hunger is not written to the save (' + r.trough + ', ' + r.fed + ')');
      H.assert(g.errors.length === 0, 'page errors: ' + g.errors[0]);
      await g.ctx.close(); } },
  { name: 'sanctuary.feed.diets-restrict-trough-and-eating', run: async t => {
      const g = await open(t);
      const r = await g.page.evaluate(() => {
        const api = RPGSanctuaries;
        // 1. Zone with only a sheep (herbivore) rejects meat and spends nothing
        S.sanctuaries.zones.meadow.animals = [];
        api.buy(ANI.findIndex(a => a.id === 'sheep'));
        S.inv.meat = 2;
        const rejectedMeat = api.dropFood('meadow', 'meat') === false && inv('meat') === 2;
        // 2. Herbivore ignores meat in trough, eats hay (preferred)
        const sheep = S.sanctuaries.zones.meadow.animals[0];
        S.sanctuaries.zones.meadow.trough = { meat: 1 };
        sheep.f = 10; sheep.ea = 0; api.tick();
        const herbivoreIgnoredMeat = sheep.f < 10 && S.sanctuaries.zones.meadow.trough.meat === 1;
        // 3. Carnivore (moon_fox) ignores hay, eats meat
        S.xp.barn = 490; S.sanctuaries.active = 'grove';
        api.buy(ANI.findIndex(a => a.id === 'moon_fox'));
        const fox = S.sanctuaries.zones.grove.animals[0];
        S.sanctuaries.zones.grove.trough = { hay: 1 };
        fox.f = 10; fox.ea = 0; api.tick();
        const carnivoreIgnoredHay = fox.f < 10 && S.sanctuaries.zones.grove.trough.hay === 1;
        S.inv.meat = 2;
        const acceptedMeat = api.dropFood('grove', 'meat') === true;
        fox.f = 10; fox.ea = 0; api.tick();
        const carnivoreAteMeat = fox.f > 40;
        // 4. Bee eats only clover
        S.sanctuaries.zones.grove.animals = [];
        api.buy(ANI.findIndex(a => a.id === 'bee'));
        const bee = S.sanctuaries.zones.grove.animals[0];
        S.sanctuaries.zones.grove.trough = { hay: 1, corn: 1 };
        bee.f = 10; bee.ea = 0; api.tick();
        const beeIgnoredOthers = bee.f < 10;
        S.inv.clover = 1; api.dropFood('grove', 'clover');
        bee.f = 10; bee.ea = 0; api.tick();
        const beeAteClover = bee.f > 40;
        // 5. Preferred food gives larger mood gain than non-preferred food
        sheep.f = 10; sheep.m = 20; sheep.ea = 0;
        S.sanctuaries.zones.meadow.trough = { [api.diets.sheep[0]]: 1 };
        api.tick();
        const moodAfterPref = sheep.m;
        sheep.f = 10; sheep.m = 20; sheep.ea = 0;
        S.sanctuaries.zones.meadow.trough = { clover: 1 };
        api.tick();
        const moodAfterNonPref = sheep.m;
        return { rejectedMeat, herbivoreIgnoredMeat, carnivoreIgnoredHay, acceptedMeat, carnivoreAteMeat, beeIgnoredOthers, beeAteClover, moodAfterPref, moodAfterNonPref };
      });
      H.assert(r.rejectedMeat, 'herbivore-only zone should reject meat without spending it');
      H.assert(r.herbivoreIgnoredMeat, 'herbivore ate meat from trough');
      H.assert(r.carnivoreIgnoredHay, 'carnivore ate hay from trough');
      H.assert(r.acceptedMeat && r.carnivoreAteMeat, 'carnivore did not accept or eat meat');
      H.assert(r.beeIgnoredOthers && r.beeAteClover, 'bee should eat only clover');
      H.assert(r.moodAfterPref > r.moodAfterNonPref, 'preferred food should give larger mood gain (' + r.moodAfterPref + ' vs ' + r.moodAfterNonPref + ')');
      H.assert(g.errors.length === 0, 'page errors: ' + g.errors[0]);
      await g.ctx.close(); } },
  { name: 'sanctuary.feed.bars-timers-diet-info-breed-and-water', run: async t => {
      const g = await open(t); const p = g.page;
      // 1. Bars & production timer visible on animal
      await clickAt(p, '.sanctuary-animal');
      const ui = await p.evaluate(() => ({
        hpBar: !!document.querySelector('.sanctuary-animal .sanctuary-hp'),
        fedBar: !!document.querySelector('.sanctuary-animal .sanctuary-fed'),
        timer: /\d+s|Collect/.test(document.querySelector('.sanctuary-animal small')?.textContent || ''),
        menuDiet: (document.querySelector('.sanctuary-menu')?.textContent || '').toLowerCase().includes('corn'),
        waterBtn: !!document.querySelector('.sanctuary-water')
      }));
      H.assert(ui.hpBar && ui.fedBar, 'animal should show both health/mood bar and hunger bar');
      H.assert(ui.timer, 'animal should show production timer or Collect');
      H.assert(ui.menuDiet, 'animal menu should show what the animal eats');
      H.assert(ui.waterBtn, 'zone should have a water trough');
      // 2. Breeding takes time (not instant)
      const br = await p.evaluate(() => {
        const api = RPGSanctuaries;
        api.buy(0); // second chicken
        S.sanctuaries.zones.meadow.animals.forEach(a => delete a.baby);
        S.inv.clover = 2;
        const beforeN = S.sanctuaries.zones.meadow.animals.length;
        const ok = api.breed ? api.breed('meadow') : false;
        const afterClickN = S.sanctuaries.zones.meadow.animals.length;
        const a0 = S.sanctuaries.zones.meadow.animals[0];
        const hasTimer = !!(a0 && a0.breedUntil && a0.breedUntil > Date.now());
        if (a0) a0.breedUntil = Date.now() - 1000;
        api.tick();
        const afterTimerN = S.sanctuaries.zones.meadow.animals.length;
        return { ok, beforeN, afterClickN, hasTimer, afterTimerN };
      });
      H.assert(br.beforeN === 2 && br.afterClickN === 2 && br.hasTimer, 'breeding should start a timer instead of spawning immediately');
      H.assert(br.afterTimerN === 3, 'baby should spawn after breeding timer finishes');
      // 3. Water trough & thirst
      const wt = await p.evaluate(() => {
        const api = RPGSanctuaries, a = S.sanctuaries.zones.meadow.animals[0];
        api.addWater('meadow');
        const wAfterFill = S.sanctuaries.zones.meadow.water;
        a.w = 10; a.wa = 0; api.tick();
        return { wAfterFill, drank: a.w > 40, waterLeft: S.sanctuaries.zones.meadow.water };
      });
      H.assert(wt.wAfterFill >= 1 && wt.drank && wt.waterLeft < wt.wAfterFill, 'animal should drink from water trough when thirsty');
      H.assert(g.errors.length === 0, 'page errors: ' + g.errors[0]);
      await g.ctx.close(); } },
  { name: 'sanctuary.feed.h3-sickness-starvation-and-death-in-all-zones', run: async t => {
      const g = await open(t);
      const r = await g.page.evaluate(() => {
        const api = RPGSanctuaries;
        S.xp.barn = 490; S.sanctuaries.active = 'grove';
        api.buy(ANI.findIndex(a => a.id === 'goat'));
        const ga = S.sanctuaries.zones.grove.animals[0];
        // 1. Active hunger counter increments per tick, resets when fed
        ga.f = 0; ga.hs = 0; api.tick();
        const hsAfter1 = ga.hs;
        // 2. Closed game (old timestamps) never increments hs/sk or kills
        ga.ea = Date.now() - 99999999; ga.at = Date.now() - 99999999;
        api.migrate();
        const aliveAfterOldTs = S.sanctuaries.zones.grove.animals.length === 1;
        // 3. Death after hungryDeathMs
        ga.hs = (api.death ? api.death.hungryDeathMs : 1200000) - 500;
        api.tick();
        const diedHungry = S.sanctuaries.zones.grove.animals.length === 0;
        // 4. Sickness death in non-meadow zone
        api.buy(ANI.findIndex(a => a.id === 'goat'));
        const ga2 = S.sanctuaries.zones.grove.animals[0];
        ga2.sick = true; ga2.sk = (api.death ? api.death.sickDeathMs : 900000) - 500;
        api.tick();
        const diedSick = S.sanctuaries.zones.grove.animals.length === 0;
        return { hsAfter1, aliveAfterOldTs, diedHungry, diedSick };
      });
      H.assert(r.hsAfter1 === 1000, 'active hunger counter should increment by 1000ms per tick (' + r.hsAfter1 + ')');
      H.assert(r.aliveAfterOldTs, 'old timestamps must never kill an animal');
      H.assert(r.diedHungry, 'neglected hungry animal should die after hungryDeathMs');
      H.assert(r.diedSick, 'neglected sick animal in Grove should die after sickDeathMs');
      H.assert(g.errors.length === 0, 'page errors: ' + g.errors[0]);
      await g.ctx.close(); } },
  { name: 'sanctuary.feed.h4-cooked-animal-feeds-and-diets', run: async t => {
      const g = await open(t);
      const r = await g.page.evaluate(() => {
        const api = RPGSanctuaries;
        const ids = ['f_mixedfeed', 'f_meatfeed', 'f_crystalfeed', 'f_emberfeed'];
        const inDish = ids.every(id => !!MATS[id]);
        const inFoods = ids.every(id => !!api.feed.foods[id]);
        const dietsOk = api.diets.sheep.includes('f_mixedfeed')
          && api.diets.moon_fox.includes('f_meatfeed')
          && api.diets.prism_drake.includes('f_crystalfeed')
          && api.diets.phoenix.includes('f_emberfeed');
        return { inDish, inFoods, dietsOk };
      });
      H.assert(r.inDish, 'cooked animal feeds should be registered in DISH and MATS');
      H.assert(r.inFoods, 'cooked animal feeds should be registered in SANCTUARY_FEED.foods');
      H.assert(r.dietsOk, 'cooked animal feeds should be in the matching species diets');
      H.assert(g.errors.length === 0, 'page errors: ' + g.errors[0]);
      await g.ctx.close(); } },
  { name: 'sanctuary.feed.h5-art-bubbles-and-walking', run: async t => {
      const g = await open(t); const p = g.page;
      const r = await p.evaluate(() => {
        const missingArt = Object.values(SANCTUARY_ZONES).flatMap(z => z.species).filter(id => !ANIART[id]);
        const a = S.sanctuaries.zones.meadow.animals[0];
        a.sick = true; a.f = 0; a.at = Date.now() - 1e9; render();
        const sickBubble = document.querySelector('.sanctuary-animal .sanctuary-bubble')?.textContent || '';
        a.sick = false; render();
        const hungryBubble = document.querySelector('.sanctuary-animal .sanctuary-bubble')?.textContent || '';
        a.f = 80; render();
        const readyBubble = document.querySelector('.sanctuary-animal .sanctuary-bubble')?.textContent || '';
        return { missingArt, sickBubble, hungryBubble, readyBubble };
      });
      H.assert(r.missingArt.length === 0, 'missing ANIART for: ' + r.missingArt.join(', '));
      H.assert(r.sickBubble.includes('\u{1F912}'), 'sick bubble should take top priority: ' + r.sickBubble);
      H.assert(r.hungryBubble.includes('\u{1F33E}'), 'hungry bubble should show when not sick: ' + r.hungryBubble);
      H.assert(r.readyBubble.includes('\u2728'), 'ready bubble should show when ready & fed: ' + r.readyBubble);
      // Walking updates position in place without replacing DOM node
      const w = await p.evaluate(() => {
        window.__testEl = document.querySelector('.sanctuary-animal');
        return { left0: window.__testEl.style.left, top0: window.__testEl.style.top };
      });
      // the walk loop pauses 2-5 s before the first move: poll up to 8 s instead of a fixed 900 ms
      for (let i = 0; i < 32; i++) { const cur = await p.evaluate(() => { const e = document.querySelector('.sanctuary-animal'); return e.style.left + '|' + e.style.top; }); if (cur !== w.left0 + '|' + w.top0) break; await p.waitForTimeout(250); }
      const w2 = await p.evaluate(() => {
        const el = document.querySelector('.sanctuary-animal');
        return { sameEl: el === window.__testEl, left1: el.style.left, top1: el.style.top };
      });
      H.assert(w2.sameEl, 'walking must update positions in place without replacing DOM nodes');
      H.assert(w.left0 !== w2.left1 || w.top0 !== w2.top1, 'animal should walk/move in place (' + w.left0 + ' -> ' + w2.left1 + ')');
      H.assert(g.errors.length === 0, 'page errors: ' + g.errors[0]);
      await g.ctx.close(); } },
];
