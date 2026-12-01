/* shot-nights.js PAGE DATA.json [OUTDIR] -- drive the page as built, in a headless browser, and hold it against the core and the data.
   Ends with "PAGE TEST: N assertions, M failed"; a test that stops counts as a failure and exits 2.
   A  at fourteen widths: no script error; nothing wider than the screen with every fold open; the two changing lines keep one height and the
      foot of the page one place over every painting of every group
   B  at 390 wide, at every painting of every group: the two sentences, the line under the picture, the picture, the link, the slider and
      the pressed button are the core's
   C  on a phone's first screen (390 by 660, less 48 for the site's line if it is not there) the bold sentence is in view
   D  real keys and clicks: the arrow keys and the two step buttons move one painting; a group's button keeps the period and the place in
      its row; a click on a stripe chooses that painting
   E  with scripts off: the picture and words of the first painting are there, the controls have no box, a sentence says so
   F  a thumb that lands on the slider, a button or the picture while scrolling changes nothing; a finger sliding along the slider moves along
      the rows; a finger's tap on a stripe chooses it
   G  the words that do not change are the pinned ones (pinned-words.json; PIN=yes writes them)
   H  light and dark: the ground is light or dark, and the first stripe of the first row shows the colour the data give it (read from pixels)
   I  left alone the page changes nothing by itself; on a slow phone (CPU x4) a step of the slider is redrawn within 250 ms */
const { chromium } = require('playwright');
const path = require('path'); const fs = require('fs'); const crypto = require('crypto');
const HERE = __dirname; const PAGE = path.resolve(process.argv[2]); const DATA = JSON.parse(fs.readFileSync(process.argv[3], 'utf8'));
const core = require(path.join(HERE, 'core.js')).init(DATA); const OUT = process.argv[4] || path.join(HERE, 'shots'); const URL = 'file://' + PAGE;
let asserts = 0, fails = 0;
function must(cond, what) { asserts++; if (!cond) { fails++; if (fails <= 40) console.log('FAILED: ' + what); } }
const WIDTHS = [320, 340, 360, 375, 390, 393, 412, 430, 480, 540, 600, 640, 768, 1024];
const GROUPS = core.GROUPS.filter(g => core.count(g) > 0); const TOTAL = GROUPS.reduce((s, g) => s + core.count(g), 0); const NORM = {}, NORMG = {};
function fnv(s) { let h = 0x811c9dc5; for (let i = 0; i < s.length; i++) { h ^= s.charCodeAt(i); h = Math.imul(h, 0x01000193) >>> 0; } return h + ':' + s.length; }   /* a picture's fingerprint: the page's is compared with the core's */
async function read(p) { return await p.evaluate(() => { const g = id => document.getElementById(id); const s = g('sN');
  const fnv = s => { let h = 0x811c9dc5; for (let i = 0; i < s.length; i++) { h ^= s.charCodeAt(i); h = Math.imul(h, 0x01000193) >>> 0; } return h + ':' + s.length; };
  return { st: window.NIGHTSSTATE ? window.NIGHTSSTATE() : null, say: g('say').textContent, note: g('say2').textContent, cap: g('capg').textContent, scene: fnv(g('scene').innerHTML), mark: g('mark').innerHTML, link: g('see').getAttribute('href'), value: s.value, max: s.max,
    pressed: Array.from(g('pick').querySelectorAll('button[data-g]')).filter(b => b.getAttribute('aria-pressed') === 'true').map(b => b.getAttribute('data-g')) }; }); }
async function set(p, g, idx) { await p.evaluate(({ g, idx }) => { if (window.NIGHTSSTATE().g !== g) document.querySelector('#pick button[data-g="' + g + '"]').click();
  const s = document.getElementById('sN'); s.value = String(idx); s.dispatchEvent(new Event('input', { bubbles: true })); }, { g, idx }); }
