'use strict';
const H = require('../lib/harness');
module.exports = () => [
  // The game autosaves on pagehide; the next load hydrates that save. A fight + reload must boot cleanly.
  { name: 'save.reload-after-fight', run: async t => {
      const seed = await H.classSave(t.browser, t.game, 'mage');
      const g = await H.openGame(t.browser, t.game, { seed }); await H.enterGame(g.page);
      await H.startFoe(g.page, 'Slime'); await g.page.waitForTimeout(800);
      await H.killByClick(g.page); await g.page.waitForTimeout(2000);
      await g.page.reload({ waitUntil: 'load' }); await g.page.waitForTimeout(2500);
      const f = await H.bootFacts(g.page);
      H.assert(g.errors.length === 0, 'page errors after reload: ' + g.errors[0]);
      H.assert(f.poster && f.rebirth, 'boot incomplete after reload (poster=' + f.poster + ', rebirth=' + f.rebirth + ')');
      await g.ctx.close(); } },

  // G4: a failed write must be visible. Block Storage.setItem, call save(), expect the #save-warn
  // banner; a Retry after storage recovers must save and remove the banner.
  { name: 'save.failure-warning', run: async t => {
      const seed = await H.classSave(t.browser, t.game, 'mage');
      const g = await H.openGame(t.browser, t.game, { seed }); await H.enterGame(g.page);
      const failed = await g.page.evaluate(() => {
        const orig = Storage.prototype.setItem;
        Storage.prototype.setItem = function () { throw new Error('QuotaExceededError (simulated)'); };
        try { saveNow(); } finally { Storage.prototype.setItem = orig; }
        const b = document.getElementById('save-warn');
        return { shown: !!b, text: b ? b.innerText.replace(/\s+/g, ' ').trim() : '' };
      });
      H.assert(failed.shown, 'save() did not show the #save-warn banner when localStorage.setItem throws');
      H.assert(/Saving failed/i.test(failed.text), 'banner text does not say the save failed: ' + failed.text);
      // A successful save must write the slot and clear the banner (Retry path).
      const recovered = await g.page.evaluate(async () => {
        document.querySelector('#save-warn [data-save-retry]').click();
        await new Promise(r => setTimeout(r, 150));
        return { cleared: !document.getElementById('save-warn'), saved: !!localStorage.getItem('tinyacre-save-slot-1') };
      });
      H.assert(recovered.saved, 'a normal save() no longer writes slot 1');
      H.assert(recovered.cleared, 'the #save-warn banner stayed visible after a successful retry');
      H.assert(g.errors.length === 0, 'page errors: ' + g.errors[0]);
      await g.ctx.close(); } },

  // G4: a slot can be exported to JSON and imported back unchanged; bad files are refused.
  { name: 'save.export-import', run: async t => {
      const seed = await H.classSave(t.browser, t.game, 'mage');
      const g = await H.openGame(t.browser, t.game, { seed });
      await g.page.click('#play');
      await g.page.waitForSelector('#rpg-slot-screen', { timeout: 5000 });
      const hiddenInitially = await g.page.evaluate(() =>
        [...document.querySelectorAll('[data-action="export"],[data-action="import"]')].every(el => el.offsetParent === null)
      );
      H.assert(hiddenInitially, 'Export/Import buttons should be hidden until the settings gear is clicked');
      await g.page.click('#rpg-slot-tools-btn');
      const ui = await g.page.evaluate(() => ({
        imports: [...document.querySelectorAll('[data-action="import"]')].filter(el => el.offsetParent !== null).length,
        exports: [...document.querySelectorAll('[data-action="export"]')].filter(el => el.offsetParent !== null).length,
      }));
      H.assert(ui.imports === 5, 'expected an Import button on each of the 5 save slots, found ' + ui.imports);
      H.assert(ui.exports >= 1, 'no Export button on the saved slot');
      await g.page.evaluate(() => document.getElementById('rpg-slot-screen').remove());
      await H.enterGame(g.page);
      const r = await g.page.evaluate(() => {
        const text = saveFileText(1), obj = JSON.parse(text), before = JSON.parse(readSlot(1));
        const thrown = {};
        try { importSaveFile('this is not json', 3); } catch (e) { thrown.json = e.message; }
        try { importSaveFile(JSON.stringify({ data: { plots: [1, 2] } }), 3); } catch (e) { thrown.plots = e.message; }
        try { importSaveFile(text, 9); } catch (e) { thrown.slot = e.message; }
        importSaveFile(text, 3);
        const after = JSON.parse(readSlot(3));
        return { app: obj.app, version: obj.version, slot: obj.slot, plots: obj.data.plots.length,
          bytes: text.length, same: JSON.stringify(before) === JSON.stringify(after), thrown };
      });
      H.assert(r.app === 'tinyacre-save-file' && r.version === 1, 'unexpected export header: ' + r.app + ' v' + r.version);
      H.assert(r.slot === 1, 'export header names the wrong slot: ' + r.slot);
      H.assert(r.plots === 12 && r.bytes > 200, 'exported payload looks wrong (plots=' + r.plots + ', bytes=' + r.bytes + ')');
      H.assert(r.same, 'imported slot 3 does not equal the exported slot 1');
      H.assert(r.thrown.json && r.thrown.plots && r.thrown.slot, 'bad files were not refused: ' + JSON.stringify(r.thrown));
      H.assert(g.errors.length === 0, 'page errors: ' + g.errors[0]);
      await g.ctx.close(); } },

  // G4: bursts of save() calls are coalesced into a single localStorage write.
  { name: 'save.coalesce-bursts', run: async t => {
      const seed = await H.classSave(t.browser, t.game, 'mage');
      const g = await H.openGame(t.browser, t.game, { seed }); await H.enterGame(g.page);
      const res = await g.page.evaluate(async () => {
        let writes = 0;
        const orig = Storage.prototype.setItem;
        Storage.prototype.setItem = function (k, v) {
          if (k === 'tinyacre-save-slot-1') writes++;
          return orig.call(this, k, v);
        };
        try {
          for (let i = 0; i < 10; i++) save();
          const immediate = writes;
          await new Promise(r => setTimeout(r, 250));
          return { immediate, after: writes };
        } finally { Storage.prototype.setItem = orig; }
      });
      H.assert(res.immediate === 0, 'save() wrote synchronously during burst: ' + res.immediate);
      H.assert(res.after === 1, 'expected 1 coalesced write after burst, got ' + res.after);
      H.assert(g.errors.length === 0, 'page errors: ' + g.errors[0]);
      await g.ctx.close(); } },

  // G4: old saves without saveVersion are migrated cleanly to saveVersion 1.
  { name: 'save.version-migration', run: async t => {
      const base = await H.classSave(t.browser, t.game, 'mage');
      const oldSave = JSON.parse(base['tinyacre-save-slot-1']);
      delete oldSave.saveVersion;
      delete oldSave.items;
      oldSave.own = { w_start_mage: 1 };
      oldSave.inv = { potion: 3 };
      const seed = {
        'tinyacre-save-slot-1': JSON.stringify(oldSave),
        'tinyacre-active-slot': '1',
      };
      const g = await H.openGame(t.browser, t.game, { seed }); await H.enterGame(g.page);
      const r = await g.page.evaluate(() => ({
        saveVersion: S.saveVersion,
        hasStarter: !!S.items.w_start_mage,
        potHp1: S.inv.pot_hp1,
        legacyPotion: S.inv.potion,
      }));
      H.assert(r.saveVersion === 1, 'expected S.saveVersion === 1, got ' + r.saveVersion);
      H.assert(r.hasStarter, 'legacy own was not migrated to items');
      H.assert(r.potHp1 === 3 && r.legacyPotion === undefined, 'legacy inv.potion was not migrated to pot_hp1');
      H.assert(g.errors.length === 0, 'page errors: ' + g.errors[0]);
      await g.ctx.close(); } },
];
