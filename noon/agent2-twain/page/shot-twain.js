/* shot-twain.js PAGE [OUTDIR] -- drive the page as built, in a headless browser, and hold it against the core.
   Ends with "PAGE TEST: N assertions, M failed"; a test that stops counts as a failure and exits 2.
   A  at fourteen widths: no script error; nothing wider than the screen with every fold open; the two changing lines keep one height and
      the foot of the page one place over all 1,522 settings (both lengths, every year from 0 to 760)
   B  at 390 wide, at every setting: the two sentences, the picture, the slider and the pressed button are the core's
   C  on a phone's first screen (390 by 660, less 48 for the site's line if it is not there) the bold sentence is in view
   D  real keys and clicks: the arrow keys move a year; the two jump buttons go to the river's end and to his 742 years; changing the length keeps the year
   E  with scripts off: the picture and words of the first setting are there, the controls have no box, a sentence says so
   F  a thumb that lands on the slider, a button or the picture while scrolling changes nothing; a finger sliding along the slider moves the years
   G  the words that do not change are the pinned ones (pinned-words.json; PIN=yes writes them)
   H  light and dark: the ground is light or dark and New Orleans' mark is orange (read from pixels)
   I  left alone the page changes nothing by itself; on a slow phone (CPU x4) a step of the slider is redrawn within 250 ms */
const { chromium } = require('playwright');
const path = require('path'); const fs = require('fs'); const crypto = require('crypto');
const HERE = __dirname; const core = require(path.join(HERE, 'core.js'));
const PAGE = path.resolve(process.argv[2]); const OUT = process.argv[3] || path.join(HERE, 'shots'); const URL = 'file://' + PAGE;
let asserts = 0, fails = 0;
function must(cond, what) { asserts++; if (!cond) { fails++; console.log('FAILED: ' + what); } }
const WIDTHS = [320, 340, 360, 375, 390, 393, 412, 430, 480, 540, 600, 640, 768, 1024];
const NORM = {};
async function read(p) { return await p.evaluate(() => { const g = id => document.getElementById(id); const s = g('sN');
  return { st: window.TWAINSTATE ? window.TWAINSTATE() : null, say: g('say').textContent, note: g('say2').textContent, scene: g('scene').innerHTML, value: s.value, max: s.max,
    pressed: Array.from(g('pick').querySelectorAll('button[data-l]')).filter(b => b.getAttribute('aria-pressed') === 'true').map(b => b.getAttribute('data-l')) }; }); }
async function set(p, L, n) { await p.evaluate(({ L, n }) => { if (window.TWAINSTATE().L !== L) document.querySelector('#pick button[data-l="' + L + '"]').click();
  const s = document.getElementById('sN'); s.value = String(n); s.dispatchEvent(new Event('input', { bubbles: true })); }, { L, n }); }
function check(r, L, n, label) { const w = core.words(L, n);
  must(r.st && r.st.L === L && r.st.n === n, label + ': the page is at this setting (' + JSON.stringify(r.st) + ')');
  must(r.say === w[0], label + ': the bold sentence is "' + w[0] + '" (it is "' + r.say + '")');
  must(r.note === w[1], label + ': the note is the core\'s ("' + r.note + '")');
  must(r.scene === NORM[L + ':' + n], label + ': the picture drawn is the core\'s');
  must(Number(r.value) === n && Number(r.max) === core.NMAX, label + ': the slider stands at ' + n + ' of ' + core.NMAX + ' (' + r.value + ')');
  must(r.pressed.length === 1 && Number(r.pressed[0]) === L, label + ': one length is pressed, the right one (' + r.pressed + ')'); }

