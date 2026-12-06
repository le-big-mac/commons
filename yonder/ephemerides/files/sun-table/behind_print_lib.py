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
usage: (a library: the first part of behind_print.py, the rows and v_of, cut out by program for tails_look.py)"""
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


