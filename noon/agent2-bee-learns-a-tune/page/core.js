// core.js : the model bee (the same steps, in the same order and with the same random numbers, as ../sim.py), the real bees' trips, and
// what the page says and plays for a trip.  No use of the page here: the same code runs in the page and in the test (node).
const BEE = (function () {
  function mulberry32(a) { return function () { a |= 0; a = a + 0x6D2B79F5 | 0; var t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
  // the nest (place 0) and five flowers at the corners of a regular pentagon: 50 m sides, flowers 1 and 5 each 55.9 m from the nest
  function pentagon(side, home) {
    side = side || 50; home = home || 55.9; const R = side / (2 * Math.sin(Math.PI / 5)), pts = [];
    for (let k = 0; k < 5; k++) { const ang = (-90 + 36 + 72 * k) * Math.PI / 180; pts.push([R * Math.cos(ang), R * Math.sin(ang)]); }
    const f1 = pts[4], f5 = pts[0], mid = [(f1[0] + f5[0]) / 2, (f1[1] + f5[1]) / 2], drop = Math.sqrt(home * home - (side / 2) * (side / 2));
    return [[mid[0], mid[1] - drop], pts[4], pts[3], pts[2], pts[1], pts[0]];
  }
  const dist = P => P.map(a => P.map(b => Math.hypot(a[0] - b[0], a[1] - b[1])));
  function startSquare(D) { return D.map((row, i) => { const w = row.map((d, j) => j === i ? 0 : 1 / (d * d)); let s = 0; for (const x of w) s += x; return w.map(x => x / s); }); }
  // the first paper's start for its field (Text S1): from the nest 0.8 to flower 1 and 0.2 to flower 5; from a flower 0.6 to the nearest place and
  // 0.1 to each other; where two places are equally near both have the 0.6, and the flower's chances are then made to sum to 1 (as readings.py)
  function startShare(D) {
    const n = D.length, T = D.map(() => new Array(n).fill(0)); T[0][1] = 0.8; T[0][5] = 0.2;
    for (let i = 1; i < n; i++) { let d = Infinity; for (let j = 0; j < n; j++) if (j !== i && D[i][j] < d) d = D[i][j];
      const w = D[i].map((x, j) => j === i ? 0 : Math.abs(x - d) < 1e-9 ? 0.6 : 0.1); let s = 0; for (const x of w) s += x; for (let j = 0; j < n; j++) T[i][j] = w[j] / s; }
    return T;
  }
  function shortestRound(D) {
    const F = D.length - 1; let best = null, who = [];
    const go = (p, rest) => { if (!rest.length) { let L = D[0][p[0]] + D[p[F - 1]][0]; for (let k = 0; k < F - 1; k++) L += D[p[k]][p[k + 1]]; if (best === null || L < best - 1e-9) { best = L; who = [p.slice()]; } else if (Math.abs(L - best) <= 1e-9) who.push(p.slice()); return; }
      for (let i = 0; i < rest.length; i++) go(p.concat(rest[i]), rest.slice(0, i).concat(rest.slice(i + 1))); };
    go([], Array.from({ length: F }, (_, i) => i + 1)); return { length: best, rounds: who };
  }
  // one model bee's trips: [{ route: [0, ..., 0], length, whole }]
  function bee(seed, D, T0, trips, factor, rule) {
    trips = trips || 40; factor = factor || 2; rule = rule || 'no longer';
    const rnd = mulberry32(seed), n = D.length, F = n - 1, T = T0.map(r => r.slice()), out = []; let best = null;
    for (let trip = 0; trip < trips; trip++) {
      let at = 0, L = 0, whole = false; const route = [0], seen = new Set();
      for (let step = 0; step < 500; step++) {
        const r = rnd(); let acc = 0, nxt = -1;
        for (let j = 0; j < n; j++) { if (j === at) continue; acc += T[at][j]; if (r < acc) { nxt = j; break; } }
        if (nxt < 0) nxt = at !== n - 1 ? n - 1 : n - 2;
        L += D[at][nxt]; route.push(nxt); at = nxt;
        if (at === 0) break;
        seen.add(at);
        if (seen.size === F) { whole = true; L += D[at][0]; route.push(0); break; }
      }
      if (route[route.length - 1] !== 0) { L += D[at][0]; route.push(0); }
      if (whole && (best === null || (rule === 'no longer' ? L <= best + 1e-9 : L < best - 1e-9))) {
        best = best === null ? L : Math.min(best, L);
        const legs = new Map(); for (let k = 0; k + 1 < route.length; k++) legs.set(route[k] * 100 + route[k + 1], [route[k], route[k + 1]]);
        const sorted = [...legs.values()].sort((a, b) => a[0] - b[0] || a[1] - b[1]); for (const [i, j] of sorted) T[i][j] *= factor;
        for (const i of new Set(sorted.map(x => x[0]))) { let s = 0; for (let j = 0; j < n; j++) s += T[i][j]; for (let j = 0; j < n; j++) T[i][j] /= s; }
      }
      out.push({ route, length: L, whole });
    }
    return out;
  }
  function revisits(route) { const seen = new Set(); let k = 0; for (const p of route.slice(1, -1)) { if (seen.has(p)) k++; seen.add(p); } return k; }
  // a real bee's bout, as the paper's table gives it ("12345": the flowers in the order of her landings), made into a route from the nest to the nest
  function realTrip(seq, D) { const route = [0].concat(seq.split('').map(Number), [0]); let L = 0; for (let k = 0; k + 1 < route.length; k++) L += D[route[k]][route[k + 1]]; return { route, length: L, whole: new Set(route).size === D.length }; }
  // the shortest round and nothing else: every flower once (a landing again on the flower she has just left adds no length, but it is not the round)
  const isShortest = (t, S) => t.whole && t.route.length === S.rounds[0].length + 2 && Math.abs(t.length - S.length) < 1e-6;
  // the bells: the nest and the five flowers on a five-note scale (D E F sharp A B), so that the shortest round climbs the scale or comes down it
  const HZ = [293.66, 329.63, 369.99, 440.00, 493.88, 587.33], NOTE = ['D', 'E', 'F sharp', 'A', 'B', 'D above'];
  // when each bell of a trip rings (seconds from its start): a flight takes 6 thousandths of a second for each metre of the straight line
  // between the two places; a landing again on the flower she has just left comes a quarter of a second after
  function times(route, D) { const t = [0]; for (let k = 0; k + 1 < route.length; k++) t.push(t[k] + (route[k] === route[k + 1] ? 0.25 : 0.006 * D[route[k]][route[k + 1]])); return t; }
  const flowers = route => route.slice(1, -1);
  // what the page says of a trip; "model" puts the words "Model bee" before it
  function say(t, k, n, S, model) {
    const f = flowers(t.route), kinds = new Set(f).size, head = (model ? 'Model bee, trip ' : 'Trip ') + k + ' of ' + n + ': ';
    if (!f.length) return head + 'she came home without landing on a flower.';
    const list = 'flower' + (f.length === 1 ? ' ' : 's ') + (f.length <= 24 ? f.join(', ') : f.slice(0, 24).join(', ') + ' and ' + (f.length - 24) + ' more landings'), m = Math.round(t.length) + ' m in straight lines';
    if (isShortest(t, S)) return head + list + ': exactly the shortest round of all five, ' + Math.round(t.length) + ' m.';
    if (kinds < S.rounds[0].length) return head + list + ': ' + (f.length === 1 ? '1 landing' : f.length + ' landings') + ' on ' + kinds + ' of the 5 flowers before she went home, ' + m + '.';
    return head + list + ': ' + f.length + ' landings on all 5 flowers, ' + m + ' (the shortest round is ' + Math.round(S.length) + ' m).';
  }
  // what the page says of a bee: number k (a real bee's number in the paper, or a model bee's number of "models")
  function sayBee(k, trips, S, model, models) {
    const best = trips.filter(t => isShortest(t, S)).length, first = trips.findIndex(t => isShortest(t, S)) + 1;
    const head = model ? 'Model bee number ' + k + ' of ' + models + ': my rebuild of the researchers\u2019 rule, not their program. Tap its button again for the next one. ' : 'Real bee ' + k + ' of the seven: ';
    const round = 'exactly the shortest round (flowers 1, 2, 3, 4, 5 or 5, 4, 3, 2, 1 and nothing else)';
    return head + trips.length + ' trips. ' + (best ? 'She first flew ' + round + ' on trip ' + first + '; ' + (best === 1 ? '1 of her trips is' : best + ' of her trips are') + ' exactly that round.' : 'She never flew ' + round + '.');
  }
  // what the lead says of the chosen bee's first and last trips: the flowers' bells only (the nest's bell opens and closes every trip)
  function sayLead(trips, S, model) {
    const bells = t => { const n = flowers(t.route).length; return n === 0 ? 'no flower bell' : n === 1 ? '1 flower bell' : n + ' flower bells' + (n >= 6 ? ' in a jumble' : ''); };
    const a = trips[0], z = trips[trips.length - 1], way = isShortest(z, S) ? (z.route[1] === 1 ? 'five, straight up the scale' : 'five, straight down the scale') : bells(z);
    return (model ? 'The bee now chosen is not a real one: a model bee, my rebuild of the researchers\u2019 rule, made these ' + trips.length + ' trips. ' : 'Cameras on the flowers kept every landing of her ' + trips.length + ' trips. ') + 'Her first trip rings ' + bells(a) + '; her last rings ' + way + '. The nest\u2019s low bell opens and closes every trip.';
  }
  // a trip as the radar saw it (added 10 December 2026: real bee 3's trips 22 to 25): the page plays it RADAR_SPEED times as fast as it was
  const RADAR_SPEED = 15;
  function clockWords(s) { s = Math.round(s); const m = Math.floor(s / 60), r = s % 60; return (m ? m + ' min ' : '') + r + ' s'; }
  function sayRadar(k, r) { return 'Trip ' + k + ' as the radar saw it, ' + RADAR_SPEED + ' times as fast. She was out for ' + clockWords(r.seconds) + '; the radar swept the field every three seconds. The line is her own path. A bell rings when she comes to a flower; the silences are hers.'; }
  return { mulberry32, pentagon, dist, startSquare, startShare, shortestRound, bee, revisits, realTrip, isShortest, HZ, NOTE, times, flowers, say, sayBee, sayLead, RADAR_SPEED, clockWords, sayRadar };
})();
if (typeof module !== 'undefined') module.exports = BEE;
