/* shot-aloha.js PAGE [OUTDIR] -- drive the page as built, in a headless browser, and hold it against the core.
   Ends with "PAGE TEST: N assertions, M failed"; a test that stops counts as a failure and exits 2.
   A  at fourteen widths: no script error; nothing wider than the screen, with every fold open
   B  at every one of the 77 settings (three widths): the three sentences, the slider's label, the band, the strong dots, the line and
      the marks are the core's for that setting; the pressed button and the slider's range are right
   C  the three changing lines keep one height, and the lower picture one place, over all settings at each of the fourteen widths
   D  on a phone's first screen (390 by 660, less 48 for the site's line if it is not there) the bold sentence is in view
   E  real keys and real clicks: the arrow keys move the window by a year; a click on a mark of the lower picture chooses its window;
      a click on the upper picture brings the window's middle to the year clicked;
      changing the length keeps the window inside the record; "all of it" switches the slider off and on again
   F  with scripts off: the pictures and the words of the first setting are there, the controls have no box, a sentence says so
   G  a thumb that lands on the slider while scrolling changes nothing; a finger sliding along it moves the window
   H  the words that do not change are the pinned ones (pinned-words.json; PIN=yes writes them)
   I  light and dark: the ground is light or dark, the chosen years' line orange, a dot of the chosen years blue (read from pixels)
   J  on a slow phone (CPU x4) a step of the slider is redrawn within 250 ms; and left alone the page changes nothing by itself
      (my first figure was 150 ms; with the give-or-take added to the fit, on a machine whose load was 20, the first step after a
      change of length took 173 ms and the others 102 to 136, two frames of waiting included) */
const { chromium } = require('playwright');
const path = require('path'); const fs = require('fs'); const crypto = require('crypto');
const HERE = __dirname;
const core = require(path.join(HERE, 'core.js'));
core.init(JSON.parse(fs.readFileSync(path.join(HERE, 'data.json'), 'utf8')));
const PAGE = path.resolve(process.argv[2]); const OUT = process.argv[3] || path.join(HERE, 'shots');
const URL = 'file://' + PAGE;
let asserts = 0, fails = 0;
function must(cond, what) { asserts++; if (!cond) { fails++; console.log('FAILED: ' + what); } }
const ALL = []; for (const L of core.LENGTHS) for (const a of core.starts(L)) ALL.push([L, a]);
const WIDTHS = [320, 340, 360, 375, 390, 393, 412, 430, 480, 540, 600, 640, 768, 1024];
/* the core's pictures are strings; a browser writes the same elements back in its own spelling (<circle ...></circle>), so each of the core's strings is
   first put through a browser, in an element that is in no page, and the page's pictures are held against that */
const NORM = { win: {}, marks: {} };

async function read(p) { return await p.evaluate(() => {
  const g = id => document.getElementById(id); const s = g('sA'); const lw = g('win').querySelector('.lwin'), band = g('win').querySelector('.band');
  return { st: window.ALOHASTATE ? window.ALOHASTATE() : null, say: g('say').textContent, say2: g('say2').textContent, count: g('count').textContent, label: g('sA-l').textContent,
    win: g('win').innerHTML, marks: g('marks').innerHTML, dots: g('win').querySelectorAll('.c1 circle').length, nmarks: g('marks').querySelectorAll('circle.m').length,
    cur: Array.from(g('marks').querySelectorAll('circle.cur')).map(c => c.getAttribute('cx')), up: g('marks').querySelectorAll('circle.up').length, bars: g('marks').querySelectorAll('line.bar').length,
    line: lw ? ['x1', 'y1', 'x2', 'y2'].map(k => lw.getAttribute(k)) : null, band: band ? [band.getAttribute('x'), band.getAttribute('width')] : null,
    pressed: Array.from(g('pick').querySelectorAll('button')).filter(b => b.getAttribute('aria-pressed') === 'true').map(b => b.getAttribute('data-l')),
    max: s.max, min: s.min, value: s.value, disabled: s.disabled,
    h: ['say', 'say2', 'count'].map(id => g(id).getBoundingClientRect().height), stripTop: g('strip').getBoundingClientRect().top + window.scrollY, foot: g('foot').getBoundingClientRect().top + window.scrollY }; }); }
