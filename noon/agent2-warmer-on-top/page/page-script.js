// page-script.js : the page's own doing: the guesses and the answer; the three mountains and their views to choose from; the picture of months and hours to tap.
(function () {
  const $ = id => document.getElementById(id), NS = 'http://www.w3.org/2000/svg';
  const el = (tag, attrs, text) => { const e = document.createElementNS(NS, tag); for (const k in attrs) e.setAttribute(k, attrs[k]); if (text !== undefined) e.textContent = text; return e; };
  // the chosen mountain, its chosen view (all years, or one site of the lower station) and the chosen square; the square stays chosen
  // when another mountain or view is taken, so that they can be held side by side; a newly chosen mountain opens with all its years
  let done = false, pair = 0, view = 0, selM = WARM.GUESS_MONTH, selH = WARM.GUESS_HOUR;
  // ---- the guess
  WARM.GUESSES.forEach(g => {
    const b = document.createElement('button'); b.type = 'button'; b.textContent = g.label; b.setAttribute('data-v', g.v); b.setAttribute('aria-pressed', 'false');
    b.addEventListener('click', () => {
      if (done) return; done = true; const j = WARM.judge(g.v, DATA);
      [...$('guesses').querySelectorAll('button')].forEach(x => { x.disabled = true; if (+x.getAttribute('data-v') === WARM.ANSWER) x.classList.add('answer'); });
      b.setAttribute('aria-pressed', 'true'); $('guess-say').textContent = j.text; $('after').hidden = false; document.body.setAttribute('data-right', j.right);
      mountains(); views(); draw(); document.body.setAttribute('data-done', '1');
    });
    $('guesses').appendChild(b);
  });
  // ---- the three mountains
  function mountains() {
    const box = $('pairs'); if (box.firstChild) return;
    DATA.pairs.forEach((p, i) => {
      const b = document.createElement('button'); b.type = 'button'; b.textContent = p.top; b.setAttribute('data-pair', p.key); b.setAttribute('aria-pressed', i === pair ? 'true' : 'false');
      b.addEventListener('click', () => { pair = i; view = 0; [...box.querySelectorAll('button')].forEach(x => x.setAttribute('aria-pressed', x === b ? 'true' : 'false')); views(); draw(); });
      box.appendChild(b);
    });
  }
  // ---- the views of the chosen mountain: all years, and each site of the lower station where it was moved
  function views() {
    const box = $('views'), p = DATA.pairs[pair]; while (box.firstChild) box.removeChild(box.firstChild);
    $('moved-say').textContent = p.moved; box.hidden = p.views.length < 2;
    if (p.views.length < 2) return;
    p.views.forEach((v, i) => {
      const b = document.createElement('button'); b.type = 'button'; b.textContent = v.button; b.setAttribute('data-view', v.id); b.setAttribute('aria-pressed', i === view ? 'true' : 'false');
      b.addEventListener('click', () => { view = i; [...box.querySelectorAll('button')].forEach(x => x.setAttribute('aria-pressed', x === b ? 'true' : 'false')); draw(); });
      box.appendChild(b);
    });
  }
  // ---- the picture: twelve months across, the 24 hours of the day down; a square is darker the more often it was warmer on top
  const W = 350, left = 22, top = 16, cw = (W - left) / 12, ch = 20, legendTop = top + 24 * ch + 24, H = legendTop + 53;
  function draw() {
    const svg = $('grid'), p = DATA.pairs[pair], v = p.views[view]; while (svg.firstChild) svg.removeChild(svg.firstChild);
    svg.setAttribute('viewBox', '0 0 ' + W + ' ' + H); svg.setAttribute('data-pair', p.key); svg.setAttribute('data-view', v.id);
    DATA.months.forEach((mo, m) => svg.appendChild(el('text', { x: left + (m + 0.5) * cw, y: top - 5, 'text-anchor': 'middle', class: 'tick month', 'data-m': m }, mo.slice(0, 3))));
    for (let h = 0; h < 24; h++) svg.appendChild(el('text', { x: left - 5, y: top + (h + 0.5) * ch + 3.5, 'text-anchor': 'end', class: 'tick hour', 'data-h': h }, String(h)));
    const frame = el('rect', { id: 'frame', x: 0, y: 0, width: cw + 2, height: ch + 2, fill: 'none', stroke: 'var(--ink)', 'stroke-width': 2, rx: 3, visibility: 'hidden', 'pointer-events': 'none' });
    const tell = (m, h) => {
      selM = m; selH = h; frame.setAttribute('x', left + m * cw - 1); frame.setAttribute('y', top + h * ch - 1); frame.setAttribute('visibility', 'visible');
      $('tip').textContent = WARM.sayCell(p, v, m, h, DATA); $('tip').setAttribute('data-m', m); $('tip').setAttribute('data-h', h); $('tip').setAttribute('data-pair', p.key); $('tip').setAttribute('data-view', v.id);
    };
    for (let m = 0; m < 12; m++) for (let h = 0; h < 24; h++) {
      const c = v.grid[m][h], k = WARM.cls(c[0], c[1]), say = WARM.sayCell(p, v, m, h, DATA);
      const r = el('rect', { x: left + m * cw + 1.5, y: top + h * ch + 1.5, width: cw - 3, height: ch - 3, rx: 2, class: 'cell q' + k, 'data-m': m, 'data-h': h, 'data-k': c[0], 'data-n': c[1], 'data-q': k, tabindex: 0, role: 'button', 'aria-label': say });
      r.addEventListener('click', () => { tell(m, h); $('tip').scrollIntoView({ block: 'nearest' }); }); r.addEventListener('mouseenter', () => tell(m, h)); r.addEventListener('focus', () => tell(m, h));
      r.addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); tell(m, h); } });
      svg.appendChild(r);
    }
    svg.appendChild(frame);
    // the key: seven squares with their words, three to a row so that a phone can read them
    svg.appendChild(el('text', { x: 0, y: legendTop - 7, class: 'tick', id: 'key-name' }, 'Of 100 hours of that month at that hour, warmer on top in:'));
    const sw = 14, colw = W / 3;
    WARM.CLASSES.forEach((name, k) => {
      const x = (k % 3) * colw, y = legendTop + Math.floor(k / 3) * 17;
      svg.appendChild(el('rect', { x: x + 1.5, y: y + 1.5, width: sw - 3, height: 13 - 3, rx: 2, class: 'key q' + k, 'data-q': k }));
      svg.appendChild(el('text', { x: x + sw + 3, y: y + 10, class: 'tick key-word', 'data-q': k }, name));
    });
    $('pair-say').textContent = WARM.sayPair(p, v); $('grid-say').textContent = WARM.sayGrid(v, DATA);
    tell(selM, selH);
  }
  document.body.setAttribute('data-settled', '1');
})();
