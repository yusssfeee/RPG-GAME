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
      const source = 'delete S.sanctuaries;S.barn=' + JSON.stringify(LEGACY_ANIMALS) + ';';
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
];
