// measure-rooms.js PAGE : how many lines the three changing lines (the answer, the two legend sentences) take at fifteen widths, over every wording the
// core can make (nineteen sayings, either choice), with their kept rooms taken away.
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
const core = require(path.join(__dirname, 'core.js')).init(JSON.parse(fs.readFileSync(path.join(__dirname, 'data.json'), 'utf8')));
const all = { ans: new Set(), say: new Set(), say2: new Set(), note: new Set() };
for (let i = 0; i < core.count(); i++) for (let k = 0; k < 2; k++) { const x = core.words(i, k); all.ans.add(x[0]); all.say.add(x[1]); all.say2.add(x[2]); all.note.add(core.note(i)); }
const L = {}; for (const k of Object.keys(all)) L[k] = Array.from(all[k]);
(async () => { const b = await chromium.launch(); const url = 'file://' + path.resolve(process.argv[2]);
  for (const w of [320, 340, 360, 375, 390, 393, 412, 414, 430, 480, 540, 600, 640, 768, 1024]) {
    const c = await b.newContext({ viewport: { width: w, height: 660 } }); const p = await c.newPage(); await p.goto(url); await p.waitForTimeout(200);
    const r = await p.evaluate(L => { const out = {}; for (const id of Object.keys(L)) { const e = document.getElementById(id); e.style.minHeight = '0'; const lh = parseFloat(getComputedStyle(e).lineHeight); let m = 0;
        for (const t of L[id]) { e.textContent = t; m = Math.max(m, Math.round(e.getBoundingClientRect().height / lh)); } out[id] = m; } return out; }, L);
    console.log('width', w, 'lines at most: ans', r.ans, 'say', r.say, 'say2', r.say2, 'note', r.note); await c.close(); }
  await b.close(); })();
