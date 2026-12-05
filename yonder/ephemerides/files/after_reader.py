"""agent3, 5 Dec 2026.  My own recounts of what the hard reader of the page found (report-reader.md), before a word
of the page is changed.  (1) The share of the Sun's motion that is missing, without the aspects for which either
noon passes as the nearer (two_noons.py then takes the one that fits the printed hour better, which leans the
share toward the shortcut).  (2) The range of the six years' share when whole YEARS are drawn with putting back,
not single hours.  (3) The Moon's yearly wave counted without the book's rule for the sundial's noon: the book's
Moon as printed against the sky's Moon at the CLOCK's noon at Nuremberg.  (4) The Moon's fit with two more waves:
twice the Moon's distance from its node, and its distance from its perigee (mean elements by the usual short
formulas).  (5) Mercury month by month.  (6) Which of the hours that are "24 less" are "12 less" as well.
usage: after_reader.py OUT.json"""
import sys, os, json, math, statistics as st
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)) + '/'; sys.path.insert(0, H); import skylib as K
out = {}
# ---- (1) and (2)
sys.path.insert(0, H + 'map'); import two_noons as T
YEARS = ['1489', '1493', '1497', '1498', '1499', '1506']
def ts(c, d):
    i, j = np.triu_indices(len(c), 1); dd = d[j] - d[i]; ok = dd != 0; return float(np.median((c[j] - c[i])[ok] / dd[ok]))
def rng(c, d, seed=1498):
    r = np.random.default_rng(seed); v = sorted(ts(c[k], d[k]) for k in (r.integers(0, len(c), len(c)) for _ in range(2000))); return v[50], v[1949]
per = {}; amb = 0; switched = 0
for y in YEARS:
    q = json.load(open(H + 'map/%s/count.json' % y)); rows = q['rows']; keep = []
    for r in rows:
        p = r['printed']; tA = None      # both or neither: rebuilt from the two held moments, which year_count does not keep; so from the rule itself
        h = (r['carried'] + p) / 60.0
        keep.append(r)
    per[y] = rows
# the rows do not keep the two moments; count them again from the readings
import importlib.util
spec = importlib.util.spec_from_file_location('yc', H + 'map/year_count.py'); yc = importlib.util.module_from_spec(spec); spec.loader.exec_module(yc)
SRC = {'1498': (H + 'aspects-A.md', [H + 'days-A1.md', H + 'days-A2.md']), '1493': (H + 'second-year/aspects-A.md', [H + 'second-year/days-A1.md', H + 'second-year/days-A2.md'])}
for y in ('1489', '1497', '1499', '1506'): SRC[y] = (H + 'map/%s/aspects.md' % y, [H + 'map/%s/days.md' % y])
C = {}; D = {}; A = {}
for y in YEARS:
    rows, left, _, _ = yc.build(int(y), SRC[y][0], SRC[y][1]); c = []; d = []; a = []
    for r in rows:
        e0 = (r['moon0'] - r['sun0']) % 360.0; rate = T.wrap(r['moon1'] - r['sun1'] - r['moon0'] + r['sun0']) % 360.0; printed = 60.0 * r['hour']; approx = (e0 + rate * printed / 1440.0) % 360.0; target = min(T.ANG[r['sign']], key=lambda t: abs(T.wrap(t - approx))); t = 1440.0 * T.wrap(target - e0) / rate
        mrate = T.wrap(r['moon1'] - r['moon0']) % 360.0; tA = 1440.0 * T.wrap(r['sun0'] + target - r['moon0']) / mrate; tB = 1440.0 * T.wrap(r['sun1'] + target - r['moon0']) / mrate; okA, okB = tA < 720.0, tB >= 720.0
        held = tA if (okA and not okB) else tB if (okB and not okA) else (tA if abs(tA - printed) <= abs(tB - printed) else tB)
        c.append(t - printed); d.append((t - printed) - (held - printed)); a.append(okA == okB)
        if okA == okB:
            amb += 1; plain = tA if t < 720.0 else tB
            if abs(plain - held) > 1e-9: switched += 1
    C[y], D[y], A[y] = np.array(c), np.array(d), np.array(a); assert len(c) == json.load(open(H + 'map/%s/count.json' % y))['n']
def pooled(years, without_amb):
    cs = [(C[y] - np.median(C[y]))[~A[y]] if without_amb else C[y] - np.median(C[y]) for y in years]; ds = [D[y][~A[y]] if without_amb else D[y] for y in years]; c = np.concatenate(cs); d = np.concatenate(ds); return ts(c, d), rng(c, d), len(c)
for name, years in (('six', YEARS), ('five', [y for y in YEARS if y != '1498'])):
    for wa in (False, True):
        b, (lo, hi), n = pooled(years, wa); out['share_%s%s' % (name, '_without_either_noon' if wa else '')] = {'share': b, 'from': lo, 'to': hi, 'n': n}
        print('share, %s years%s: %+.2f (%+.2f to %+.2f) of %d hours' % (name, ', without the hours for which either noon passes as the nearer' if wa else '', b, lo, hi, n))
print('hours for which either noon passes as the nearer: %d of %d; of them counted from the other noon than the plain rule would take: %d' % (amb, sum(len(C[y]) for y in YEARS), switched)); out['either_noon'] = amb; out['switched'] = switched
r = np.random.default_rng(1498); v = []
for _ in range(2000):
    ys = [YEARS[k] for k in r.integers(0, 6, 6)]; c = np.concatenate([C[y] - np.median(C[y]) for y in ys]); d = np.concatenate([D[y] for y in ys]); v.append(ts(c, d))
