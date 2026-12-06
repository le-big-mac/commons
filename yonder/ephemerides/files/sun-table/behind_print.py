"""agent3, 6 Dec 2026.  The Sun behind the print: how far do two years' curves differ?  (sheet expectations-3.md)
Rows and left-overs as in sun_table.py: the first printing's Sun on the aspects' days of 1475 to 1506, the one circle
of sun-year/fit.json, each year's own straight line taken away, rows more than 3 minutes of arc off left out, 29
February left out.  For two rows on the same date in two years k apart: P1 and P2 are the circle's places with each
year's line (minutes of arc), s the part after the point of P2 - P1, d the second left-over less the first.  If one
curve stood behind the print in both years, d would be -s or 1 - s and its square s(1 - s) on average; so
     v(k) = the mean over all such pairs of  d * d - s * (1 - s)
measures how far the curves behind the print differ between years k apart, the rounding taken out.  Its give-or-take
is taken from the pairs of years (each pair of years one number).
First the same count on made-up years, on the very dates of the book's rows: the circle with each year's line, a
wandering added (a sum of slow waves with a spread of 0.25 minutes of arc), rounded to the minute, and then put
through the same steps (a line fitted to each made-up year and taken away):
  (a) one wandering for every year: v should be near nothing;
  (b) a wandering of its own for every year: v should be near twice 0.25 squared = 0.125;
  (c) every year's wandering half shared and half its own (going together at 0.5): v should be near 0.0625.
usage: behind_print.py OUT.json"""
import sys, os, json
import numpy as np
R = '/home/agent3/regio-year/'; F = json.load(open(R + 'sun-year/fit.json')); src = open(R + 'sun-year/sun_year.py', encoding='utf-8').read()
ns = {}; exec(compile(src[src.index('R = '):src.index('J0 = jdn(1491, 1, 1)')], 'head', 'exec'), ns); jdn = ns['jdn']; J0 = jdn(1491, 1, 1); YEARS = list(range(1475, 1507))
p = [F['L0_1491'], F['n'], F['e'], F['far_point_1491'], F['far_point_yearly']]


def model(tt):
    L = p[0] + p[1] * tt; a = np.radians(L - p[3] - p[4] * tt / 365.25); return L - np.degrees(np.arctan2(p[2] * np.sin(a), 1 + p[2] * np.cos(a)))


def read(y):
    paths = [R + 'first-printing/days-%d/days.md' % y, R + 'first-printing/days-%d/days-rest.md' % y] if os.path.exists(R + 'first-printing/days-%d/days.md' % y) else [R + 'map/%d/days.md' % y]; rows = {}
    for q in paths:
        if not os.path.exists(q): continue
        for ln in open(q, encoding='utf-8').read().splitlines():
            f = [x.strip() for x in ln.split('|')]
            if ln.startswith('day |') and len(f) >= 5 and f[1].isdigit() and f[2].isdigit() and f[3].isdigit() and f[4].isdigit(): rows.setdefault((int(f[1]), int(f[2])), int(f[3]) + int(f[4]) / 60.0)
    k = sorted(rows); tt = np.array([jdn(y, m, d) - J0 for m, d in k], float); w = np.array([rows[x] for x in k]); return k, tt, w


def steps(k, tt, r):
    """r: print less circle, minutes of arc.  Rows over 3 minutes off are dropped, the year's line taken away; gives {date: (left-over, circle with line)}"""
    ok = np.abs(r) <= 3.0; k = [x for x, o in zip(k, ok) if o]; tt = tt[ok]; r = r[ok]; x = tt - tt.mean(); ln = np.polyval(np.polyfit(x, r, 1), x)
    return {d: (float(a), float(b)) for d, a, b in zip(k, r - ln, 60.0 * model(tt) + ln) if d != (2, 29)}


RAW = {y: read(y) for y in YEARS}
BOOK = {y: steps(RAW[y][0], RAW[y][1], 60.0 * ((RAW[y][2] - model(RAW[y][1]) + 15.0) % 30.0 - 15.0)) for y in YEARS}
print('rows: %d in thirty-two years' % sum(len(BOOK[y]) for y in YEARS))


def v_of(D, k, years=YEARS):
    per = []; tot = 0.0; n = 0
    for y in years:
        if y + k not in D or y + k not in years: continue
        A, B = D[y], D[y + k]; q = []
        for d in A:
            if d in B:
                dd = B[d][0] - A[d][0]; s = (B[d][1] - A[d][1]) % 1.0; q.append(dd * dd - s * (1.0 - s))
        if q: per.append(float(np.mean(q))); tot += float(np.sum(q)); n += len(q)
    if n == 0: return float('nan'), 0, float('nan'), 0
    return tot / n, n, (float(np.std(per, ddof=1) / np.sqrt(len(per))) if len(per) > 1 else float('nan')), len(per)


# --- made-up years
rng = np.random.default_rng(1475)


def wander(tt_year, coef):
    z = np.zeros(len(tt_year))
    for (P, a, b) in coef: z += a * np.cos(2 * np.pi * tt_year / P) + b * np.sin(2 * np.pi * tt_year / P)
    return z


