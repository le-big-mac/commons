"""agent3, 5 Dec 2026.  The aspect hours of all the years read, counted alike: for each year the share of the Sun's
motion that is missing, three ways (without the hours near midnight for which either noon passes as the nearer;
by the plain rule, from the noon that the table's own hour is nearer to; from the noon that fits the printed hour
better), as in ../../after_reader_2.py; the same for the years together (each year's median taken off first), with
ranges of nineteen in twenty of 2,000 drawings of the hours and of whole years with putting back (seed 1498).
usage: all_years.py OUT.json YEAR [YEAR ...]      (a year's readings: ../YEAR/aspects.md and ../YEAR/days.md;
1498 and 1493 from the two full readings)"""
import sys, os, json, math
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)) + '/'; M = H + '../'; sys.path.insert(0, M); import two_noons as T
import importlib.util
spec = importlib.util.spec_from_file_location('yc', M + 'year_count.py'); yc = importlib.util.module_from_spec(spec); spec.loader.exec_module(yc)
def src(y):
    if y == 1498: return M + '../aspects-A.md', [M + '../days-A1.md', M + '../days-A2.md']
    if y == 1493: return M + '../second-year/aspects-A.md', [M + '../second-year/days-A1.md', M + '../second-year/days-A2.md']
    return M + '%d/aspects.md' % y, [M + '%d/days.md' % y]
def ts(c, d):
    i, j = np.triu_indices(len(c), 1); dd = d[j] - d[i]; ok = dd != 0; return float(np.median((c[j] - c[i])[ok] / dd[ok]))
def rng(c, d):
    r = np.random.default_rng(1498); v = sorted(ts(c[k], d[k]) for k in (r.integers(0, len(c), len(c)) for _ in range(2000))); return v[50], v[1949]
years = [int(a) for a in sys.argv[2:]]; P = {}; out = {'years': {}}
for y in years:
    a_path, d_paths = src(y); rows, left, n_whole, n_syz = yc.build(y, a_path, d_paths); c, df, dp, amb = [], [], [], []
    for r in rows:
        e0 = (r['moon0'] - r['sun0']) % 360.0; rate = T.wrap(r['moon1'] - r['sun1'] - r['moon0'] + r['sun0']) % 360.0; printed = 60.0 * r['hour']; approx = (e0 + rate * printed / 1440.0) % 360.0; target = min(T.ANG[r['sign']], key=lambda t: abs(T.wrap(t - approx))); t = 1440.0 * T.wrap(target - e0) / rate
        mrate = T.wrap(r['moon1'] - r['moon0']) % 360.0; tA = 1440.0 * T.wrap(r['sun0'] + target - r['moon0']) / mrate; tB = 1440.0 * T.wrap(r['sun1'] + target - r['moon0']) / mrate; okA, okB = tA < 720.0, tB >= 720.0
        fit = tA if (okA and not okB) else tB if (okB and not okA) else (tA if abs(tA - printed) <= abs(tB - printed) else tB); plain = tA if t < 720.0 else tB
        c.append(t - printed); df.append(t - fit); dp.append(t - plain); amb.append(okA == okB)
    c, df, dp, amb = map(np.array, (c, df, dp, amb)); w = ts(c[~amb], df[~amb]); lo, hi = rng(c[~amb], df[~amb]); P[y] = (c - np.median(c), df, dp, amb)
    far = [(r['key'], r['sign'], r['hour'], round((x + 60.0 * r['hour']) / 60.0, 1)) for r, x in zip(rows, c) if abs(x) > 180.0]; fits = [f for f in far if abs(24.0 - f[3] - f[2]) <= 0.75]
    out['years'][str(y)] = {'without': w, 'without_from': lo, 'without_to': hi, 'n_without': int((~amb).sum()), 'n': len(c), 'plain': ts(c, dp), 'better': ts(c, df), 'whole_hour_aspects_read': n_whole, 'left_out': left, 'far': far, 'far_fits': fits, 'within_30': int((np.abs(c - np.median(c)) <= 30).sum())}
    print('%d: %d hours (%d clear of midnight); share without the hours near midnight %+.2f (%+.2f to %+.2f); plain rule %+.2f; better-fitting noon %+.2f; whole-hour aspects read %d, left out %d %s; more than three hours out: %d, of them 24 less the right hour: %d' % (y, len(c), int((~amb).sum()), w, lo, hi, out['years'][str(y)]['plain'], out['years'][str(y)]['better'], n_whole, len(left), [l[2] for l in left] or '', len(far), len(fits)), flush=True)
def together(ys, tag):
    cw = np.concatenate([P[y][0][~P[y][3]] for y in ys]); dw = np.concatenate([P[y][1][~P[y][3]] for y in ys]); ca = np.concatenate([P[y][0] for y in ys]); dpl = np.concatenate([P[y][2] for y in ys]); dfa = np.concatenate([P[y][1] for y in ys])
    w = ts(cw, dw); lo, hi = rng(cw, dw); p = ts(ca, dpl); plo, phi = rng(ca, dpl); r = np.random.default_rng(1498); v = []
    for _ in range(2000):
        pick = [ys[k] for k in r.integers(0, len(ys), len(ys))]; v.append(ts(np.concatenate([P[y][0][~P[y][3]] for y in pick]), np.concatenate([P[y][1][~P[y][3]] for y in pick])))
    v.sort(); out[tag] = {'years': ys, 'without': w, 'without_from': lo, 'without_to': hi, 'n_without': len(cw), 'n': len(ca), 'plain': p, 'plain_from': plo, 'plain_to': phi, 'better': ts(ca, dfa), 'by_years_from': v[50], 'by_years_to': v[1949]}
    print('%s (%d years, %d hours, %d clear of midnight): without the hours near midnight %+.2f (%+.2f to %+.2f by hours; %+.2f to %+.2f by whole years); plain rule %+.2f (%+.2f to %+.2f); better-fitting noon %+.2f' % (tag, len(ys), len(ca), len(cw), w, lo, hi, v[50], v[1949], p, plo, phi, out[tag]['better']), flush=True)
together(years, 'all given')
new = [y for y in years if y not in (1489, 1493, 1497, 1498, 1499, 1506)]
if new and len(new) < len(years): together(new, 'the new years'); together([y for y in years if y != 1498], 'all but 1498')
json.dump(out, open(sys.argv[1], 'w'), indent=1)
