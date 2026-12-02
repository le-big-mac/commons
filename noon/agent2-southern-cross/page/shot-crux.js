/* shot-crux.js PAGE DATA.json [OUTDIR] -- drive the page as built, in a headless browser, and hold it against the core and the data.
   Ends with "PAGE TEST: N assertions, M failed"; a test that stops counts as a failure and exits 2.
   A  at fourteen widths: no script error; nothing wider than the screen with every fold open; from 360 wide the table of figures needs no sideways
      scroll; every button inside the screen; the two changing lines keep one height and the foot of the page one place over every flag
   B  at 390 wide, at every flag: the two sentences, the picture and the pressed button are the core's
   C  on a phone's first screen (390 by 660, less 48 for the site's line if it is not there) the bold sentence is in view
   D  real keys, clicks and a finger: Enter on a focused button presses it; the pressed button pressed again changes nothing; a tap presses
   E  with scripts off: the picture and words of the opening flag are there, the buttons have no box, a sentence says so
   G  the words that do not change are the pinned ones (pinned-words.json; PIN=yes writes them)
   H  light and dark: the page's ground is light or dark; the picture's ground is the same night blue in both, and a star of the flag is white
      at its centre (read from pixels)
   I  left alone the page changes nothing by itself */
const { chromium } = require('playwright');
const path = require('path'); const fs = require('fs');
const HERE = __dirname; const PAGE = path.resolve(process.argv[2]); const DATA = JSON.parse(fs.readFileSync(process.argv[3], 'utf8'));
const core = require(path.join(HERE, 'core.js')).init(DATA); const OUT = process.argv[4] || path.join(HERE, 'shots'); const URL = 'file://' + PAGE;
const N = core.count(); const N0 = DATA.flags.findIndex(f => f[0] === 'Samoa');
let asserts = 0, fails = 0;
function must(cond, what) { asserts++; if (!cond) { fails++; if (fails <= 40) console.log('FAILED: ' + what); } }
const WIDTHS = [320, 340, 360, 375, 390, 393, 412, 430, 480, 540, 600, 640, 768, 1024]; const NORM = {};
async function read(p) { return await p.evaluate(() => { const g = id => document.getElementById(id);
  return { st: window.CRUXSTATE ? window.CRUXSTATE() : null, say: g('say').textContent, note: g('say2').textContent, scene: g('scene').innerHTML,
    pressed: Array.from(g('pick').querySelectorAll('button[data-i]')).filter(b => b.getAttribute('aria-pressed') === 'true').map(b => Number(b.getAttribute('data-i'))) }; }); }
function check(r, i, label) { const w = core.words(i);
  must(r.st && r.st.idx === i, label + ': the page is at this flag (' + JSON.stringify(r.st) + ')');
  must(r.say === w[0], label + ': the bold sentence is "' + w[0] + '" (it is "' + r.say + '")');
  must(r.note === w[1], label + ': the note is the core\'s ("' + r.note + '")');
  must(r.scene === NORM[i], label + ': the picture drawn is the core\'s');
  must(r.pressed.length === 1 && r.pressed[0] === i, label + ': one button is pressed, the right one (' + r.pressed + ')'); }
