// look2.js PAGE.html OUTDIR -- pictures of the page as a phone shows it, for my own look after the plain reader's changes: the first screen, the
// first answer, the picture of the rows with boiled trout and with bread, the second question and its answer, the folds.
const { chromium } = require('playwright'); const path = require('path');
(async () => { const b = await chromium.launch(); const c = await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, hasTouch: true }); const p = await c.newPage(); const out = process.argv[3]; let k = 0;
  const shot = async name => { k++; await p.screenshot({ path: out + '/s' + String(k).padStart(2, '0') + '-' + name + '.png' }); };
  const to = async id => { await p.evaluate(i => { const e = document.getElementById(i); window.scrollTo(0, e.getBoundingClientRect().top + window.scrollY - 8); }, id); await p.waitForTimeout(80); };
  await p.goto('file://' + path.resolve(process.argv[2])); await p.waitForSelector('body[data-settled="1"]'); await shot('first');
  await p.click('#guess1 button[data-g="About ten"]'); await p.waitForTimeout(150); await to('q1'); await shot('answer1');
  await to('cap1'); await shot('rows-rice'); await p.click('#noted button[data-n="5"]'); await to('cap1'); await shot('rows-trout');
  await p.click('#noted button[data-n="71"]'); await to('cap1'); await shot('rows-bread'); await p.click('#list-sum'); await to('noted'); await shot('bread-list');
  await p.click('#noted button[data-n="94"]'); await to('noted'); await shot('pork-and-question2');
  await p.click('#guess2 button[data-g="225"]'); await p.waitForTimeout(150); await to('q2'); await shot('answer2'); await to('cap2'); await shot('strip-and-folds');
  await p.click('#f-join summary'); await to('f-join'); await shot('fold-join'); await p.click('#f-join summary'); await p.click('#f-meal summary'); await to('f-meal'); await shot('fold-meal');
  await b.close(); })();
