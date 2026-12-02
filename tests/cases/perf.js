'use strict';
// G5: regression guard for the idle Farm screen (see GOALS.md).
// Deterministic check: with 12 ripe plots the Farm tab must run EXACTLY these CSS animations:
//   wxSheen x1   (weather banner shimmer, .v4wx:before)
//   v4ripe  x12  (ripe-plot hop, .plot.ripe)
// Any extra running animation means a returning infinite animation, and the case fails.
// A replaced animation also fails (v4ripe would be missing).
//
// WHY NOT the old RecalcStyleDuration timing (kept here as evidence, not as the check):
// MEASURED 2026-12-02 (headless Chromium, file://, one machine): adding a *real* second infinite
// animation to the same 12 plots (25 running animations instead of 13) moved the old metric by
// under 0.02 s: healthy 0.146 s, +transform 0.157 s, +background-position 0.143 s (old limit 0.30 s).
// Restyling an element that is already animating every frame is almost free, so that timer cannot
// see a second animation on the same element. Counting animations is exact and load-independent.
// NOT covered: a JS requestAnimationFrame loop (not a CSS animation), other tabs, other machines.
const H = require('../lib/harness');
const EXPECTED = { wxSheen: 1, v4ripe: 12 };
const TRANSIENT = ['v4in']; // 2 short entrance animations; may still be running on a loaded machine
const WAIT_MS = 15000;

const snap = page => page.evaluate(transient => {
  const m = {};
  for (const a of document.getAnimations()) {
    if (a.playState !== 'running') continue;
    const n = a.animationName || 'js';
    if (transient.indexOf(n) >= 0) continue;
    m[n] = (m[n] || 0) + 1;
  }
  return m;
}, TRANSIENT);

const fmt = m => Object.keys(m).sort().map(k => k + ' x' + m[k]).join(', ') || 'none';
const same = (a, b) => {
  const ka = Object.keys(a).sort(), kb = Object.keys(b).sort();
  return ka.length === kb.length && ka.every((k, i) => k === kb[i] && a[k] === b[k]);
};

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
      const t0 = Date.now();
      let now = {};
      while (Date.now() - t0 < WAIT_MS) {
        now = await snap(page);
        if (same(now, EXPECTED)) break;
        await page.waitForTimeout(500);
      }
      console.log('      perf.farm-idle: running=[' + fmt(now) + '] expected=[' + fmt(EXPECTED) + '] after '
        + ((Date.now() - t0) / 1000).toFixed(1) + ' s');
      H.assert(same(now, EXPECTED),
        'unexpected CSS animations running on the idle Farm tab: got [' + fmt(now) + '], expected [' + fmt(EXPECTED) + ']. '
        + 'A returning infinite animation is a regression. If the change is intended, update EXPECTED in tests/cases/perf.js '
        + 'and the baseline in tests/README.md.');
    } finally { await ctx.close(); }
  }
}];
