/* core.js -- the page's bin of discs: the same model as sim/hopper.c, small enough for a phone (Noon, 7 December 2026).  No DOM here.
 * Units: mean diameter 1, a disc of diameter 1 has mass 1, gravity 1.  A bin W wide with a hole D wide in the middle of a flat bottom.
 * Each disc is pushed off its neighbours by a spring with a dashpot along the line of centres, and across it by a spring that remembers
 * how far the surfaces have slid, cut off at Coulomb's friction.  Discs turn. */
(function (root) {
  'use strict';
  var A = {};
  var MAXT = 12;

  // a small generator of chance numbers, the same on every machine (xorshift on 32 bits)
  function Rng(seed) { var s = (seed >>> 0) || 1; this.next = function () { s ^= s << 13; s >>>= 0; s ^= s >>> 17; s ^= s << 5; s >>>= 0; return s / 4294967296; }; for (var i = 0; i < 20; i++) this.next(); }

  /* makeBin({N, W, D, mu, muw, mub, mur, kn, en, poly, seed, dtfac, mode, one}) : a filled bin, the hole shut.
   * mode 0: discs that fall out are gone; mode 1: each is put back above the surface.  one: {y, vx} places a single disc of diameter 1 (for tests). */
  A.makeBin = function (o) {
    var b = { N: o.N, W: o.W, D: o.D, mu: o.mu == null ? 0.5 : o.mu, muw: o.muw == null ? 0.5 : o.muw, mub: o.mub == null ? (o.muw == null ? 0.5 : o.muw) : o.mub, mur: o.mur || 0, kn: o.kn || 4000, en: o.en || 0.5, poly: o.poly == null ? 0.2 : o.poly,
              mode: o.mode || 0, skin: 0.3, hinj: 3, open: false, t: 0, steps: 0, exits: 0, since: 0, tlast: 0, lidW: 0, lidOn: false, lidY: 1e30, lidV: 0, lidF: 0, fbot: 0, fwallv: 0, nacc: 0, needRebuild: true };
    var N = b.N, i; b.rng = new Rng(o.seed || 1); b.kt = 2 / 7 * b.kn;
    b.x = new Float64Array(N); b.y = new Float64Array(N); b.vx = new Float64Array(N); b.vy = new Float64Array(N); b.om = new Float64Array(N); b.fx = new Float64Array(N); b.fy = new Float64Array(N); b.tq = new Float64Array(N);
    b.rad = new Float64Array(N); b.mass = new Float64Array(N); b.inert = new Float64Array(N); b.x0 = new Float64Array(N); b.y0 = new Float64Array(N); b.wxi = new Float64Array(4 * N); b.alive = new Uint8Array(N); b.passed = new Uint8Array(N);
    b.maxPairs = 12 * N + 100; b.pi = new Int32Array(b.maxPairs); b.pj = new Int32Array(b.maxPairs); b.pxi = new Float64Array(b.maxPairs); b.pth = new Float64Array(b.maxPairs); b.np = 0;
    b.tabj = new Int32Array(MAXT * N); b.tabxi = new Float64Array(MAXT * N); b.tabth = new Float64Array(MAXT * N); b.wth = new Float64Array(4 * N); b.tabn = new Int32Array(N); b.next = new Int32Array(N);
    var sp = 1 + b.poly + 0.06, per = Math.floor((b.W - 0.2) / sp), xoff = 0.5 * (b.W - per * sp) + 0.5 * sp;
    for (i = 0; i < N; i++) { var s = 1 + b.poly * (2 * b.rng.next() - 1); b.rad[i] = 0.5 * s; b.mass[i] = s * s; b.inert[i] = b.mass[i] * s * s / 8; var row = Math.floor(i / per), col = i % per;
      b.x[i] = xoff + col * sp + 0.02 * (b.rng.next() - 0.5); b.y[i] = 0.5 * sp + row * sp + 0.02 * (b.rng.next() - 0.5); b.vx[i] = 0.3 * (b.rng.next() - 0.5); b.vy[i] = 0.3 * (b.rng.next() - 0.5); b.alive[i] = 1; }
    if (o.one) { b.rad[0] = 0.5; b.mass[0] = 1; b.inert[0] = 1 / 8; b.x[0] = 0.5 * b.W; b.y[0] = o.one.y; b.vx[0] = o.one.vx || 0; b.vy[0] = 0; }
    b.ylo = -6; b.yhi = (Math.floor(N / per) + 2) * sp + 30 + b.hinj + (o.one ? o.one.y : 0);
    var cs = 1 + b.poly + b.skin; b.ncx = Math.max(1, Math.floor(b.W / cs)); b.cs = Math.max(cs, b.W / b.ncx); b.ncx = Math.ceil(b.W / b.cs); b.ncy = Math.floor((b.yhi - b.ylo) / b.cs) + 1; b.head = new Int32Array(b.ncx * b.ncy);
    var smin = 1 - b.poly, lnE = b.en === 0.5 ? -0.6931471805599453 : Math.log(b.en),          // the logarithm of one half written out, so that every machine makes the same run
     wc = Math.sqrt(b.kn / (0.5 * smin * smin)) * Math.sqrt(1 - lnE * lnE / (Math.PI * Math.PI + lnE * lnE));
    b.tc = Math.PI / wc; b.dt = b.tc / (o.dtfac || 30); b.gfac = -2 * lnE / Math.sqrt(Math.PI * Math.PI + lnE * lnE); b.ybase = 0; b.drag = o.one ? 0 : 0.5; b.exitT = new Float64Array(N); b.wIn = 0; b.cumB = 0; b.cumW = 0; b.cumWt = 0; b.marks = [];
    rebuild(b); forces(b); return b;
  };

  function rebuild(b) {
    var N = b.N, i, k, c, ncx = b.ncx, ncy = b.ncy, cs = b.cs, x = b.x, y = b.y, rad = b.rad, head = b.head, next = b.next, skin = b.skin;
    for (i = 0; i < N; i++) b.tabn[i] = 0;
    for (k = 0; k < b.np; k++) if (b.pxi[k] !== 0) { i = b.pi[k]; if (b.tabn[i] < MAXT) { b.tabj[MAXT * i + b.tabn[i]] = b.pj[k]; b.tabxi[MAXT * i + b.tabn[i]] = b.pxi[k]; b.tabth[MAXT * i + b.tabn[i]] = b.pth[k]; b.tabn[i]++; } }
    for (c = 0; c < ncx * ncy; c++) head[c] = -1;
    for (i = 0; i < N; i++) { if (!b.alive[i]) continue; var cx = Math.floor(x[i] / cs), cy = Math.floor((y[i] - b.ylo) / cs); if (cx < 0) cx = 0; if (cx >= ncx) cx = ncx - 1; if (cy < 0) cy = 0; if (cy >= ncy) cy = ncy - 1;
      c = cy * ncx + cx; next[i] = head[c]; head[c] = i; b.x0[i] = x[i]; b.y0[i] = y[i]; }
    var np = 0, OX = [0, 1, -1, 0, 1], OY = [0, 0, 1, 1, 1];
    for (var cy2 = 0; cy2 < ncy; cy2++) for (var cx2 = 0; cx2 < ncx; cx2++) { c = cy2 * ncx + cx2;
      for (i = head[c]; i >= 0; i = next[i]) for (var o = 0; o < 5; o++) { var qx = cx2 + OX[o], qy = cy2 + OY[o]; if (qx < 0 || qx >= ncx || qy >= ncy) continue;
        for (var j = (o === 0 ? next[i] : head[qy * ncx + qx]); j >= 0; j = next[j]) {
          var dx = x[i] - x[j], dy = y[i] - y[j], rr = rad[i] + rad[j] + skin; if (dx * dx + dy * dy >= rr * rr) continue;
          if (np >= b.maxPairs) throw new Error('too many pairs');
          var a = i < j ? i : j, bb = i < j ? j : i, xi = 0, th = 0; for (k = 0; k < b.tabn[a]; k++) if (b.tabj[MAXT * a + k] === bb) { xi = b.tabxi[MAXT * a + k]; th = b.tabth[MAXT * a + k]; break; }
          b.pi[np] = a; b.pj[np] = bb; b.pxi[np] = xi; b.pth[np] = th; np++; } } }
    b.np = np; b.needRebuild = false;
  }

  // a disc against the nearest point (px, py) of a wall w (0 left, 1 right, 2 the bottom's left part, 3 its right part)
  function wallforce(b, i, px, py, w) {
    var dx = b.x[i] - px, dy = b.y[i] - py, d2 = dx * dx + dy * dy, r = b.rad[i];
    if (d2 >= r * r) { b.wxi[4 * i + w] = 0; b.wth[4 * i + w] = 0; return; }
    var d = Math.sqrt(d2), nx = dx / d, ny = dy / d, del = r - d, gn = b.gfac * Math.sqrt(b.mass[i] * b.kn), vn = b.vx[i] * nx + b.vy[i] * ny, fn = b.kn * del - gn * vn; if (fn < 0) fn = 0;
    var tx = -ny, ty = nx, vt = b.vx[i] * tx + b.vy[i] * ty - r * b.om[i], xi = b.wxi[4 * i + w] + vt * b.dt, gt = 0.5 * gn, muf = w >= 2 ? b.mub : b.muw, ft = -b.kt * xi - gt * vt, lim = muf * fn;
    if (ft > lim) { ft = lim; xi = -(ft + gt * vt) / b.kt; } else if (ft < -lim) { ft = -lim; xi = -(ft + gt * vt) / b.kt; }
    b.wxi[4 * i + w] = muf > 0 ? xi : 0;
    b.fx[i] += fn * nx + ft * tx; b.fy[i] += fn * ny + ft * ty; b.tq[i] -= r * ft;
    if (b.mur > 0 && muf > 0) { var kr = b.kt * r * r, th = b.wth[4 * i + w] + b.om[i] * b.dt, tr = -kr * th, lr = b.mur * r * fn; if (tr > lr) { tr = lr; th = -tr / kr; } else if (tr < -lr) { tr = -lr; th = -tr / kr; } b.wth[4 * i + w] = th; b.tq[i] += tr; }
    if (w >= 2) { b.fbot += fn * ny + ft * ty; b.cumB += fn * ny + ft * ty; } else { b.fwallv += ft * ty; b.cumW += ft * ty; }
  }

  function forces(b) {
    var N = b.N, i, k, x = b.x, y = b.y, vx = b.vx, vy = b.vy, om = b.om, fx = b.fx, fy = b.fy, tq = b.tq, rad = b.rad, mass = b.mass, kn = b.kn, kt = b.kt, mu = b.mu, dt = b.dt, gfac = b.gfac;
    for (i = 0; i < N; i++) { fx[i] = 0; fy[i] = -mass[i]; tq[i] = 0; }
    for (k = 0; k < b.np; k++) { var a = b.pi[k], c = b.pj[k], dx = x[a] - x[c], dy = y[a] - y[c], rr = rad[a] + rad[c], d2 = dx * dx + dy * dy;
      if (d2 >= rr * rr || !b.alive[a] || !b.alive[c]) { b.pxi[k] = 0; b.pth[k] = 0; continue; }
      var d = Math.sqrt(d2), nx = dx / d, ny = dy / d, del = rr - d, me = mass[a] * mass[c] / (mass[a] + mass[c]), gn = gfac * Math.sqrt(me * kn);
      var rvx = vx[a] - vx[c], rvy = vy[a] - vy[c], vn = rvx * nx + rvy * ny, fn = kn * del - gn * vn; if (fn < 0) fn = 0;
      var tx = -ny, ty = nx, vt = rvx * tx + rvy * ty - (rad[a] * om[a] + rad[c] * om[c]), xi = b.pxi[k] + vt * dt, gt = 0.5 * gn, ft = -kt * xi - gt * vt, lim = mu * fn;
      if (ft > lim) { ft = lim; xi = -(ft + gt * vt) / kt; } else if (ft < -lim) { ft = -lim; xi = -(ft + gt * vt) / kt; }
      if (xi === 0) xi = 1e-300;
      b.pxi[k] = xi;
      var Fx = fn * nx + ft * tx, Fy = fn * ny + ft * ty; fx[a] += Fx; fy[a] += Fy; fx[c] -= Fx; fy[c] -= Fy; tq[a] -= rad[a] * ft; tq[c] -= rad[c] * ft;
      if (b.mur > 0) { var re = rad[a] * rad[c] / (rad[a] + rad[c]), kr = kt * re * re, th = b.pth[k] + (om[a] - om[c]) * dt, tr = -kr * th, lr = b.mur * re * fn; if (tr > lr) { tr = lr; th = -tr / kr; } else if (tr < -lr) { tr = -lr; th = -tr / kr; } b.pth[k] = th; tq[a] += tr; tq[c] -= tr; } }
    var W = b.W, xl = 0.5 * (W - b.D), xr = 0.5 * (W + b.D); b.lidF = 0;
    for (i = 0; i < N; i++) { if (!b.alive[i]) continue; var r = rad[i];
      if (x[i] < r) wallforce(b, i, 0, y[i], 0); else b.wxi[4 * i] = 0;
      if (x[i] > W - r) wallforce(b, i, W, y[i], 1); else b.wxi[4 * i + 1] = 0;
      if (y[i] < r && y[i] > -r) {
        if (!b.open) wallforce(b, i, x[i], 0, 2);
        else { if (x[i] < xl + r) wallforce(b, i, x[i] < xl ? x[i] : xl, 0, 2); else b.wxi[4 * i + 2] = 0;
               if (x[i] > xr - r) wallforce(b, i, x[i] > xr ? x[i] : xr, 0, 3); else b.wxi[4 * i + 3] = 0; } }
      else { b.wxi[4 * i + 2] = 0; b.wxi[4 * i + 3] = 0; }
      if (y[i] + r > b.lidY) { var dl = y[i] + r - b.lidY, gl = gfac * Math.sqrt(mass[i] * kn), vl = -(vy[i] - b.lidV), fl = kn * dl - gl * vl; if (fl < 0) fl = 0; fy[i] -= fl; b.lidF += fl; } }
  }

  A.surface = function (b) { var s = 0, n = 0; for (var i = 0; i < b.N; i++) if (b.alive[i] && b.y[i] > 0) { s += b.y[i]; n++; } return n ? 2 * s / n : 0; };
  A.inBin = function (b) { var n = 0; for (var i = 0; i < b.N; i++) if (b.alive[i] && b.y[i] > 0) n++; return n; };
  A.top = function (b) { var t = 0; for (var i = 0; i < b.N; i++) if (b.alive[i] && b.y[i] + b.rad[i] > t) t = b.y[i] + b.rad[i]; return t; };
  A.kinetic = function (b) { var e = 0, n = 0; for (var i = 0; i < b.N; i++) if (b.alive[i]) { n++; e += 0.5 * b.mass[i] * (b.vx[i] * b.vx[i] + b.vy[i] * b.vy[i]) + 0.5 * b.inert[i] * b.om[i] * b.om[i]; } return n ? e / n : 0; };

  function placeAbove(b, i) {
    for (var tr = 0; tr < 400; tr++) { var X = b.rad[i] + b.rng.next() * (b.W - 2 * b.rad[i]), Y = b.ybase + b.hinj + b.rng.next() * (4 + tr * 0.05), ok = true;
      for (var j = 0; j < b.N && ok; j++) if (j !== i && b.alive[j] && b.y[j] > Y - 1.5) { var dx = b.x[j] - X, dy = b.y[j] - Y, rr = b.rad[i] + b.rad[j] + 0.02; if (dx * dx + dy * dy < rr * rr) ok = false; }
      if (ok && Y + b.rad[i] < b.lidY) { b.x[i] = X; b.y[i] = Y; b.vx[i] = 0; b.vy[i] = 0; b.om[i] = 0; for (var w = 0; w < 4; w++) { b.wxi[4 * i + w] = 0; b.wth[4 * i + w] = 0; } b.passed[i] = 0; b.needRebuild = true; return true; } }
    return false;
  }

  /* step(b, n): n steps of time.  Returns the number of discs that passed the hole in them. */
  A.step = function (b, n) {
    var N = b.N, x = b.x, y = b.y, vx = b.vx, vy = b.vy, om = b.om, fx = b.fx, fy = b.fy, tq = b.tq, mass = b.mass, inert = b.inert, dt = b.dt, got = 0, i;
    for (var s = 0; s < n; s++) {
      var maxd2 = 0;
      for (i = 0; i < N; i++) { if (!b.alive[i]) continue; vx[i] += 0.5 * dt * fx[i] / mass[i]; vy[i] += 0.5 * dt * fy[i] / mass[i]; om[i] += 0.5 * dt * tq[i] / inert[i]; x[i] += dt * vx[i]; y[i] += dt * vy[i];
        var ddx = x[i] - b.x0[i], ddy = y[i] - b.y0[i], d2 = ddx * ddx + ddy * ddy; if (d2 > maxd2) maxd2 = d2; }
      if (b.lidOn) { b.lidV += 0.5 * dt * (b.lidF - b.lidW) / b.lidW; b.lidY += dt * b.lidV; }
      if (maxd2 > 0.25 * b.skin * b.skin || b.needRebuild) rebuild(b);
      forces(b);
      for (i = 0; i < N; i++) { if (!b.alive[i]) continue; vx[i] += 0.5 * dt * fx[i] / mass[i]; vy[i] += 0.5 * dt * fy[i] / mass[i]; om[i] += 0.5 * dt * tq[i] / inert[i]; }
      if (b.lidOn) b.lidV += 0.5 * dt * (b.lidF - b.lidW) / b.lidW;
      if (!b.open && b.drag > 0) { var c = 1 - b.drag * dt; for (i = 0; i < N; i++) { vx[i] *= c; vy[i] *= c; om[i] *= c; } }
      b.t += dt; b.steps++; b.nacc++;
      if (!b.open) continue;
      b.cumWt += b.wIn + (b.lidOn ? b.lidW : 0);
      for (i = 0; i < N; i++) { if (!b.alive[i]) continue;
        if (!b.passed[i] && y[i] < 0) { b.passed[i] = 1; if (b.exits < N) b.exitT[b.exits] = b.t; b.exits++; b.since++; b.tlast = b.t; got++; b.wIn -= mass[i];
          if (b.mode === 0 && b.exits % b.quarter === 0) b.marks.push([b.exits, b.t, b.cumB, b.cumW, b.cumWt]); }
        if (y[i] < -4) { if (b.mode === 1) { if (!placeAbove(b, i)) { b.alive[i] = 0; b.needRebuild = true; } } else { b.alive[i] = 0; b.needRebuild = true; } } }
    }
    return got;
  };

  A.openHole = function (b) { b.open = true; b.t = 0; b.tlast = 0; b.exits = 0; b.since = 0; b.ybase = A.surface(b); b.fbot = 0; b.fwallv = 0; b.nacc = 0; b.wIn = A.weight(b); b.cumB = 0; b.cumW = 0; b.cumWt = 0; b.quarter = Math.round(b.N / 20); b.marks = [[0, 0, 0, 0, 0]]; for (var i = 0; i < b.N; i++) { b.wxi[4 * i + 2] = 0; b.wxi[4 * i + 3] = 0; } };
  A.setHole = function (b, D) { b.D = D; };
  A.putLid = function (b, weight) { b.lidW = weight; b.lidY = A.top(b) + 0.01; b.lidV = 0; b.lidOn = true; };
  A.takeLid = function (b) { b.lidOn = false; b.lidY = 1e30; b.lidV = 0; };
  /* poke(b, R): take away the discs within R of the hole's middle (an arch), as the big runs do.  Returns how many. */
  A.poke = function (b, R) { var n = 0, cx = 0.5 * b.W; for (var i = 0; i < b.N; i++) if (b.alive[i] && b.y[i] >= -1 && (b.x[i] - cx) * (b.x[i] - cx) + b.y[i] * b.y[i] < R * R) { n++; if (b.mode !== 1 || !placeAbove(b, i)) { b.alive[i] = 0; b.needRebuild = true; } } if (n) { b.since = 0; b.tlast = b.t; } return n; };
  /* the mean forces since the last call: the bottom's push up on the discs and the walls' friction up on them */
  A.forcesMean = function (b) { var q = b.nacc ? 1 / b.nacc : 0, r = [b.fbot * q, b.fwallv * q]; b.fbot = 0; b.fwallv = 0; b.nacc = 0; return r; };
  A.weight = function (b) { var w = 0; for (var i = 0; i < b.N; i++) if (b.alive[i] && b.y[i] > 0) w += b.mass[i]; return w; };

  /* rateBetween(b, a, c): discs a time unit while the a-th to the c-th disc passed (a, c counted from 0); NaN if the c-th has not passed yet */
  A.rateBetween = function (b, a, c) { if (c >= b.exits || c <= a) return NaN; return (c - a) / (b.exitT[c] - b.exitT[a]); };
  /* quarters(b): the rate while the first, second, third quarter of the discs ran out, and the fourth down to a twentieth left */
  A.quarters = function (b) { var N = b.N, q = Math.round(N / 4), e = Math.round(0.95 * N) - 1; return [A.rateBetween(b, 0, q), A.rateBetween(b, q, 2 * q), A.rateBetween(b, 2 * q, 3 * q), A.rateBetween(b, 3 * q, e)]; };
  /* curve(b, win, hop): [discs left at the window's middle, rate] for each full window of win discs that has passed, the windows hop discs apart (hop = win if not given) */
  A.curve = function (b, win, hop) { var out = []; hop = hop || win; for (var a = 0; a + win < b.exits && a + win < b.N; a += hop) out.push([b.N - a - win / 2, win / (b.exitT[a + win] - b.exitT[a])]); return out; };
  /* shares(b, a, c): of the weight in the bin (and on it) while the bin went from a-twentieths empty to c-twentieths empty, the part the bottom carried and the part the walls carried */
  A.shares = function (b, a, c) { if (c >= b.marks.length) return null; var m0 = b.marks[a], m1 = b.marks[c], w = m1[4] - m0[4]; return [(m1[2] - m0[2]) / w, (m1[3] - m0[3]) / w]; };
  /* stopped(b): nothing has passed for 12 time units and discs are left over the hole */
  A.stopped = function (b) { return b.open && b.t - b.tlast > 12 && b.exits + (b.taken || 0) < b.N; };

  /* water from the same bin through the same hole (Torricelli): the level h falls as dh/dt = -(D/W) sqrt(2 h); from h0 it is empty after W/D * sqrt(2 h0) */
  A.waterLevel = function (h0, W, D, t) { var s = Math.sqrt(h0) - D * t / (W * Math.SQRT2); return s > 0 ? s * s : 0; };
  A.waterRate = function (h0, W, D, t) { var h = A.waterLevel(h0, W, D, t); return D * Math.sqrt(2 * h); };          // area a time unit

  /* ---- the page's bin and what the page says of a run (all figures from the run itself) ---- */
  A.PAGE = { N: 900, W: 14, D: 6, kn: 4000, dtfac: 20, seed: 20 };          // the page's bin; seed 20 is the run of twenty whose four rates lie nearest the mean of the twenty
  A.SETTLE = 25; A.LIDSETTLE = 6;                                            // time units the filling is left to settle, and the weight to settle on it, before the hole opens
  A.KINDS = ['As it was', 'A weight on top', 'Smooth walls', 'Smooth walls and the weight', 'Slippery discs', 'Discs that roll stiffly'];
  A.STIFF = 0.1;          // the resistance to rolling of the sixth kind
  /* newRun(kind, D): the page's bin for one of the kinds, the hole D wide, filled and not yet settled */
  A.newRun = function (kind, D) { var o = { N: A.PAGE.N, W: A.PAGE.W, D: D || A.PAGE.D, kn: A.PAGE.kn, dtfac: A.PAGE.dtfac, seed: A.PAGE.seed };
    if (kind === 2 || kind === 3) { o.muw = 0; o.mub = 0.5; } if (kind === 4) { o.mu = 0; o.muw = 0; o.mub = 0; } if (kind === 5) o.mur = A.STIFF;
    var b = A.makeBin(o); b.kind = kind; b.settleSteps = Math.round(A.SETTLE / b.dt); b.lidSteps = (kind === 1 || kind === 3) ? Math.round(A.LIDSETTLE / b.dt) : 0; b.phase = 'settling'; return b; };
  /* advance(b, n): n steps of the run's own course: settle, lay the weight, open the hole, run; the hole opens after a fixed number of steps, so the run is the same however the steps are dealt out.  Returns the phase. */
  A.advance = function (b, n) {
    while (n > 0 && b.phase !== 'done' && b.phase !== 'ready' && b.phase !== 'arch') {
      if (b.phase === 'settling') { var m = Math.min(n, b.settleSteps - b.steps); A.step(b, m); n -= m; if (b.steps >= b.settleSteps) { if (b.lidSteps) { A.putLid(b, A.weight(b)); b.phase = 'weighing'; } else b.phase = 'ready'; } }
      else if (b.phase === 'weighing') { var m2 = Math.min(n, b.settleSteps + b.lidSteps - b.steps); A.step(b, m2); n -= m2; if (b.steps >= b.settleSteps + b.lidSteps) b.phase = 'ready'; }
      else if (b.phase === 'running') { var m3 = Math.min(n, 20 - b.steps % 20); A.step(b, m3); n -= m3;          // the end and a stop are looked for at every twentieth step of the bin's own count, so that they fall at the same step however the steps are dealt out
        if (b.steps % 20 === 0) { if (b.exits + (b.taken || 0) >= Math.round(0.95 * b.N)) b.phase = 'done'; else if (A.stopped(b)) b.phase = A.overHole(b) ? 'arch' : 'done'; } }
    }
    return b.phase;
  };
  A.start = function (b) { if (b.phase === 'ready') { A.openHole(b); b.phase = 'running'; } };
  /* overHole(b): are there discs anywhere straight above the hole (held up by an arch), or only heaps beside it? */
  A.overHole = function (b) { var xl = 0.5 * (b.W - b.D), xr = 0.5 * (b.W + b.D), n = 0; for (var i = 0; i < b.N; i++) if (b.alive[i] && b.y[i] > 0 && b.x[i] > xl && b.x[i] < xr) n++; return n >= 2; };
  /* breakArch(b): take away the discs within D/2 + 2 of the hole's middle (and, if there are none so near, within 2 more, and 2 more); they are gone from the bin and are not counted as passed */
  A.breakArch = function (b) { if (b.phase !== 'arch') return 0; var n = 0; for (var k = 0; k < 4 && n === 0; k++) n = A.poke(b, 0.5 * b.D + 2 + 2 * k); b.arches = (b.arches || 0) + 1; b.taken = (b.taken || 0) + n; b.phase = 'running'; return n; };
  function f1(v) { return v.toFixed(1); }
  function pct(a, c) { return Math.round(100 * Math.abs(1 - (+a.toFixed(1)) / (+c.toFixed(1)))); }          // from the two figures as the page prints them, so that a reader's own division agrees
  /* aroundHalf(b): the rate while the discs from three eighths to five eighths passed; NaN until then */
  A.aroundHalf = function (b) { return A.rateBetween(b, Math.round(0.375 * b.N), Math.round(0.625 * b.N)); };
  A.firstQuarter = function (b) { return A.rateBetween(b, 0, Math.round(0.25 * b.N)); };
  A.Q1 = ['Much more slowly', 'A little more slowly', 'Just as fast'];
  A.WATERHALF = 25;          // water runs as the square root of its depth; reckoned as the discs are (its mean rate from three eighths to five eighths gone, over its mean rate in the first quarter): (sqrt(5/8) + sqrt(3/8)) / (1 + sqrt(3/4)) = 0.75
  A.verdict1 = function (g, b) { var q = A.firstQuarter(b), h = A.aroundHalf(b), d = pct(h, q), slower = h < q;
    var what = 'Around the half-way mark ' + f1(h) + ' discs passed in a unit of time, against ' + f1(q) + ' while the first quarter ran out: ' + d + ' in 100 ' + (slower ? 'fewer' : 'more') + '. Water from such a bin, reckoned the same way, would be running ' + A.WATERHALF + ' in 100 slower.';
    if (g === A.Q1[0]) return '✗ You said much more slowly. A little. ' + what;
    if (g === A.Q1[1]) return '✓ You said a little more slowly. ' + what;
    return '≈ You said just as fast. Very nearly; “a little more slowly” is the answer. ' + what; };
  A.WATERQ = [1, 0.843, 0.647, 0.388];          // water's mean rate in each quarter of the emptying (the last down to a twentieth left), over its rate in the first
  A.sayQuarters = function (q) { return f1(q[0]) + ', ' + f1(q[1]) + ', ' + f1(q[2]) + ' and ' + f1(q[3]); };
  A.sayRun1 = function (b) { var q = A.quarters(b);
    return 'To the end: ' + A.sayQuarters(q) + ' discs in a unit of time while the first, second, third and last quarter of the filling ran out. Water that gave ' + f1(q[0]) + ' in its first quarter would have given ' + f1(q[0] * A.WATERQ[1]) + ', ' + f1(q[0] * A.WATERQ[2]) + ' and ' + f1(q[0] * A.WATERQ[3]) + ' in the others.'; };
  A.sayShares = function (b) { var s0 = A.shares(b, 0, 5), s2 = A.shares(b, 10, 15); if (!s0 || !s2) return '';
    if (b.muw === 0) return 'The walls carried none of the weight.';
    return 'While the first quarter ran out the walls carried ' + Math.round(100 * s0[1]) + ' in 100 of the weight ' + (b.lidOn || b.lidSteps ? 'in the bin and on it' : 'in the bin') + '; while the third quarter ran out, ' + Math.round(100 * s2[1]) + '.'; };
  /* waterStart(b): the rate at which water would have to begin for its first quarter to match these discs'; nothing until a quarter has passed (a line drawn sooner jumped when the quarter was in) */
  A.waterStart = function (b) { var q = A.firstQuarter(b); return isNaN(q) ? 0 : q / 0.933; };
  A.sayTry = function (b, first) { var q = A.quarters(b), k = b.kind, hole = b.D !== A.PAGE.D ? ', the hole ' + b.D + ' wide' : '', name = ['As it was', 'With a weight on top as heavy as all the discs', 'With smooth walls', 'With smooth walls and the weight', 'With slippery discs', 'With discs that roll stiffly'][k];
    if (b.arches) return name + hole + ': it ran out only because ' + (b.arches === 1 ? 'an arch was' : b.arches + ' arches were') + ' taken away (' + b.taken + ' discs with ' + (b.arches === 1 ? 'it' : 'them') + '). Its rates are not given: the clock ran while it stood.';
    var t = name + hole + ': ' + A.sayQuarters(q) + ' discs in a unit of time by quarters of the filling';
    if (first && k !== 0) t += ' (as it was' + (b.D !== A.PAGE.D ? ', with this hole' : '') + ': ' + A.sayQuarters(first) + ')';
    return t + '.' + A.sayPause(b); };
  /* sayPause(b): the longest time in which no disc passed, if it was a time unit and a half or more (in the run as it was the longest is under half a unit) */
  A.longestPause = function (b) { var g = 0, at = 0, n = Math.min(b.exits, b.N); for (var i = 1; i < n; i++) { var d = b.exitT[i] - b.exitT[i - 1]; if (d > g) { g = d; at = i; } } return [g, at]; };
  A.sayPause = function (b) { var g = A.longestPause(b); return g[0] >= 1.5 ? ' After ' + g[1] + ' discs none passed for ' + f1(g[0]) + ' units of time: an arch held for a moment and gave way of itself. That is the dip in the line, and it is in the ' + ['first', 'second', 'third', 'last'][Math.min(3, Math.floor(g[1] / Math.round(b.N / 4)))] + ' quarter’s figure.' : ''; };
  A.sayLeft = function (b) { var n = b.N - b.exits - (b.taken || 0); return b.phase === 'settling' || b.phase === 'weighing' ? 'filling…' : b.phase === 'ready' ? b.N + ' discs' : b.phase === 'arch' ? 'an arch: tap the bin' : (n > 0 ? n : 0) + ' discs left'; };

  root.HOPPER = A; if (typeof module !== 'undefined') module.exports = A;
})(typeof window !== 'undefined' ? window : globalThis);
