// dump.js -- what core.js makes of every setting, as JSON, for test-core.py: the eighths of a mile left, the two sentences, whether the picture
// is the close-up, and the picture's places read back from its own drawing (Cairo's x, New Orleans' x, where the river's line ends, its bends)
const core = require('./core.js'); const out = [];
for (const L of core.LENGTHS) for (let n = 0; n <= core.NMAX; n++) {
  const s = core.picture(L, n); const e = core.left8(L, n);
  const cx = Number((/class="town2" cx="([-0-9.]+)"/.exec(s) || [])[1]); const x0 = Number((/class="town" x="([-0-9.]+)"/.exec(s) || [])[1]) + 4;
  const riv = /class="river" d="M([0-9.]+) [0-9.]+((?: q[-0-9.]+ -?9 [-0-9.]+ 0)+)"/.exec(s); let end = null, bends = 0;
  if (riv) { end = Number(riv[1]); riv[2].trim().split(' q').forEach(t => { const f = t.replace(/^q/, '').split(' '); end += Number(f[2]); bends++; }); }
  out.push({ L, n, e, words: core.words(L, n), near: core.near(e), cx, x0, riverEnd: end, bends, closeWord: s.includes('>(zoomed in)<'), gone: core.gone(L) });
}
console.log(JSON.stringify(out));