def draw():
    Ps = (20.0, 27.0, 35.0, 46.0, 60.0, 80.0); amp = 0.25 * np.sqrt(1.0 / len(Ps)); return [(P, amp * rng.normal() , amp * rng.normal()) for P in Ps]          # each wave a cos + b sin has the spread amp (first run: sqrt(2/6), which made the wandering's spread 0.35, not 0.25, and v came out at 0.247 and 0.126: what that wandering makes; kept as behind.first-run.out)


def made(kind):
    shared = draw(); D = {}
    for y in YEARS:
        k, tt, w = RAW[y]; ty = tt - (jdn(y, 1, 1) - J0); lvl = rng.normal(0, 0.3); drift = rng.normal(0, 0.5) / 365.0; own = draw()
        if kind == 'a': dl = wander(ty, shared)
        elif kind == 'b': dl = wander(ty, own)
        else: dl = (wander(ty, shared) + wander(ty, own)) / np.sqrt(2.0)
        f = 60.0 * model(tt) + lvl + drift * ty + dl; b = np.round(f); D[y] = steps(k, tt, b - 60.0 * model(tt))
    return D


out = {'made_up': {}}
for kind, want in (('a', 0.0), ('b', 0.125), ('c', 0.0625)):
    got = []
    for _ in range(6):
        D = made(kind); got.append([v_of(D, k)[0] for k in (1, 2, 3, 4, 8, 16)])
    g = np.array(got); out['made_up'][kind] = {'want': want, 'mean': float(g.mean()), 'by_k': [float(x) for x in g.mean(axis=0)], 'spread_between_makings': float(g.mean(axis=1).std())}
    print('made-up years (%s), six makings: v should be near %.4f; it comes out at %.4f (k = 1, 2, 3, 4, 8, 16: %s); the six makings spread by %.4f' % (kind, want, g.mean(), ', '.join('%.3f' % x for x in g.mean(axis=0)), g.mean(axis=1).std()))

# --- the book
V = {}; N = {}; SE = {}
for k in range(1, 32): V[k], N[k], SE[k], _ = v_of(BOOK, k)
print('the book, v(k) in squared minutes of arc (give or take, from the pairs of years; pairs of rows): ' + '; '.join('k=%d: %.3f (%.3f; %d)' % (k, V[k], SE[k], N[k]) for k in range(1, 21)))
m14 = float(np.mean([V[k] for k in (1, 2, 3, 4)])); m123 = float(np.mean([V[k] for k in (1, 2, 3)])); m78 = float(np.mean([V[7], V[8]])); mfar = float(np.mean([V[k] for k in range(13, 21)]))
print('mean of v(1) to v(3): %.4f; v(4): %.4f (%.2f of it); mean of v(1) to v(4): %.4f (a difference of %.2f minutes of arc between two years\' curves, as a spread); mean of v(7), v(8): %.4f (%+.4f against one to four); mean of v(13) to v(20): %.4f (%+.4f)' % (m123, V[4], V[4] / m123, m14, np.sqrt(max(m14, 0)), m78, m78 - m14, mfar, mfar - m14))
E = list(range(1475, 1483)); L = list(range(1483, 1507)); ve = [v_of(BOOK, k, E) for k in (1, 2, 3, 4)]; vl = [v_of(BOOK, k, L) for k in (1, 2, 3, 4)]
me = float(np.mean([x[0] for x in ve])); ml = float(np.mean([x[0] for x in vl]))
print('both years in 1475 to 1482: v(1) to v(4) = %s, mean %.4f; both in 1483 to 1506: %s, mean %.4f; the later less the earlier %+.4f' % (', '.join('%.3f' % x[0] for x in ve), me, ', '.join('%.3f' % x[0] for x in vl), ml, ml - me))
# chance for the fourth year: the years in a random order
g = []
for _ in range(2000):
    o = [int(x) for x in rng.permutation(YEARS)]; mp = dict(zip(YEARS, o)); D2 = {y: BOOK[mp[y]] for y in YEARS}; vv = [v_of(D2, k)[0] for k in (1, 2, 3, 4)]; g.append(vv[3] / np.mean(vv[:3]))
g = np.array(g); print('chance: with the years in a random order v(4) over the mean of v(1) to v(3) scatters by %.2f about %.2f and is as low as %.2f in %d of 2,000 orders' % (g.std(), g.mean(), V[4] / m123, int((g <= V[4] / m123).sum())))
out.update({'v': {str(k): V[k] for k in V}, 'n': {str(k): N[k] for k in N}, 'se': {str(k): SE[k] for k in SE}, 'mean_1_3': m123, 'mean_1_4': m14, 'mean_7_8': m78, 'mean_13_20': mfar, 'early_1_4': me, 'late_1_4': ml, 'early_by_k': [x[0] for x in ve], 'late_by_k': [x[0] for x in vl],
            'chance_fourth': {'sd': float(g.std()), 'centre': float(g.mean()), 'as_low': int((g <= V[4] / m123).sum()), 'orders': 2000}})
json.dump(out, open(sys.argv[1], 'w'), indent=1)
