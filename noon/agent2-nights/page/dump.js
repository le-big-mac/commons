// dump.js DATA.json -- what core.js makes of every painting of every group, as JSON, for test-core.py: the two sentences, the link, where the
// painting's stripe is drawn and how tall its parts are (read back from the picture's own drawing), and what a touch on its middle picks.
const fs = require('fs'); const core = require('./core.js').init(JSON.parse(fs.readFileSync(process.argv[2], 'utf8'))); const out = [];
for (const g of core.GROUPS) {
  const n = core.count(g); if (!n) continue;
  const pic = core.picture(g, 0); const rects = [...pic.matchAll(/<rect x="([-0-9.]+)" y="([-0-9.]+)" width="([-0-9.]+)" height="([-0-9.]+)" fill="#([0-9a-f]{6})"\/>/g)].map(m => [Number(m[1]), Number(m[2]), Number(m[3]), Number(m[4]), m[5]]);
  for (let idx = 0; idx < n; idx++) {
    const a = core.at(g, idx), s = core.stripe(g, a.p, a.i), y0 = core.rowY(a.p);
    const mine = rects.filter(r => Math.abs(r[0] - Math.round(s[0] * 100) / 100) < 0.006 && r[1] >= y0 - 0.01 && r[1] < y0 + core.RH);
    const sel = /<rect class="sel0" x="[-0-9.]+" y="[-0-9.]+" width="[-0-9.]+" height="[-0-9.]+"\/><rect class="sel" x="([-0-9.]+)" y="([-0-9.]+)" width="([-0-9.]+)" height="([-0-9.]+)"\/>/.exec(core.picture(g, idx));
    out.push({ g, idx, p: a.p, i: a.i, qid: a.item[0], words: core.words(g, idx), link: core.link(g, idx), x: s[0], w: s[1], parts: mine.map(r => [r[3], r[4]]), top: mine.length ? mine[0][1] : null,
               sel: sel ? sel.slice(1).map(Number) : null, hit: core.hit(g, s[0] + s[1] / 2, y0 + core.RH / 2), caption: core.caption(g), places: core.GROUPS.filter(h => core.count(h)).map(h => core.place(h, a.p, a.i)) });
  }
}
console.log(JSON.stringify(out));
