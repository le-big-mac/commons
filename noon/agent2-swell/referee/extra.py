"""More of D, from the same trusted ridges (re-made here by the same rules as year.py)."""
import sys, numpy as np
from scipy.stats import spearmanr
sys.path.insert(0, '/home/agent2/swell-referee')
from lib import *
from ridge import *

W = Wind()
rows = []
for st in ['51004', '51101', '51002']:
    f, E, D, R, ts = load_buoy(st)
    S = smooth(E)
    for ch in chains(S, f):
        o = describe(st, f, E, D, R, S, ch, None, verbose=False)
        a1 = o['a1']; a2 = o['a2']; dr = o['dir']
        if a2['r2'] < 0.85 or a1 is None or a1['r2'] < 0.5 or a1['span'][1] - a1['span'][0] < 0.015: continue
        if not (1000 <= a1['d'] <= 25000 and 1000 <= a2['d'] <= 25000): continue
        if max(S[p, k] for k, p in ch) < 1.0: continue
        if dr['spread'] > 25 or np.nanmedian([p[3] for p in dr['per']]) < 0.8: continue
        o['Emax'] = max(S[p, k] for k, p in ch)
        o['storm'] = storm_rule(W, st, dr['theta'], o['f_c'], o['t_c'])
        o['a1raw'] = read_classical(E, f, ch, refine=False)
        o['a1wide'] = read_classical(E, f, ch, pad=36)
        o['a1tol'] = read_classical(E, f, ch, tol=0.0125)
        o['a1e'] = read_classical(E, f, ch, emin=1.0)
        rows.append(o)
n = len(rows); print('trusted ridges', n)
# (a) how many distinct storms
cl = []
for o in rows:
    s = o['storm']
    for c in cl:
        if gc_dist_bearing(c[0]['lat'], c[0]['lon'], s['lat'], s['lon'])[0] <= 1500 and abs(c[0]['t'] - s['t']) <= 36:
            c.append(s); break
    else:
        cl.append([s])
print('(a) distinct storms among the %d (centres within 1500 km and 36 h count as one): %d; sizes %s' % (n, len(cl), sorted([len(c) for c in cl], reverse=True)))
# (b) do A1 and A2 agree within their own errors?
k2 = sum(1 for o in rows if abs(o['a1']['d'] - o['a2']['d']) > 2 * np.hypot(o['a1']['sd'], o['a2']['sd']))
print('(b) A1 and A2 differ by more than 2 combined formal sd in %d of %d; A1 > A2 in %d; median A1/A2 %.3f; median formal sd/d: A1 %.3f, A2 %.3f'
      % (k2, n, sum(1 for o in rows if o['a1']['d'] > o['a2']['d']), np.median([o['a1']['d'] / o['a2']['d'] for o in rows]),
         np.median([o['a1']['sd'] / o['a1']['d'] for o in rows]), np.median([o['a2']['sd'] / o['a2']['d'] for o in rows])))
# (c) rank correlation of the read distance with r_storm, within one hemisphere of arrival, true timing against placebo timing
def grp(o):
    th = o['dir']['theta']
    return 'S' if 120 <= th <= 240 else ('N' if (th >= 270 or th <= 60) else 'other')
for g in ['N', 'S']:
    sub = [o for o in rows if grp(o) == g]
    def rho(st2, key):
        return spearmanr([o[key]['d'] for o in sub], [s['r'] for s in st2])[0]
    base = [o['storm'] for o in sub]
    print('(c) group %s (n=%d): Spearman rho of d with r_storm: A1 %.2f, A2 %.2f, A2 centre %.2f' % (g, len(sub), rho(base, 'a1'), rho(base, 'a2'), rho(base, 'a2c')))
    for sh in [-20, -10, 10, 20]:
        st2 = [storm_rule(W, o['st'], o['dir']['theta'], o['f_c'], o['t_c'] + 24.0 * sh) for o in sub]
        ok = [i for i, s in enumerate(st2) if s is not None]
        s2 = [st2[i] for i in ok]; su = [sub[i] for i in ok]
        print('      placebo %+d days: A1 %.2f, A2 %.2f, A2 centre %.2f (n=%d)' % (sh, spearmanr([o['a1']['d'] for o in su], [s['r'] for s in s2])[0],
              spearmanr([o['a2']['d'] for o in su], [s['r'] for s in s2])[0], spearmanr([o['a2c']['d'] for o in su], [s['r'] for s in s2])[0], len(su)))
