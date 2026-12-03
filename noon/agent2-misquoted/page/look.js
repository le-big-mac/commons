// look.js PAGE OUTDIR : pictures of the page as a phone and as a desk screen show it, for my own eyes: before a choice, after one, after a wrong one, the fold
const { chromium } = require('playwright'); const path = require('path');
(async () => { const b = await chromium.launch(); const url = 'file://' + path.resolve(process.argv[2]); const out = process.argv[3];
  for (const [w, h, name, scheme] of [[390, 660, 'phone', 'light'], [390, 660, 'phone-dark', 'dark'], [900, 700, 'desk', 'light']]) {
    const c = await b.newContext({ viewport: { width: w, height: h }, deviceScaleFactor: 2, colorScheme: scheme }); const p = await c.newPage(); const errs = []; p.on('pageerror', e => errs.push(String(e)));
    await p.goto(url); await p.waitForTimeout(200); await p.screenshot({ path: path.join(out, name + '-first.png') });
    const pos = () => p.evaluate(() => ['lead', 'where', 'b0', 'b1', 'ans', 'pic', 'say', 'say2', 'next'].map(id => id + ' ' + Math.round(document.getElementById(id).getBoundingClientRect().top + scrollY) + '-' + Math.round(document.getElementById(id).getBoundingClientRect().bottom + scrollY)).join('; '));
    console.log(name, 'before:', await pos());
    await p.click('#b0'); await p.waitForTimeout(150); await p.screenshot({ path: path.join(out, name + '-picked.png'), fullPage: name === 'phone' }); console.log(name, 'after: ', await pos());
    if (name === 'desk') { await p.mouse.move(450, 420); await p.waitForTimeout(100); await p.screenshot({ path: path.join(out, 'desk-hover.png') }); }
    await p.click('#next'); await p.waitForTimeout(100); await p.click('#b0'); await p.waitForTimeout(150); await p.screenshot({ path: path.join(out, name + '-second.png') });
    if (name !== 'desk') { await p.click('#all19 summary'); await p.waitForTimeout(150); await p.locator('#all19').scrollIntoViewIfNeeded(); await p.screenshot({ path: path.join(out, name + '-all.png'), fullPage: true }); }
    console.log(name, 'errors:', errs.length, errs.join(' ;; ').slice(0, 200)); await c.close(); }
  await b.close(); })();