function check(r, g, idx, label, withScene) { const w = core.words(g, idx);
  must(r.st && r.st.g === g && r.st.idx === idx, label + ': the page is at this painting (' + JSON.stringify(r.st) + ')');
  must(r.say === w[0], label + ': the bold sentence is "' + w[0] + '" (it is "' + r.say + '")');
  must(r.note === w[1], label + ': the note is the core\'s ("' + r.note + '")');
  must(r.link === core.link(g, idx), label + ': the link is the painting\'s (' + r.link + ')');
  must(r.cap === core.caption(g), label + ': the line under the picture is the group\'s ("' + r.cap + '")');
  if (withScene) must(r.scene === NORMG[g] && r.mark === NORM[g + ':' + idx], label + ': the picture drawn is the core\'s, with the mark on this painting');
  must(Number(r.value) === idx && Number(r.max) === core.count(g) - 1, label + ': the slider stands at ' + idx + ' of ' + (core.count(g) - 1) + ' (' + r.value + ' of ' + r.max + ')');
  must(r.pressed.length === 1 && r.pressed[0] === g, label + ': one group is pressed, the right one (' + r.pressed + ')'); }

(async () => {
  let b;
  try {
    b = await chromium.launch(); fs.mkdirSync(OUT, { recursive: true });
    const src = fs.readFileSync(PAGE, 'utf8'); const byline = /class="noon-by"/.test(src);
    /* the core's pictures as a browser writes them back: the whole picture for the first painting of each group, and every painting's mark */
    const ctx0 = await b.newContext(); const p0 = await ctx0.newPage(); await p0.setContent('<svg id="s"></svg>');
    const norm = async raw => await p0.evaluate(raw => { const res = {}; for (const k in raw) { const g = document.createElementNS('http://www.w3.org/2000/svg', 'g'); g.innerHTML = raw[k]; res[k] = g.innerHTML; } return res; }, raw);
    for (const g of GROUPS) { const raw = {}; const n = core.count(g); for (let i = 0; i < n; i++) raw[g + ':' + i] = core.mark(g, i); Object.assign(NORM, await norm(raw)); NORMG[g] = fnv((await norm({ s: core.stripes(g) })).s);
      must(core.picture(g, 0) === core.stripes(g) + core.mark(g, 0), 'the core\'s picture of the ' + g + ' is its stripes and its mark'); }
    await ctx0.close(); must(Object.keys(NORM).length === TOTAL, 'the core draws a mark for each of ' + TOTAL + ' paintings');

    /* A, B, C */
    for (const w of WIDTHS) {
      const ctx = await b.newContext({ viewport: { width: w, height: 660 }, deviceScaleFactor: 2 });
      const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(String(e))); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
      await p.goto(URL); await p.waitForTimeout(150); const Lb = 'width ' + w;
      check(await read(p), 'night', 0, Lb + ', as loaded', true);
      if (w === 390) { const end = await p.evaluate(() => document.getElementById('say').getBoundingClientRect().bottom); const budget = 660 - (byline ? 0 : 48);
        console.log('   first screen at 390: the bold sentence ends at ' + end.toFixed(1) + ' px; budget ' + budget); must(end <= budget, Lb + ': the bold sentence is on the first screen (' + end.toFixed(1) + ' of ' + budget + ')');
        await p.screenshot({ path: path.join(OUT, 'phone.png') });
        for (const g of GROUPS) for (let i = 0; i < core.count(g); i++) { await set(p, g, i); check(await read(p), g, i, Lb + ', ' + g + ' ' + i, true); }
        await set(p, 'night', 0); }
      const moved = await p.evaluate(() => { const g = id => document.getElementById(id); const s = g('sN'); const h0 = [g('say').getBoundingClientRect().height, g('say2').getBoundingClientRect().height, g('cap').getBoundingClientRect().height, g('foot').getBoundingClientRect().top + window.scrollY]; let bad = 0, n = 0;
        for (const bt of Array.from(document.querySelectorAll('#pick button[data-g]'))) { bt.click(); for (let k = 0; k <= Number(s.max); k++) { s.value = k; s.dispatchEvent(new Event('input', { bubbles: true })); n++;
          const h = [g('say').getBoundingClientRect().height, g('say2').getBoundingClientRect().height, g('cap').getBoundingClientRect().height, g('foot').getBoundingClientRect().top + window.scrollY]; if (h.some((v, i) => Math.abs(v - h0[i]) > 0.5)) bad++; } } return [bad, n]; });
      must(moved[0] === 0 && moved[1] === TOTAL, Lb + ': the three changing lines keep their height and the foot its place at all ' + moved[1] + ' paintings (changed at ' + moved[0] + ')');
      must(errs.length === 0, Lb + ': no script error (' + errs.slice(0, 1).join('') + ')');
      const shut = await p.evaluate(() => Array.from(document.querySelectorAll('details')).map(d => d.open)); must(shut.length >= 3 && shut.every(v => !v), Lb + ': the folds are shut at load (' + shut.length + ')');
      await p.evaluate(() => document.querySelectorAll('details').forEach(d => { d.open = true; })); await p.waitForTimeout(80);
      const over = await p.evaluate(() => { let m = 0; const W = document.documentElement.clientWidth; document.querySelectorAll('body *').forEach(e => { if (e.closest('.scroll') && !e.classList.contains('scroll')) return; if (e.closest('svg')) return; const r = e.getBoundingClientRect(); if (r.width && r.right - W > m) m = r.right - W; }); return [m, document.documentElement.scrollWidth - W]; });
      must(over[0] <= 0.5 && over[1] <= 0, Lb + ': nothing reaches past the right edge with every fold open (' + over.map(v => v.toFixed(1)) + ')');
      if (w === 390) { const links = await p.evaluate(() => Array.from(document.querySelectorAll('a[href]')).map(a => a.getAttribute('href'))); const local = links.filter(h => !/^https?:/.test(h)); const missing = local.filter(h => !fs.existsSync(path.join(path.dirname(PAGE), h)));
        must(local.length >= 1 && missing.length === 0, Lb + ': every link to a file finds its file (' + local.length + ' links; missing: ' + missing.join(' ') + ')');
        await p.screenshot({ path: path.join(OUT, 'phone-open.png'), fullPage: true }); }
      await ctx.close();
    }

    /* D */
    { const ctx = await b.newContext({ viewport: { width: 390, height: 900 }, deviceScaleFactor: 2 }); const p = await ctx.newPage(); await p.goto(URL); await p.waitForTimeout(150); const nN = core.count('night');
      await p.locator('#sN').focus(); await p.keyboard.press('ArrowLeft'); check(await read(p), 'night', 0, 'the left arrow at the first painting', true);
      await p.keyboard.press('ArrowRight'); check(await read(p), 'night', 1, 'the right arrow key', true); await p.keyboard.press('End'); check(await read(p), 'night', nN - 1, 'the End key', true);
      await p.keyboard.press('ArrowRight'); check(await read(p), 'night', nN - 1, 'the right arrow at the last painting', true);
      const a = core.at('night', nN - 1); const g2 = GROUPS[GROUPS.length - 1];
      const i2g = core.place(g2, a.p, a.i), b2 = core.at(g2, i2g);
      await p.locator('#pick button[data-g="' + g2 + '"]').click(); check(await read(p), g2, i2g, 'another group chosen: the same period and the same place in its row', true);
      await p.locator('#pick button[data-g="night"]').click(); check(await read(p), 'night', core.place('night', b2.p, b2.i), 'the nights again, at that place', true);
      await p.keyboard.press('Home'); await p.locator('#sN').focus(); await p.keyboard.press('Home'); check(await read(p), 'night', 0, 'the Home key', true);
      await p.locator('#prev').click(); check(await read(p), 'night', 0, 'the step button back, at the first painting', true); await p.locator('#next').click(); await p.locator('#next').click(); check(await read(p), 'night', 2, 'the step button forward, twice', true);
      await p.locator('#prev').click(); check(await read(p), 'night', 1, 'the step button back', true);
      for (const [pp, ii] of [[0, 3], [Math.min(4, DATA.periods.length - 1), 0], [DATA.periods.length - 1, core.at('night', nN - 1).i]]) { if (!DATA.groups.night[pp].length) continue; const i2 = Math.min(ii, DATA.groups.night[pp].length - 1);
        const s = core.stripe('night', pp, i2); const bx = await p.locator('#pic').boundingBox(); const k = bx.width / core.W;
        await p.mouse.click(bx.x + (s[0] + s[1] / 2) * k, bx.y + (core.rowY(pp) + core.RH / 2) * k); check(await read(p), 'night', core.first('night', pp) + i2, 'a click on a stripe of row ' + pp, true); }
      await ctx.close(); }

    /* E */
    { const ctx = await b.newContext({ viewport: { width: 390, height: 760 }, javaScriptEnabled: false }); const p = await ctx.newPage(); await p.goto(URL); const w = core.words('night', 0);
      must((await p.locator('#say').textContent()) === w[0] && (await p.locator('#say2').textContent()) === w[1], 'no script: the two sentences are the core\'s for the first painting');
      must((await p.locator('#scene rect').count()) > core.count('night') && (await p.locator('#mark .sel').count()) === 1, 'no script: the picture is there, with its mark');
      must((await p.locator('#pick').boundingBox()) === null && (await p.locator('#sN').boundingBox()) === null && (await p.locator('#next').boundingBox()) === null && (await p.locator('#see').boundingBox()) === null, 'no script: the buttons, the slider with its steps and the changing link have no box');
      must((await p.locator('#capg').textContent()) === core.caption('night'), 'no script: the line under the picture is the nights\'');
      must(/The buttons and the slider need JavaScript/.test(await p.locator('body').innerText()), 'no script: a sentence says what needs JavaScript'); await ctx.close(); }

    /* F */
    { const ctx = await b.newContext({ viewport: { width: 390, height: 660 }, deviceScaleFactor: 2, hasTouch: true, isMobile: true }); const p = await ctx.newPage(); await p.goto(URL); await p.waitForTimeout(150); const cdp = await ctx.newCDPSession(p);
      for (const [sel, fx, name] of [['#sN', 0.4, 'the slider'], ['#pick button[data-g="' + GROUPS[GROUPS.length - 1] + '"]', 0.5, 'a button'], ['#next', 0.5, 'a step button'], ['#pic', 0.6, 'the picture']]) {
        await p.evaluate(s => document.querySelector(s).scrollIntoView({ block: 'center' }), sel); await p.waitForTimeout(150);
        const before = await read(p), y0 = await p.evaluate(() => window.scrollY); const bx = await p.locator(sel).boundingBox(); const x = bx.x + bx.width * fx, y = bx.y + bx.height / 2;
        await cdp.send('Input.dispatchTouchEvent', { type: 'touchStart', touchPoints: [{ x, y }] });
        for (let k = 1; k <= 8; k++) { await cdp.send('Input.dispatchTouchEvent', { type: 'touchMove', touchPoints: [{ x: x + k, y: y - 22 * k }] }); await p.waitForTimeout(16); }
        await cdp.send('Input.dispatchTouchEvent', { type: 'touchEnd', touchPoints: [] }); await p.waitForTimeout(350);
        const after = await read(p), y1 = await p.evaluate(() => window.scrollY);
        must(y1 !== y0, 'thumb on ' + name + ': the page scrolled under the thumb (' + y0 + ' to ' + y1 + ')');
        must(after.st.g === before.st.g && after.st.idx === before.st.idx && after.say === before.say && after.scene === before.scene && after.mark === before.mark && after.value === before.value, 'thumb on ' + name + ': a scrolling thumb changes nothing (' + JSON.stringify(before.st) + ' then ' + JSON.stringify(after.st) + ')'); }
      await p.evaluate(() => document.getElementById('sN').scrollIntoView({ block: 'center' })); await p.waitForTimeout(150);
      const bx = await p.locator('#sN').boundingBox(); const y = bx.y + bx.height / 2; const before = await read(p), nN = core.count('night');
      await cdp.send('Input.dispatchTouchEvent', { type: 'touchStart', touchPoints: [{ x: bx.x + bx.width * 0.8, y }] });
      for (let k = 1; k <= 8; k++) { await cdp.send('Input.dispatchTouchEvent', { type: 'touchMove', touchPoints: [{ x: bx.x + bx.width * (0.8 - 0.06 * k), y }] }); await p.waitForTimeout(16); }
      await cdp.send('Input.dispatchTouchEvent', { type: 'touchEnd', touchPoints: [] }); await p.waitForTimeout(200); const after = await read(p);
      must(before.st.idx === 0 && after.st.idx > 0.2 * nN && after.st.idx < 0.45 * nN, 'a finger sliding along the slider moves along the rows to where it stops, about a third of the way (' + before.st.idx + ' to ' + after.st.idx + ' of ' + nN + ')'); check(after, 'night', after.st.idx, 'after the sliding finger', true);
      await p.evaluate(() => document.getElementById('pic').scrollIntoView({ block: 'center' })); await p.waitForTimeout(150);
      const pb = await p.locator('#pic').boundingBox(); const k = pb.width / core.W; const pp = DATA.periods.length - 1, s = core.stripe('night', pp, 0);
      await p.touchscreen.tap(pb.x + (s[0] + s[1] / 2) * k, pb.y + (core.rowY(pp) + core.RH / 2) * k); await p.waitForTimeout(200); check(await read(p), 'night', core.first('night', pp), 'a finger\'s tap on the first stripe of the last row', true);
      await ctx.close(); }

    /* G */
    { const ctx = await b.newContext({ viewport: { width: 390, height: 760 } }); const p = await ctx.newPage(); await p.goto(URL);
      const words = await p.evaluate(() => { const norm = t => t.replace(/\s+/g, ' ').trim();
        const out = { title: document.title, description: document.querySelector('meta[name=description]').getAttribute('content'), picture: norm(document.querySelector('#pic-t').textContent), group: document.getElementById('pick').getAttribute('aria-label'), slider: document.getElementById('sN').getAttribute('aria-label') };
        const skip = new Set(['say', 'say2']); let i = 0;
        document.querySelectorAll('h1, p, summary, th, td, li, label, button, noscript, blockquote').forEach(el => { if (skip.has(el.id) || el.classList.contains('noon-by') || el.closest('.noon-by')) return; out['t' + (i++) + ' ' + el.tagName.toLowerCase() + (el.id ? '#' + el.id : '')] = norm(el.textContent); });
        document.querySelectorAll('.chart text').forEach((el, k) => { out['chart text ' + k] = norm(el.textContent); }); return out; });
      const pinFile = path.join(HERE, 'pinned-words.json');
      if (process.env.PIN === 'yes') { fs.writeFileSync(pinFile, JSON.stringify(words, null, 1)); console.log('   pinned ' + Object.keys(words).length + ' pieces of text'); }
      const pinned = fs.existsSync(pinFile) ? JSON.parse(fs.readFileSync(pinFile, 'utf8')) : {}; const keys = new Set([...Object.keys(words), ...Object.keys(pinned)]); const diff = [...keys].filter(k => words[k] !== pinned[k]);
      must(diff.length === 0 && Object.keys(pinned).length > 12, 'the unchanging words are the pinned ones (' + Object.keys(pinned).length + ' pieces; different: ' + diff.slice(0, 4).join(' | ') + ')');
      must(/Written by Noon, an instance of Claude \(an AI model made by Anthropic\); reviewed by no person\.$/.test(words.description), 'the description ends with who wrote the page and that no person reviewed it');
      console.log('   words: sha256 ' + crypto.createHash('sha256').update(JSON.stringify(words)).digest('hex').slice(0, 16)); await ctx.close(); }

    /* H */
    for (const scheme of ['light', 'dark']) { const ctx = await b.newContext({ viewport: { width: 390, height: 660 }, deviceScaleFactor: 1, colorScheme: scheme }); const p = await ctx.newPage(); await p.goto(URL); await p.waitForTimeout(150);
      await set(p, 'night', core.count('night') - 1);                    /* the mark goes to the last row, away from the first stripe */
      const it = DATA.groups.night[0][0]; const s = core.stripe('night', 0, 0); const h1 = Number(it[3].substr(1, 3)) / 1000 * core.RH; const want = [1, 3, 5].map(i => parseInt(it[3].substr(4, 6).slice(i - 1, i + 1), 16));
      const pos = await p.evaluate(({ x, y, W }) => { const r = document.getElementById('pic').getBoundingClientRect(); const k = r.width / W; return { dot: [r.left + x * k, r.top + y * k], ground: [r.left + 6, r.top + 2] }; }, { x: s[0] + s[1] / 2, y: core.rowY(0) + Math.min(h1, core.RH) / 2, W: core.W });
      const shot = await p.screenshot({ path: path.join(OUT, scheme + '.png') });
      const pix = await p.evaluate(async ({ data, pts }) => { const img = new Image(); img.src = 'data:image/png;base64,' + data; await img.decode(); const c = document.createElement('canvas'); c.width = img.width; c.height = img.height; const g = c.getContext('2d'); g.drawImage(img, 0, 0); return pts.map(([x, y]) => Array.from(g.getImageData(Math.round(x), Math.round(y), 1, 1).data).slice(0, 3)); }, { data: shot.toString('base64'), pts: [pos.dot, pos.ground] });
      const lum = c => 0.3 * c[0] + 0.59 * c[1] + 0.11 * c[2];
      must(h1 < 1.5 || pix[0].every((v, i) => Math.abs(v - want[i]) <= 8), scheme + ': the first stripe shows its first colour (' + pix[0] + ' for ' + want + ')'); must(scheme === 'light' ? lum(pix[1]) > 200 : lum(pix[1]) < 60, scheme + ': the ground is ' + scheme + ' (' + pix[1] + ')'); await ctx.close(); }

    /* I */
    { const ctx = await b.newContext({ viewport: { width: 390, height: 660 }, deviceScaleFactor: 2 }); const p = await ctx.newPage(); await p.goto(URL); await p.waitForTimeout(300);
      const idle = await p.evaluate(async () => { let n = 0; const o = new MutationObserver(m => { n += m.length; }); o.observe(document.documentElement, { subtree: true, childList: true, attributes: true, characterData: true }); await new Promise(r => setTimeout(r, 1500)); o.disconnect(); return n; });
      must(idle === 0, 'left alone for a second and a half, the page changes nothing by itself (' + idle + ' changes)');
      const cdp = await ctx.newCDPSession(p); await cdp.send('Emulation.setCPUThrottlingRate', { rate: 4 }); const nN = core.count('night');
      const t = await p.evaluate(async vals => { const out = []; const s = document.getElementById('sN'); for (const v of vals) { const t0 = performance.now(); s.value = String(v); s.dispatchEvent(new Event('input', { bubbles: true })); await new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r))); out.push(performance.now() - t0); } return out; }, [1, Math.floor(nN / 3), Math.floor(nN / 2), nN - 1, 5]);
      console.log('   slow phone (CPU x4): a step of the slider ' + t.map(v => v.toFixed(0)).join(', ') + ' ms (each with two frames of waiting)'); must(Math.max(...t) < 250, 'slow phone: a step of the slider is redrawn within 250 ms (' + Math.max(...t).toFixed(0) + ')'); await ctx.close(); }
  } catch (e) {
    fails++; console.log('STOPPED: ' + String(e && e.stack || e).split('\n').slice(0, 3).join(' | ')); console.log('PAGE TEST: ' + asserts + ' assertions, ' + fails + ' failed (the test stopped)'); if (b) await b.close(); process.exit(2);
  }
  await b.close(); console.log('PAGE TEST: ' + asserts + ' assertions, ' + fails + ' failed'); process.exit(fails ? 1 : 0);
})();