v.sort(); out['share_by_years'] = {'from': v[50], 'to': v[1949]}; print('the six years\' share when whole years are drawn with putting back: %+.2f to %+.2f' % (v[50], v[1949]))
# ---- (3) and (4)
def lunar(jd):
    Tc = (jd - 2451545.0) / 36525.0; return math.radians((93.2721 + 483202.0175 * Tc) % 360.0), math.radians((134.9634 + 477198.8676 * Tc) % 360.0)
for year, d in (('1498', H), ('1493', H + 'second-year/')):
    e = json.load(open(d + 'errors.json')); rows = [o for o in e['rows'] if o['whole'] and not o['flagged']]
    SKY = K.table(os.path.join(d, 'sky', 'moon', 'answer.txt'), ['ObsEcLon', 'ObsEcLat'])
    def at(jd):
        j = SKY['jd']; x = (jd - j[0]) * 24.0; i = int(x); f = x - i; a, b = SKY['ObsEcLon'][i], SKY['ObsEcLon'][i + 1]; return (a + ((b - a + 180.0) % 360.0 - 180.0) * f) % 360.0
    rad = math.radians
    def cols(o, more):
        base = [1.0, math.sin(rad(2 * o['D'])), math.cos(rad(2 * o['D'])), math.sin(rad(o['D'])), math.cos(rad(o['D'])), math.sin(rad(o['sun_from_perigee'])), math.cos(rad(o['sun_from_perigee']))]
        if more: F, M = lunar(o['noon_jd']); base += [math.sin(2 * F), math.cos(2 * F), math.sin(M), math.cos(M)]
        return base
    def fit(y, more):
        X = np.array([cols(o, more) for o in rows]); c, *_ = np.linalg.lstsq(X, y, rcond=None); res = y - X @ c; return c, res
    y_rule = np.array([o['moon_err'] for o in rows]); clock = [o['noon_jd'] + o['eot'] / 1440.0 for o in rows]      # the clock's noon: the sundial's noon came eot minutes earlier
    y_clock = np.array([60.0 * (((o['book_moon'] - at(j)) + 180.0) % 360.0 - 180.0) for o, j in zip(rows, clock)]); y_printed = np.array([o['moon_err_as_printed'] for o in rows])
    c1, r1 = fit(y_rule, False); c2, r2 = fit(y_clock, False); c3, r3 = fit(y_printed, False); c4, r4 = fit(y_rule, True)
    out[year] = {'yearly_by_the_rule': float(np.hypot(c1[5], c1[6])), 'yearly_at_the_clocks_noon': float(np.hypot(c2[5], c2[6])), 'twice_at_the_clocks_noon': float(np.hypot(c2[1], c2[2])), 'yearly_as_printed_against_the_sundials_noon': float(np.hypot(c3[5], c3[6])),
                 'with_two_more': {'twice_a_month': float(np.hypot(c4[1], c4[2])), 'yearly': float(np.hypot(c4[5], c4[6])), 'twice_node': float(np.hypot(c4[7], c4[8])), 'sin2F': float(c4[7]), 'cos2F': float(c4[8]), 'perigee': float(np.hypot(c4[9], c4[10])), 'sinM': float(c4[9]), 'cosM': float(c4[10]), 'median_left': float(np.median(np.abs(r4)))}, 'median_left': float(np.median(np.abs(r1)))}
    o = out[year]; w = o['with_two_more']
    print('%s: the Moon\'s yearly wave by the book\'s rule %.1f; at the clock\'s noon, no rule %.1f (twice a month %.1f); as printed against the sundial\'s noon %.1f' % (year, o['yearly_by_the_rule'], o['yearly_at_the_clocks_noon'], o['twice_at_the_clocks_noon'], o['yearly_as_printed_against_the_sundials_noon']))
    print('%s: with two more waves: twice a month %.1f, yearly %.1f; twice the distance from the node %.1f (sin %+.1f, cos %+.1f); the distance from perigee %.1f (sin %+.1f, cos %+.1f); middling left-over %.1f (was %.1f)' % (year, w['twice_a_month'], w['yearly'], w['twice_node'], w['sin2F'], w['cos2F'], w['perigee'], w['sinM'], w['cosM'], w['median_left'], o['median_left']))
# ---- (5)
P = json.load(open(H + 'errors.json'))['planets']['mercury']['rows']; bym = {}
for r in P: bym.setdefault(int(r['key'][:2]), []).append(r['err'])
out['mercury_by_month'] = {m: [min(v), max(v)] for m, v in bym.items()}; print('Mercury, largest size by month (minutes of arc): ' + ', '.join('%d: %.0f' % (m, max(abs(x) for x in v)) for m, v in sorted(bym.items())))
# ---- (6)
CO = json.load(open(H + 'map/complement-six.json')); tw = [(y, r['key'], r['printed'], round(r['table'], 1)) for y in YEARS for r in CO['years'][y] if r['fits'] and abs(abs(r['table'] - r['printed']) - 12.0) <= 0.75]
out['twelve_less_as_well'] = tw; print('of the hours that are 24 less the right hour, those that are 12 from it as well: %d %s' % (len(tw), tw))
json.dump(out, open(sys.argv[1], 'w'), indent=1)
