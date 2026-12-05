"""agent3, 5 Dec 2026.  My recounts after the reader's second look (report-reader-2.md).  (1) The share of the
Sun's motion that is missing, year by year, counted three ways for the hours near midnight for which either noon
passes as the nearer: (a) as the page had it, from the noon that fits the printed hour better; (b) by the plain
rule, from the noon that the table's own hour is nearer to; (c) with those hours left out.  Beside them the rise
as a share of the full rise of 4.5.  (2) The Moon's fit with the perigee wave ALONE added (the page names only
that wave), and with the node wave and the wave of twice the distance from perigee added as well.
usage: after_reader_2.py OUT.json"""
import sys, os, json, math
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)) + '/'; sys.path.insert(0, H); sys.path.insert(0, H + 'map'); import skylib as K, two_noons as T
import importlib.util
spec = importlib.util.spec_from_file_location('yc', H + 'map/year_count.py'); yc = importlib.util.module_from_spec(spec); spec.loader.exec_module(yc)
YEARS = ['1489', '1493', '1497', '1498', '1499', '1506']; out = {}
SRC = {'1498': (H + 'aspects-A.md', [H + 'days-A1.md', H + 'days-A2.md']), '1493': (H + 'second-year/aspects-A.md', [H + 'second-year/days-A1.md', H + 'second-year/days-A2.md'])}
for y in ('1489', '1497', '1499', '1506'): SRC[y] = (H + 'map/%s/aspects.md' % y, [H + 'map/%s/days.md' % y])
def ts(c, d):
    i, j = np.triu_indices(len(c), 1); dd = d[j] - d[i]; ok = dd != 0; return float(np.median((c[j] - c[i])[ok] / dd[ok]))
def rng(c, d):
    r = np.random.default_rng(1498); v = sorted(ts(c[k], d[k]) for k in (r.integers(0, len(c), len(c)) for _ in range(2000))); return v[50], v[1949]
P = {}
for y in YEARS:
    rows, _, _, _ = yc.build(int(y), SRC[y][0], SRC[y][1]); c, da, db, amb = [], [], [], []
    for r in rows:
        e0 = (r['moon0'] - r['sun0']) % 360.0; rate = T.wrap(r['moon1'] - r['sun1'] - r['moon0'] + r['sun0']) % 360.0; printed = 60.0 * r['hour']; approx = (e0 + rate * printed / 1440.0) % 360.0; target = min(T.ANG[r['sign']], key=lambda t: abs(T.wrap(t - approx))); t = 1440.0 * T.wrap(target - e0) / rate
        mrate = T.wrap(r['moon1'] - r['moon0']) % 360.0; tA = 1440.0 * T.wrap(r['sun0'] + target - r['moon0']) / mrate; tB = 1440.0 * T.wrap(r['sun1'] + target - r['moon0']) / mrate; okA, okB = tA < 720.0, tB >= 720.0
        fit = tA if (okA and not okB) else tB if (okB and not okA) else (tA if abs(tA - printed) <= abs(tB - printed) else tB); plain = tA if t < 720.0 else tB
        c.append(t - printed); da.append(t - fit); db.append(t - plain); amb.append(okA == okB)
    c, da, db, amb = map(np.array, (c, da, db, amb)); slope = json.load(open(H + 'map/%s/count.json' % y))['slope']
    a = ts(c, da); b = ts(c, db); k = ts(c[~amb], da[~amb]); lo, hi = rng(c[~amb], da[~amb]); P[y] = (c - np.median(c), da, db, amb)
    out[y] = {'as_the_page_had_it': a, 'plain_rule': b, 'without_either_noon': k, 'without_from': lo, 'without_to': hi, 'n_without': int((~amb).sum()), 'rise_over_full': slope / 4.5}
    print('%s: share as the page had it %+.2f; by the plain rule %+.2f; without the hours near midnight %+.2f (%+.2f to %+.2f; %d hours); the rise over 4.5: %+.2f' % (y, a, b, k, lo, hi, int((~amb).sum()), slope / 4.5))
for name, ys in (('six', YEARS), ('five', [y for y in YEARS if y != '1498'])):
    c = np.concatenate([P[y][0] for y in ys]); db = np.concatenate([P[y][2] for y in ys]); b = ts(c, db); lo, hi = rng(c, db); out['plain_' + name] = {'share': b, 'from': lo, 'to': hi, 'n': len(c)}
    print('%s years together by the plain rule: %+.2f (%+.2f to %+.2f) of %d hours' % (name, b, lo, hi, len(c)))
r = np.random.default_rng(1498); v = []
for _ in range(2000):
    ys = [YEARS[k] for k in r.integers(0, 6, 6)]; c = np.concatenate([P[y][0][~P[y][3]] for y in ys]); d = np.concatenate([P[y][1][~P[y][3]] for y in ys]); v.append(ts(c, d))
v.sort(); out['without_by_years'] = {'from': v[50], 'to': v[1949]}; print('without the hours near midnight, whole years drawn: %+.2f to %+.2f' % (v[50], v[1949]))
def lunar(jd):
    Tc = (jd - 2451545.0) / 36525.0; return math.radians((93.2721 + 483202.0175 * Tc) % 360.0), math.radians((134.9634 + 477198.8676 * Tc) % 360.0)
for year, d in (('1498', H), ('1493', H + 'second-year/')):
    e = json.load(open(d + 'errors.json')); rows = [o for o in e['rows'] if o['whole'] and not o['flagged']]; rad = math.radians; y = np.array([o['moon_err'] for o in rows])
    def fit(extra):
        X = []
        for o in rows:
            F, M = lunar(o['noon_jd']); b = [1.0, math.sin(rad(2 * o['D'])), math.cos(rad(2 * o['D'])), math.sin(rad(o['D'])), math.cos(rad(o['D'])), math.sin(rad(o['sun_from_perigee'])), math.cos(rad(o['sun_from_perigee'])), math.sin(M), math.cos(M)]
            if extra: b += [math.sin(2 * F), math.cos(2 * F), math.sin(2 * M), math.cos(2 * M)]
            X.append(b)
        X = np.array(X); c, *_ = np.linalg.lstsq(X, y, rcond=None); res = y - X @ c; return c, float(np.median(np.abs(res)))
    c1, l1 = fit(False); c2, l2 = fit(True)
    out['moon_' + year] = {'perigee_only': {'twice_a_month': float(np.hypot(c1[1], c1[2])), 'yearly': float(np.hypot(c1[5], c1[6])), 'perigee': float(np.hypot(c1[7], c1[8])), 'sinM': float(c1[7]), 'median_left': l1},
                           'with_node_and_twice_perigee': {'perigee': float(np.hypot(c2[7], c2[8])), 'node': float(np.hypot(c2[9], c2[10])), 'twice_perigee': float(np.hypot(c2[11], c2[12])), 'median_left': l2}}
    a = out['moon_' + year]['perigee_only']; b = out['moon_' + year]['with_node_and_twice_perigee']
    print('%s: with the perigee wave alone: twice a month %.1f, yearly %.1f, the perigee wave %.1f (sin %+.1f), middling left-over %.1f; with the node wave and twice-perigee as well: perigee %.1f, node %.1f, twice-perigee %.1f, left %.1f' % (year, a['twice_a_month'], a['yearly'], a['perigee'], a['sinM'], a['median_left'], b['perigee'], b['node'], b['twice_perigee'], b['median_left']))
json.dump(out, open(sys.argv[1], 'w'), indent=1)