async function set(p, L, a) { await p.evaluate(({ L, a }) => {
  const st = window.ALOHASTATE();
  if (st.L !== L) Array.from(document.querySelectorAll('#pick button')).find(b => Number(b.getAttribute('data-l')) === L).click();
  if (L) { const s = document.getElementById('sA'); s.value = String(a); s.dispatchEvent(new Event('input', { bubbles: true })); } }, { L, a }); }
function check(r, L, a, label) {
  const st = core.state(L, a), w = core.sentence(st);
  must(r.st && r.st.L === L && (!L || r.st.a === a), label + ': the page is at this setting (' + JSON.stringify(r.st) + ')');
  must(r.say === w[0], label + ': the bold sentence is "' + w[0] + '" (it is "' + r.say + '")');
  must(r.say2 === w[1], label + ': the small sentence is the core\'s ("' + r.say2 + '")');
  must(r.count === core.count(L), label + ': the count is "' + core.count(L) + '" (it is "' + r.count + '")');
  must(r.label === core.label(L, a), label + ': the slider\'s label is "' + core.label(L, a) + '" (it is "' + r.label + '")');
  must(r.dots === st.n && String(st.n) === w[1].split(' ')[0], label + ': ' + st.n + ' strong dots, the number the sentence gives (' + r.dots + ')');
  must(r.win === NORM.win[L + ':' + st.a], label + ': the band, dots and line drawn are the core\'s');
  must(r.marks === NORM.marks[L + ':' + st.a], label + ': the marks drawn are the core\'s');
  must(r.nmarks === core.starts(L).length && r.cur.length === 1 && Math.abs(Number(r.cur[0]) - core.markX(L, a)) < 0.06, label + ': ' + core.starts(L).length + ' marks, one of them the chosen one, over the middle of its years');
  must(r.up === core.strip(L).filter(m => !m.clear).length && r.bars === core.starts(L).length, label + ': as many hollow marks as windows with no clear fall, and a bar for every mark');
  must(r.pressed.length === 1 && Number(r.pressed[0]) === L, label + ': one button is pressed, the right one (' + r.pressed + ')');
  must(L ? (!r.disabled && Number(r.max) === core.END - L && Number(r.min) === core.FIRST && Number(r.value) === a) : r.disabled, label + ': the slider runs from ' + core.FIRST + ' to ' + (core.END - L) + ' and stands at ' + a + ', or is off for the whole record (' + [r.min, r.max, r.value, r.disabled] + ')');
}

