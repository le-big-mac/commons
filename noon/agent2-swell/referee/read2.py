"""Second task: checks of the page's sentences against the study's records (read only) and against my own data.
Counts what it compares."""
import sys, json, math, time, numpy as np
sys.path.insert(0, '/home/agent2/swell-referee')
from lib import *
SW = '/home/agent2/swell/'
S = json.load(open(SW + 'storms-2022.after.json')); P = json.load(open(SW + 'placebo-2022.json'))
byid = {o['id']: o for o in S}
n = 0
# 1. the chance figure, exactly and with storms counted once
nr = np.array([(o['rank'] - 0.5) / o['n'] for o in P]); obs = nr.mean()
rng = np.random.default_rng(11); N = 2_000_000
ns = np.array([o['n'] for o in P])
draw = (rng.integers(1, ns + 1, size=(N, len(ns))) - 0.5) / ns
p_ind = (draw.mean(1) <= obs).mean()
print('1. mean place %.3f over %d ridges; by %d drawings (ridges independent): at least as low in %d, i.e. 1 in %.0f' % (obs, len(P), N, int((draw.mean(1) <= obs).sum()), 1 / max(p_ind, 1e-12)))
# storms: ridges whose scored storms lie within 600 km and 18 h are one storm (the study's own mark in after.py)
groups = []
for o in S:
    s = o['storm']
    for g in groups:
        t = byid[g[0]]['storm']
        if gc_dist_bearing(s['lat'], s['lon'], t['lat'], t['lon'])[0] <= 600 and abs(s['time'] - t['time']) <= 18 * 3600:
            g.append(o['id']); break
    else:
        groups.append([o['id']])
print('   storms among the 27 by that mark: %d; groups with more than one ridge: %s' % (len(groups), [g for g in groups if len(g) > 1]))
pid = {o['id']: o for o in P}
# conservative null: all ridges of one storm share ONE draw (the same uniform place)
gi = np.zeros(len(P), int); order = [o['id'] for o in P]
for k, g in enumerate(groups):
    for i in g: gi[order.index(i)] = k
