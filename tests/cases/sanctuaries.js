'use strict';
const H = require('../lib/harness');

const LEGACY_ANIMALS = [
  { t: 0, at: 101, d: 20, m: 71, fe: 5001, pet: 22, baby: false, sick: false },
  { t: 1, at: 202, d: 45, m: 34, fe: 5002, pet: 23, baby: true, sick: true },
  { t: 2, at: 303, d: 40, m: 88, fe: 5003, pet: 24, baby: false, sick: false },
  { t: 3, at: 404, d: 60, m: 49, fe: 5004, pet: 25, baby: false, sick: true },
  { t: 4, at: 505, d: 25, m: 63, fe: 5005, pet: 26, baby: true, sick: false },
  { t: 5, at: 606, d: 30, m: 91, fe: 5006, pet: 27, baby: false, sick: false },
  { t: 6, at: 707, d: 50, m: 56, fe: 5007, pet: 28, baby: false, sick: false },
  { t: 7, at: 808, d: 55, m: 28, fe: 5008, pet: 29, baby: false, sick: true },
  { t: 8, at: 909, d: 75, m: 100, fe: 5009, pet: 30, baby: false, sick: false },
];

module.exports = () => [
  { name: 'sanctuary.migration.preserves-legacy-animals', run: async t => {
      const source = 'S.sanctuaries=null;Object.defineProperty(S,"barn",{value:' + JSON.stringify(LEGACY_ANIMALS) + ',writable:true,configurable:true,enumerable:true});';
      const seed = await H.makeSave(t.browser, t.game, source);
      const g = await H.openGame(t.browser, t.game, { seed });
      const state = await g.page.evaluate(() => ({ sanctuaries: S.sanctuaries, api: !!window.RPGSanctuaries }));
      H.assert(state.api, 'sanctuary migration API is missing');
      H.assert(state.sanctuaries && state.sanctuaries.zones && state.sanctuaries.zones.meadow,
        'legacy save did not create the Sunny Meadow sanctuary');
      const animals = state.sanctuaries.zones.meadow.animals;
      H.assert(animals.length === 9, 'migrated ' + animals.length + ' animals (expected 9)');
      LEGACY_ANIMALS.forEach((before, index) => {
        const after = animals[index];
        ['t', 'at', 'd', 'm', 'fe', 'pet', 'baby', 'sick'].forEach(key => {
          H.assert(after[key] === before[key], 'animal ' + index + ' lost ' + key + ' during migration');
        });
        H.assert(after.slot === index, 'animal ' + index + ' did not receive stable meadow slot ' + index);
      });
      await g.page.reload({ waitUntil: 'load' });
      const afterReload = await g.page.evaluate(() => S.sanctuaries.zones.meadow.animals.length);
      H.assert(afterReload === 9, 'migration ran twice after reload: ' + afterReload + ' meadow animals');
      H.assert(g.errors.length === 0, 'page errors: ' + g.errors[0]);
      await g.ctx.close();
    } },
  { name: 'sanctuary.zones.lock-by-husbandry-level-and-register-drops', run: async t => {
      const g = await H.openGame(t.browser, t.game);
      const facts = await g.page.evaluate(() => {
        const xpFor = level => (level - 1) * (level - 1) * 10;
        const locked = level => {
          S.xp.barn = xpFor(level);
          return ['meadow', 'grove', 'crystal', 'ember'].map(id => [id, window.RPGSanctuaries.isUnlocked(id)]);
        };
        const registered = Object.values(SANCTUARY_ZONES).every(zone =>
          Array.isArray(zone.bonusDrops) && zone.bonusDrops.every(drop => !!MATS[drop.id]));
        return { at1: locked(1), at8: locked(8), at16: locked(16), at28: locked(28), registered,
          zones: Object.values(SANCTUARY_ZONES).map(zone => ({ id: zone.id, species: zone.species, multiplier: zone.multiplier, positions: zone.positions })) };
      });
      const at = entries => Object.fromEntries(entries);
      H.assert(at(facts.at1).meadow && !at(facts.at1).grove, 'level 1 should unlock only Sunny Meadow');
      H.assert(at(facts.at8).grove && !at(facts.at8).crystal, 'level 8 should unlock Moonlit Grove only after Meadow');
      H.assert(at(facts.at16).crystal && !at(facts.at16).ember, 'level 16 should unlock Crystal Hollow but not Emberwild');
      H.assert(at(facts.at28).ember, 'level 28 should unlock Emberwild Enclosure');
      H.assert(facts.registered, 'every sanctuary bonus drop must resolve in the item registry');
      facts.zones.forEach(zone => {
        H.assert(Array.isArray(zone.species) && zone.species.length > 0, zone.id + ' needs species');
        H.assert(typeof zone.multiplier === 'number' && zone.multiplier >= 1, zone.id + ' needs a production multiplier');
        H.assert(Array.isArray(zone.positions) && zone.positions.length > 0, zone.id + ' needs scene positions');
      });
      H.assert(g.errors.length === 0, 'page errors: ' + g.errors[0]);
      await g.ctx.close();
    } },
  { name: 'sanctuary.scene.selects-animals-and-protects-locked-or-full-zones', run: async t => {
      const seed = await H.makeSave(t.browser, t.game,
        'S.sanctuaries=null;Object.defineProperty(S,"barn",{value:[{t:0,at:Date.now(),d:9999,f:60,m:50},null,null,null,null,null,null,null,null,null,null,null],writable:true,configurable:true,enumerable:true});');
      const g = await H.openGame(t.browser, t.game, { seed });
      await g.page.evaluate(() => { document.getElementById('intro').hidden = true; S.tab = 'barn'; render(); });
      H.assert(await g.page.locator('#sanctuary-scene').count() === 1, 'Barn should render a sanctuary scene');
      H.assert(await g.page.locator('[data-sanctuary="meadow"]').count() === 1, 'Sunny Meadow zone tab is missing');
      const animal = g.page.locator('[data-animal-id]').first();
      H.assert(await animal.count() === 1, 'migrated animal should be clickable in the scene');
      await animal.click({ force: true }); // animals sway all the time, so Playwright never sees them as stable; a forced click still lands on the element
      const selected = await g.page.evaluate(() => S.sanctuaries.selected);
      H.assert(selected && selected.zone === 'meadow' && selected.slot === 0, 'scene click should select the exact animal');
      await g.page.locator('[data-sanctuary="grove"]').click({ force: true });
      H.assert(await g.page.evaluate(() => S.sanctuaries.active) === 'meadow', 'locked zone tab changed the active zone');
      const full = await g.page.evaluate(() => {
        const zone = S.sanctuaries.zones.meadow;
        zone.animals = Array.from({ length: window.RPGSanctuaries.capacity('meadow') }, (_, slot) => ({ t: 0, at: Date.now(), d: 9999, f: 60, m: 50, slot }));
        S.coins = 9999; render();
        return { coins: S.coins, count: zone.animals.length };
      });
      await g.page.evaluate(() => window.RPGSanctuaries.buy(0));
      const after = await g.page.evaluate(() => ({ coins: S.coins, count: S.sanctuaries.zones.meadow.animals.length }));
      H.assert(after.coins === full.coins && after.count === full.count, 'full sanctuary purchase changed coins or animal count');
      H.assert(g.errors.length === 0, 'page errors: ' + g.errors[0]);
      await g.ctx.close();
    } },
  { name: 'sanctuary.production.applies-zone-rewards-and-safe-breeding', run: async t => {
      const g = await H.openGame(t.browser, t.game);
      const facts = await g.page.evaluate(() => {
        const prism = ANI.findIndex(animal => animal.id === 'prism_drake');
        const chicken = ANI.findIndex(animal => animal.id === 'chicken');
        const originalRandom = Math.random;
        Math.random = () => 0;
        S.up.brush = 0; S.up.bin = 0; S.xp.barn = 0; S.inv = { clover: 2 };
        S.sanctuaries = { active: 'crystal', zones: {
          meadow: { animals: [] },
          grove: { animals: [] },
          crystal: { animals: [{ t: prism, at: 0, d: 1, f: 60, m: 50, slot: 0 }] },
          ember: { animals: [] }
        } };
        const collected = window.RPGSanctuaries.collect('crystal', 0);
        const crystalOutput = S.inv.crystal || 0;
        const crystalBonus = ['moon_dust', 'starlight_essence'].every(id => (S.inv[id] || 0) >= 1);
        S.sanctuaries.active = 'meadow';
        S.sanctuaries.zones.meadow.animals = [
          { t: chicken, at: Date.now(), d: 9999, f: 60, m: 50, slot: 0 },
          { t: chicken, at: Date.now(), d: 9999, f: 60, m: 50, slot: 1 }
        ];
        const bred = window.RPGSanctuaries.breed('meadow');
        document.getElementById('intro').hidden = true;
        S.sanctuaries.zones.meadow.animals.forEach(a => { if (a.breedUntil) a.breedUntil = Date.now() - 1; }); window.RPGSanctuaries.tick();
        const afterBreed = { count: S.sanctuaries.zones.meadow.animals.length, clover: S.inv.clover, baby: S.sanctuaries.zones.meadow.animals[2]?.baby };
        S.sanctuaries.zones.meadow.animals = Array.from({ length: window.RPGSanctuaries.capacity('meadow') }, (_, slot) => ({ t: chicken, at: Date.now(), d: 9999, f: 60, m: 50, slot }));
        const beforeFull = { count: S.sanctuaries.zones.meadow.animals.length, clover: S.inv.clover };
        const blocked = window.RPGSanctuaries.breed('meadow');
        Math.random = originalRandom;
        return { collected, crystalOutput, crystalBonus, bred, afterBreed, beforeFull, blocked, afterFull: { count: S.sanctuaries.zones.meadow.animals.length, clover: S.inv.clover } };
      });
      H.assert(facts.collected, 'ready sanctuary animal was not collected');
      H.assert(facts.crystalOutput === 4, 'Crystal Hollow should multiply a double harvest of 2 into 3 and add its Crystal Shard bonus');
      H.assert(facts.crystalBonus, 'Crystal Hollow should add its rare bonus drops independently');
      H.assert(facts.bred, 'same-species adults with space and clover should breed');
      H.assert(facts.afterBreed.count === 3 && facts.afterBreed.clover === 0 && facts.afterBreed.baby === true, 'breeding did not add one baby and spend exactly two clover');
      H.assert(!facts.blocked && facts.afterFull.count === facts.beforeFull.count && facts.afterFull.clover === facts.beforeFull.clover, 'full sanctuary breeding changed animals or resources');
      H.assert(g.errors.length === 0, 'page errors: ' + g.errors[0]);
      await g.ctx.close();
    } },
  { name: 'sanctuary.review.uses-canonical-state-and-design-progression', run: async t => {
      const g = await H.openGame(t.browser, t.game);
      const facts = await g.page.evaluate(() => {
        const legacy = { barn: [{ t: 0, at: 12, d: 20, f: 61, m: 52 }], sanctuaries: null };
        const migrated = window.RPGSanctuaries.migrate(legacy);
        S.sk.stalls = 0;
        const initialCapacity = window.RPGSanctuaries.capacity('meadow');
        S.sk.stalls = 8;
        const maximumCapacity = window.RPGSanctuaries.capacity('meadow');
        S.xp.barn = 6250; // Husbandry level 26: above 25, below 28.
        const emberAt26 = window.RPGSanctuaries.isUnlocked('ember');
        S.xp.barn = 7290; // Husbandry level 28.
        const emberAt28 = window.RPGSanctuaries.isUnlocked('ember');
        const meadow = window.RPGSanctuaries.zone('meadow');
        meadow.animals = [{ t: 0, at: 12, d: 20, f: 61, m: 52, slot: 0 }];
        S.barn[0].m = 77;
        S.barn[1] = { t: 1, at: 13, d: 21, f: 62, m: 53 };
        const grove = window.RPGSanctuaries.zone('grove');
        const groveAt = Date.now();
        grove.animals = [{ t: 9, at: groveAt, d: 100, f: 0, m: 50, slot: 0 }];
        document.getElementById('intro').hidden = true;
        window.RPGSanctuaries.tick();
        return {
          migratedCount: migrated.zones.meadow.animals.length,
          legacyBarnCount: legacy.barn.filter(Boolean).length,
          initialCapacity, maximumCapacity, emberAt26, emberAt28,
          meadow: SANCTUARY_ZONES.meadow.species, grove: SANCTUARY_ZONES.grove.species,
          adaptedMood: meadow.animals[0].m, adaptedInsert: meadow.animals[1]?.slot,
          grovePausedBy: grove.animals[0].at - groveAt, groveMood: grove.animals[0].m
        };
      });
      H.assert(facts.migratedCount === 1 && facts.legacyBarnCount === 0, 'migration should move, not clone, legacy barn records');
      H.assert(facts.initialCapacity === 4 && facts.maximumCapacity === 12, 'Sunny Meadow capacity should follow Extra Stall upgrades from 4 to 12');
      H.assert(!facts.emberAt26 && facts.emberAt28, 'Ember Wilds should unlock at Husbandry level 28');
      H.assert(facts.meadow.join(',') === 'chicken,sheep,duck,cow', 'Sunny Meadow should contain its documented baseline species');
      H.assert(facts.grove.includes('goat') && facts.grove.includes('llama') && facts.grove.includes('bee'), 'Whispering Grove should contain the documented advanced mundane species');
      H.assert(facts.adaptedMood === 77 && facts.adaptedInsert === 1, 'legacy care adapter should update canonical Meadow animals instead of a copy');
      H.assert(facts.grovePausedBy === 1000 && facts.groveMood < 50, 'non-Meadow sanctuary animals should receive the same hunger progression');
      H.assert(g.errors.length === 0, 'page errors: ' + g.errors[0]);
      await g.ctx.close();
    } },
];
