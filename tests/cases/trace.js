'use strict';
const H = require('../lib/harness');

// Step 3.3 prerequisite: differential state/DOM trace across startFight -> enemyAttack -> foeDown
// so refactoring wrapped globals into ordered hook lists preserves exact behaviour.
module.exports = () => [
  { name: 'trace.combat-hooks', run: async t => {
      const seed = await H.classSave(t.browser, t.game, 'mage');
      const g = await H.openGame(t.browser, t.game, { seed }); await H.enterGame(g.page);
      const trace = await g.page.evaluate(async () => {
        const snap = label => ({
          label,
          tab: S.tab,
          cls: S.cls,
          hp: S.hp,
          coins: S.coins,
          kills: (S.story && S.story.kills) || 0,
          hasFight: !!fight,
          foe: fight ? fight.n : null,
          foeHp: fight ? fight.hp : null,
          hasGrid: !!document.querySelector('#grid'),
          hasStg: !!document.querySelector('#stg'),
          hasEo: !!document.querySelector('#eo'),
        });
        const out = [snap('boot')];
        S.tab = 'fight';
        startFight(mkFoe('Goblin', 1));
        render();
        out.push(snap('startFight'));

        enemyAttack(false);
        render();
        out.push(snap('enemyAttack'));

        fight.hp = 0;
        const downRet = foeDown();
        render();
        out.push({ ...snap('foeDown'), downRet });

        startFight(mkFoe('Goblin Shaman', 1));
        render();
        fight.hp = 0;
        const shamanRet = foeDown();
        await new Promise(r => setTimeout(r, 120));
        out.push({ ...snap('shamanDown'), shamanRet });
        return out;
      });

      const by = Object.fromEntries(trace.map(x => [x.label, x]));
      H.assert(by.boot.tab === 'farm' && by.boot.hasGrid, 'boot checkpoint mismatch: ' + JSON.stringify(by.boot));
      H.assert(by.startFight.hasFight && by.startFight.foe === 'Goblin' && by.startFight.hasStg && by.startFight.hasEo,
        'startFight checkpoint mismatch: ' + JSON.stringify(by.startFight));
      H.assert(by.enemyAttack.hasFight && by.enemyAttack.foe === 'Goblin',
        'enemyAttack checkpoint mismatch: ' + JSON.stringify(by.enemyAttack));
      H.assert(by.foeDown.downRet === true && !by.foeDown.hasFight && by.foeDown.kills === 1 && by.foeDown.coins > by.boot.coins,
        'foeDown checkpoint mismatch: ' + JSON.stringify(by.foeDown));
      H.assert(by.shamanDown.shamanRet === true && by.shamanDown.kills === 2,
        'shamanDown checkpoint mismatch: ' + JSON.stringify(by.shamanDown));
      const hooks = await g.page.evaluate(() => ({
        foeDown: (window.__RPG_HOOKS && window.__RPG_HOOKS.reg.foeDown) ? window.__RPG_HOOKS.reg.foeDown.hooks.map(h => h.label) : [],
        startFight: (window.__RPG_HOOKS && window.__RPG_HOOKS.reg.startFight) ? window.__RPG_HOOKS.reg.startFight.hooks.map(h => h.label) : [],
        enemyAttack: (window.__RPG_HOOKS && window.__RPG_HOOKS.reg.enemyAttack) ? window.__RPG_HOOKS.reg.enemyAttack.hooks.map(h => h.label) : [],
      }));
      H.assert(hooks.foeDown.length === 10, 'expected 10 foeDown hooks, got ' + hooks.foeDown.length + ': ' + hooks.foeDown.join(','));
      H.assert(hooks.startFight.length === 6, 'expected 6 startFight hooks, got ' + hooks.startFight.length);
      H.assert(hooks.enemyAttack.length === 6, 'expected 6 enemyAttack hooks, got ' + hooks.enemyAttack.length);
      H.assert(g.errors.length === 0, 'page errors: ' + g.errors[0]);
      await g.ctx.close(); } },
];
