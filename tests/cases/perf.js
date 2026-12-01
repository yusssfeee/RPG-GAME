'use strict';
// G5: performance guard for the idle Farm screen (see GOALS.md).
// 12 ripe plots, 3 s warm-up, then 3 windows of 10 s. Takes the SMALLEST
// RecalcStyleDuration of the 3 windows (machine load only adds time) and fails above MAX_STYLE_S.
// MEASURED (headless Chromium, file://): healthy 0.138-0.248 s per window; with an artificial
// extra infinite animation 0.335-0.565 s. RecalcStyleCount is NOT used: about 600 in both cases.
const H = require('../lib/harness');
const MAX_STYLE_S = 0.30;
const WINDOWS = 3;
module.exports = () => [{
  name: 'perf.farm-idle',
  run: async t => {
    const seed = await H.classSave(t.browser, t.game, 'mage');
    const { ctx, page } = await H.openGame(t.browser, t.game, { seed });
    try {
      await H.enterGame(page, 1);
      const ripe = await page.evaluate(() => {
        S.plots.forEach(p => { p.open = true; p.c = 0; p.at = Date.now() - 1e9; p.d = 6; p.w = false; });
        S.tab = 'farm'; render();
        return document.querySelectorAll('.plot.ripe').length;
      });
      H.assert(ripe === 12, 'expected 12 ripe plots on the Farm tab, found ' + ripe);
      await page.waitForTimeout(3000);
      const cdp = await ctx.newCDPSession(page);
      await cdp.send('Performance.enable');
      const m = async () => Object.fromEntries((await cdp.send('Performance.getMetrics')).metrics.map(x => [x.name, x.value]));
      const styleS = [];
      for (let i = 0; i < WINDOWS; i++) {
        const a = await m(); await page.waitForTimeout(10000); const b = await m();
        styleS.push(+(b.RecalcStyleDuration - a.RecalcStyleDuration).toFixed(3));
      }
      const best = Math.min(...styleS);
      console.log('      perf.farm-idle: styleS windows=[' + styleS.join(', ') + '] min=' + best + ' (limit ' + MAX_STYLE_S + ')');
      H.assert(best <= MAX_STYLE_S, 'style recalculation time per 10 s = ' + best + ' s (limit ' + MAX_STYLE_S + ')');
    } finally { await ctx.close(); }
  }
}];
