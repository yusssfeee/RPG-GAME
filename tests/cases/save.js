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
        try { save(); } finally { Storage.prototype.setItem = orig; }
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
];
