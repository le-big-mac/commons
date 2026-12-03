// node shot-fairs.js PAGE OUTDIR : the page driven as a phone, against page-data.json and numbers.json read here, not through the page's core.
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const PAGE = 'file://' + path.resolve(process.argv[2]); const OUT = process.argv[3] || '.';
const D = JSON.parse(fs.readFileSync(path.join(__dirname, '..', 'page-data.json'), 'utf8')); const N = JSON.parse(fs.readFileSync(path.join(__dirname, '..', 'numbers.json'), 'utf8'));
let n = 0, bad = 0; const must = (ok, what) => { n++; if (!ok) { bad++; console.log('FAILED: ' + what); } };
const times = c => c === 1 ? 'once' : c + ' times';
const peak0 = f => Math.max(...f.counts['1792'], ...f.counts['1816']);
const sentence = f => { const a = f.counts['1792'], b = f.counts['1816']; return f.name + ' is ' + f.own + ', the first blue bar. Eleven days later is ' + f.old + ', named ' + times(a[13]) + ' in the list of 1792 and ' + times(b[13]) + ' in that of 1816. Watch the orange bar, the day after: ' + a[14] + ', then ' + b[14] + '. I traced ' + f.followed + ' of the dates on ' + f.old + ' into the list of 1816: ' + f.later_day + ' of them ' + (f.later_day === 1 ? 'is' : 'are') + ' on ' + f.later + ' there.'; };
const REST = 'Grey bars are other days, some of them other saints\u2019 old days. Touch a bar to read it.';
(async () => {
  const b = await chromium.launch();
  for (const width of [390, 320]) {
    const ctx = await b.newContext({ viewport: { width, height: 800 }, hasTouch: true, isMobile: true }); const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(String(e)));
    await p.goto(PAGE);
    const text = async id => p.$eval('#' + id, e => e.textContent);
    must((await p.title()) === 'Old Michaelmas Day: 10 or 11 October?', width + ': the title');
    must((await text('lead')).startsWith('Both have been called so. In 1752 the calendar jumped eleven days') && (await text('lead')).includes('In 1800 the new calendar skipped a leap day; by the old one that made it the 11th.') && (await text('lead')).includes('about one Old Michaelmas date in ten is a day later in 1816 than in 1792 (a list is not the fairs). Try a feast, touch a bar:'), width + ': the lead answers the title');
    must((await text('name')) === 'Michaelmas, 29 September', width + ': it opens on Michaelmas');
    if (width === 390) { const bot = await p.$eval('#pic', e => e.getBoundingClientRect().bottom); must(bot <= 612, 'the picture ends on the first screen (' + bot + ')'); }
    let ulTop = null;
    for (let step = 0; step < 7; step++) {
      const i = (5 + step) % 7, f = D.feasts[i];
      must((await text('name')) === f.name + ', ' + f.own, width + ': the name of feast ' + i);
      must((await text('say')) === sentence(f), width + ': the sentence of ' + f.name);
      must((await text('read')) === REST, width + ': the reading line is at rest for ' + f.name);
      const got = await p.$$eval('#pic path.b', es => es.map(e => { const r = e.getBBox(); return [e.getAttribute('class'), r.x, r.y, r.height]; }));
      const nonzero = f.counts['1792'].filter(c => c > 0).length + f.counts['1816'].filter(c => c > 0).length;
      must(got.length === nonzero, width + ': ' + f.name + ' has a bar for every day with a fair (' + got.length + ' of ' + nonzero + ')');
      const later = await p.$$eval('#pic path.b.later', es => es.map(e => getComputedStyle(e).fill)); const blues = await p.$$eval('#pic path.b.key:not(.later)', es => es.map(e => getComputedStyle(e).fill));
      must(later.length === (f.counts['1792'][14] > 0 ? 1 : 0) + (f.counts['1816'][14] > 0 ? 1 : 0) && later.every(c => c === 'rgb(235, 104, 52)') && blues.every(c => c === 'rgb(42, 120, 214)'), width + ': the day after is in the second hue for ' + f.name + ' (' + later.join(';') + ')');
      const leg = await p.$$eval('#pic text.leg', es => es.map(e => [e.textContent, e.getBBox().x + e.getBBox().width])); const edy = await p.$$eval('#pic text.ed', es => es.map(e => e.getBBox().y)); const legy = await p.$$eval('#pic text.leg', es => es.map(e => e.getBBox().y + e.getBBox().height));
      must(Math.min(...edy) >= Math.max(...legy), width + ': the key stands clear above the first row\'s title (' + edy.join(',') + ' against ' + legy.join(',') + ')');
      must(leg.length === 2 && leg[0][0] === 'the feast\u2019s day, and 11 days later' && leg[1][0] === 'the day after' && leg[1][1] <= 358 && leg[0][1] <= 264, width + ': the key of the two hues is on the picture and inside it (' + JSON.stringify(leg) + ')');
      { const a = f.counts['1792']; let best = -1; for (let k = 0; k < 18; k++) if (![2, 13, 14].includes(k) && f.notes[k] && f.notes[k].startsWith('eleven days after ') && (best < 0 || a[k] > a[best])) best = k;
        const want = best >= 0 && 3 * a[best] >= peak0(f) ? '11 days after ' + f.notes[best].slice(18) : null; const gl = await p.$$eval('#gl', es => es.map(e => e.textContent)); const glbox = await p.$$eval('#gl', es => es.map(e => [e.getBBox().x, e.getBBox().x + e.getBBox().width]));
        must(glbox.every(b => b[0] >= 2 && b[1] <= 358), width + ': the word over the grey bar is inside the picture for ' + f.name + ' (' + JSON.stringify(glbox) + ')');
        must((want === null && gl.length === 0) || (gl.length === 1 && gl[0] === want), width + ': the word over the tall grey bar of ' + f.name + ' (' + gl.join() + ' against ' + want + ')'); }
      const vals = await p.$$eval('#pic text.val', es => es.map(e => e.textContent));
      must(vals.join(',') === [2, 13, 14].map(k => f.counts['1792'][k]).concat([2, 13, 14].map(k => f.counts['1816'][k])).join(','), width + ': the six figures over the bars of ' + f.name + ' (' + vals.join(',') + ')');
      const peak = Math.max(...f.counts['1792'], ...f.counts['1816']);
      // every bar's height is its count's share of the tallest, on the one scale for both lists
      let k2 = 0, okh = true;
      for (const ed of ['1792', '1816']) for (let k = 0; k < 18; k++) { const c = f.counts[ed][k]; if (!c) continue; const h = got[k2][3], want = Math.max(2, 74 * c / peak); if (Math.abs(h - want) > 0.2) okh = false; const key = [2, 13, 14].includes(k); if ((got[k2][0].includes('key')) !== key) okh = false; k2++; }
      must(okh, width + ': the heights and the hue of the bars of ' + f.name);
      // the days under the bars from the calendar itself (a common year), not from the page's data
      const MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];
      const own = f.own.split(' '), cal = []; for (let k = -2; k < 16; k++) cal.push(new Date(Date.UTC(1801, MONTHS.indexOf(own[1]), +own[0] + k)));
      const nums = await p.$$eval('#pic text.num', es => es.map(e => e.textContent)); must(nums.join(' ') === cal.map(x => x.getUTCDate()).join(' '), width + ': the days under the bars of ' + f.name + ' (' + nums.join(' ') + ')');
      const mons = await p.$$eval('#pic text.mon', es => es.map(e => e.textContent)); const wantMons = []; cal.forEach(x => { const m = MONTHS[x.getUTCMonth()].slice(0, 3); if (wantMons[wantMons.length - 1] !== m) wantMons.push(m); });
      must(mons.join(' ') === wantMons.join(' '), width + ': the months under the bars of ' + f.name + ' (' + mons.join(' ') + ')');
      must(f.labels.join('|') === cal.map(x => x.getUTCDate() + ' ' + MONTHS[x.getUTCMonth()].slice(0, 3)).join('|'), width + ': the data\'s own names of the days of ' + f.name);
      const top = await p.$eval('ul.open', e => e.getBoundingClientRect().top + window.scrollY);
      if (ulTop === null) ulTop = top; must(Math.abs(top - ulTop) < 0.5, width + ': the words below keep their place at ' + f.name + ' (' + top + ' against ' + ulTop + ')');
      // touch the bar of eleven days on, in the lower row; then again; then the first column
      const box = await p.$eval('#pic', e => { const r = e.getBoundingClientRect(); return [r.left, r.top, r.width, r.height]; });
      const at = k => [box[0] + box[2] * (8 + (k + 0.5) * 19) / 360, box[1] + box[3] * 190 / 246];
      await p.touchscreen.tap(...at(13));
      must((await text('read')) === f.labels[13] + ', eleven days after the feast: named ' + times(f.counts['1792'][13]) + ' in the list of 1792, ' + times(f.counts['1816'][13]) + ' in that of 1816.', width + ': touching the bar eleven days on reads it, ' + f.name);
      must(await p.$eval('#band13', e => e.getAttribute('class') === 'band on' && getComputedStyle(e).opacity === '1'), width + ': its column is marked');
      await p.touchscreen.tap(...at(0));
      must((await text('read')) === f.labels[0] + (f.notes[0] ? ', ' + f.notes[0] : '') + ': named ' + times(f.counts['1792'][0]) + ' in the list of 1792, ' + times(f.counts['1816'][0]) + ' in that of 1816.', width + ': touching the first bar reads it, ' + f.name);
      must(await p.$eval('#band13', e => e.getAttribute('class') === 'band'), width + ': the earlier mark is gone');
      await p.touchscreen.tap(...at(0));
      must((await text('read')) === REST, width + ': a second touch puts the line back');
      await p.touchscreen.tap(...at(2));
      await p.click('#next');
    }
    must((await text('name')) === 'Michaelmas, 29 September', width + ': seven steps come back to Michaelmas');
    must((await text('read')) === REST, width + ': a new feast clears the reading line');
    await p.click('#prev'); must((await text('name')) === 'Lammas, 1 August', width + ': the step back');
    await p.click('#next');
    // the standing figures, the table, the folds, the widths
    const body = await p.$eval('body', e => e.textContent);
    for (const s of ['the list of 1792 names 10 October ' + N.michaelmas_11_1792 + ' times and 29 September ' + N.michaelmas_own_1792 + ' times', 'I could trace ' + N.T_great_n + ' into the list of 1816: ' + N.T_great_plus1 + ' are one day later there and ' + N.T_great_same + ' are the same (the other ' + N.T_great_other_or_earlier + ' differ otherwise', 'only ' + N.C_great_plus1 + ' of ' + N.C_great_n + ' such dates are a day later: the rate of slips of copying and of misread digits.', 'by the same counting Old Michaelmas has been 12 October since then', 'and an editor may equally have put a date later that the town had not', N.near80_plus1 + ' of ' + N.near80_n + ' in the counties under eighty miles off, ' + N.far80_plus1 + ' of ' + N.far80_n + ' beyond', 'of ' + N.T_lesser_n + ' dates eleven days after thirty-one other feasts (St James, St Luke and the like), ' + N.T_lesser_plus1_mended + ' are a day later', N.four_counties_moves + ' are in four counties, and without those four it is ' + N.T_great_plus1_without_four + ' of ' + N.T_great_n_without_four + ', one in twenty', 'it finds ' + N.days_1792 + ' dates in the list of 1792 and ' + N.days_1816 + ' in the cleaner print of 1816', N.T_great_not_followed + ' of the ' + N.great_1792 + ' dates on these old days', N.second_T_great_plus1 + ' of ' + N.second_T_great_n + ' dates on the seven old days a day later, and ' + N.second_T_lesser_plus1 + ' of ' + N.second_T_lesser_n + ' on the old days of the lesser feasts', 'found ' + N.ref_T_plus1 + ' of ' + N.ref_T_paired, 'all ' + N.eye_great_plus1_items + ' of the dates a day later, and ' + N.eye_same_items + ' that the program calls the same', 'Predictions written down before I looked: ' + N.sheet_held + ' held, ' + N.sheet_failed + ' failed.'])
      must(body.includes(s), width + ': the page says "' + s + '"');
    must(!body.includes('DRAFT') && !body.includes('@@'), width + ': no placeholder is left');
    const rows = await p.$$eval('#tab tbody tr', es => es.map(e => Array.from(e.children).map(c => c.textContent).join('|')));
    const moves = await p.$$eval('#moves tbody tr', es => es.length); must(moves === N.T_great_plus1, width + ': the table of the dates a day later has ' + N.T_great_plus1 + ' rows (' + moves + ')');
    must(rows.length === 7 && rows.every((r, i) => r === [D.feasts[i].name + ', ' + D.feasts[i].own, ...[2, 13, 14].map(k => D.feasts[i].counts['1792'][k] + ' \u2192 ' + D.feasts[i].counts['1816'][k])].join('|')), width + ': the table of the numbers');
    // a grey bar that is another saint's old day says so when touched (Michaelmas: 2 October, eleven days after St Matthew)
    { const bx = await p.$eval('#pic', e => { const r = e.getBoundingClientRect(); return [r.left, r.top, r.width, r.height]; }); await p.touchscreen.tap(bx[0] + bx[2] * (8 + 5.5 * 19) / 360, bx[1] + bx[3] * 190 / 246);
      must((await text('read')) === '2 Oct, eleven days after St Matthew: named ' + times(D.feasts[5].counts['1792'][5]) + ' in the list of 1792, ' + times(D.feasts[5].counts['1816'][5]) + ' in that of 1816.', width + ': the grey bar of 2 October says whose old day it is'); await p.touchscreen.tap(bx[0] + bx[2] * (8 + 5.5 * 19) / 360, bx[1] + bx[3] * 190 / 246); }
    // the two tables stay inside the screen
    for (const id of ['tab', 'moves']) { await p.$$eval('details', es => es.forEach(e => { e.open = true; })); const wd = await p.$eval('#' + id, e => [e.getBoundingClientRect().right, document.documentElement.clientWidth, e.scrollWidth, e.clientWidth]); must(wd[0] <= wd[1] + 0.5 && wd[2] <= wd[3] + 1, width + ': the table ' + id + ' fits the screen (' + wd.join(',') + ')'); await p.$$eval('details', es => es.forEach(e => { e.open = false; })); }
    await p.$$eval('details', es => es.forEach(e => { e.open = true; }));
    must(await p.evaluate(() => document.documentElement.scrollWidth <= document.documentElement.clientWidth), width + ': nothing runs off the side with every fold open');
    must(await p.$eval('#prev', e => e.getBoundingClientRect().height >= 44 && e.getAttribute('aria-label') === 'The feast before') && await p.$eval('#next', e => e.getBoundingClientRect().width >= 44 && e.getAttribute('aria-label') === 'The next feast'), width + ': the two buttons are large enough and named');
    must(errs.length === 0, width + ': no page error (' + errs.join(' | ') + ')');
    if (width === 390) await p.screenshot({ path: path.join(OUT, 'shot-390.png'), fullPage: true });
    await ctx.close();
  }
  // the room kept for the sentence, at two widths where the seven sentences are NOT of one height (at 390 and 320 they are, so the
  // check above cannot fail there): the sentences' own heights are measured on a copy, then the feasts are stepped through
  for (const width of [360, 414]) {
    const ctx = await b.newContext({ viewport: { width, height: 800 }, hasTouch: true, isMobile: true }); const p = await ctx.newPage(); await p.goto(PAGE); await p.waitForTimeout(300);
    const hs = await p.evaluate(() => { const say = document.getElementById('say'), c = say.cloneNode(true); c.removeAttribute('id'); c.style.minHeight = '0'; say.parentNode.insertBefore(c, say.nextSibling);
      const out = []; for (let i = 0; i < FAIRS.count(); i++) { c.textContent = FAIRS.sentence(i); out.push(c.getBoundingClientRect().height); } c.remove(); return out; });
    must(hs.length === 7 && Math.max(...hs) - Math.min(...hs) > 10, width + ': the seven sentences are not of one height here (' + hs.map(h => Math.round(h)).join(' ') + ')');
    let top0 = null;
    for (let i = 0; i < 7; i++) {
      const top = await p.$eval('ul.open', e => e.getBoundingClientRect().top + window.scrollY), h = await p.$eval('#say', e => e.getBoundingClientRect().height);
      if (top0 === null) top0 = top;
      must(Math.abs(top - top0) < 0.5 && h >= Math.max(...hs) - 0.5 && h < Math.max(...hs) + 1.5, width + ': the words below keep their place at feast ' + i + ' (' + top + ' against ' + top0 + '; the sentence ' + h + ')');
      await p.tap('#next'); await p.waitForTimeout(60);
    }
    await ctx.close();
  }
  // a mouse: moving over a bar reads it, leaving puts the line back; and the dark scheme changes the bars' grey and the page's ground
  const ctx = await b.newContext({ viewport: { width: 900, height: 900 }, colorScheme: 'dark' }); const p = await ctx.newPage(); await p.goto(PAGE);
  const box = await p.$eval('#pic', e => { const r = e.getBoundingClientRect(); return [r.left, r.top, r.width, r.height]; });
  await p.mouse.move(box[0] + box[2] * (8 + 14.5 * 19) / 360, box[1] + box[3] * 0.4);
  must((await p.$eval('#read', e => e.textContent)) === '11 Oct, twelve days after the feast: named 16 times in the list of 1792, 30 times in that of 1816.', 'a mouse over the bar twelve days on reads it');
  await p.mouse.move(5, 5); must((await p.$eval('#read', e => e.textContent)) === REST, 'the mouse leaving puts the line back');
  const dark = await p.evaluate(() => [getComputedStyle(document.body).backgroundColor, getComputedStyle(document.querySelector('path.b:not(.key)')).fill, getComputedStyle(document.querySelector('path.b.key')).fill]);
  must(dark[0] === 'rgb(26, 26, 25)' && dark[1] === 'rgb(92, 91, 86)' && dark[2] === 'rgb(57, 135, 229)' && (await p.evaluate(() => getComputedStyle(document.querySelector('path.b.later')).fill)) === 'rgb(217, 89, 38)', 'the dark scheme (' + dark.join('; ') + ')');
  await ctx.close(); await b.close();
  console.log('PAGE TEST: ' + n + ' assertions, ' + bad + ' failed');
  process.exit(bad ? 1 : 0);
})();