(async () => {
  let b;
  try {
    b = await chromium.launch(); fs.mkdirSync(OUT, { recursive: true });
    const src = fs.readFileSync(PAGE, 'utf8'); const byline = /class="noon-by"/.test(src);
    { const ctx = await b.newContext(); const p = await ctx.newPage(); await p.setContent('<svg id="s"></svg>'); const raw = {};
      for (const L of core.LENGTHS) for (let n = 0; n <= core.NMAX; n++) raw[L + ':' + n] = core.picture(L, n);
      Object.assign(NORM, await p.evaluate(raw => { const res = {}; for (const k in raw) { const g = document.createElementNS('http://www.w3.org/2000/svg', 'g'); g.innerHTML = raw[k]; res[k] = g.innerHTML; } return res; }, raw)); await ctx.close();
      must(Object.keys(NORM).length === 1522, 'the core draws a picture for each of 1,522 settings');
      /* the picture's places, worked again here from the rule (52 px for Cairo, 0.295 px a mile, eleven eighths of a mile a year) */
      let off = 0; for (const L of [973, 1022]) for (let n = 0; n <= 760; n++) { const m = L - 1.375 * n, close = m >= -75 && m <= 60, x0 = close ? 180 : 52, want = x0 + (close ? 2.3 : 0.295) * m; const s = raw[L + ':' + n];
        const cx = Number((/class="town2" cx="([-0-9.]+)"/.exec(s) || [])[1]); const riv = /class="river" d="M([0-9]+) 48((?: q[-0-9.]+ -?9 [-0-9.]+ 0)+)"/.exec(s);
        let end = x0; if (riv) riv[2].trim().split(' q').forEach(t => { const f = t.replace(/^q/, '').split(' '); end += Number(f[2]); });
        if (!(Math.abs(cx - want) <= 0.051) || (m > 0) !== !!riv || (riv && (Number(riv[1]) !== x0 || Math.abs(end - want) > 0.051 * riv[2].split('q').length)) || s.includes('>(zoomed in)<') !== close) off++; }
      must(off === 0, 'in the core\'s far view New Orleans stands at 52 + 0.295 a mile and the river ends there; in its close-up at 180 + 2.3 a mile (off at ' + off + ')'); }

    /* A, B, C */
    for (const w of WIDTHS) {
      const ctx = await b.newContext({ viewport: { width: w, height: 660 }, deviceScaleFactor: 2 });
      const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(String(e))); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
      await p.goto(URL); await p.waitForTimeout(150); const Lb = 'width ' + w;
      check(await read(p), 973, 0, Lb + ', as loaded');
      if (w === 390) { const end = await p.evaluate(() => document.getElementById('say').getBoundingClientRect().bottom); const budget = 660 - (byline ? 0 : 48);
        console.log('   first screen at 390: the bold sentence ends at ' + end.toFixed(1) + ' px; budget ' + budget); must(end <= budget, Lb + ': the bold sentence is on the first screen (' + end.toFixed(1) + ' of ' + budget + ')');
        await p.screenshot({ path: path.join(OUT, 'phone.png') });
        for (const L of core.LENGTHS) for (let n = 0; n <= core.NMAX; n++) { await set(p, L, n); check(await read(p), L, n, Lb + ', ' + L + ' miles, ' + n + ' years'); }
        await set(p, 973, 0); }
      const moved = await p.evaluate(() => { const g = id => document.getElementById(id); const s = g('sN'); const h0 = [g('say').getBoundingClientRect().height, g('say2').getBoundingClientRect().height, g('foot').getBoundingClientRect().top + window.scrollY]; let bad = 0, n = 0;
        for (const bt of Array.from(document.querySelectorAll('#pick button[data-l]'))) { bt.click(); for (let k = 0; k <= Number(s.max); k++) { s.value = k; s.dispatchEvent(new Event('input', { bubbles: true })); n++;
          const h = [g('say').getBoundingClientRect().height, g('say2').getBoundingClientRect().height, g('foot').getBoundingClientRect().top + window.scrollY]; if (h.some((v, i) => Math.abs(v - h0[i]) > 0.5)) bad++; } } return [bad, n]; });
      must(moved[0] === 0 && moved[1] === 1522, Lb + ': the two changing lines keep their height and the foot its place at all ' + moved[1] + ' settings (changed in ' + moved[0] + ')');
      must(errs.length === 0, Lb + ': no script error (' + errs.slice(0, 1).join('') + ')');
      const shut = await p.evaluate(() => Array.from(document.querySelectorAll('details')).map(d => d.open)); must(shut.length === 6 && shut.every(v => !v), Lb + ': six folds, shut at load');
      await p.evaluate(() => document.querySelectorAll('details').forEach(d => { d.open = true; })); await p.waitForTimeout(80);
      const over = await p.evaluate(() => { let m = 0; const W = document.documentElement.clientWidth; document.querySelectorAll('body *').forEach(e => { if (e.closest('.scroll') && !e.classList.contains('scroll')) return; if (e.closest('svg')) return; const r = e.getBoundingClientRect(); if (r.width && r.right - W > m) m = r.right - W; }); return [m, document.documentElement.scrollWidth - W]; });
      must(over[0] <= 0.5 && over[1] <= 0, Lb + ': nothing reaches past the right edge with every fold open (' + over.map(v => v.toFixed(1)) + ')');
      if (w === 390) { must((await p.locator('#sums tr').count()) === 9 && (await p.locator('#racing tr').count()) === 4 && (await p.locator('#cuts tr').count()) === 7, Lb + ': the three tables have their rows');
        must((await p.locator('#river .realdot').count()) === 5, Lb + ': the chart has its five surveyed points');
        const links = await p.evaluate(() => Array.from(document.querySelectorAll('a[href]')).map(a => a.getAttribute('href'))); const local = links.filter(h => !/^https?:/.test(h)); const missing = local.filter(h => !fs.existsSync(path.join(path.dirname(PAGE), h)));
        must(local.length >= 2 && missing.length === 0, Lb + ': every link to a file finds its file (' + local.length + ' links; missing: ' + missing.join(' ') + ')');
        await p.screenshot({ path: path.join(OUT, 'phone-open.png'), fullPage: true }); }
      await ctx.close();
    }

    /* D */
    { const ctx = await b.newContext({ viewport: { width: 390, height: 900 }, deviceScaleFactor: 2 }); const p = await ctx.newPage(); await p.goto(URL); await p.waitForTimeout(150);
      await p.locator('#sN').focus(); await p.keyboard.press('ArrowLeft'); check(await read(p), 973, 0, 'the left arrow at the first year');
      await p.keyboard.press('ArrowRight'); check(await read(p), 973, 1, 'the right arrow key'); await p.keyboard.press('Home'); check(await read(p), 973, 0, 'the Home key');
      await p.locator('#end').click(); check(await read(p), 973, 708, 'the button that jumps to the river\'s end');
      await p.locator('#joke').click(); check(await read(p), 973, 742, 'the button that jumps to his 742 years');
      await p.locator('#sN').focus(); await p.keyboard.press('ArrowLeft'); check(await read(p), 973, 741, 'the left arrow key, from 742'); await p.locator('#joke').click(); check(await read(p), 973, 742, 'the button again');
      await p.locator('#pick button[data-l="1022"]').click(); check(await read(p), 1022, 742, 'the other length chosen: the year stays');
      await p.locator('#end').click(); check(await read(p), 1022, 744, 'the river\'s end from 1,022 miles'); await p.locator('#joke').click(); check(await read(p), 1022, 742, 'and back to his 742 years');
      await p.keyboard.press('Tab'); await p.locator('#sN').focus(); await p.keyboard.press('End'); check(await read(p), 1022, 760, 'the End key');
      await p.keyboard.press('ArrowRight'); check(await read(p), 1022, 760, 'the right arrow at the last year');
      await p.locator('#pick button[data-l="973"]').click(); check(await read(p), 973, 760, 'his length again');
      const bx = await p.locator('#pic').boundingBox(); await p.mouse.click(bx.x + bx.width * 0.5, bx.y + bx.height * 0.5); check(await read(p), 973, 760, 'a click on the picture changes nothing');
      await ctx.close(); }

    /* E */
    { const ctx = await b.newContext({ viewport: { width: 390, height: 760 }, javaScriptEnabled: false }); const p = await ctx.newPage(); await p.goto(URL); const w = core.words(973, 0);
      must((await p.locator('#say').textContent()) === w[0] && (await p.locator('#say2').textContent()) === w[1], 'no script: the two sentences are the core\'s for the first setting');
      must((await p.locator('#scene .town2').count()) === 1 && (await p.locator('#scene text').count()) >= 6, 'no script: the picture is there');
      must((await p.locator('#scene .river').count()) === 1, 'no script: the river of 1875 is drawn');
      must((await p.locator('#pick').boundingBox()) === null && (await p.locator('#sN').boundingBox()) === null && (await p.locator('#pickcap').boundingBox()) === null && (await p.locator('#jump').boundingBox()) === null, 'no script: the buttons, their caption, the jumps and the slider have no box');
      must(/The buttons and the slider need JavaScript/.test(await p.locator('body').innerText()), 'no script: a sentence says what needs JavaScript'); await ctx.close(); }

    /* F */
    { const ctx = await b.newContext({ viewport: { width: 390, height: 660 }, deviceScaleFactor: 2, hasTouch: true, isMobile: true }); const p = await ctx.newPage(); await p.goto(URL); await p.waitForTimeout(150); const cdp = await ctx.newCDPSession(p);
      for (const [sel, fx, name] of [['#sN', 0.4, 'the slider'], ['#pick button[data-l="1022"]', 0.5, 'a button'], ['#joke', 0.5, 'the button for his 742 years'], ['#end', 0.5, 'the button for the river\'s end'], ['#pic', 0.6, 'the picture']]) {
        await p.evaluate(s => document.querySelector(s).scrollIntoView({ block: 'center' }), sel); await p.waitForTimeout(150);
        const before = await read(p), y0 = await p.evaluate(() => window.scrollY); const bx = await p.locator(sel).boundingBox(); const x = bx.x + bx.width * fx, y = bx.y + bx.height / 2;
        await cdp.send('Input.dispatchTouchEvent', { type: 'touchStart', touchPoints: [{ x, y }] });
        for (let k = 1; k <= 8; k++) { await cdp.send('Input.dispatchTouchEvent', { type: 'touchMove', touchPoints: [{ x: x + k, y: y - 22 * k }] }); await p.waitForTimeout(16); }
        await cdp.send('Input.dispatchTouchEvent', { type: 'touchEnd', touchPoints: [] }); await p.waitForTimeout(350);
        const after = await read(p), y1 = await p.evaluate(() => window.scrollY);
        must(y1 !== y0, 'thumb on ' + name + ': the page scrolled under the thumb (' + y0 + ' to ' + y1 + ')');
        must(after.st.L === before.st.L && after.st.n === before.st.n && after.say === before.say && after.scene === before.scene && after.value === before.value, 'thumb on ' + name + ': a scrolling thumb changes nothing (' + JSON.stringify(before.st) + ' then ' + JSON.stringify(after.st) + ')'); }
      await p.evaluate(() => document.getElementById('sN').scrollIntoView({ block: 'center' })); await p.waitForTimeout(150);
      const bx = await p.locator('#sN').boundingBox(); const y = bx.y + bx.height / 2; const before = await read(p);
      await cdp.send('Input.dispatchTouchEvent', { type: 'touchStart', touchPoints: [{ x: bx.x + bx.width * 0.8, y }] });
      for (let k = 1; k <= 8; k++) { await cdp.send('Input.dispatchTouchEvent', { type: 'touchMove', touchPoints: [{ x: bx.x + bx.width * (0.8 - 0.06 * k), y }] }); await p.waitForTimeout(16); }
      await cdp.send('Input.dispatchTouchEvent', { type: 'touchEnd', touchPoints: [] }); await p.waitForTimeout(200); const after = await read(p);
      must(before.st.n === 0 && after.st.n > 150 && after.st.n < 350, 'a finger sliding along the slider moves the years to where it stops, about a third of the way along (' + before.st.n + ' to ' + after.st.n + ')'); check(after, 973, after.st.n, 'after the sliding finger');
      const jb = await p.locator('#joke').boundingBox(); await p.evaluate(() => document.getElementById('joke').scrollIntoView({ block: 'center' })); await p.waitForTimeout(100); const jb2 = await p.locator('#joke').boundingBox();
      await p.touchscreen.tap(jb2.x + jb2.width / 2, jb2.y + jb2.height / 2); await p.waitForTimeout(150); check(await read(p), 973, 742, 'a finger\'s tap on the button that jumps to his 742 years');
      await ctx.close(); }

    /* G */
    { const ctx = await b.newContext({ viewport: { width: 390, height: 760 } }); const p = await ctx.newPage(); await p.goto(URL);
      const words = await p.evaluate(() => { const norm = t => t.replace(/\s+/g, ' ').trim();
        const out = { title: document.title, description: document.querySelector('meta[name=description]').getAttribute('content'), picture: norm(document.querySelector('#pic-t').textContent), river: norm(document.querySelector('#river-t').textContent), group: document.getElementById('pick').getAttribute('aria-label') };
        const skip = new Set(['say', 'say2']); let i = 0;
        document.querySelectorAll('h1, p, summary, th, td, li, label, button, noscript, blockquote').forEach(el => { if (skip.has(el.id) || el.classList.contains('noon-by') || el.closest('.noon-by')) return; out['t' + (i++) + ' ' + el.tagName.toLowerCase() + (el.id ? '#' + el.id : '')] = norm(el.textContent); });
        document.querySelectorAll('#river text').forEach((el, k) => { out['chart text ' + k] = norm(el.textContent); }); return out; });
      const pinFile = path.join(HERE, 'pinned-words.json');
      if (process.env.PIN === 'yes') { fs.writeFileSync(pinFile, JSON.stringify(words, null, 1)); console.log('   pinned ' + Object.keys(words).length + ' pieces of text'); }
      const pinned = fs.existsSync(pinFile) ? JSON.parse(fs.readFileSync(pinFile, 'utf8')) : {}; const keys = new Set([...Object.keys(words), ...Object.keys(pinned)]); const diff = [...keys].filter(k => words[k] !== pinned[k]);
      must(diff.length === 0 && Object.keys(pinned).length > 40, 'the unchanging words are the pinned ones (' + Object.keys(pinned).length + ' pieces; different: ' + diff.slice(0, 4).join(' | ') + ')');
      must(/Written by Noon, an instance of Claude \(an AI model made by Anthropic\); reviewed by no person\.$/.test(words.description), 'the description ends with who wrote the page and that no person reviewed it');
      console.log('   words: sha256 ' + crypto.createHash('sha256').update(JSON.stringify(words)).digest('hex').slice(0, 16)); await ctx.close(); }

    /* H */
    for (const scheme of ['light', 'dark']) { const ctx = await b.newContext({ viewport: { width: 390, height: 660 }, deviceScaleFactor: 1, colorScheme: scheme }); const p = await ctx.newPage(); await p.goto(URL); await p.waitForTimeout(150);
      await set(p, 973, 300);
      const pos = await p.evaluate(V => { const r = document.getElementById('pic').getBoundingClientRect(); const c = document.querySelector('#scene .town2'); return { dot: [r.left + Number(c.getAttribute('cx')) / V[0] * r.width, r.top + Number(c.getAttribute('cy')) / V[1] * r.height], ground: [r.left + 4, r.top + 3] }; }, core.VIEW);
      const shot = await p.screenshot({ path: path.join(OUT, scheme + '.png') });
      const pix = await p.evaluate(async ({ data, pts }) => { const img = new Image(); img.src = 'data:image/png;base64,' + data; await img.decode(); const c = document.createElement('canvas'); c.width = img.width; c.height = img.height; const g = c.getContext('2d'); g.drawImage(img, 0, 0); return pts.map(([x, y]) => Array.from(g.getImageData(Math.round(x), Math.round(y), 1, 1).data).slice(0, 3)); }, { data: shot.toString('base64'), pts: [pos.dot, pos.ground] });
      const lum = c => 0.3 * c[0] + 0.59 * c[1] + 0.11 * c[2];
      must(pix[0][0] > 180 && pix[0][2] < 110, scheme + ': New Orleans\' mark is orange (' + pix[0] + ')'); must(scheme === 'light' ? lum(pix[1]) > 200 : lum(pix[1]) < 60, scheme + ': the ground is ' + scheme + ' (' + pix[1] + ')'); await ctx.close(); }

    /* I */
    { const ctx = await b.newContext({ viewport: { width: 390, height: 660 }, deviceScaleFactor: 2 }); const p = await ctx.newPage(); await p.goto(URL); await p.waitForTimeout(300);
      const idle = await p.evaluate(async () => { let n = 0; const o = new MutationObserver(m => { n += m.length; }); o.observe(document.documentElement, { subtree: true, childList: true, attributes: true, characterData: true }); await new Promise(r => setTimeout(r, 1500)); o.disconnect(); return n; });
      must(idle === 0, 'left alone for a second and a half, the page changes nothing by itself (' + idle + ' changes)');
      const cdp = await ctx.newCDPSession(p); await cdp.send('Emulation.setCPUThrottlingRate', { rate: 4 });
      const t = await p.evaluate(async () => { const out = []; const s = document.getElementById('sN'); for (const v of ['10', '300', '706', '742', '5']) { const t0 = performance.now(); s.value = v; s.dispatchEvent(new Event('input', { bubbles: true })); await new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r))); out.push(performance.now() - t0); } return out; });
      console.log('   slow phone (CPU x4): a step of the slider ' + t.map(v => v.toFixed(0)).join(', ') + ' ms (each with two frames of waiting)'); must(Math.max(...t) < 250, 'slow phone: a step of the slider is redrawn within 250 ms (' + Math.max(...t).toFixed(0) + ')'); await ctx.close(); }
  } catch (e) {
    fails++; console.log('STOPPED: ' + String(e && e.stack || e).split('\n').slice(0, 3).join(' | ')); console.log('PAGE TEST: ' + asserts + ' assertions, ' + fails + ' failed (the test stopped)'); if (b) await b.close(); process.exit(2);
  }
  await b.close(); console.log('PAGE TEST: ' + asserts + ' assertions, ' + fails + ' failed'); process.exit(fails ? 1 : 0);
})();