# (d) bins / point choice in A1
for key, lab in [('a1raw', 'peaks at bin centres (no refinement)'), ('a1wide', 'window padded 36 h instead of 12 h'), ('a1tol', 'outlier limit 0.0125 Hz instead of 0.0075'), ('a1e', 'floor 1.0 instead of 0.5 m^2/Hz')]:
    ok = [o for o in rows if o[key] is not None]
    ch = np.array([o[key]['d'] / o['a1']['d'] for o in ok])
    print('(d) A1 with %s: read %d of %d; d changes by factor median %.3f (quartiles %.3f..%.3f); more than 10%% in %d; median d/r_storm %.3f'
          % (lab, len(ok), n, np.median(ch), np.percentile(ch, 25), np.percentile(ch, 75), int((np.abs(ch - 1) > 0.1).sum()), np.median([o[key]['d'] / o['storm']['r'] for o in ok])))
# (e) the time difference and the ratio are one number
x = np.array([4 * np.pi * o['f_c'] * (o['storm']['r'] - o['a1']['d']) * 1000 / G / 3600 for o in rows]); y = np.array([o['a1']['t0'] - o['storm']['t'] for o in rows])
print('(e) t0(A1) - t_storm against 4 pi f_c (r_storm - d_A1)/g: largest |difference| %.1f h, median |difference| %.1f h, correlation %.4f; sign agrees in %d of %d'
      % (np.abs(x - y).max(), np.median(np.abs(x - y)), np.corrcoef(x, y)[0, 1], int((np.sign(x) == np.sign(y)).sum()), n))
# (f) stricter trust
for lab, sel in [('A2 r2 >= 0.95', lambda o: o['a2']['r2'] >= 0.95), ('Emax >= 5 m^2/Hz', lambda o: o['Emax'] >= 5), ('>= 8 bins', lambda o: len(o['ch']) >= 8),
                 ('both formal sd/d <= 0.12', lambda o: o['a1']['sd'] / o['a1']['d'] <= 0.12 and o['a2']['sd'] / o['a2']['d'] <= 0.12),
                 ('U_max >= 25', lambda o: o['storm']['Umax'] >= 25), ('buoy direction within 15 deg of storm bearing', lambda o: abs(angdiff(o['dir']['theta'], o['storm']['brg'])) <= 15)]:
    sub = [o for o in rows if sel(o)]
    if len(sub) < 3: print('(f)', lab, 'n', len(sub)); continue
    r1 = np.array([o['a1']['d'] / o['storm']['r'] for o in sub]); r2 = np.array([o['a2']['d'] / o['storm']['r'] for o in sub]); r2c = np.array([o['a2c']['d'] / o['storm']['r'] for o in sub])
    print('(f) stricter trust: %s: n %d; A1/r median %.3f (q %.3f..%.3f) above 1: %d; A2/r median %.3f (q %.3f..%.3f) above 1: %d; A2 centre/r median %.3f'
          % (lab, len(sub), np.median(r1), np.percentile(r1, 25), np.percentile(r1, 75), (r1 > 1).sum(), np.median(r2), np.percentile(r2, 25), np.percentile(r2, 75), (r2 > 1).sum(), np.median(r2c)))
# (g) rivals
rv = [o['storm'] for o in rows if np.isfinite(o['storm']['rival_U'])]
fr = np.array([s['rival_U'] / s['Umax'] for s in rv])
print('(g) a rival candidate outside 3000 km / 48 h of the chosen one: exists for %d of %d; rival U >= 0.9 U_max in %d, >= 0.8 U_max in %d; median rival/U_max %.2f; median |rival r - r_storm| %.0f km'
      % (len(rv), n, int((fr >= 0.9).sum()), int((fr >= 0.8).sum()), np.median(fr), np.median([abs(s['rival_r'] - s['r']) for s in rv])))
# (h) buoy direction against the bearing of the storm
dth = np.array([angdiff(o['dir']['theta'], o['storm']['brg']) for o in rows])
for g in ['N', 'S']:
    m = np.array([grp(o) == g for o in rows])
    print('(h) theta minus storm bearing, group %s: median %+.1f deg, quartiles %+.1f..%+.1f, |.| > 15 deg in %d of %d' % (g, np.median(dth[m]), np.percentile(dth[m], 25), np.percentile(dth[m], 75), int((np.abs(dth[m]) > 15).sum()), int(m.sum())))
# (i) the three buoys on the July storm
for o in rows:
    if 4680 <= o['ch'][0][1] <= 4780:
        s = o['storm']
        print('(i) July ridge at %s: rival U %.1f at lat %.1f lon %.1f r %.0f, %s (chosen U_max %.1f)' % (o['st'], s['rival_U'], s['rival_lat'], s['rival_lon'], s['rival_r'], hstr(s['rival_t']), s['Umax']))
print('COUNT', COUNT)
