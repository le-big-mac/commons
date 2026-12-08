// core.js -- the entry program of sim/entry.py, written again for the page: a body falling into an atmosphere with no lift.
// The same equations, the same steps (fourth order; each no longer than a second, nor than lets the body fall 50 m or lose 2 in 1,000 of
// its speed), the same two atmospheres.  test-port.js holds what this gives against what the Python program gives.
(function (root) {
  var A = {}; A.G0 = 9.80665; A.EARTH = { R: 6371000.0, mu: 3.986004418e14 };
  var R0 = 6356766.0, RSTAR = 8314.32, M0 = 28.9644;
  var HB = [0.0, 11000.0, 20000.0, 32000.0, 47000.0, 51000.0, 71000.0, 84852.0], LB = [-0.0065, 0.0, 0.0010, 0.0028, 0.0, -0.0028, -0.0020], TB = [288.15], PB = [101325.0];
  for (var i = 0; i < 7; i++) { var dh = HB[i + 1] - HB[i], t = TB[i] + LB[i] * dh; TB.push(t);
    PB.push(LB[i] === 0 ? PB[i] * Math.exp(-A.G0 * M0 * dh / (RSTAR * TB[i])) : PB[i] * Math.pow(TB[i] / t, A.G0 * M0 / (RSTAR * LB[i]))); }
  var UP = [[86, 6.958e-6], [90, 3.416e-6], [95, 1.393e-6], [100, 5.604e-7], [105, 2.325e-7], [110, 9.708e-8], [115, 4.289e-8], [120, 2.222e-8], [130, 8.152e-9], [140, 3.831e-9],
    [150, 2.076e-9], [160, 1.233e-9], [180, 5.194e-10], [200, 2.541e-10], [250, 6.073e-11], [300, 1.916e-11], [400, 2.803e-12], [500, 5.215e-13]];
  A.std76 = function (h) {          // density in kg/m^3 at the geometric height h in metres
    if (h < 0) h = 0;
    if (h <= 86000) { var H = R0 * h / (R0 + h), i = 6; while (i > 0 && H < HB[i]) i--; var dh = H - HB[i], T = TB[i] + LB[i] * dh;
      var p = LB[i] === 0 ? PB[i] * Math.exp(-A.G0 * M0 * dh / (RSTAR * TB[i])) : PB[i] * Math.pow(TB[i] / T, A.G0 * M0 / (RSTAR * LB[i])); return p * M0 / (RSTAR * T); }
    var z = h / 1000; if (z >= UP[UP.length - 1][0]) return UP[UP.length - 1][1] * Math.exp(-(z - UP[UP.length - 1][0]) / 60.0);
    var k = 0; while (UP[k + 1][0] < z) k++; return Math.exp(Math.log(UP[k][1]) + (Math.log(UP[k + 1][1]) - Math.log(UP[k][1])) * (z - UP[k][0]) / (UP[k + 1][0] - UP[k][0])); };
  A.std76T = function (h) { var hh = Math.min(Math.max(h, 0), 86000), H = R0 * hh / (R0 + hh), i = 6; while (i > 0 && H < HB[i]) i--; return TB[i] + LB[i] * (H - HB[i]); };
  A.exponential = function (rho0, H) { return function (h) { return rho0 * Math.exp(-h / H); }; };
  A.formula = function (v0, angleDeg, H) { return v0 * v0 * Math.sin(angleDeg * Math.PI / 180) / (2 * Math.E * H) / A.G0; };
  // fly: o = { rho: function, h0: 120000, gravity: true, keep: false }.  Returns { peak (in g0), hPeak, vPeak, tPeak, hEnd, vEnd, tEnd, why, track }.
  A.fly = function (v0, angleDeg, B, o) {
    o = o || {}; var rho = o.rho || A.std76, h0 = o.h0 == null ? 120000.0 : o.h0, gravity = o.gravity !== false, keep = !!o.keep, R = A.EARTH.R, mu = A.EARTH.mu;
    var r = R + h0, v = v0, gam = -angleDeg * Math.PI / 180, t = 0, best = [-1, 0, 0, 0], prev = [], track = [], why = 'the ground';
    function f(v, gam, r) { var h = r - R, a = rho(h) * v * v / (2.0 * B); if (!gravity) return [-a, 0.0, v * Math.sin(gam), a];
      var g = mu / (r * r); return [-a - g * Math.sin(gam), (v / r - g / v) * Math.cos(gam), v * Math.sin(gam), a]; }
    for (;;) {
      var h = r - R, a = f(v, gam, r)[3]; prev.push([t, a, h, v]); if (prev.length > 3) prev.shift();
      if (keep) track.push([t, h, v, -gam * 180 / Math.PI, a / A.G0]);
      if (prev.length === 3 && prev[1][1] >= prev[0][1] && prev[1][1] >= prev[2][1] && prev[1][1] > best[0]) {
        var t0 = prev[0][0], a0 = prev[0][1], t1 = prev[1][0], a1 = prev[1][1], t2 = prev[2][0], a2 = prev[2][1];
        var den = (t0 - t1) * (t0 - t2) * (t1 - t2), AA = (t2 * (a1 - a0) + t1 * (a0 - a2) + t0 * (a2 - a1)) / den, BB = (t2 * t2 * (a0 - a1) + t1 * t1 * (a2 - a0) + t0 * t0 * (a1 - a2)) / den, tp, ap;
        if (AA < 0) { tp = -BB / (2 * AA); ap = AA * tp * tp + BB * tp + (a0 - AA * t0 * t0 - BB * t0); } else { tp = t1; ap = a1; }
        best = [ap, prev[1][2], prev[1][3], tp]; }
      if (h <= 0) break;
      if (v < 30.0) { why = 'slower than 30 m/s'; break; }
      if (h > h0 + 1000.0 && Math.sin(gam) > 0) { why = 'it left the atmosphere again'; break; }
      if (t > 20000.0) { why = 'more than 20,000 seconds'; break; }
      var dt = Math.min(1.0, 50.0 / Math.max(1.0, Math.abs(v * Math.sin(gam))), 0.002 * v / Math.max(a, 1e-9));
      var k1 = f(v, gam, r), k2 = f(v + 0.5 * dt * k1[0], gam + 0.5 * dt * k1[1], r + 0.5 * dt * k1[2]), k3 = f(v + 0.5 * dt * k2[0], gam + 0.5 * dt * k2[1], r + 0.5 * dt * k2[2]), k4 = f(v + dt * k3[0], gam + dt * k3[1], r + dt * k3[2]);
      v += dt * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0]) / 6; gam += dt * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1]) / 6; r += dt * (k1[2] + 2 * k2[2] + 2 * k3[2] + k4[2]) / 6; t += dt; }
    var out = { peak: best[0] / A.G0, hPeak: best[1], vPeak: best[2], tPeak: best[3], hEnd: r - R, vEnd: v, tEnd: t, why: why }; if (keep) out.track = track; return out; };
  // ---- the page's question, its choices and its sentences
  A.PATHS = [{ key: 'orbit', v: 7800.0, angle: 1.5, name: 'From orbit', say: 'from a low orbit (7.8 km a second, 1.5 degrees below the horizontal)' },
    { key: 'steep', v: 7000.0, angle: 30.0, name: 'Steeply', say: 'steeply (7 km a second, 30 degrees below the horizontal)' },
    { key: 'moon', v: 11000.0, angle: 6.5, name: 'From the Moon', say: 'from the Moon (11 km a second, 6.5 degrees below the horizontal)' }];
  A.BODIES = [20, 60, 200, 600, 2000];
  A.AIRS = [{ key: 'standard', name: 'The real air', say: 'in the real air' }, { key: 'even', name: 'Even air', say: 'in air that thins evenly' }];
  A.SEE = [['moon', 60, 600, 'standard', 'The same two capsules coming back from the Moon'], ['orbit', 60, 600, 'even', 'The same two from orbit, in air that thins evenly'], ['orbit', 20, 200, 'standard', 'From orbit, 20 against 200: nearly the same']];
  A.air = function (key) { return key === 'even' ? A.exponential(1.225, 7200.0) : A.std76; };
  A.Q1 = ['The heavy one', 'The light one', 'Both the same'];
  A.g2 = function (x) { return (Math.round(x * 100 + 1e-9) / 100).toFixed(2); };
  A.km = function (h) { return String(Math.round(h / 1000)); };
  A.pct = function (a, b) { return String(Math.round(100 * Math.abs(a / b - 1) + 1e-9)); };
  // the air's temperature in kelvin: the standard's up to 86 km (above, this page draws none); air that thins evenly is equally warm at every height
  A.TEVEN = A.G0 * M0 * 7200.0 / RSTAR;
  A.airT = function (airKey, h) { return airKey === 'even' ? A.TEVEN : A.std76T(h); };
  A.degC = function (T) { var c = Math.floor(T - 273.15 + 0.5); return (c < 0 ? '\u2212' : '') + Math.abs(c); };
  // (the air's temperature at the worst moment is said only where it decides: on the steep path)
  A.sayBody = function (name, x, airKey, tie) { return name + ': ' + A.g2(x.peak) + ' g at its worst, ' + A.km(x.hPeak) + ' km up' + (tie ? ', where the air is at ' + A.degC(A.airT(airKey, x.hPeak)) + ' \u00b0C' : ''); };
  A.tied = function (pathKey) { return pathKey === 'steep'; };
  A.sayTie = function (pathKey, airKey) { return !A.tied(pathKey) ? '' : airKey === 'even' ? 'The dotted lines run to the air\u2019s temperature at each worst moment: in this air it is the same everywhere.' : 'The dotted lines run to the air\u2019s temperature at each worst moment: on a steep fall, the colder the air there, the harder the braking.'; };
  A.sayDiff = function (B1, B2, r) {
    if (B1 === B2) return 'They are one and the same body.';
    var firstHarder = r[0].peak > r[1].peak, d = A.pct(Math.max(r[0].peak, r[1].peak), Math.min(r[0].peak, r[1].peak));
    if (d === '0') return 'They are braked equally hard, to within 1 in 200.';
    var who = 'The ' + ((B1 < B2) === firstHarder ? 'lighter' : 'heavier') + ' one is braked ', ratio = Math.max(r[0].peak, r[1].peak) / Math.min(r[0].peak, r[1].peak);
    return +d >= 50 ? who + (Math.round(ratio * 10 + 1e-9) / 10).toFixed(1) + ' times as hard.' : who + d + ' in 100 harder.'; };
  // a body that the air has slowed to 30 m a second before the ground: the program leaves it there, and the page says so
  A.sayEnd = function (B, x) { return x.why === 'the ground' ? '' : 'The body of ' + B.toLocaleString('en-US') + ' is down to 30 m a second ' + A.km(x.hEnd) + ' km up; the program stops following it there.'; };
  A.pair = function (pathKey, B1, B2, airKey) {          // the two falls of a chart: [light, heavy] as given, each with its track
    var P = A.PATHS.filter(function (x) { return x.key === pathKey; })[0], rho = A.air(airKey);
    return [A.fly(P.v, P.angle, B1, { rho: rho, keep: true }), A.fly(P.v, P.angle, B2, { rho: rho, keep: true })]; };
  A.verdict1 = function (guess, r) {          // r: the page's first pair, light then heavy, from a low orbit in the real air
    var what = 'the light capsule is braked at ' + A.g2(r[0].peak) + ' g at its worst and the heavy one at ' + A.g2(r[1].peak) + ' g, ' + A.pct(r[1].peak, r[0].peak) + ' in 100 harder (1 g: 9.8 metres a second of speed lost every second)';
    if (guess === 'The heavy one') return '\u2713 You said the heavy one. By this page\u2019s program ' + what + '. In print you will find \u201cboth the same\u201d; one report of 1958 gives both answers, as you will see.';
    if (guess === 'Both the same') return 'Half right: \u201cboth the same\u201d stands in print, and it is true of air that thins by the same factor with every kilometre climbed. In the real air, by this page\u2019s program, ' + what + '. A report of 1958 that says \u201cboth the same\u201d also draws the difference, in a figure.';
    return '\u2717 You said the light one. By this page\u2019s program ' + what + '. For other pairs and on other paths it can be the light one: try it below.'; };
  // where a fall is heading at its worst moment: degrees below the horizontal, from its track
  A.heading = function (x) { var k = 0; for (var i = 1; i < x.track.length; i++) if (x.track[i][4] > x.track[k][4]) k = i; return (Math.round(x.track[k][3] * 10 + 1e-9) / 10).toFixed(1); };
  A.sayHeading = function (pathKey, B1, B2, r) { if (pathKey !== 'moon') return ''; var P = A.PATHS.filter(function (x) { return x.key === pathKey; })[0];
    return B1 === B2 ? 'At its worst moment it is heading ' + A.heading(r[0]) + ' degrees below the horizontal; it began at ' + P.angle + '.' : 'At its worst moment the first is heading ' + A.heading(r[0]) + ' degrees below the horizontal and the second ' + A.heading(r[1]) + '; both began at ' + P.angle + '. Each path is at its flattest a few seconds before that moment; the height changes least about then, which I take to be why the humps are pointed.'; };
  A.sayPair = function (pathKey, B1, B2, airKey, r) {          // the whole of what stands under the second chart, in one piece (for a reader that cannot see it)
    var P = A.PATHS.filter(function (x) { return x.key === pathKey; })[0], air = A.AIRS.filter(function (x) { return x.key === airKey; })[0];
    var s = 'Falling ' + P.say + ', ' + air.say + ', ' + A.sayBody('the body of ' + B1.toLocaleString('en-US'), r[0], airKey, A.tied(pathKey)) + '; ' + A.sayBody('the body of ' + B2.toLocaleString('en-US'), r[1], airKey, A.tied(pathKey)) + '. ' + A.sayDiff(B1, B2, r);
    var e = [A.sayHeading(pathKey, B1, B2, r), A.sayEnd(B1, r[0]), B1 === B2 ? '' : A.sayEnd(B2, r[1])].filter(function (x) { return x; }).join(' '); return e ? s + ' ' + e : s; };
  // how hard a fall is braked at the height h (in metres), from its track, by a straight line between two steps; null where the track does not reach
  A.at = function (track, h) { if (!track.length || h > track[0][1] || h < track[track.length - 1][1]) return null; var lo = 0, hi = track.length - 1;
    while (hi - lo > 1) { var m = (lo + hi) >> 1; if (track[m][1] >= h) lo = m; else hi = m; }
    var a = track[lo], b = track[hi]; return a[1] === b[1] ? a[4] : a[4] + (b[4] - a[4]) * (a[1] - h) / (a[1] - b[1]); };
  // what a chart says of one height (h in whole kilometres) when a finger rests on it
  A.sayAt = function (h, names, r, airKey) {
    function one(name, x) { var a = A.at(x.track, h * 1000); return a == null ? name + ' is no longer followed' : name + ' is braked at ' + A.g2(a) + ' g'; }
    var t = (airKey === 'even' || h <= 86) ? ', where the air is at ' + A.degC(A.airT(airKey, h * 1000)) + ' \u00b0C' : '';
    return h + ' km up' + t + ': ' + one(names[0], r[0]) + ', ' + one(names[1], r[1]) + '.'; };
  if (typeof module !== 'undefined' && module.exports) module.exports = A; else root.ENTRY = A;
})(typeof window !== 'undefined' ? window : this);
