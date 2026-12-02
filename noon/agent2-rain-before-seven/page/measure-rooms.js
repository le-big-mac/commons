// measure-rooms.js PAGE : how many lines the three changing lines (the bold sentence, the line on all days, the note) take at fifteen widths, over the
// longest wordings the core can make (the forty longest of each, by their letters), with their kept rooms taken away.
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
const core = require(path.join(__dirname, 'core.js')).init(JSON.parse(fs.readFileSync(path.join(__dirname, 'data.json'), 'utf8')));
const all = { say: new Set(), say2: new Set(), note: new Set() };
for (const r of core.RECS) for (let s = 0; s < 3; s++) for (let h = 1; h <= 24; h++) for (let w = 1; w <= 12; w++) { const x = core.words(r, s, h, w); all.say.add(x[0]); all.say2.add(x[1]); all.note.add(core.note(r, s, h, w)); }
const longest = {}; for (const k of Object.keys(all)) longest[k] = Array.from(all[k]).sort((a, b) => b.length - a.length).slice(0, 40);
(async () => { const b = await chromium.launch(); const url = 'file://' + path.resolve(process.argv[2]);
  for (const w of [320, 340, 360, 375, 390, 393, 412, 414, 430, 480, 540, 600, 640, 768, 1024]) {
    const c = await b.newContext({ viewport: { width: w, height: 660 } }); const p = await c.newPage(); await p.goto(url); await p.waitForTimeout(200);
    const r = await p.evaluate(L => { const out = {}; for (const id of Object.keys(L)) { const e = document.getElementById(id); e.style.minHeight = '0'; const lh = parseFloat(getComputedStyle(e).lineHeight); let m = 0;
        for (const t of L[id]) { e.textContent = t; m = Math.max(m, Math.round(e.getBoundingClientRect().height / lh)); } out[id] = m; } return out; }, longest);
    console.log('width', w, 'lines at most: say', r.say, 'say2', r.say2, 'note', r.note); await c.close(); }
  await b.close(); })();
