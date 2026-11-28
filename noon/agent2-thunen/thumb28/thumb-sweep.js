// thumb-sweep.js -- on each hand-made page, as a phone: does a thumb that lands on a control and flicks up, to scroll the page, change anything?
//   cd ~/public-pass && node thumb-sweep.js ~/public reach.list.now.txt [WIDTH] > thumb-sweep.now.out
// (Made on 28 November 2026 after the Thünen page: there a scrolling thumb moved two sliders and got an answer from the second picture.)
// FIRST PASS, on the page as it opens.  For every slider, menu, canvas and picture drawn by the page (svg) that is on the page and at least
// 60 by 30 px (the first fourteen): bring it to the middle of the screen; note every slider's and menu's value, every button's words and
// whether it is pressed, the page's words, its length and its pictures; land a finger on it, move it up 170 px in eight steps and lift
// (raw touches); note again.  A slider is landed on twice, at two tenths and at eight tenths of its width, so that the finger comes down
// on either side of the handle wherever the handle stands; anything else at three tenths.
// SECOND PASS, with something going.  The page is opened afresh, and the first button whose words begin with play, run, let it, start or go
// is pressed; then each slider is landed on once, at eight tenths.  Asked: the buttons are as they were (a run that was going still goes),
// and, where the page stands still after the press, its words and pictures too.
// Reported: what changed, and how far the page scrolled (0 px: a finger that lands there cannot scroll the page).  A page whose words or
// pictures change by themselves is compared by its sliders, menus and buttons only.
// (The second pass, the two landings and the pictures were added the same day at the asking of the referee of the first mend, whose
// broken copies an earlier form of this script had let through three times in nine.)
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
(async () => { const root = path.resolve(process.argv[2]), list = fs.readFileSync(process.argv[3], 'utf8').split('\n').filter(Boolean), W = +(process.argv[4] || 390), H = W === 390 ? 844 : W === 360 ? 640 : 568;
  const b = await chromium.launch(); let pages = 0, things = 0, changed = 0, stuck = 0;
  const SNAP = () => { const hash = t => { let h = 0; for (let i = 0; i < t.length; i += (t.length > 40000 ? 7 : 1)) h = (h * 31 + t.charCodeAt(i)) | 0; return h; };
    return { vals: [...document.querySelectorAll('input, select')].map(e => e.type === 'checkbox' || e.type === 'radio' ? String(e.checked) : e.value).join('|'), btns: [...document.querySelectorAll('button')].map(e => e.textContent.trim() + '/' + (e.getAttribute('aria-pressed') || '')).join('|'),
      text: hash(document.body.innerText), len: document.documentElement.scrollHeight, y: Math.round(scrollY),
      pics: [...document.querySelectorAll('canvas, svg')].map(e => { try { return e.tagName === 'CANVAS' ? hash(e.toDataURL()) : hash(e.outerHTML); } catch (x) { return 0; } }).join('|') }; };
  const flick = async (p, cdp, x, y0) => { await cdp.send('Input.dispatchTouchEvent', { type: 'touchStart', touchPoints: [{ x, y: y0 }] }); for (let i = 1; i <= 8; i++) { await cdp.send('Input.dispatchTouchEvent', { type: 'touchMove', touchPoints: [{ x, y: y0 - 170 * i / 8 }] }); await p.waitForTimeout(16); } await cdp.send('Input.dispatchTouchEvent', { type: 'touchEnd', touchPoints: [] }); await p.waitForTimeout(450); };
  const open = async rel => { const ctx = await b.newContext({ viewport: { width: W, height: H }, deviceScaleFactor: 2, hasTouch: true, isMobile: true }), p = await ctx.newPage(), errs = []; p.on('pageerror', e => errs.push(String(e).slice(0, 80)));
    await p.goto('file://' + path.join(root, rel), { waitUntil: 'load', timeout: 30000 }); await p.waitForTimeout(700); return { ctx, p, errs, cdp: await ctx.newCDPSession(p) }; };
  const still = async p => { const s0 = await p.evaluate(SNAP); await p.waitForTimeout(500); const s1 = await p.evaluate(SNAP); return { words: s0.text === s1.text, pics: s0.pics === s1.pics, vals: s0.vals === s1.vals }; };
  const pick = p => p.evaluate(() => { window.__sweep = [...document.querySelectorAll('input[type=range], select, canvas, svg')].filter(e => { const r = e.getBoundingClientRect(); return r.width >= 60 && r.height >= 14 && (e.tagName === 'INPUT' || e.tagName === 'SELECT' || r.height >= 30) && e.checkVisibility && e.checkVisibility(); }).slice(0, 14); return window.__sweep.map(e => e.type === 'range'); });
  const box = (p, k) => p.evaluate(k => { const e = window.__sweep[k]; e.scrollIntoView({ block: 'center' }); const r = e.getBoundingClientRect(); return [r.left, r.top, r.width, r.height, e.tagName.toLowerCase() + (e.id ? '#' + e.id : '') + (e.type === 'range' ? ' (slider)' : '')]; }, k);
  const judge = (a, c, st, what) => { if (st.vals && a.vals !== c.vals) what.push('a slider or menu changed'); if (a.btns !== c.btns) what.push('a button changed'); if (st.words && a.text !== c.text) what.push('the words changed'); if (st.words && Math.abs(a.len - c.len) > 1) what.push('the page is ' + (c.len - a.len) + ' px longer'); if (st.words && st.pics && a.pics !== c.pics) what.push('a picture changed'); };
  for (const rel of list) { let o; try { o = await open(rel); } catch (e) { console.log(rel + ': DID NOT LOAD'); continue; } pages++; const out = [];
    // ---- first pass
    { const { p, cdp } = o, st = await still(p), ranges = await pick(p);
      for (let k = 0; k < ranges.length; k++) for (const at of ranges[k] ? [0.2, 0.8] : [0.3]) { const bx = await box(p, k); await p.waitForTimeout(250); const x = Math.max(4, Math.min(W - 4, bx[0] + bx[2] * at)), y0 = Math.max(180, Math.min(H - 10, bx[1] + Math.min(bx[3] / 2, 60))), a = await p.evaluate(SNAP); await flick(p, cdp, x, y0); const c = await p.evaluate(SNAP), what = []; things++;
        judge(a, c, st, what); if (c.y - a.y < 20 && a.len > H + 200) { what.push('the page did not scroll (' + (c.y - a.y) + ' px)'); stuck++; }
        if (what.some(w => !w.startsWith('the page did not scroll'))) changed++; if (what.length) out.push('   ' + bx[4] + (ranges[k] ? ' at ' + at : '') + ': ' + what.join('; ')); }
      var head = ranges.length + ' things tried' + (st.words && st.pics ? '' : ' (its ' + (st.words ? 'pictures' : 'words') + ' change by themselves)') + (o.errs.length ? '; page errors: ' + o.errs[0] : ''); await o.ctx.close(); }
    // ---- second pass: with something going
    { const o2 = await open(rel), { p, cdp } = o2, name = await p.evaluate(() => { const bt = [...document.querySelectorAll('button')].find(e => /^(play|run|let it|start|go)\b/i.test(e.textContent.trim()) && e.checkVisibility && e.checkVisibility() && !e.disabled); if (!bt) return null; bt.scrollIntoView({ block: 'center' }); window.__go = bt; return bt.textContent.trim().slice(0, 40); });
      if (name) { await p.waitForTimeout(200); const r = await p.evaluate(() => { const q = window.__go.getBoundingClientRect(); return [q.left + q.width / 2, q.top + q.height / 2]; }); await p.touchscreen.tap(r[0], r[1]); await p.waitForTimeout(400); const st = await still(p), ranges = await pick(p); st.vals = st.vals && st.words;
        for (let k = 0; k < ranges.length; k++) if (ranges[k]) { const bx = await box(p, k); await p.waitForTimeout(250); const x = Math.max(4, Math.min(W - 4, bx[0] + bx[2] * 0.8)), y0 = Math.max(180, Math.min(H - 10, bx[1] + bx[3] / 2)), a = await p.evaluate(SNAP); await flick(p, cdp, x, y0); const c = await p.evaluate(SNAP), what = []; things++;
          judge(a, c, st, what); if (what.length) { changed++; out.push('   after "' + name + '" was pressed, ' + bx[4] + ': ' + what.join('; ')); } }
        head += '; again after pressing "' + name + '"' + (st.words ? '' : ' (which keeps the page moving)'); }
      await o2.ctx.close(); }
    console.log(rel + ': ' + head + (out.length ? '\n' + out.join('\n') : '')); }
  console.log('THUMB SWEEP at ' + W + ' px: ' + pages + ' pages, ' + things + ' things a thumb landed on; ' + changed + ' where something changed; ' + stuck + ' where the page did not scroll'); await b.close(); })();
