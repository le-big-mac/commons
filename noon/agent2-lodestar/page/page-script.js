// page-script.js -- the page: the dial (the pole, the Pole Star on its daily round, the Guard) for one of five years and one of eight
// positions, the rule's height beside the sky's, and the chart of what the books said.  All figures come from DATA; all sentences from LODE.
(function () {
  const $ = id => document.getElementById(id), NS = 'http://www.w3.org/2000/svg';
  const el = (tag, at, text) => { const e = document.createElementNS(NS, tag); for (const k in at) e.setAttribute(k, at[k]); if (text != null) e.textContent = text; return e; };
  const SHORT = ['N', 'NE', 'E', 'SE', 'S', 'SW', 'W', 'NW'];
  // it opens on the north, a position that the books mark themselves: the Guard straight above the star
  let year = 1574, k = 0, book = -1;

  function dial() {
    const svg = $('dial'); while (svg.firstChild) svg.removeChild(svg.firstChild);
    const G = LODE.DIAL, p = DATA.pos[String(year)][k], r = DATA.rule[k], rad = G.sc * Math.hypot(p[0], p[1]);
    const s = LODE.xy(p[1], p[0]), g = LODE.guardXY(s, k), ry = G.cy - G.sc * r;
    svg.appendChild(el('text', { x: 4, y: 14, class: 'lab' }, '↑ higher in the sky'));
    svg.appendChild(el('text', { x: 4, y: G.h - 6, class: 'lab' }, 'west'));
    svg.appendChild(el('text', { x: G.w - 4, y: G.h - 6, class: 'lab', 'text-anchor': 'end' }, 'east'));
    svg.appendChild(el('circle', { cx: G.cx, cy: G.cy, r: rad.toFixed(1), class: 'round', id: 'round' }));
    // the rule's line.  Where the Guard stands level with the star (east, west) it is drawn only beside the star, on the side away from the
    // Guard, so that it does not run along the line to the Guard.  Its name stands at its end that is away from the Guard.
    const lvl = k === 2 || k === 6, away = g[0] < s[0] ? 1 : -1, rx1 = lvl ? s[0] + away * 10 : G.cx - 70, rx2 = lvl ? s[0] + away * 60 : G.cx + 70;
    svg.appendChild(el('line', { x1: rx1.toFixed(1), y1: ry.toFixed(1), x2: rx2.toFixed(1), y2: ry.toFixed(1), class: 'rule', id: 'rule-line', 'data-min': r }));
    svg.appendChild(el('text', { x: (lvl ? rx2 + away * 4 : G.cx + (g[0] < G.cx ? 74 : -74)).toFixed(1), y: (ry + 3.5).toFixed(1), class: 'lab', 'text-anchor': (lvl ? away > 0 : g[0] < G.cx) ? 'start' : 'end', id: 'rule-name' }, 'the rule'));
    svg.appendChild(el('line', { x1: G.cx - 6, y1: G.cy, x2: G.cx + 6, y2: G.cy, class: 'pole' }));
    svg.appendChild(el('line', { x1: G.cx, y1: G.cy - 6, x2: G.cx, y2: G.cy + 6, class: 'pole' }));
    // the pole's name: the first of fourteen places beside the cross (the last two further off, for a small ring) whose box lies inside the ring and keeps clear of the rule's line and of the
    // line from the star to the Guard (which passes close by the pole)
    const a = k * Math.PI / 4, tx = Math.sin(a), ty = -Math.cos(a);
    const places = [[8, 3.5, 'start'], [-8, 3.5, 'end'], [0, -11, 'middle'], [0, 19, 'middle'], [8, -9, 'start'], [-8, -9, 'end'], [8, 17, 'start'], [-8, 17, 'end'], [10, -11, 'middle'], [-10, -11, 'middle'], [10, 19, 'middle'], [-10, 19, 'middle'], [0, -24, 'middle'], [0, 32, 'middle']].map(c => {
      const x = G.cx + c[0], y = G.cy + c[1], w = 40, x0 = c[2] === 'start' ? x : c[2] === 'end' ? x - w : x - w / 2; return { x: x, y: y, a: c[2], x0: x0, x1: x0 + w, y0: y - 9, y1: y + 3 }; });
    const clear = b => {
      if ([[b.x0, b.y0], [b.x1, b.y0], [b.x0, b.y1], [b.x1, b.y1]].some(q => Math.hypot(q[0] - G.cx, q[1] - G.cy) > rad - 3)) return false;
      if (ry > b.y0 - 3 && ry < b.y1 + 3 && Math.min(rx1, rx2) < b.x1 + 3 && Math.max(rx1, rx2) > b.x0 - 3) return false;
      for (let t = 0; t <= 1; t += 0.01) { const x = s[0] + t * (g[0] - s[0]), y = s[1] + t * (g[1] - s[1]); if (x > b.x0 - 4 && x < b.x1 + 4 && y > b.y0 - 4 && y < b.y1 + 4) return false; }
      return true; };
    const pb = places.find(clear) || places[2];
    svg.appendChild(el('text', { x: pb.x.toFixed(1), y: pb.y.toFixed(1), class: 'lab', 'text-anchor': pb.a, id: 'pole-name', 'data-clear': String(clear(pb)) }, 'the pole'));
    svg.appendChild(el('line', { x1: s[0].toFixed(1), y1: s[1].toFixed(1), x2: g[0].toFixed(1), y2: g[1].toFixed(1), class: 'tie' }));
    svg.appendChild(el('circle', { cx: s[0].toFixed(1), cy: s[1].toFixed(1), r: 5, class: 'star', id: 'star', 'data-up': p[0], 'data-right': p[1] }));
    svg.appendChild(el('circle', { cx: g[0].toFixed(1), cy: g[1].toFixed(1), r: 5, class: 'guard', id: 'guard' }));
    // the Guard's name stands beyond its dot, on the side away from the star: over it, under it, or beside it
    const gx = Math.round(tx), gy = Math.round(ty);
    svg.appendChild(el('text', { x: (g[0] + 9 * gx).toFixed(1), y: (g[1] + (gy < 0 ? -10 : gy > 0 ? 18 : 3.5)).toFixed(1), class: 'lab', 'text-anchor': gy ? 'middle' : gx > 0 ? 'start' : 'end', id: 'guard-name' }, 'the Guard'));
    // the names are drawn last (each has a rim of the page's ground), so that a line or the ring that passes a name does not cut its letters
    svg.querySelectorAll('text').forEach(t => svg.appendChild(t));
    $('pos-say').textContent = LODE.sayPos(DATA, k, year); $('year-say').textContent = LODE.sayYear(DATA, year);
    document.querySelectorAll('#where button').forEach(b => b.setAttribute('aria-pressed', String(+b.dataset.k === k)));
    document.querySelectorAll('#years button').forEach(b => b.setAttribute('aria-pressed', String(+b.dataset.y === year)));
    document.body.setAttribute('data-k', k); document.body.setAttribute('data-year', year);
  }

  function chart() {
    const svg = $('chart'); while (svg.firstChild) svg.removeChild(svg.firstChild); const C = LODE.CHART;
    for (const m of [120, 150, 180, 210, 240]) {
      svg.appendChild(el('line', { x1: C.x0, y1: LODE.cy(m).toFixed(1), x2: C.x1, y2: LODE.cy(m).toFixed(1), class: 'grid' }));
      svg.appendChild(el('text', { x: C.x0 - 5, y: (LODE.cy(m) + 3.5).toFixed(1), class: 'lab', 'text-anchor': 'end' }, m % 60 ? (Math.floor(m / 60) + '½°') : (m / 60 + '°')));
    }
    for (const y of [1560, 1600, 1650, 1700]) svg.appendChild(el('text', { x: LODE.cx(y).toFixed(1), y: C.y1 + 16, class: 'lab', 'text-anchor': y === 1560 ? 'start' : y === 1700 ? 'end' : 'middle' }, y));
    const pts = []; for (let y = C.xa; y <= C.xb; y++) pts.push(LODE.cx(y).toFixed(1) + ',' + LODE.cy(DATA.dist[String(y)]).toFixed(1));
    svg.appendChild(el('polyline', { points: pts.join(' '), class: 'sky', id: 'sky-line' }));
    svg.appendChild(el('line', { x1: 42, y1: 166, x2: 62, y2: 166, class: 'sky' })); svg.appendChild(el('text', { x: 67, y: 169.5, class: 'lab' }, 'the sky of the year'));
    svg.appendChild(el('circle', { cx: 52, cy: 182, r: 4, class: 'dot' })); svg.appendChild(el('text', { x: 67, y: 185.5, class: 'lab' }, 'what a book says'));
    DATA.books.forEach((b, i) => svg.appendChild(el('circle', { cx: LODE.cx(b.year).toFixed(1), cy: LODE.cy(b.shown).toFixed(1), r: 4, class: 'dot' + (b.doubted ? ' doubted' : ''), 'data-i': i })));
    svg.appendChild(el('circle', { cx: -20, cy: -20, r: 8, class: 'here', id: 'here' }));
    const hit = el('rect', { x: C.x0 - 6, y: C.y0 - 6, width: C.x1 - C.x0 + 12, height: C.y1 - C.y0 + 12, class: 'hit', id: 'chart-hit' });
    hit.addEventListener('click', ev => {
      const r = svg.getBoundingClientRect(), x = (ev.clientX - r.left) / r.width * C.w, y = (ev.clientY - r.top) / r.height * C.h; let best = 0, bd = 1e9;
      DATA.books.forEach((b, i) => { const d = Math.hypot(LODE.cx(b.year) - x, LODE.cy(b.shown) - y); if (d < bd) { bd = d; best = i; } });
      choose(best);
    });
    svg.appendChild(hit);
  }

  function choose(i) {
    book = (i + DATA.books.length) % DATA.books.length; const b = DATA.books[book];
    $('here').setAttribute('cx', LODE.cx(b.year).toFixed(1)); $('here').setAttribute('cy', LODE.cy(b.shown).toFixed(1));
    $('book-say').textContent = LODE.sayBook(b); document.body.setAttribute('data-book', book);
  }

  function build() {
    const w = $('where'), ys = $('years');
    DATA.names.forEach((n, i) => { const b = document.createElement('button'); b.type = 'button'; b.textContent = SHORT[i]; b.dataset.k = i; b.setAttribute('aria-label', 'Guards in the ' + n); b.addEventListener('click', () => { k = i; dial(); }); w.appendChild(b); });
    DATA.years.forEach(y => { const b = document.createElement('button'); b.type = 'button'; b.textContent = y; b.dataset.y = y; b.addEventListener('click', () => { year = y; dial(); }); ys.appendChild(b); });
    // the sky turns against the clock for a man who faces north: from the north the Guard goes to the north-west, the west, and so round
    $('turn').addEventListener('click', () => { k = (k + 7) % 8; dial(); });
    $('prev').addEventListener('click', () => choose(book < 0 ? DATA.books.length - 1 : book - 1)); $('next').addEventListener('click', () => choose(book + 1));
    dial(); chart(); choose(0); document.body.setAttribute('data-settled', '1');
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', build); else build();
})();
