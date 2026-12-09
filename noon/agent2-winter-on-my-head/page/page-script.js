// page-script.js : the page's own doing: the line's words as buttons, the answer, the chart with its stacks to tap.
(function () {
  const $ = id => document.getElementById(id), NS = 'http://www.w3.org/2000/svg';
  const el = (tag, attrs, text) => { const e = document.createElementNS(NS, tag); for (const k in attrs) e.setAttribute(k, attrs[k]); if (text !== undefined) e.textContent = text; return e; };
  let picks = [], done = false;
  // ---- the line
  const line = $('line');
  LINE.AROUND.forEach((w, i) => {
    const b = document.createElement('button'); b.type = 'button'; b.className = 'w'; b.textContent = w; b.setAttribute('data-i', i); b.setAttribute('aria-pressed', 'false');
    b.addEventListener('click', () => {
      if (done) return;
      if (picks.includes(i)) picks = picks.filter(x => x !== i); else picks.push(i);
      b.setAttribute('aria-pressed', picks.includes(i) ? 'true' : 'false');
      if (picks.length === 2) finish(picks.slice()); else $('guess-say').textContent = picks.length === 1 ? 'And one more.' : 'Tap two words.';
    });
    line.appendChild(b);
  });
  $('show').addEventListener('click', () => { if (!done) finish(null); });
  function finish(p) {
    done = true; const v = LINE.judge(p);
    [...line.querySelectorAll('button')].forEach(b => {
      const i = +b.getAttribute('data-i'); b.disabled = true; b.setAttribute('aria-pressed', 'false');
      if (LINE.WRONG.includes(i)) { b.classList.add('not-his'); b.innerHTML = '<s></s><b></b>'; b.querySelector('s').textContent = LINE.AROUND[i]; b.querySelector('b').textContent = LINE.FRENCH_HAS[i]; b.setAttribute('aria-label', LINE.AROUND[i] + ': not in the printed French; there: ' + LINE.FRENCH_HAS[i]); }
    });
    $('guess-say').textContent = v.text; $('show').hidden = true; $('frames').hidden = false; $('after').hidden = false; document.body.setAttribute('data-found', v.found === null ? 'shown' : String(v.found));
    draw(); document.body.setAttribute('data-done', '1');
  }
  // ---- the chart: a stack of dots for each decade, "and" above the band of years and "but" below
  const G = { left: 9, r: 4.2, step: 9.4, top: 16 };
  function draw() {
    const svg = $('chart'); while (svg.firstChild) svg.removeChild(svg.firstChild);
    const st = LINE.stacks(SCANS), maxA = Math.max.apply(null, st.map(s => s.and.length)), maxB = Math.max.apply(null, st.map(s => s.but.length));
    const W = 350, pitch = (W - 2 * G.left) / st.length, axisTop = G.top + maxA * G.step + 4, axisBot = axisTop + 20, H = axisBot + 4 + maxB * G.step + 8;
    svg.setAttribute('viewBox', '0 0 ' + W + ' ' + H); svg.setAttribute('data-axis-top', axisTop); svg.setAttribute('data-axis-bot', axisBot);
    svg.appendChild(el('rect', { x: 0, y: axisTop, width: W, height: axisBot - axisTop, fill: 'var(--panel)' }));
    const band = el('rect', { id: 'band', x: 0, y: 0, width: pitch, height: 0, fill: 'none', stroke: 'var(--ink)', 'stroke-width': 1, rx: 3, visibility: 'hidden' }); svg.appendChild(band);
    st.forEach((s, k) => {
      const cx = G.left + k * pitch + pitch / 2;
      svg.appendChild(el('text', { x: cx, y: axisTop + 14, 'text-anchor': 'middle', class: 'tick' }, String(s.d)));
      [['and', s.and, -1], ['but', s.but, 1]].forEach(([which, list, dir]) => {
        if (!list.length) return;
        list.forEach((r, j) => svg.appendChild(el('circle', { cx: cx, cy: dir < 0 ? axisTop - 4 - G.r - j * G.step : axisBot + 4 + G.r + j * G.step, r: G.r, fill: which === 'and' ? 'var(--s1)' : 'var(--s2)', class: 'dot ' + which, 'data-year': r[0] })));
        const h = Math.max(list.length * G.step + 6, 44), y = dir < 0 ? axisTop - h : axisBot, say = LINE.sayStack(s.d, which, list);
        const hit = el('rect', { x: cx - pitch / 2, y: y, width: pitch, height: h, fill: 'transparent', class: 'hit', tabindex: 0, role: 'button', 'aria-label': say.head, 'data-d': s.d, 'data-which': which, 'data-n': list.length });
        const tell = () => { band.setAttribute('x', cx - pitch / 2); band.setAttribute('y', dir < 0 ? axisTop - list.length * G.step - 6 : axisBot); band.setAttribute('height', list.length * G.step + 6); band.setAttribute('visibility', 'visible');
          const t = $('tip'); t.textContent = ''; const b = document.createElement('b'); b.textContent = say.head; t.appendChild(b); t.appendChild(document.createTextNode(' ' + say.body)); t.setAttribute('data-d', s.d); t.setAttribute('data-which', which); };
        // after a tap the words about the stack are brought into sight (they stand under the chart)
        hit.addEventListener('click', () => { tell(); $('tip').scrollIntoView({ block: 'nearest' }); }); hit.addEventListener('mouseenter', tell); hit.addEventListener('focus', tell);
        hit.addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); tell(); } });
        svg.appendChild(hit);
      });
    });
    // the two names, each in the corner its stacks leave empty
    const nA = SCANS.and.length, nB = SCANS.but.length;
    svg.appendChild(el('rect', { x: 214, y: G.top + 2, width: 9, height: 9, fill: 'var(--s1)' })); svg.appendChild(el('text', { x: 228, y: G.top + 10, class: 'val', id: 'name-and' }, 'above, ' + LINE.NAME.and + ': ' + nA));
    svg.appendChild(el('rect', { x: 214, y: G.top + 18, width: 9, height: 9, fill: 'var(--s2)' })); svg.appendChild(el('text', { x: 228, y: G.top + 26, class: 'val', id: 'name-but' }, 'below, ' + LINE.NAME.but + ': ' + nB));
    $('chart-say').textContent = LINE.sayChart(SCANS);
  }
  document.body.setAttribute('data-settled', '1');
})();