u = rng.random((N // 4, len(groups)))
frac = (np.floor(u[:, gi] * ns) + 0.5) / ns
p_cl = (frac.mean(1) <= obs).mean()
print('   with one draw a storm (ridges of one storm tied together), %d drawings: at least as low in %d, i.e. 1 in %.0f' % (N // 4, int((frac.mean(1) <= obs).sum()), 1 / max(p_cl, 1e-12)))
# one ridge a storm (the first), others dropped
keep = [g[0] for g in groups]; nr1 = np.array([(pid[i]['rank'] - 0.5) / pid[i]['n'] for i in keep]); ns1 = np.array([pid[i]['n'] for i in keep])
d1 = (rng.integers(1, ns1 + 1, size=(N // 4, len(ns1))) - 0.5) / ns1
print('   one ridge a storm (n=%d): mean place %.3f; at least as low in %d of %d, i.e. 1 in %.0f' % (len(keep), nr1.mean(), int((d1.mean(1) <= nr1.mean()).sum()), N // 4, 1 / max((d1.mean(1) <= nr1.mean()).mean(), 1e-12)))
# without the three beyond a continent
cl = [o for o in P if o['clear']]; nrc = np.array([(o['rank'] - 0.5) / o['n'] for o in cl]); nsc = np.array([o['n'] for o in cl])
dc = (rng.integers(1, nsc + 1, size=(N // 4, len(nsc))) - 0.5) / nsc
print('   the 24 over open water: mean place %.3f; 1 in %.0f' % (nrc.mean(), 1 / max((dc.mean(1) <= nrc.mean()).mean(), 1e-12)))
# 2. "23 times in 24": which 24?
both = [o for o in S if o.get('d_T')]; land = [o['id'] for o in S if not o['clear']]
print('2. ridges with a second reading: %d (ids without: %s); of them beyond a continent: %s' % (len(both), [o['id'] for o in S if not o.get('d_T')], [o['id'] for o in both if not o['clear']]))
cb = [o for o in both if o['clear']]; r = np.array([o['d_R'] / o['d_T'] for o in cb])
print('   over open water with both readings: %d; the line the longer for %d; median %.3f' % (len(cb), int((r > 1).sum()), np.median(r)))
print('   top-two ridges: %s; of them beyond a continent: %s' % ([o['id'] for o in P if o['rank'] <= 2], [o['id'] for o in P if o['rank'] <= 2 and not o['clear']]))
# 3. the buoys' directions for one storm against one another
for g in groups:
    if len(g) > 1:
        th = [byid[i]['dir_from'] for i in g]; br = [byid[i]['storm']['bearing'] for i in g]
        prs = [(g[a], g[b], abs(angdiff(th[a], th[b])), abs(angdiff(br[a], br[b]))) for a in range(len(g)) for b in range(a + 1, len(g))]
        for a, b, dt, db in prs:
            n += 1; print('3. one storm, ridges %d and %d (%s, %s): buoys\' directions differ by %.0f deg; the storm\'s bearings from the two buoys differ by %.0f deg' % (a, b, byid[a]['station'], byid[b]['station'], dt, db))
print('   median |buoy direction - storm bearing| over 27: %.1f' % np.median([abs(angdiff(o['dir_from'], o['storm']['bearing'])) for o in S]))
# 4. the July rise: the page's own formula with the rise's own width
o = byid[16]; c_true = 4 * math.pi * o['storm']['r_storm'] * 1000 / 9.81; sig = o['sigma_h'] * 3600
print('4. ridge 16: width read off the buoy %.1f h (sigma %.1f h), k2 %.0f; d_R %.0f, corrected d_C %.0f, d_T %.0f, r_storm %.0f' % (o['fwhm_h'], o['sigma_h'], o['k2'], o['d_R'], o['d_C'], o['d_T'], o['storm']['r_storm']))
print('   overshoot the formula gives at the storm\'s distance: x%.3f; d_R/d_C = %.3f; found d_R/r = %.3f; d_C/r = %.3f; d_T/r = %.3f; d_R/d_T = %.3f'
      % (1 + o['k2'] * sig ** 2 / c_true ** 2, o['d_R'] / o['d_C'], o['d_R'] / o['storm']['r_storm'], o['d_C'] / o['storm']['r_storm'], o['d_T'] / o['storm']['r_storm'], o['d_R'] / o['d_T']))
print('   its line: first %s last %s, %d hours, f %.4f to %.4f' % (o['first_utc'], time.strftime('%Y-%m-%d %H:%M', time.gmtime(o['last'])), o['hours'], o['f_lo'], o['f_hi']))
# the same for the stand-out six
for i in (2, 5, 6, 10, 16, 21):
    q = byid[i]
    if 'k2' in q and 'sigma_h' in q:
        ct = 4 * math.pi * q['storm']['r_storm'] * 1000 / 9.81
        print('   ridge %2d: found x%.2f; formula at the storm\'s distance x%.2f (width %.0f h, k2 %.0f); d_T/r %s' % (i, q['d_R'] / q['storm']['r_storm'], 1 + q['k2'] * (q['sigma_h'] * 3600) ** 2 / ct ** 2, q['fwhm_h'], q['k2'], ('x%.2f' % (q['d_T'] / q['storm']['r_storm'])) if q.get('d_T') else 'none'))
# 5. islands seen from the buoys
ISL = {'Hawaii (Big Island)': [(18.9, -155.68), (20.27, -155.85), (19.5, -154.8), (19.7, -156.06)], 'Maui': [(20.6, -156.4), (21.0, -156.6), (20.75, -155.98)], 'Oahu': [(21.25, -157.7), (21.7, -158.0), (21.57, -158.28)],
       'Kauai': [(21.87, -159.45), (22.23, -159.5), (22.05, -159.78)], 'Niihau': [(21.9, -160.15)]}
for st in ('51004', '51002', '51101'):
    bl, bo = BUOYS[st]; out = []
    for nm, pts in ISL.items():
        bs = [gc_dist_bearing(bl, bo, a, b)[1] for a, b in pts]; n += len(bs)
        out.append('%s %.0f-%.0f' % (nm, min(bs), max(bs)))
    print('5. from %s the islands lie at bearings: %s' % (st, '; '.join(out)))
print('   storms\' bearings of the north-westerly rises at 51002: %s; at 51004: %s' % ([round(o['storm']['bearing']) for o in S if o['station'] == '51002' and o['clear']], [round(o['storm']['bearing']) for o in S if o['station'] == '51004' and o['clear'] and o['storm']['bearing'] > 200]))
# 6. the older swell of 15 July: where from?
f, E, D, R, ts = load_buoy('51004')
for h0, h1, lab in ((4680, 4692, '15 Jul 00-12'), (4692, 4710, '15 Jul 12 - 16 Jul 06')):
    for k in range(6, 12):
        e = E[h0:h1, k]; a = D[h0:h1, k]; ok = np.isfinite(e) & np.isfinite(a); n += int(ok.sum())
        x = (e[ok] * np.sin(np.radians(a[ok]))).sum(); y = (e[ok] * np.cos(np.radians(a[ok]))).sum()
        print('6. %s  f %.4f  mean density %.2f  direction %.0f  (resultant %.2f)' % (lab, f[k], e[ok].mean(), math.degrees(math.atan2(x, y)) % 360, math.hypot(x, y) / e[ok].sum()))
# 7. July 10: greatest wind toward the buoy by the hour, from the study's own storm-life record
for ln in open(SW + 'storm-life.out'):
    if ln.startswith('10 July') or ln.startswith('09 July 18'):
        print('7.', ln.strip()[:110])
print('things compared in 3, 5, 6:', n)