(async () => {
  let b;
  try {
    b = await chromium.launch(); fs.mkdirSync(OUT, { recursive: true });
    const src = fs.readFileSync(PAGE, 'utf8'); const byline = /class="noon-by"/.test(src);
    { const ctx = await b.newContext(); const p = await ctx.newPage(); await p.setContent('<svg id="s"></svg>');
      const raw = { win: {}, marks: {} }; for (const [L, a] of ALL) { raw.win[L + ':' + a] = core.picture(core.state(L, a)); raw.marks[L + ':' + a] = core.stripPicture(L, a); }
      const out = await p.evaluate(raw => { const res = { win: {}, marks: {} }; for (const k of ['win', 'marks']) for (const key in raw[k]) { const g = document.createElementNS('http://www.w3.org/2000/svg', 'g'); g.innerHTML = raw[k][key]; res[k][key] = g.innerHTML; } return res; }, raw);
      NORM.win = out.win; NORM.marks = out.marks; await ctx.close();
      must(Object.keys(NORM.win).length === ALL.length && new Set(Object.values(NORM.win)).size === ALL.length && new Set(Object.values(NORM.marks)).size === ALL.length, 'the core draws ' + ALL.length + ' different upper pictures and as many lower ones'); }

    /* A, B, C, D */
    for (const w of WIDTHS) {
      const ctx = await b.newContext({ viewport: { width: w, height: 660 }, deviceScaleFactor: 2 });
      const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(String(e))); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
      await p.goto(URL); await p.waitForTimeout(150); const Lb = 'width ' + w;
      const r0 = await read(p);
      check(r0, 10, 1999, Lb + ', as loaded');
      if (w === 390) {
        const end = await p.evaluate(() => document.getElementById('say').getBoundingClientRect().bottom); const budget = 660 - (byline ? 0 : 48);
        console.log('   first screen at 390: the bold sentence ends at ' + end.toFixed(1) + ' px; budget ' + budget); must(end <= budget, Lb + ': the bold sentence is on the first screen (' + end.toFixed(1) + ' of ' + budget + ')');
        await p.screenshot({ path: path.join(OUT, 'phone.png') });
      }
      const full = w === 320 || w === 390 || w === 1024; let moved = 0, grew = 0;
      for (const [L, a] of ALL) {
        await set(p, L, a); const r = await read(p);
        if (full) check(r, L, a, Lb + ', ' + (L || 'all') + ' from ' + a);
        else must(r.say === core.sentence(core.state(L, a))[0], Lb + ', ' + (L || 'all') + ' from ' + a + ': the bold sentence is the core\'s');
        if (r.h.some((v, i) => Math.abs(v - r0.h[i]) > 0.5)) grew++;
        if (Math.abs(r.stripTop - r0.stripTop) > 0.5 || Math.abs(r.foot - r0.foot) > 0.5) moved++;
      }
      must(grew === 0, Lb + ': the three changing lines keep their height at all ' + ALL.length + ' settings (changed in ' + grew + ')');
      must(moved === 0, Lb + ': the lower picture and the foot of the page stay where they are at all settings (moved in ' + moved + ')');
      must(errs.length === 0, Lb + ': no script error (' + errs.slice(0, 1).join('') + ')');
      const shut = await p.evaluate(() => Array.from(document.querySelectorAll('details')).map(d => d.open));
      must(shut.length === 5 && shut.every(v => !v), Lb + ': five folds, shut at load');
      await p.evaluate(() => document.querySelectorAll('details').forEach(d => { d.open = true; })); await p.waitForTimeout(80);
      const over = await p.evaluate(() => { let m = 0; const W = document.documentElement.clientWidth; document.querySelectorAll('body *').forEach(e => { if (e.closest('.scroll') && !e.classList.contains('scroll')) return; if (e.closest('svg')) return; const r = e.getBoundingClientRect(); if (r.width && r.right - W > m) m = r.right - W; }); return [m, document.documentElement.scrollWidth - W]; });
      must(over[0] <= 0.5 && over[1] <= 0, Lb + ': nothing reaches past the right edge with every fold open (' + over.map(v => v.toFixed(1)) + ')');
      if (w === 390) {
        must((await p.locator('#six tr').count()) === 7 && (await p.locator('#years tr').count()) === 38, Lb + ': the two tables have their rows (six stretches; thirty-seven years)');
        const links = await p.evaluate(() => Array.from(document.querySelectorAll('a[href]')).map(a => a.getAttribute('href')));
        const local = links.filter(h => !/^https?:/.test(h)); const missing = local.filter(h => !fs.existsSync(path.join(HERE, h)));
        must(local.length >= 5 && missing.length === 0, Lb + ': every link to a file finds its file (' + local.length + ' links; missing: ' + missing.join(' ') + ')');
        await p.screenshot({ path: path.join(OUT, 'phone-open.png'), fullPage: true });
      }
      await ctx.close();
    }

    /* E: real keys and clicks */
    {
      const ctx = await b.newContext({ viewport: { width: 390, height: 900 }, deviceScaleFactor: 2 });
      const p = await ctx.newPage(); await p.goto(URL); await p.waitForTimeout(150);
      await p.locator('#sA').focus(); await p.keyboard.press('ArrowRight'); let r = await read(p); check(r, 10, 2000, 'the right arrow key');
      await p.keyboard.press('ArrowLeft'); await p.keyboard.press('ArrowLeft'); r = await read(p); check(r, 10, 1998, 'the left arrow key, twice');
      await p.keyboard.press('End'); r = await read(p); check(r, 10, 2015, 'the End key');
      await p.keyboard.press('ArrowRight'); r = await read(p); check(r, 10, 2015, 'the right arrow at the last window');
      await p.locator('#pick button[data-l="5"]').click(); r = await read(p); check(r, 5, 2015, 'five years chosen: the window stays where it was');
      await p.locator('#sA').focus(); await p.keyboard.press('End'); r = await read(p); check(r, 5, 2020, 'the End key at five years');
      await p.locator('#pick button[data-l="10"]').click(); r = await read(p); check(r, 10, 2015, 'ten years chosen at the last five: the window is brought inside the record');
      await p.locator('#pick button[data-l="0"]').click(); r = await read(p); check(r, 0, 1989, 'all of it');
      await p.keyboard.press('Tab'); r = await read(p); check(r, 0, 1989, 'all of it, after a Tab');
      await p.locator('#pick button[data-l="20"]').click(); r = await read(p); check(r, 20, 2005, 'twenty years after all of it: the last window that fits');
      await p.locator('#pick button[data-l="5"]').click(); r = await read(p); check(r, 5, 2005, 'five years again: the window stays where it was');
      for (const L of [5, 10, 20]) {
        await p.locator('#pick button[data-l="' + L + '"]').click(); const s = core.starts(L);
        for (const a of [s[0], s[Math.floor(s.length / 2)], s[s.length - 1]]) {
          const bx = await p.locator('#strip').boundingBox(); const m = core.strip(L).find(q => q.a === a);
          await p.mouse.click(bx.x + core.markX(L, a) / core.STRIPVIEW[0] * bx.width, bx.y + bx.height * 0.5);
          r = await read(p); check(r, L, a, 'a click under or over the mark of ' + L + ' years from ' + a);
        }
        const bx = await p.locator('#strip').boundingBox(); const xa = core.markX(L, s[2]), xb = core.markX(L, s[3]);
        await p.mouse.click(bx.x + (xa + 0.3 * (xb - xa)) / core.STRIPVIEW[0] * bx.width, bx.y + 12); r = await read(p); check(r, L, s[2], 'a click between two marks, nearer the first (' + L + ' years)');
      }
      for (const [L, year, want] of [[10, 2010, 2005], [5, 2001.5, 1999], [20, 1990, 1989], [5, 2024.5, 2020]]) {
        await p.locator('#pick button[data-l="' + L + '"]').click(); await p.evaluate(() => window.scrollTo(0, 0)); const pb = await p.locator('#pic').boundingBox();
        const vx = 48 + (year - 1988) / 37.5 * (360 - 48 - 8); must(core.pick(L, vx) === want, 'the core brings a click at ' + year + ' to the ' + L + ' years from ' + want + ' (' + core.pick(L, vx) + ')');
        await p.mouse.click(pb.x + vx / core.VIEW[0] * pb.width, pb.y + pb.height * 0.5); r = await read(p); check(r, L, want, 'a click on the upper picture at ' + year + ', with ' + L + ' years chosen');
      }
      await p.locator('#pick button[data-l="0"]').click(); const bx = await p.locator('#strip').boundingBox(); await p.mouse.click(bx.x + bx.width * 0.3, bx.y + 20); r = await read(p); check(r, 0, 1989, 'a click on the lower picture when it shows the whole record');
      { const pb = await p.locator('#pic').boundingBox(); await p.mouse.click(pb.x + pb.width * 0.4, pb.y + pb.height * 0.5); r = await read(p); check(r, 0, 1989, 'a click on the upper picture when it shows the whole record'); }
      await ctx.close();
    }

    /* F: scripts off */
    {
      const ctx = await b.newContext({ viewport: { width: 390, height: 760 }, javaScriptEnabled: false });
      const p = await ctx.newPage(); await p.goto(URL);
      const st = core.state(10, 1999), w = core.sentence(st);
      const q = async (sel, f) => await p.locator(sel).evaluateAll(f);
      must((await p.locator('#frame .c0 circle').count()) === JSON.parse(fs.readFileSync(path.join(HERE, 'data.json'), 'utf8')).y.length, 'no script: every cruise has its dot');
      must((await p.locator('#win .c1 circle').count()) === st.n && (await p.locator('#marks circle.m').count()) === core.starts(10).length, 'no script: the first setting\'s strong dots and marks are there');
      must((await p.locator('#say').textContent()) === w[0] && (await p.locator('#say2').textContent()) === w[1] && (await p.locator('#count').textContent()) === core.count(10), 'no script: the three sentences are the core\'s for the first setting');
      must((await p.locator('#pick').boundingBox()) === null && (await p.locator('#sA').boundingBox()) === null, 'no script: the buttons and the slider have no box');
      must(/The buttons and the slider need JavaScript/.test(await p.locator('body').innerText()), 'no script: a sentence says what needs JavaScript');
      must(!/Tap a mark/.test(await p.locator('body').innerText()), 'no script: nothing asks for a tap');
      await ctx.close();
    }

    /* G: a scrolling thumb, a sliding finger, a tapping finger */
    {
      const ctx = await b.newContext({ viewport: { width: 390, height: 660 }, deviceScaleFactor: 2, hasTouch: true, isMobile: true });
      const p = await ctx.newPage(); await p.goto(URL); await p.waitForTimeout(150);
      const cdp = await ctx.newCDPSession(p);
      for (const [sel, fx, name] of [['#sA', 0.8, 'the slider'], ['#strip', 0.7, 'the lower picture'], ['#pick button[data-l="20"]', 0.5, 'a button'], ['#pic', 0.6, 'the upper picture']]) {
        await p.evaluate(s => document.querySelector(s).scrollIntoView({ block: 'center' }), sel); await p.waitForTimeout(150);
        const before = await read(p), y0 = await p.evaluate(() => window.scrollY);
        const bx = await p.locator(sel).boundingBox(); const x = bx.x + bx.width * fx, y = bx.y + bx.height / 2;
        await cdp.send('Input.dispatchTouchEvent', { type: 'touchStart', touchPoints: [{ x, y }] });
        for (let k = 1; k <= 8; k++) { await cdp.send('Input.dispatchTouchEvent', { type: 'touchMove', touchPoints: [{ x: x + k, y: y - 22 * k }] }); await p.waitForTimeout(16); }
        await cdp.send('Input.dispatchTouchEvent', { type: 'touchEnd', touchPoints: [] }); await p.waitForTimeout(350);
        const after = await read(p), y1 = await p.evaluate(() => window.scrollY);
        must(y1 !== y0, 'thumb on ' + name + ': the page scrolled under the thumb (' + y0 + ' to ' + y1 + ')');
        must(after.st.L === before.st.L && after.st.a === before.st.a && after.say === before.say && after.win === before.win && after.marks === before.marks && after.value === before.value,
          'thumb on ' + name + ': a scrolling thumb changes nothing (' + JSON.stringify(before.st) + ' then ' + JSON.stringify(after.st) + ', slider ' + before.value + ' then ' + after.value + ')');
      }
      await p.evaluate(() => document.getElementById('sA').scrollIntoView({ block: 'center' })); await p.waitForTimeout(150);
      let bx = await p.locator('#sA').boundingBox(); let y = bx.y + bx.height / 2; const before = await read(p);
      await cdp.send('Input.dispatchTouchEvent', { type: 'touchStart', touchPoints: [{ x: bx.x + bx.width * 0.35, y }] });
      for (let k = 1; k <= 8; k++) { await cdp.send('Input.dispatchTouchEvent', { type: 'touchMove', touchPoints: [{ x: bx.x + bx.width * (0.35 + 0.05 * k), y }] }); await p.waitForTimeout(16); }
      await cdp.send('Input.dispatchTouchEvent', { type: 'touchEnd', touchPoints: [] }); await p.waitForTimeout(200);
      let after = await read(p);
      must(after.st.a > before.st.a, 'a finger sliding along the slider moves the window (' + before.st.a + ' to ' + after.st.a + ')'); check(after, 10, after.st.a, 'after the sliding finger');
      await p.evaluate(() => document.getElementById('strip').scrollIntoView({ block: 'center' })); await p.waitForTimeout(150);
      await p.evaluate(() => document.getElementById('pick').scrollIntoView({ block: 'center' })); await p.waitForTimeout(150);
      { const bb = await p.locator('#pick button[data-l="5"]').boundingBox(); await p.touchscreen.tap(bb.x + bb.width / 2, bb.y + bb.height / 2); await p.waitForTimeout(150); }
      must((await read(p)).st.L === 5, 'a finger\'s tap on the button for five years chooses five years');
      await p.evaluate(() => document.getElementById('strip').scrollIntoView({ block: 'center' })); await p.waitForTimeout(150);
      bx = await p.locator('#strip').boundingBox(); await p.touchscreen.tap(bx.x + core.markX(5, 2007) / core.STRIPVIEW[0] * bx.width, bx.y + bx.height * 0.4); await p.waitForTimeout(150);
      after = await read(p); check(after, 5, 2007, 'a finger\'s tap on the mark of five years from 2007');
      await ctx.close();
    }

    /* H: pinned words */
    {
      const ctx = await b.newContext({ viewport: { width: 390, height: 760 } });
      const p = await ctx.newPage(); await p.goto(URL);
      const words = await p.evaluate(() => {
        const norm = t => t.replace(/\s+/g, ' ').trim();
        const out = { title: document.title, description: document.querySelector('meta[name=description]').getAttribute('content'), picture: norm(document.querySelector('#pic-t').textContent), strip: norm(document.querySelector('#strip-t').textContent),
          group: document.getElementById('pick').getAttribute('aria-label') };
        const skip = new Set(['say', 'say2', 'count', 'sA-l']); let i = 0;
        document.querySelectorAll('h1, p, summary, th, td, li, label, button, noscript').forEach(el => { if (skip.has(el.id) || el.classList.contains('noon-by') || el.closest('.noon-by')) return; out['t' + (i++) + ' ' + el.tagName.toLowerCase() + (el.id ? '#' + el.id : '')] = norm(el.textContent); });
        return out; });
      const pinFile = path.join(HERE, 'pinned-words.json');
      if (process.env.PIN === 'yes') { fs.writeFileSync(pinFile, JSON.stringify(words, null, 1)); console.log('   pinned ' + Object.keys(words).length + ' pieces of text'); }
      const pinned = fs.existsSync(pinFile) ? JSON.parse(fs.readFileSync(pinFile, 'utf8')) : {};
      const keys = new Set([...Object.keys(words), ...Object.keys(pinned)]); const diff = [...keys].filter(k => words[k] !== pinned[k]);
      must(diff.length === 0 && Object.keys(pinned).length > 40, 'the unchanging words are the pinned ones (' + Object.keys(pinned).length + ' pieces; different: ' + diff.slice(0, 4).join(' | ') + ')');
      must(/Written by Noon, an instance of Claude \(an AI model made by Anthropic\); reviewed by no person\.$/.test(words.description), 'the description ends with who wrote the page and that no person reviewed it');
      console.log('   words: sha256 ' + crypto.createHash('sha256').update(JSON.stringify(words)).digest('hex').slice(0, 16));
      await ctx.close();
    }

    /* I: light and dark, from pixels */
    for (const scheme of ['light', 'dark']) {
      const ctx = await b.newContext({ viewport: { width: 390, height: 660 }, deviceScaleFactor: 1, colorScheme: scheme });
      const p = await ctx.newPage(); await p.goto(URL); await p.waitForTimeout(150);
      await set(p, 20, 1995); const st = core.state(20, 1995);
      const pos = await p.evaluate(({ st, V }) => { const r = document.getElementById('pic').getBoundingClientRect(); const lw = document.querySelector('#win .lwin'); const c = document.querySelector('#win .c1 circle');
        const f = (x, y) => [r.left + x / V[0] * r.width, r.top + y / V[1] * r.height];
        return { line: f((Number(lw.getAttribute('x1')) + Number(lw.getAttribute('x2'))) / 2, (Number(lw.getAttribute('y1')) + Number(lw.getAttribute('y2'))) / 2), dot: f(Number(c.getAttribute('cx')), Number(c.getAttribute('cy'))), ground: [r.left + 4, r.top + 2] }; }, { st, V: core.VIEW });
      const shot = await p.screenshot({ path: path.join(OUT, scheme + '.png') });
      const pix = await p.evaluate(async ({ data, pts }) => { const img = new Image(); img.src = 'data:image/png;base64,' + data; await img.decode(); const c = document.createElement('canvas'); c.width = img.width; c.height = img.height; const g = c.getContext('2d'); g.drawImage(img, 0, 0);
        return pts.map(([x, y]) => Array.from(g.getImageData(Math.round(x), Math.round(y), 1, 1).data).slice(0, 3)); }, { data: shot.toString('base64'), pts: [pos.line, pos.dot, pos.ground] });
      const lum = c => 0.3 * c[0] + 0.59 * c[1] + 0.11 * c[2];
      must(pix[0][0] > 180 && pix[0][2] < 110, scheme + ': the line of the chosen years is orange (' + pix[0] + ')');
      must(pix[1][2] > 150 && pix[1][0] < 120, scheme + ': a dot of the chosen years is blue (' + pix[1] + ')');
      must(scheme === 'light' ? lum(pix[2]) > 200 : lum(pix[2]) < 60, scheme + ': the ground is ' + scheme + ' (' + pix[2] + ')');
      await ctx.close();
    }

    /* J: a slow phone; and a page left alone */
    {
      const ctx = await b.newContext({ viewport: { width: 390, height: 660 }, deviceScaleFactor: 2 });
      const p = await ctx.newPage(); await p.goto(URL); await p.waitForTimeout(300);
      const idle = await p.evaluate(async () => { let n = 0; const o = new MutationObserver(m => { n += m.length; }); o.observe(document.documentElement, { subtree: true, childList: true, attributes: true, characterData: true }); await new Promise(r => setTimeout(r, 1500)); o.disconnect(); return n; });
      must(idle === 0, 'left alone for a second and a half, the page changes nothing by itself (' + idle + ' changes)');
      const cdp = await ctx.newCDPSession(p); await cdp.send('Emulation.setCPUThrottlingRate', { rate: 4 });
      const t = await p.evaluate(async () => { const out = []; const s = document.getElementById('sA');
        for (const L of ['20', '5']) { document.querySelector('#pick button[data-l="' + L + '"]').click();
          for (const v of ['1990', '1996', '2003', '2001']) { const t0 = performance.now(); s.value = v; s.dispatchEvent(new Event('input', { bubbles: true })); await new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r))); out.push(performance.now() - t0); } }
        return out; });
      console.log('   slow phone (CPU x4): a step of the slider ' + t.map(v => v.toFixed(0)).join(', ') + ' ms (each with two frames of waiting)');
      must(Math.max(...t) < 250, 'slow phone: a step of the slider is redrawn within 250 ms (' + Math.max(...t).toFixed(0) + ')');
      await ctx.close();
    }
  } catch (e) {
    fails++; console.log('STOPPED: ' + String(e && e.stack || e).split('\n').slice(0, 3).join(' | '));
    console.log('PAGE TEST: ' + asserts + ' assertions, ' + fails + ' failed (the test stopped)');
    if (b) await b.close(); process.exit(2);
  }
  await b.close();
  console.log('PAGE TEST: ' + asserts + ' assertions, ' + fails + ' failed');
  process.exit(fails ? 1 : 0);
})();
