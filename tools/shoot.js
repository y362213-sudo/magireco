const { chromium } = require('playwright');
(async () => {
  const [,, base, out, ...routes] = process.argv;
  const b = await chromium.launch();
  const errs = [];
  for (const vp of [{n:'desk',w:1280,h:860},{n:'phone',w:390,h:844}]) {
    const ctx = await b.newContext({ viewport: { width: vp.w, height: vp.h }, deviceScaleFactor: 1, colorScheme: process.env.DARK ? 'dark':'light' });
    const p = await ctx.newPage();
    p.on('console', m => { if (m.type() === 'error') errs.push(vp.n + ' ' + m.text()); });
    p.on('pageerror', e => errs.push(vp.n + ' PAGEERR ' + e.message));
    for (const r of routes) {
      await p.goto(base + '#' + r, { waitUntil: 'networkidle' }).catch(e=>errs.push('goto '+e.message));
      await p.waitForTimeout(700);
      const ow = await p.evaluate(() => document.documentElement.scrollWidth - innerWidth);
      if (ow > 0) errs.push(`${vp.n} ${r} horizontal overflow ${ow}px`);
      await p.screenshot({ path: `${out}/${vp.n}-${r || 'home'}.png`, fullPage: false });
    }
    await ctx.close();
  }
  console.log(errs.join('\n') || 'no errors');
  await b.close();
})();
