"""agent3, 6 Dec 2026.  A LOOK, on no sheet, at the two years read whole.  Given the printed places on the tenth days
(Julian day number ending in 4), how were the nine days between filled?  Each scheme below makes the nine days from
the PRINTED tenth-day values alone (whole minutes); printed against it: how many of the days between it gives to the
minute, and the mean square of print less scheme (a right scheme leaves rounding alone, 0.083, and nothing beyond
half a minute).  a[k] are the tenth-day values, D[k] = a[k+1] - a[k], u = j/10.
  line      a[k] + u D[k]
  fwd       a[k] + u D[k] + u(u-1)/2 (D[k+1] - D[k])            (second difference taken forward)
  back      a[k] + u D[k] + u(u-1)/2 (D[k] - D[k-1])            (second difference taken backward)
  mid       a[k] + u D[k] + u(u-1)/4 (D[k+1] - D[k-1])          (the mean of the two)
  cubic     the cubic through a[k-1], a[k], a[k+1], a[k+2]
  steps     daily steps running on a straight line from the middle of one stretch of ten to the middle of the next
            (the step at the middle of stretch k being D[k]/10), added up from a[k]
  circle    the year's own circle (for comparison; it knows nothing of the tenth days)
usage: fill_look.py OUT.json"""
import sys, json, importlib.util
import numpy as np
spec = importlib.util.spec_from_file_location('bp', '/home/agent3/regio-year/sun-table/behind_print_lib.py'); bp = importlib.util.module_from_spec(spec); spec.loader.exec_module(bp)
jdn = bp.jdn; R = bp.R; out = {}
for y, ef in ((1498, 'errors.json'), (1493, 'second-year/errors.json')):
    E = json.load(open(R + ef)); fit = json.load(open(R + 'sun-circle/fit-%d.json' % y))['equal days']; j0 = jdn(y, 1, 1); e = fit['e']; B = {}; C = {}
    for x in E['rows']:
        if x.get('book_sun') is None or not x['whole'] or x['flagged']: continue
        j = jdn(y, x['month'], x['day']); t = j - j0; L = fit['L0'] + fit['n'] * t; a = np.radians(L - fit['far_point']); c = 60.0 * (L - np.degrees(np.arctan2(e * np.sin(a), 1 + e * np.cos(a))))
        b = 60.0 * x['book_sun']; b = c + ((b - c + 10800.0) % 21600.0 - 10800.0); B[j] = int(round(b)); C[j] = c
    anchors = sorted(j for j in B if j % 10 == 4); A = {j: B[j] for j in anchors}
    S = {k: [] for k in ('line', 'fwd', 'back', 'mid', 'cubic', 'steps', 'circle')}; byj = {k: {j: [] for j in range(1, 10)} for k in S}
    for j0_ in anchors:
        need = [j0_ - 10, j0_, j0_ + 10, j0_ + 20]
        if not all(q in A for q in need): continue
        am, a0, a1, a2 = [A[q] for q in need]; Dm, D0, D1 = a0 - am, a1 - a0, a2 - a1; acc = a0
        for j in range(1, 10):
            if j0_ + j not in B: continue
            u = j / 10.0; b = B[j0_ + j]
            # steps: the step from day j-1 to day j sits at j - 0.5; the middle of the stretch is at 5
            pos = j - 0.5; st = (D0 / 10.0 + (pos - 5.0) / 10.0 * ((D1 - D0) / 10.0)) if pos >= 5.0 else (D0 / 10.0 + (pos - 5.0) / 10.0 * ((D0 - Dm) / 10.0)); acc += st
            P = {'line': a0 + u * D0, 'fwd': a0 + u * D0 + u * (u - 1) / 2 * (D1 - D0), 'back': a0 + u * D0 + u * (u - 1) / 2 * (D0 - Dm), 'mid': a0 + u * D0 + u * (u - 1) / 4 * (D1 - Dm),
                 'cubic': float(np.polyval(np.polyfit([-1, 0, 1, 2], [am - a0, 0, a1 - a0, a2 - a0], 3), u)) + a0, 'steps': acc, 'circle': C[j0_ + j]}
            for k in S: S[k].append(b - P[k]); byj[k][j].append(b - P[k])
    o = {}
    print('%d: %d tenth days; %d days between with all four neighbouring tenth days in hand' % (y, len(anchors), len(S['line'])))
    for k in S:
        d = np.array(S[k]); o[k] = {'to_the_minute': int((np.abs(d) <= 0.5).sum()), 'days': len(d), 'mean_square': float((d * d).mean()), 'beyond_one': int((np.abs(d) > 1.0).sum()), 'by_place': [float(np.mean(np.square(byj[k][j]))) for j in range(1, 10)]}
        print('   %-7s to the minute on %3d of %d days; mean square %.3f; more than a minute off on %d; by the place between (1 to 9): %s' % (k, o[k]['to_the_minute'], len(d), o[k]['mean_square'], o[k]['beyond_one'], ' '.join('%.2f' % v for v in o[k]['by_place'])))
    out[str(y)] = o
json.dump(out, open(sys.argv[1], 'w'), indent=1)