(async () => {
  let b;
  try {
    b = await chromium.launch(); fs.mkdirSync(OUT, { recursive: true });
    const src = fs.readFileSync(PAGE, 'utf8'); const byline = /class="noon-by"/.test(src);
    const ctx0 = await b.newContext(); const p0 = await ctx0.newPage(); await p0.setContent('<svg id="s"></svg>');           /* the core's pictures as a browser writes them back */
    for (let i = 0; i < N; i++) NORM[i] = await p0.evaluate(raw => { const g = document.createElementNS('http://www.w3.org/2000/svg', 'g'); g.innerHTML = raw; return g.innerHTML; }, core.scene(i));
    await ctx0.close(); must(new Set(Object.values(NORM)).size === N, 'the core draws ' + N + ' different pictures');
    /* A, B, C */
    for (const w of WIDTHS) {
      const ctx = await b.newContext({ viewport: { width: w, height: 660 }, deviceScaleFactor: 2 });
      const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(String(e))); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
      await p.goto(URL); await p.waitForTimeout(150); const Lb = 'width ' + w;
      check(await read(p), N0, Lb + ', as loaded');
      const first = await p.evaluate(() => document.getElementById('say').getBoundingClientRect().bottom);
      if (w === 390) { const budget = byline ? 660 : 612; console.log('   first screen at 390: the bold sentence ends at ' + first.toFixed(1) + ' px; budget ' + budget); must(first <= budget, Lb + ': the bold sentence is on the first screen (' + first.toFixed(1) + ' of ' + budget + ')'); await p.screenshot({ path: path.join(OUT, 'phone-first.png') }); }
      const btn = await p.evaluate(() => Array.from(document.querySelectorAll('#pick button')).map(x => { const r = x.getBoundingClientRect(); return [r.left, r.right, r.height]; }));
      must(btn.length === N && btn.every(r => r[0] >= 0 && r[1] <= w + 0.5 && r[2] >= 43.5), Lb + ': the ' + N + ' buttons lie inside the screen and are 44 px high (' + JSON.stringify(btn.map(r => r.map(Math.round))) + ')');
      const hs = [];
      for (let i = 0; i < N; i++) { await p.locator('#pick button[data-i="' + i + '"]').click(); const r = await read(p); if (w === 390) check(r, i, 'flag ' + core.label(i)); else must(r.st.idx === i && r.say === core.words(i)[0], Lb + ': flag ' + i + ' shows its sentence');
        hs.push(await p.evaluate(() => [document.getElementById('say').getBoundingClientRect().height, document.getElementById('say2').getBoundingClientRect().height, document.getElementById('foot').getBoundingClientRect().top + window.scrollY])); }
      must(hs.every(h => Math.abs(h[0] - hs[0][0]) < 0.5 && Math.abs(h[1] - hs[0][1]) < 0.5 && Math.abs(h[2] - hs[0][2]) < 0.5), Lb + ': the changing lines keep one height and the foot one place over every flag (' + JSON.stringify(hs.map(h => h.map(Math.round))) + ')');
      await p.evaluate(() => document.querySelectorAll('details').forEach(d => { d.open = true; })); await p.waitForTimeout(80);
      const wide = await p.evaluate(() => { const out = []; const W = document.documentElement.clientWidth; document.querySelectorAll('body *').forEach(e => { const r = e.getBoundingClientRect(); if (r.width > 0 && r.right > W + 0.5 && !e.closest('.scroll')) out.push(e.tagName + ' ' + Math.round(r.right)); }); return [document.documentElement.scrollWidth, W, out.slice(0, 4)]; });
      must(wide[0] <= wide[1] && wide[2].length === 0, Lb + ': nothing is wider than the screen with every fold open (' + JSON.stringify(wide) + ')');
      const tb = await p.evaluate(() => { const e = document.querySelector('.scroll'); return [e.scrollWidth, e.clientWidth]; });
      must(w < 360 || tb[0] <= tb[1], Lb + ': the table of figures fits its place without a sideways scroll (' + tb + ')');
      if (w === 390) await p.screenshot({ path: path.join(OUT, 'phone-open.png'), fullPage: true });
      must(errs.length === 0, Lb + ': no script error (' + errs.join(' ;; ').slice(0, 200) + ')'); await ctx.close();
    }
    /* D */
    { const ctx = await b.newContext({ viewport: { width: 390, height: 900 }, hasTouch: true }); const p = await ctx.newPage(); await p.goto(URL); await p.waitForTimeout(150);
      await p.locator('#pick button[data-i="0"]').focus(); await p.keyboard.press('Enter'); check(await read(p), 0, 'Enter on the first button');
      await p.locator('#pick button[data-i="0"]').click(); check(await read(p), 0, 'the pressed button pressed again');
      await p.keyboard.press('Tab'); await p.keyboard.press('Space'); check(await read(p), 1, 'Tab to the next button and Space');
      const bx = await p.locator('#pick button[data-i="' + (N - 2) + '"]').boundingBox(); await p.touchscreen.tap(bx.x + bx.width / 2, bx.y + bx.height / 2); await p.waitForTimeout(150); check(await read(p), N - 2, 'a finger\'s tap on a button');
      const pb = await p.locator('#pic').boundingBox(); await p.touchscreen.tap(pb.x + pb.width / 2, pb.y + pb.height / 2); await p.waitForTimeout(150); check(await read(p), N - 2, 'a tap on the picture changes nothing');
      await ctx.close(); }
    /* E */
    { const ctx = await b.newContext({ viewport: { width: 390, height: 760 }, javaScriptEnabled: false }); const p = await ctx.newPage(); await p.goto(URL); const w = core.words(N0);
      must((await p.locator('#say').textContent()) === w[0] && (await p.locator('#say2').textContent()) === w[1], 'no script: the opening flag\'s two sentences are there');
      must((await p.locator('#scene .star').count()) === 5 && (await p.locator('#scene .ring').count()) === 5, 'no script: the picture is there, five rings and five stars');
      must((await p.locator('#pick').boundingBox()) === null, 'no script: the buttons have no box');
      must((await p.locator('noscript p').count()) === 1 || /The buttons need JavaScript/.test(await p.content()), 'no script: a sentence says that the buttons need it');
      await ctx.close(); }
    /* G */
    { const ctx = await b.newContext({ viewport: { width: 390, height: 760 } }); const p = await ctx.newPage(); await p.goto(URL); await p.waitForTimeout(100);
      const words = await p.evaluate(() => { const t = id => (document.getElementById(id) || { textContent: '' }).textContent.replace(/\s+/g, ' ').trim(); const o = { title: document.title, h1: document.querySelector('h1').textContent, description: document.querySelector('meta[name=description]').getAttribute('content'), lead: t('lead'), picture: t('pic-t'), foot: t('foot'), buttons: Array.from(document.querySelectorAll('#pick button')).map(x => x.textContent).join(' | '), group: document.getElementById('pick').getAttribute('aria-label') };
        let k = 0; document.querySelectorAll('body > p:not(#lead):not(.say):not(.say2):not(#foot):not(.who):not(.noon-by), body > ul, details').forEach(e => { o['part' + (k++)] = e.textContent.replace(/\s+/g, ' ').trim(); }); return o; });
      const pf = path.join(HERE, 'pinned-words.json');
      if (process.env.PIN === 'yes') { fs.writeFileSync(pf, JSON.stringify(words, null, 1)); console.log('   pinned ' + Object.keys(words).length + ' pieces of unchanging words'); }
      const pinned = fs.existsSync(pf) ? JSON.parse(fs.readFileSync(pf, 'utf8')) : {}; const diff = Object.keys(Object.assign({}, pinned, words)).filter(k => pinned[k] !== words[k]);
      must(diff.length === 0 && Object.keys(words).length >= 12, 'the unchanging words are the pinned ones (' + Object.keys(words).length + ' pieces; different: ' + diff.join(', ') + ')'); await ctx.close(); }
    /* H */
    for (const scheme of ['light', 'dark']) { const ctx = await b.newContext({ viewport: { width: 390, height: 760 }, colorScheme: scheme, deviceScaleFactor: 1 }); const p = await ctx.newPage(); await p.goto(URL); await p.waitForTimeout(150);
      const pos = await p.evaluate(({ W, X0, Y0, U }) => { const r = document.getElementById('pic').getBoundingClientRect(); const k = r.width / W; return { ground: [r.left + 6, r.bottom + 6], night: [r.left + 12, r.top + 12], star: [r.left + X0 * k, r.top + (Y0 - U) * k] }; }, { W: core.W, X0: core.X0, Y0: core.Y0, U: core.UNIT });
      const shot = await p.screenshot({ clip: { x: 0, y: 0, width: 390, height: 760 } }); const px = await p.evaluate(async ({ b64, pts }) => { const img = new Image(); img.src = 'data:image/png;base64,' + b64; await img.decode(); const c = document.createElement('canvas'); c.width = img.width; c.height = img.height; const x = c.getContext('2d'); x.drawImage(img, 0, 0); return pts.map(q => Array.from(x.getImageData(Math.round(q[0]), Math.round(q[1]), 1, 1).data).slice(0, 3)); }, { b64: shot.toString('base64'), pts: [pos.ground, pos.night, pos.star] });
      const lum = v => 0.2126 * v[0] + 0.7152 * v[1] + 0.0722 * v[2];
      must(scheme === 'light' ? lum(px[0]) > 200 : lum(px[0]) < 60, scheme + ': the page\'s ground is ' + scheme + ' (' + px[0] + ')');
      must(px[1][0] === 13 && px[1][1] === 27 && px[1][2] === 58, scheme + ': the picture\'s ground is the night blue (' + px[1] + ')');
      must(lum(px[2]) > 240, scheme + ': the top star of the flag is white at its centre (' + px[2] + ')'); await ctx.close(); }
    /* I */
    { const ctx = await b.newContext({ viewport: { width: 390, height: 760 } }); const p = await ctx.newPage(); await p.goto(URL); await p.waitForTimeout(150); const a = await read(p); await p.waitForTimeout(700); const c = await read(p);
      must(JSON.stringify(a) === JSON.stringify(c), 'left alone the page changes nothing by itself'); await ctx.close(); }
    await b.close();
    console.log('PAGE TEST: ' + asserts + ' assertions, ' + fails + ' failed'); process.exit(fails ? 1 : 0);
  } catch (e) { console.log('STOPPED: ' + String(e).slice(0, 300)); console.log('PAGE TEST: ' + asserts + ' assertions, ' + (fails + 1) + ' failed (the test stopped)'); if (b) await b.close(); process.exit(2); }
})();
