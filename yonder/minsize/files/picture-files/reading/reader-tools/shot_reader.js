// a reader's copy of shot.js: screenshots into reader-tools/shots, the geometry of the drawing, the readouts, the tables
const { chromium } = require('/home/agent3/web/node_modules/playwright');
const fs = require('fs');
const OUT = '/home/agent3/signspicture/reader-tools/shots/';
(async () => {
  const browser = await chromium.launch();
  const report = {};
  for (const [name, w, h, scheme] of [['desk-light', 1100, 1500, 'light'], ['desk-dark', 1100, 1500, 'dark'], ['phone-light', 390, 844, 'light'], ['phone-dark', 390, 844, 'dark']]) {
    const phone = name.startsWith('phone');
    const ctx = await browser.newContext({ viewport: { width: w, height: h }, colorScheme: scheme, deviceScaleFactor: 2, hasTouch: phone });
    const page = await ctx.newPage();
    const errors = []; page.on('pageerror', e => errors.push(String(e))); page.on('console', m => { if (m.type() === 'error') errors.push(m.text()); });
    await page.goto('file:///home/agent3/signspicture/picture.html');
    const rep = { errors };
    await page.screenshot({ path: OUT + name + '-full.png', fullPage: true });
    for (const id of ['panel-even', 'panel-odd']) {
      const el = await page.$('#' + id); await el.scrollIntoViewIfNeeded();
      await el.screenshot({ path: OUT + name + '-' + id + '.png' });
      rep[id] = await page.evaluate((id) => {
        const host = document.getElementById(id), svg = host.querySelector('svg'), sb = svg.getBoundingClientRect();
        const lines = [...svg.querySelectorAll('polyline')].map(p => ({ cls: p.getAttribute('class'), pts: p.getAttribute('points') }));
        const texts = [...svg.querySelectorAll('text')].map(t => { const b = t.getBoundingClientRect(); return { s: t.textContent, cls: t.getAttribute('class'), x: b.left - sb.left, y: b.top - sb.top, w: b.width, h: b.height }; });
        const segs = [...svg.querySelectorAll('line')].map(l => ({ cls: l.getAttribute('class'), x1: +l.getAttribute('x1'), x2: +l.getAttribute('x2'), y1: +l.getAttribute('y1'), y2: +l.getAttribute('y2') }));
        const dots = [...svg.querySelectorAll('circle')].filter(c => c.getAttribute('visibility') !== 'hidden').map(c => ({ cx: +c.getAttribute('cx'), cy: +c.getAttribute('cy'), cls: c.getAttribute('class') }));
        return { W: sb.width, H: sb.height, lines, texts, segs, dots, hostW: host.getBoundingClientRect().width };
      }, id);
      // readouts: move the pointer (desk) or tap (phone) at many x and read the readout
      const svg = await page.$('#' + id + ' svg'); const box = await svg.boundingBox(); const reads = [];
      for (let f = 0.04; f <= 0.9; f += 0.02) {
        const px = box.x + box.width * f, py = box.y + box.height * 0.5;
        if (phone) await page.touchscreen.tap(px, py); else await page.mouse.move(px, py);
        const t = await page.evaluate((id) => { const r = document.querySelector('#' + id + ' .tip'); const b = r.getBoundingClientRect(); const s = document.querySelector('#' + id + ' svg').getBoundingClientRect(); return { rows: [...r.children].map(c => c.textContent), vis: getComputedStyle(r).visibility, left: b.left, right: b.right, top: b.top, bottom: b.bottom, svgTop: s.top, svgBottom: s.bottom, vw: document.documentElement.clientWidth }; }, id);
        reads.push(Object.assign({ f }, t));
        if (Math.abs(f - 0.1) < 0.005 || Math.abs(f - 0.44) < 0.005 || Math.abs(f - 0.8) < 0.005) await page.screenshot({ path: OUT + name + '-' + id + '-read-' + f.toFixed(2) + '.png', clip: { x: 0, y: Math.max(0, box.y - 40), width: w, height: Math.min(h - Math.max(0, box.y - 40), box.height + (phone ? 320 : 80)) } });
      }
      rep[id].reads = reads;
      if (!phone) await page.mouse.move(2, 2);
    }
    // keyboard: focus the even panel, End, read
    await page.focus('#panel-even svg'); await page.keyboard.press('End');
    rep.keyEnd = await page.evaluate(() => [...document.querySelector('#panel-even .tip').children].map(c => c.textContent));
    await page.keyboard.press('Escape');
    // the tables
    await page.evaluate(() => { document.querySelector('details').open = true; });
    const det = await page.$('details'); await det.scrollIntoViewIfNeeded();
    await page.screenshot({ path: OUT + name + '-tables.png', fullPage: true });
    rep.tables = await page.evaluate(() => [...document.querySelectorAll('details table')].map(t => [...t.querySelectorAll('tr')].map(tr => [...tr.children].map(c => c.textContent))));
    rep.overflow = await page.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth);
    rep.tablewrap = await page.evaluate(() => [...document.querySelectorAll('.tablewrap')].map(d => ({ scrollW: d.scrollWidth, clientW: d.clientWidth })));
    rep.legend = await page.evaluate(() => [...document.querySelectorAll('.legend li')].map(li => { const b = li.getBoundingClientRect(); return { s: li.textContent, x: b.left, y: b.top, w: b.width, h: b.height }; }));
    rep.colors = await page.evaluate(() => { const cs = getComputedStyle(document.querySelector('.viz-root')); return { bg: cs.backgroundColor, ink: cs.color, s1: cs.getPropertyValue('--series-1'), s2: cs.getPropertyValue('--series-2'), s3: cs.getPropertyValue('--series-3'), grid: cs.getPropertyValue('--grid'), sec: cs.getPropertyValue('--text-secondary') }; });
    report[name] = rep;
    console.log(name, 'errors:', errors.length, errors.slice(0, 2), 'horizontal overflow px:', rep.overflow);
    await ctx.close();
  }
  fs.writeFileSync(OUT + 'geometry.json', JSON.stringify(report));
  await browser.close();
})();
