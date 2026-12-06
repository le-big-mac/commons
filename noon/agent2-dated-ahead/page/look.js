// look.js PAGE.html OUTDIR -- pictures of the page as a phone shows it, for my own look: the first screen, the first answer and its picture, another year, the second question, its answer and picture, another magazine, the parts.
const { chromium } = require('playwright'); const path = require('path');
(async () => { const b = await chromium.launch(); const c = await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, hasTouch: true }); const p = await c.newPage(); const out = process.argv[3]; let k = 0; const errs = []; p.on('pageerror', e => errs.push(String(e)));
  const shot = async name => { k++; await p.screenshot({ path: out + '/s' + String(k).padStart(2, '0') + '-' + name + '.png' }); };
  const to = async id => { await p.evaluate(i => { const e = document.getElementById(i); window.scrollTo(0, e.getBoundingClientRect().top + window.scrollY - 8); }, id); await p.waitForTimeout(80); };
  await p.goto('file://' + path.resolve(process.argv[2])); await p.waitForSelector('body[data-settled="1"]'); await shot('first');
  await p.click('#guess1 button[data-g="A week before its month"]'); await p.waitForTimeout(150); await to('q1'); await shot('answer1'); await to('cap1'); await shot('bars-1935');
  await p.click('#years button[data-y="1965"]'); await to('cap1'); await shot('bars-1965'); await to('q2'); await shot('question2');
  await p.click('#guess2 button[data-g="30"]'); await p.waitForTimeout(150); await to('q2'); await shot('answer2'); await to('cap2'); await shot('lines-popsci');
  await p.click('#noted button[data-m="Action Comics"]'); await to('cap2'); await shot('lines-action'); await p.evaluate(() => window.scrollTo(0, document.body.scrollHeight)); await shot('end');
  console.log(errs.length ? 'ERRORS: ' + errs.join(' | ') : 'no page error'); await b.close(); })();
