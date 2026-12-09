// page-script.js : the page's own doing: the guesses, the answer, the bars to tap, the seven hens to tap in threes.
(function () {
  const $ = id => document.getElementById(id), NS = 'http://www.w3.org/2000/svg';
  const el = (tag, attrs, text) => { const e = document.createElementNS(NS, tag); for (const k in attrs) e.setAttribute(k, attrs[k]); if (text !== undefined) e.textContent = text; return e; };
  let done = false;
  // ---- the guess
  PECK.GUESSES.forEach(g => {
    const b = document.createElement('button'); b.type = 'button'; b.textContent = g.label; b.setAttribute('data-v', g.v); b.setAttribute('aria-pressed', 'false');
    b.addEventListener('click', () => {
      if (done) return; done = true; const j = PECK.judge(g.v, DATA);
      [...$('guesses').querySelectorAll('button')].forEach(x => { x.disabled = true; if (+x.getAttribute('data-v') === 2) x.classList.add('answer'); });
      b.setAttribute('aria-pressed', 'true'); $('guess-say').textContent = j.text; $('after').hidden = false; document.body.setAttribute('data-right', j.right);
      draw(); document.body.setAttribute('data-done', '1');
    });
    $('guesses').appendChild(b);
  });
  // ---- the bars: the groups by their circles in 100 trios; the first bar (no circle at all) stands a little apart
  function draw() {
    const svg = $('bars'); while (svg.firstChild) svg.removeChild(svg.firstChild);
    const W = 350, top = 18, base = 190, H = 232, left = 8, gap0 = 10, gapc = 6, n = DATA.bins.length, bw = (W - 2 * left - gap0 - gapc) / n, max = Math.max.apply(null, DATA.bins), k = (base - top - 12) / max;
    svg.setAttribute('viewBox', '0 0 ' + W + ' ' + H); svg.setAttribute('data-base', base);
    svg.appendChild(el('line', { x1: 0, y1: base, x2: W, y2: base, stroke: 'var(--line)', 'stroke-width': 1 }));
    // the frame of the tapped bar: as tall as the bar and its number, no taller
    const band = el('rect', { id: 'band', x: 0, y: top, width: bw, height: base - top, fill: 'none', stroke: 'var(--ink)', 'stroke-width': 1, rx: 3, visibility: 'hidden' }); svg.appendChild(band);
    const x0 = i => left + i * bw + (i > 0 ? gap0 : 0);
    DATA.bins.forEach((v, i) => {
      const x = x0(i), h = Math.max(v * k, v ? 2 : 0);
      svg.appendChild(el('rect', { x: x + 1, y: base - h, width: bw - 2, height: h, rx: 2, fill: 'var(--s1)', class: 'bar', 'data-k': i, 'data-n': v }));
      svg.appendChild(el('text', { x: x + bw / 2, y: base - h - 4, 'text-anchor': 'middle', class: 'val num', 'data-k': i }, String(v)));
      const say = PECK.sayBar(i, DATA), hit = el('rect', { x: x, y: top, width: bw, height: base - top + 14, fill: 'transparent', class: 'hit', tabindex: 0, role: 'button', 'aria-label': say, 'data-k': i });
      const tell = () => { band.setAttribute('x', x); band.setAttribute('y', base - h - 16); band.setAttribute('height', h + 16); band.setAttribute('visibility', 'visible'); $('tip').textContent = say; $('tip').setAttribute('data-k', i); };
      hit.addEventListener('click', () => { tell(); $('tip').scrollIntoView({ block: 'nearest' }); }); hit.addEventListener('mouseenter', tell); hit.addEventListener('focus', tell);
      hit.addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); tell(); } });
      svg.appendChild(hit);
    });
    // under the bars: "none" under the first; then the edges 5, 10, 15 and 20 under the others (no 0: the second bar begins above none),
    // and 25 under the mark of coin tosses, which stands a little clear of the last bar
    const xc = x0(1) + 10 * bw + gapc;
    svg.appendChild(el('text', { x: x0(0) + bw / 2, y: base + 14, 'text-anchor': 'middle', class: 'tick' }, 'none'));
    [5, 10, 15, 20].forEach(t => svg.appendChild(el('text', { x: x0(1) + (t / 2.5) * bw, y: base + 14, 'text-anchor': 'middle', class: 'tick', 'data-edge': t }, String(t))));
    svg.appendChild(el('text', { x: xc, y: base + 14, 'text-anchor': 'middle', class: 'tick', 'data-edge': 25 }, '25'));
    svg.appendChild(el('text', { x: W / 2, y: H - 6, 'text-anchor': 'middle', class: 'tick', id: 'axis-name' }, 'circles in 100 trios'));
    // where coin tosses stand: at 25
    svg.appendChild(el('line', { x1: xc, y1: top + 14, x2: xc, y2: base, stroke: 'var(--s2)', 'stroke-width': 2, 'stroke-dasharray': '4 3', id: 'chance' }));
    svg.appendChild(el('text', { x: xc - 4, y: top + 10, 'text-anchor': 'end', class: 'val', id: 'chance-name' }, 'coin tosses: 25 on average'));
    $('bars-say').textContent = PECK.sayBars(DATA);
    hens();
  }
  // ---- the flock of 1922: seven hens, tapped in threes
  let pick = [], tried = new Set(), found = false;
  function hens() {
    const box = $('hens'); if (box.firstChild) return; const pk = PECK.pecksFn(DATA);
    DATA.hens.forEach(h => {
      const b = document.createElement('button'); b.type = 'button'; b.className = 'hen'; b.setAttribute('data-hen', h); b.setAttribute('aria-pressed', 'false');
      const cnt = PECK.counts(DATA)[DATA.hens.indexOf(h)]; b.innerHTML = '<b></b><small></small>'; b.querySelector('b').textContent = h; b.querySelector('small').textContent = 'pecks ' + cnt;
      b.addEventListener('click', () => {
        if (pick.length === 3) { pick = []; [...box.querySelectorAll('button')].forEach(x => { x.setAttribute('aria-pressed', 'false'); x.classList.remove('circle'); }); }
        if (pick.includes(h)) pick = pick.filter(x => x !== h); else pick.push(h);
        b.setAttribute('aria-pressed', pick.includes(h) ? 'true' : 'false');
        if (pick.length < 3) { $('trio-say').textContent = pick.length === 0 ? 'Tap three hens.' : pick.length === 1 ? 'Two more.' : 'One more.'; return; }
        const t = PECK.trio(pick, DATA); tried.add(pick.slice().sort().join(' '));
        if (t.kind === 'circle') { found = true; [...box.querySelectorAll('button[aria-pressed=true]')].forEach(x => x.classList.add('circle')); }
        $('trio-say').textContent = t.text + (t.kind === 'circle' ? PECK.sayFound(DATA) : ' Tap another hen to begin a new trio.');
        $('trio-count').textContent = 'Trios looked at: ' + tried.size + ' of ' + PECK.trios(DATA.hens.length) + '.' + (found ? ' The circle is found.' : '');
        document.body.setAttribute('data-trios', tried.size); document.body.setAttribute('data-found', found ? '1' : '0');
      });
      box.appendChild(b);
    });
  }
  document.body.setAttribute('data-settled', '1');
})();
