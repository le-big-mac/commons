// page-script.js : the page's own doing: which bee, which trip, the field's picture, the strip of trips, and the bells.
(function () {
  const $ = id => document.getElementById(id), NS = 'http://www.w3.org/2000/svg';
  const el = (tag, attrs, text) => { const e = document.createElementNS(NS, tag); for (const k in attrs) e.setAttribute(k, attrs[k]); if (text !== undefined) e.textContent = text; return e; };
  const P = BEE.pentagon(), D = BEE.dist(P), S = BEE.shortestRound(D), T0 = BEE.startShare(D), MODELS = 1000;          // the model bee: the first paper's recipe for this field, its tie shared
  let who = 'real 3', trips = [], cur = 0, modelSeed = 0, timers = [], ctx = null, playing = false;
  const isModel = () => who === 'model';
  // ---- the bells: a soft bell for each place (three partials that die away); nothing sounds before a tap
  function ring(place, when) {
    if (!ctx) return; const f = BEE.HZ[place], t0 = ctx.currentTime + when, out = ctx.createGain(); out.gain.value = place === 0 ? 0.16 : 0.22; out.connect(ctx.destination);
    [[1, 1, 1.8], [2, 0.3, 1.1], [3.01, 0.12, 0.7]].forEach(([m, a, d]) => { const o = ctx.createOscillator(), g = ctx.createGain(); o.type = 'sine'; o.frequency.value = f * m; g.gain.setValueAtTime(0.0001, t0); g.gain.exponentialRampToValueAtTime(a, t0 + 0.008); g.gain.exponentialRampToValueAtTime(0.0001, t0 + d); o.connect(g); g.connect(out); o.start(t0); o.stop(t0 + d + 0.05); });
  }
  // a tap on "Stop" (the third button while anything plays) ends the playing; bells already struck die away
  function stop() { timers.forEach(clearTimeout); timers = []; playing = false; document.body.setAttribute('data-playing', '0'); $('mark').setAttribute('visibility', 'hidden'); $('all').textContent = 'Play all her trips'; }
  // play trip k (from 0), then call done
  function playTrip(k, done) {
    show(k); const t = trips[k], at = BEE.times(t.route, D), X = xy();
    if (!ctx) { const AC = window.AudioContext || window.webkitAudioContext; if (AC) ctx = new AC(); } if (ctx && ctx.state === 'suspended') ctx.resume();
    document.body.setAttribute('data-playing', '1'); document.body.setAttribute('data-rung', '0'); playing = true; $('all').textContent = 'Stop';
    // the picture and the words under it are brought onto the screen if they are below it
    if ($('trip-say').getBoundingClientRect().bottom > window.innerHeight) $('trip-say').scrollIntoView({ block: 'end' });
    t.route.forEach((p, i) => { ring(p, at[i] + 0.05); timers.push(setTimeout(() => { const m = $('mark'); m.setAttribute('cx', X[p][0]); m.setAttribute('cy', X[p][1]); m.setAttribute('visibility', 'visible'); document.body.setAttribute('data-rung', i + 1); }, 1000 * at[i] + 50)); });
    timers.push(setTimeout(() => { if (done) done(); else stop(); }, 1000 * at[at.length - 1] + 700));
  }
  function playAll(k) { if (k >= trips.length) { stop(); return; } playTrip(k, () => playAll(k + 1)); }
  // ---- a trip as the radar saw it (eleven trips of real bees 1 to 5): her own path in the field, each fix at its own time, RADAR_SPEED times as fast;
  // the nest's bell at her first fix and her last, a flower's bell where the data has one (the rule is the study's, not the page's)
  const radarOf = k => { const m = /^real (\d)$/.exec(who); return (m && DATA.radar[m[1]] && DATA.radar[m[1]][k + 1]) || null; };
  const offerStop = () => { const a = $('all'), ts = $('trip-say'); a.textContent = 'Stop'; if (ts.getBoundingClientRect().bottom > window.innerHeight) ts.scrollIntoView({ block: 'end' }); };          // as playTrip does: the third button stops; the picture and its words come onto the screen
  function playRadar(k) {
    const r = radarOf(k); if (!r) return; stop(); show(k); const X = xy(), g = $('legs'), sp = BEE.RADAR_SPEED, q = p => (cx + sc * p[1]).toFixed(1) + ',' + (cy - sc * p[2]).toFixed(1);
    if (!ctx) { const AC = window.AudioContext || window.webkitAudioContext; if (AC) ctx = new AC(); } if (ctx && ctx.state === 'suspended') ctx.resume();
    g.setAttribute('class', 'dim'); const line = el('polyline', { id: 'track', class: 'track', points: q(r.points[0]), 'data-n': 1, 'data-bells': '' }); g.appendChild(line);
    document.body.setAttribute('data-playing', '1'); document.body.setAttribute('data-rung', '0'); document.body.setAttribute('data-radar', k + 1); $('trip-say').textContent = BEE.sayRadar(k + 1, r); playing = true; offerStop();
    const bellAt = (place, at, n) => { ring(place, at / sp + 0.05); timers.push(setTimeout(() => { const m = $('mark'); m.setAttribute('cx', X[place][0]); m.setAttribute('cy', X[place][1]); m.setAttribute('visibility', 'visible'); document.body.setAttribute('data-rung', n); line.setAttribute('data-bells', line.getAttribute('data-bells') + place); }, 1000 * at / sp + 50)); };
    r.points.forEach((p, i) => { if (i) timers.push(setTimeout(() => { line.setAttribute('points', line.getAttribute('points') + ' ' + q(p)); line.setAttribute('data-n', i + 1); }, 1000 * p[0] / sp + 50)); });
    bellAt(0, 0, 1); r.bells.forEach((b, i) => bellAt(b[1], b[0], i + 2)); bellAt(0, r.seconds, r.bells.length + 2);
    timers.push(setTimeout(() => stop(), 1000 * r.seconds / sp + 700));
  }
  // ---- the field: the nest and the five flowers; the chosen trip as lines from place to place
  const W = 350, H = 270, sc = 1.6, cx = W / 2, cy = 106;          // 14 more above the pentagon than before 10 December: one radar track loops 16 m beyond flower 3
  const xy = () => P.map(p => [cx + sc * p[0], cy - sc * p[1]]);
  function field() {
    const svg = $('field'), X = xy(); while (svg.firstChild) svg.removeChild(svg.firstChild); svg.setAttribute('viewBox', '0 0 ' + W + ' ' + H);
    svg.appendChild(el('g', { id: 'legs' }));
    X.forEach((p, i) => { svg.appendChild(el('circle', { cx: p[0], cy: p[1], r: i === 0 ? 7 : 11, class: i === 0 ? 'nest' : 'flower', 'data-place': i }));
      svg.appendChild(el('text', { x: p[0], y: i === 0 ? p[1] + 20 : p[1] + 4, 'text-anchor': 'middle', class: i === 0 ? 'lab' : 'num' }, i === 0 ? 'nest' : String(i))); });
    svg.appendChild(el('circle', { id: 'mark', cx: 0, cy: 0, r: 15, class: 'mark', visibility: 'hidden' }));
  }
  function drawTrip(t) {
    const g = $('legs'), X = xy(); while (g.firstChild) g.removeChild(g.firstChild); g.removeAttribute('class'); const n = t.route.length - 1;
    for (let k = 0; k < n; k++) { const a = t.route[k], b = t.route[k + 1];
      if (a === b) { g.appendChild(el('circle', { cx: X[a][0] + 13, cy: X[a][1] - 13, r: 8, class: 'loop' })); continue; }
      g.appendChild(el('line', { x1: X[a][0], y1: X[a][1], x2: X[b][0], y2: X[b][1], class: 'leg' + (BEE.isShortest(t, S) ? ' best' : '') + (isModel() ? ' model' : ''), 'data-leg': a + '-' + b })); }
  }
  // ---- the strip: a bar for each trip, as tall as its landings; the exact shortest rounds in the other colour
  function strip() {
    const svg = $('strip'); while (svg.firstChild) svg.removeChild(svg.firstChild); const n = trips.length, w = 350, h = 74, base = 60, bw = (w - 4) / Math.max(n, 20), max = Math.max.apply(null, trips.map(t => BEE.flowers(t.route).length).concat([5]));
    svg.setAttribute('viewBox', '0 0 ' + w + ' ' + h); svg.appendChild(el('line', { x1: 0, y1: base, x2: w, y2: base, class: 'axis' }));
    trips.forEach((t, k) => { const f = BEE.flowers(t.route).length, hh = Math.max(3, f * (base - 6) / max), x = 2 + k * bw;
      svg.appendChild(el('rect', { x: x + 0.5, y: base - hh, width: Math.max(bw - 1, 2), height: hh, rx: 1.5, class: 'bar' + (BEE.isShortest(t, S) ? ' best' : ''), 'data-k': k, 'data-n': f }));
      const hit = el('rect', { x: x, y: 0, width: bw, height: h, class: 'hit', 'data-k': k, tabindex: 0, role: 'button', 'aria-label': BEE.say(t, k + 1, n, S, isModel()) });
      hit.addEventListener('click', () => { stop(); playTrip(k); }); hit.addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); stop(); playTrip(k); } }); svg.appendChild(hit); });
    svg.appendChild(el('rect', { id: 'here', x: 0, y: 0, width: bw, height: base + 2, rx: 2, class: 'here' }));
    svg.appendChild(el('text', { x: 2, y: h - 2, class: 'lab' }, 'trip 1')); svg.appendChild(el('text', { x: 2 + n * bw, y: h - 2, 'text-anchor': 'end', class: 'lab' }, 'trip ' + n));
  }
  function show(k) {
    cur = k; const t = trips[k]; drawTrip(t); $('trip-say').textContent = BEE.say(t, k + 1, trips.length, S, isModel()); const bar = document.querySelector('#strip rect.bar[data-k="' + k + '"]'), hb = +bar.getAttribute('height');
    $('here').setAttribute('x', 2 + k * (350 - 4) / Math.max(trips.length, 20)); $('here').setAttribute('y', +bar.getAttribute('y') - 3); $('here').setAttribute('height', hb + 5);
    document.body.setAttribute('data-trip', k + 1); document.body.removeAttribute('data-radar'); $('prev').disabled = k === 0; $('next').disabled = k === trips.length - 1; $('radar-line').hidden = !radarOf(k);
  }
  // ---- which bee
  function choose(w) {
    stop(); who = w;
    if (w === 'model') { modelSeed = modelSeed % MODELS + 1; trips = BEE.bee(modelSeed, D, T0, 40).map(t => ({ route: t.route, length: t.length, whole: t.whole })); }
    else trips = DATA.real[w.split(' ')[1]].map(s => BEE.realTrip(s, D));
    [...document.querySelectorAll('#bees button')].forEach(b => b.setAttribute('aria-pressed', b.getAttribute('data-who') === w ? 'true' : 'false'));
    $('bee-say').textContent = BEE.sayBee(w === 'model' ? modelSeed : +w.split(' ')[1], trips, S, w === 'model', MODELS); $('lead-bee').textContent = BEE.sayLead(trips, S, w === 'model');
    document.body.setAttribute('data-who', w === 'model' ? 'model ' + modelSeed : w); strip(); show(0);
  }
  DATA.order.forEach(k => { const b = document.createElement('button'); b.type = 'button'; b.textContent = k; b.setAttribute('data-who', 'real ' + k); b.setAttribute('aria-label', 'Real bee ' + k); b.setAttribute('aria-pressed', 'false'); b.addEventListener('click', () => choose('real ' + k)); $('bees').appendChild(b); });
  { const b = document.createElement('button'); b.type = 'button'; b.id = 'model'; b.textContent = 'a model bee (my rebuild)'; b.setAttribute('data-who', 'model'); b.setAttribute('aria-pressed', 'false'); b.addEventListener('click', () => choose('model')); $('bees').appendChild(b); }
  $('first').addEventListener('click', () => { stop(); playTrip(0); }); $('last').addEventListener('click', () => { stop(); playTrip(trips.length - 1); });
  $('all').addEventListener('click', () => { if (playing) stop(); else playAll(0); }); $('radar').addEventListener('click', () => playRadar(cur));
  $('prev').addEventListener('click', () => { stop(); if (cur > 0) playTrip(cur - 1); }); $('next').addEventListener('click', () => { stop(); if (cur < trips.length - 1) playTrip(cur + 1); });
  field(); choose('real 3'); document.body.setAttribute('data-settled', '1');
})();
