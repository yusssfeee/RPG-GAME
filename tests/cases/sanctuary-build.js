'use strict';
const H = require('../lib/harness');
// Goal 4 (sanctuary lab): the first barn must be BUILT (200 oak + 800 coins + Farming level 5) before animals can move in.
// Saves that already hold animals count as built; nothing is spent unless every requirement is met.
// The tests set the requirement numbers themselves, so rebalancing the game never breaks them.
const REAL = { coins: 800, farmLevel: 5, oak: 200 };
const useCost = page => page.evaluate(c => { const b = RPGSanctuaries.buildCost; b.coins = c.coins; b.farmLevel = c.farmLevel; b.wood.oak = c.oak; }, REAL);
const legacyBarn = animals => 'S.sanctuaries=null;Object.defineProperty(S,"barn",{value:' + animals + ',writable:true,configurable:true,enumerable:true});';
module.exports = () => [
  { name: 'sanctuary.build.fresh-game-shows-build-panel', run: async t => {
      const g = await H.openGame(t.browser, t.game); await useCost(g.page);
      const f = await g.page.evaluate(() => {
        document.getElementById('intro').hidden = true; S.tab = 'barn'; render();
        const st = window.RPGSanctuaries.buildStatus();
        return { built: S.sanctuaries.built, ok: st.ok, rows: st.rows.map(r => r.id + ':' + r.need).join(','),
          panel: !!document.getElementById('sanctuary-build'), scene: !!document.getElementById('sanctuary-scene'),
          buys: document.querySelectorAll('[data-sanctuary-buy]').length, tabs: document.querySelectorAll('.sanctuary-tabs button').length,
          bxHidden: document.getElementById('bx').hidden };
      });
      H.assert(f.built === false, 'a fresh game must start with the barn not built');
      H.assert(f.ok === false, 'a fresh game cannot afford the barn');
      H.assert(f.rows === 'farm:5,coins:800,oak:200', 'unexpected build requirements: ' + f.rows);
      H.assert(f.panel, 'the build panel is missing');
      H.assert(!f.scene, 'the sanctuary scene must not show before the barn is built');
      H.assert(f.buys === 0 && f.tabs === 0, 'animal shop or zone tabs are visible before the barn is built');
      H.assert(f.bxHidden, 'Pet/Feed buttons must be hidden before the barn is built');
      H.assert(g.errors.length === 0, 'page errors: ' + g.errors[0]);
      await g.ctx.close(); } },
  { name: 'sanctuary.build.refuses-and-spends-nothing-when-short', run: async t => {
      const g = await H.openGame(t.browser, t.game); await useCost(g.page);
      const shortages = [
        ['oak 199', 'S.inv.oak=199;S.coins=800;S.xp.farm=160;', 5],
        ['coins 799', 'S.inv.oak=200;S.coins=799;S.xp.farm=160;', 5],
        ['farming level 4', 'S.inv.oak=200;S.coins=800;S.xp.farm=90;', 4],
      ];
      for (const [label, setup, level] of shortages) {
        const r = await g.page.evaluate(src => {
          new Function(src)(); document.getElementById('intro').hidden = true; S.tab = 'barn'; render();
          const before = { coins: S.coins, oak: S.inv.oak, xp: S.xp.farm };
          const built = window.RPGSanctuaries.build();
          return { built, before, coins: S.coins, oak: S.inv.oak, xp: S.xp.farm, flag: S.sanctuaries.built, level: L('farm') };
        }, setup);
        H.assert(r.level === level, label + ': precondition wrong, Farming level is ' + r.level + ' (expected ' + level + ')');
        H.assert(r.built === false && r.flag === false, label + ': the barn was built although a requirement was missing');
        H.assert(r.coins === r.before.coins && r.oak === r.before.oak && r.xp === r.before.xp, label + ': resources changed on a refused build');
      }
      H.assert(g.errors.length === 0, 'page errors: ' + g.errors[0]);
      await g.ctx.close(); } },
  { name: 'sanctuary.build.real-click-spends-exactly-and-saves', run: async t => {
      const g = await H.openGame(t.browser, t.game); await useCost(g.page);
      await g.page.evaluate(() => { S.inv.oak = 250; S.coins = 1000; S.xp.farm = 160; document.getElementById('intro').hidden = true; S.tab = 'barn'; render(); });
      H.assert(await g.page.locator('[data-sanctuary-build]').count() === 1, 'the Build barn button is missing');
      H.assert(await g.page.locator('[data-sanctuary-build][aria-disabled="true"]').count() === 0, 'the button looks disabled although everything is available');
      await g.page.locator('[data-sanctuary-build]').click();
      await g.page.waitForTimeout(400);
      const a = await g.page.evaluate(() => { saveNow(); return {
        coins: S.coins, oak: S.inv.oak, built: S.sanctuaries.built,
        panel: !!document.getElementById('sanctuary-build'), scene: !!document.getElementById('sanctuary-scene'),
        buys: document.querySelectorAll('[data-sanctuary-buy]').length,
        saved: JSON.parse(localStorage.getItem(slotKey(activeSaveSlot))).sanctuaries.built }; });
      H.assert(a.coins === 200 && a.oak === 50, 'resources after building: coins ' + a.coins + ', oak ' + a.oak + ' (expected 200 and 50)');
      H.assert(a.built === true && a.saved === true, 'built flag not set or not written to the save');
      H.assert(!a.panel && a.scene && a.buys > 0, 'after building the scene and animal shop must replace the build panel');
      await g.page.evaluate(() => window.RPGSanctuaries.build());
      const again = await g.page.evaluate(() => ({ coins: S.coins, oak: S.inv.oak }));
      H.assert(again.coins === 200 && again.oak === 50, 'a second build call spent resources again');
      H.assert(g.errors.length === 0, 'page errors: ' + g.errors[0]);
      await g.ctx.close(); } },
  { name: 'sanctuary.build.gates-buying-and-breeding-until-built', run: async t => {
      const g = await H.openGame(t.browser, t.game);
      const r = await g.page.evaluate(() => {
        document.getElementById('intro').hidden = true; S.tab = 'barn'; S.coins = 9999; S.inv.clover = 5; render();
        const api = window.RPGSanctuaries, meadow = () => S.sanctuaries.zones.meadow.animals.length;
        const lockedBuy = api.buy(0), afterLocked = { coins: S.coins, count: meadow() };
        const lockedBreed = api.breed('meadow');
        S.sanctuaries.built = true; render();
        const price = ANI[0].cost, openBuy = api.buy(0);
        return { lockedBuy, afterLocked, lockedBreed, openBuy, coinsAfter: S.coins, price, count: meadow() };
      });
      H.assert(r.lockedBuy === false && r.afterLocked.coins === 9999 && r.afterLocked.count === 0, 'an animal was bought before the barn was built');
      H.assert(r.lockedBreed === false, 'breeding worked before the barn was built');
      H.assert(r.openBuy === true && r.coinsAfter === 9999 - r.price && r.count === 1, 'buying does not work after the barn is built');
      H.assert(g.errors.length === 0, 'page errors: ' + g.errors[0]);
      await g.ctx.close(); } },
  { name: 'sanctuary.build.old-saves-with-animals-count-as-built', run: async t => {
      const withAnimal = await H.makeSave(t.browser, t.game, legacyBarn('[{t:0,at:Date.now(),d:9999,f:60,m:50},null,null,null,null,null,null,null,null,null,null,null]'));
      const g1 = await H.openGame(t.browser, t.game, { seed: withAnimal });
      const a = await g1.page.evaluate(() => { document.getElementById('intro').hidden = true; S.tab = 'barn'; render();
        return { built: S.sanctuaries.built, panel: !!document.getElementById('sanctuary-build'), scene: !!document.getElementById('sanctuary-scene'), animals: S.sanctuaries.zones.meadow.animals.length }; });
      H.assert(a.built === true && a.animals === 1, 'a save that already has an animal must count as built');
      H.assert(!a.panel && a.scene, 'a player who already owns animals must not be asked to build');
      await g1.ctx.close();
      const empty = await H.makeSave(t.browser, t.game, legacyBarn('Array(12).fill(null)'));
      const g2 = await H.openGame(t.browser, t.game, { seed: empty });
      const b = await g2.page.evaluate(() => { document.getElementById('intro').hidden = true; S.tab = 'barn'; render();
        return { built: S.sanctuaries.built, panel: !!document.getElementById('sanctuary-build') }; });
      H.assert(b.built === false && b.panel, 'a save with an empty barn should have to build');
      H.assert(g1.errors.length === 0 && g2.errors.length === 0, 'page errors: ' + (g1.errors[0] || g2.errors[0]));
      await g2.ctx.close(); } },
  { name: 'sanctuary.build.screen-hides-stale-barn-controls-and-explains-needs', run: async t => {
      const g = await H.openGame(t.browser, t.game); await useCost(g.page);
      const before = await g.page.evaluate(() => {
        document.getElementById('intro').hidden = true; S.tab = 'barn'; render();
        const shown = id => { const e = document.getElementById(id); return !!e && getComputedStyle(e).display !== 'none'; };
        return { marked: document.getElementById('barn').classList.contains('sanctuary-unbuilt'),
          collectAll: shown('v4bbar'), hint: shown('v4bi'), panel: document.getElementById('sanctuary-build').innerText };
      });
      H.assert(before.marked, 'the barn is not marked as unbuilt');
      H.assert(!before.collectAll && !before.hint, 'Collect all or the old barn hint is still visible before the barn is built (' + before.collectAll + ', ' + before.hint + ')');
      H.assert(/Wood tab/.test(before.panel) && /Farm tab/.test(before.panel) && /Trade or Shop/.test(before.panel), 'the panel does not explain where to get each requirement: ' + before.panel.replace(/\s+/g, ' ').slice(0, 200));
      const after = await g.page.evaluate(() => {
        S.inv.oak = 200; S.coins = 800; S.xp.farm = 160; render();
        const ready = document.getElementById('sanctuary-build').innerText;
        RPGSanctuaries.build();
        const shown = id => { const e = document.getElementById(id); return !!e && getComputedStyle(e).display !== 'none'; };
        return { ready, marked: document.getElementById('barn').classList.contains('sanctuary-unbuilt'), on: document.getElementById('barn').classList.contains('sanctuary-on'), oldBar: shown('v4bbar'), oldCard: shown('v4bi'), scene: !!document.getElementById('sanctuary-scene') };
      });
      H.assert(!/ tab/.test(after.ready.replace('Build barn', '')), 'hints must disappear once a requirement is met: ' + after.ready.replace(/\s+/g, ' ').slice(0, 200));
      H.assert(!after.marked && after.on && after.scene, 'after building, the sanctuary scene must replace the build panel');
      H.assert(!after.oldBar && !after.oldCard, 'the old Collect all bar and animal card must stay hidden once the sanctuary is shown');
      H.assert(g.errors.length === 0, 'page errors: ' + g.errors[0]);
      await g.ctx.close(); } },
];
