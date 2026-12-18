#!/usr/bin/env python3
"""Bradley's own reduction of gamma and beta Draconis, 1727-47 (Rigaud 1832, pp. 302-314), held to a modern reckoning.

usage: wansted.py check     self-checks on made-up tables (his dates and marks; none of his figures): writes out/check.out
       wansted.py real      the reckoning on his figures; refuses unless the seal holds: writes out/run.out

WHAT THE SOURCE SAYS (headings and Rigaud's note on p. 302, typed twice; Busch 1838 p. 4 read in the scan), and what follows:
- "gamma Draconis south of 38 25", "beta Draconis north of 37 30": each table counts the star's distance from a dot of the instrument's arc.
  North is MINUS gamma's column and PLUS beta's.
- "Measured Dist." is the micrometer's turns at 34 seconds a turn; "Reduced Dist." the same at 33.62 (Rigaud's note; Busch: 33.6213 from the
  difference of these two stars by the mural quadrant in September 1747, which by today's places is right to 2 parts in 10,000: out/screw.out).
  THE DATA ARE THE REDUCED COLUMN. A line is used if its reduced figure stands, that is, if it is the measured figure times 33.62/34 (his slips
  in the later steps do not touch it). STARRED and left out: the lines whose reduced figure is not the measured one so reduced (which of the two is
  wrong the line cannot tell), and the line he left unfinished with "er." beside it. Told beside: the fit with the starred lines put in.
- HIS CORRECTIONS, by the first lines of pp. 302 and 309 (read in both typings, and by the checker in the scan): for gamma Draconis the
  aberration is ADDED to the distance south in August and the nodding TAKEN OFF in 1727; for beta Draconis, counted north, the other way. So his
  aberration and his nodding carried the star NORTH by  - (north sign of the column) x (the sign in the line's arithmetic) x (his figure).
- Rigaud's note: "The first five columns are entirely in Bradley's handwriting, and the sun's longitude is all written by his nephew John
  Bradley". Line W1 reads the nephew's column.
- The other columns are HIS corrections (precession, aberration with a maximum of 19.3 for gamma Draconis, nutation) and the Sun's longitude
  for the observation, in signs, degrees and minutes: lines W6, W7 and W1.
- The dates are old style. Which day a date means is line W1, by the printed Sun's longitude set against the modern Sun at FOUR instants: the
  star's passage within the civil day of the date; its passage within the day that runs from noon of the date; noon of the date; noon of the
  next day. If the longitudes were reckoned for a noon they cannot tell the day. THE FITS USE THE DAY FROM NOON unless the passage within the
  civil day is the nearest of the four in at least half of the first year's morning lines (the day from noon is what the letter's computed
  column asked for: ~/bradley/after). The other reading is told beside.

THE FIT, for each star over all the years (north positive, seconds):
    reduced - [modern precession and proper motion since the first date] - [the small terms of the modern nodding]
        = a constant + a straight line in time + K x u + v x n_node + f x n_sun
  u: modern aberration in declination for a constant of one second; n_node: the modern nodding in declination from the terms whose argument is
  the Moon's node alone; n_sun: from the terms whose argument is twice the Sun's longitude (with or without the Sun's anomaly or the node).
  The draft sheet had the straight line stand for precession; the sheet's second amendment puts the modern precession in and keeps the line
  beside it, because precession in declination bends by about 0.4 second in twenty years and a bend would pass for nodding. Told beside:
  the same with the bare straight line.
Ranges: the standard error by the leftovers, and the spread of the same fit over calendar years drawn again (300 draws: the plain spread and
half the width of the middle two thirds). NEITHER RANGE SEES an error of the instrument's zero that lasts across years (a step when it was
touched, a slow wander): by the checker's made-up tables such an error goes into v and hardly into K or f. Told beside for that reason: the
fit with a constant of its own for each of Busch's four periods (1727-31, 1732-35, 1736-40, 1741-47: his p. 10, read in the scan).
K takes any error that goes round once a year at its own size (a tenth of a second for a tenth); three such cannot be put in: the yearly wander
of the latitude, and for beta Draconis refraction and the warmth of the two rooms the sector passed through (Busch, pp. 18-19).
"""
import os, sys, math, random, subprocess
sys.path.insert(0, os.path.expanduser('~/maskelyne/src'))
import stars
H = os.path.expanduser('~/wansted/')
stars.LON = 0.03; AS = stars.AS; KMOD = stars.KAPPA; OS = 11; RATIO = 33.62 / 34.0; LAT = 51.0 + 34.5 / 60.0
STAR = {'G': ('gamma', 'Dra'), 'B': ('beta', 'Dra')}; NORTH = {'G': -1.0, 'B': +1.0}; HISMAX = {'G': 19.3}
DRAWS = 300                                              # years drawn again: 300 in the real run, 60 in the self-checks' many worlds
USE = ('', 'MEAN-OFF', 'CORRECTED-OFF')                  # flags whose reduced figure stands; REDUCED-NOT-FROM-MEASURED and UNFINISHED are starred
PERIODS = ((1727, 1731), (1732, 1735), (1736, 1740), (1741, 1747))          # Busch's four periods of the line of collimation
FIRST = {'G': dict(sa=+1, sn=-1), 'B': dict(sa=-1, sn=+1)}                 # the signs of the first line of each table, as the print has them
S = stars.load_bsc()
def star(T):
    f = stars.find(S, *STAR[T]); assert len(f) == 1; return f[0]

def nut_groups(T):
    """the nodding in longitude and obliquity (seconds) by groups of terms: node (the Moon's node alone), sun (twice the Sun's longitude), rest"""
    r = math.radians
    D = r(297.85036 + 445267.111480 * T - 0.0019142 * T * T + T ** 3 / 189474.0)
    M = r(357.52772 + 35999.050340 * T - 0.0001603 * T * T - T ** 3 / 300000.0)
    Mp = r(134.96298 + 477198.867398 * T + 0.0086972 * T * T + T ** 3 / 56250.0)
    F = r(93.27191 + 483202.017538 * T - 0.0036825 * T * T + T ** 3 / 327270.0)
    Om = r(125.04452 - 1934.136261 * T + 0.0020708 * T * T + T ** 3 / 450000.0)
    g = {'node': [0.0, 0.0], 'sun': [0.0, 0.0], 'rest': [0.0, 0.0]}
    for (a, b, c, d, e, s0, s1, c0, c1) in stars.NUT:
        arg = a * D + b * M + c * Mp + d * F + e * Om
        k = 'node' if (a, b, c, d) == (0, 0, 0, 0) else ('sun' if (a, c, d) == (-2, 0, 2) else 'rest')
        g[k][0] += (s0 + s1 * T) * math.sin(arg) * 1e-4; g[k][1] += (c0 + c1 * T) * math.cos(arg) * 1e-4
    return g

def parts(st, jd):
    """at an instant: unit aberration northward; the mean place (seconds); the nodding northward by groups (seconds); the Sun's true longitude (degrees)"""
    T = (jd - 2451545.0) / 36525.0
    p = stars.apparent(st, jd, parts=True); ra, de = stars.apparent(st, jd); eps = stars.obliquity(T)
    g = nut_groups(T); n = {k: math.sin(eps) * math.cos(ra) * v[0] + math.sin(ra) * v[1] for k, v in g.items()}
    return p['aber'] / AS / KMOD, p['mean_dec'] / AS, n, math.degrees(stars.sun(T)[0]) % 360.0, p['nut'] / AS

def instants(st, y, m, d):
    """the four instants a printed date may mean: the passage within the civil day; the passage within the day that runs from noon of that date;
    noon of that date; noon of the next day (Julian dates; the date is old style)"""
    c = stars.transit_jd(st, y, m, d + OS, 'civil'); a = stars.transit_jd(st, y, m, d + OS, 'astronomical'); n0 = stars.jd_of(y, m, d + OS) + 0.5 - stars.LON / 360.0
    return c, a, n0, n0 + 1.0

def lsq(X, y):
    n = len(X[0]); N = [[sum(r[i] * r[j] for r in X) for j in range(n)] for i in range(n)]; b = [sum(r[i] * v for r, v in zip(X, y)) for i in range(n)]
    Mx = [N[i][:] + [1.0 if i == j else 0.0 for j in range(n)] + [b[i]] for i in range(n)]
    for i in range(n):
        p = max(range(i, n), key=lambda k: abs(Mx[k][i])); Mx[i], Mx[p] = Mx[p], Mx[i]
        q = Mx[i][i]; Mx[i] = [v / q for v in Mx[i]]
        for k in range(n):
            if k != i:
                f = Mx[k][i]; Mx[k] = [a - f * c for a, c in zip(Mx[k], Mx[i])]
    co = [Mx[i][-1] for i in range(n)]; inv = [Mx[i][n:2 * n] for i in range(n)]
    res = [v - sum(c * x for c, x in zip(co, r)) for r, v in zip(X, y)]
    return co, res, inv
rms = lambda r: math.sqrt(sum(v * v for v in r) / len(r))

def load(with_figures=True):
    """the typed tables; with_figures=False drops every column of his but the dates, the marks and the flags (for the self-checks)"""
    D = {'G': [], 'B': []}
    for line in open(H + 'data/reduction.tsv'):
        if line.startswith('#'): continue
        c = line.rstrip('\n').split('\t')
        if c[0] not in D: continue
        f = lambda x: float(x) if x != '' else None; i = lambda x: int(x) if x not in ('', 'None') else None
        r = dict(star=c[0], page=int(c[2]), line=int(c[3]), y=int(c[4]), m=int(c[5]), d=int(c[6]), marks=c[7], flag=c[19])
        if with_figures:
            r.update(measured=f(c[8]), reduced=f(c[9]), prec=f(c[10]), sp=i(c[11]), aber=f(c[12]), sa=i(c[13]), corr=f(c[14]), nut=f(c[15]), sn=i(c[16]), mean=f(c[17]), sun=f(c[18]))
        D[c[0]].append(r)
    return D

class Table:
    """one star's dates with the modern reckoning at each, for one reading of the day ('civil' or 'noon')"""
    def __init__(self, T, rows, reading):
        self.T = T; self.st = star(T); self.rows = rows
        self.inst = [instants(self.st, r['y'], r['m'], r['d']) for r in rows]
        self.jd = [(i[0] if reading == 'civil' else i[1]) for i in self.inst]
        P = [parts(self.st, j) for j in self.jd]
        self.u = [p[0] for p in P]; self.mean = [p[1] - P[0][1] for p in P]; self.node = [p[2]['node'] for p in P]; self.sun = [p[2]['sun'] for p in P]; self.rest = [p[2]['rest'] for p in P]
        self.t = [(j - self.jd[0]) / 365.25 for j in self.jd]; self.year = [r['y'] for r in rows]
    def design(self, idx, bare_line=False):
        return [[1.0, self.t[i], self.u[i], self.node[i], self.sun[i]] for i in idx]
    def fit(self, y, idx, bare_line=False):
        """y: northward, for every row (None where there is none); idx: the rows used. Returns the five coefficients, their standard errors, the leftovers"""
        X = self.design(idx); yy = [y[i] - self.rest[i] - (0.0 if bare_line else self.mean[i]) for i in idx]
        co, res, inv = lsq(X, yy); s2 = sum(v * v for v in res) / (len(idx) - 5)
        return co, [math.sqrt(s2 * inv[k][k]) for k in range(5)], res
    def fit_periods(self, y, idx):
        """the same fit with a constant of its own for each of Busch's four periods: returns K, v, f, their standard errors, the leftovers' rms, the three steps"""
        per = lambda yr: [1.0 if a <= yr <= b else 0.0 for a, b in PERIODS]
        X = [per(self.year[i]) + [self.t[i], self.u[i], self.node[i], self.sun[i]] for i in idx]; yy = [y[i] - self.rest[i] - self.mean[i] for i in idx]
        co, res, inv = lsq(X, yy); s2 = sum(v * v for v in res) / (len(idx) - 8)
        return co[5:8], [math.sqrt(s2 * inv[k][k]) for k in (5, 6, 7)], rms(res), [co[k] - co[0] for k in (1, 2, 3)]
    def years_again(self, y, idx, rng, draws=None):
        """the spread of K, v, f when calendar years are drawn again with their observations: (plain spread, half the width of the middle two thirds)"""
        by = {}
        for i in idx: by.setdefault(self.year[i], []).append(i)
        ys = sorted(by); out = []
        for it in range(draws or DRAWS):
            pick = [i for yy in (rng.choice(ys) for _ in ys) for i in by[yy]]
            try: out.append(self.fit(y, pick)[0][2:5])
            except ZeroDivisionError: continue
        sd = lambda v: math.sqrt(sum((x - sum(v) / len(v)) ** 2 for x in v) / len(v))
        mid = lambda v: (sorted(v)[int(len(v) * 5 / 6)] - sorted(v)[int(len(v) / 6)]) / 2.0
        return [(sd([o[k] for o in out]), mid([o[k] for o in out])) for k in range(3)]

def day_count(T, rows):
    """line W1: the printed Sun's longitude against the modern one at the four instants. Returns, for the first twelve months' passages before noon:
    their number; how many have the day-from-noon passage nearer than the civil-day one; how many have the civil-day passage nearest of the
    sheet's three instants (the two passages and noon of the date); the count of the nearest of all four; and the differences (printed less
    modern, minutes of arc) for those morning lines, for the first year's other lines, and for all lines of the star"""
    st = star(T); first = (rows[0]['y'], rows[0]['m'], rows[0]['d']); n = near_noon = near_civil3 = 0; four = [0, 0, 0, 0]
    morn = [[], [], [], []]; aft = [[], [], [], []]; allrows = [[], [], [], []]
    for r in rows:
        if r.get('sun') is None: continue
        ins = instants(st, r['y'], r['m'], r['d'])
        d = [((r['sun'] - parts(st, j)[3] + 180.0) % 360.0 - 180.0) * 60.0 for j in ins]
        for k in range(4): allrows[k].append(d[k])
        months = (r['y'] - first[0]) * 12 + (r['m'] - first[1]) + (r['d'] - first[2]) / 31.0
        if months >= 12.0: continue
        if ins[1] - ins[0] > 0.5:
            n += 1; near_noon += abs(d[1]) < abs(d[0]); near_civil3 += min(range(3), key=lambda q: abs(d[q])) == 0; four[min(range(4), key=lambda q: abs(d[q]))] += 1
            for k in range(4): morn[k].append(d[k])
        else:
            for k in range(4): aft[k].append(d[k])
    return n, near_noon, near_civil3, four, morn, aft, allrows

def report(out, D, rng, label=''):
    """every figure of the sheet for tables given as his are. Returns the figures of the lines."""
    R = {}
    n, nn, nc, four, morn, aft, allrows = day_count('G', D['G']); R['W1'] = (n, nn, nc, four)
    med = lambda v: sorted(v)[len(v) // 2] if v else float('nan'); NAMES = ('the passage within the civil day', 'the passage in the day from noon', 'noon of the date', 'noon of the next day')
    out.append('%sTHE DAY (gamma Draconis, the first twelve months, passages before noon by the modern reckoning): %d lines; the printed Sun\'s longitude is nearer the modern one at the passage in the day FROM NOON than within the civil day in %d; of the sheet\'s three instants the civil-day passage is nearest in %d'
               % (label, n, nn, nc))
    out.append('   nearest of the four instants on those lines: %s' % '; '.join('%s %d' % (NAMES[k], four[k]) for k in range(4)))
    out.append('   printed less modern, minutes of arc, median over those morning lines: %s' % '; '.join('%s %+.1f' % (NAMES[k], med(morn[k])) for k in range(4)))
    out.append('   the same over the first year\'s %d other lines (passage after noon: the two passages are one instant): %s' % (len(aft[0]), '; '.join('%s %+.1f' % (NAMES[k], med(aft[k])) for k in (0, 2, 3))))
    reading = 'civil' if (n and four[0] >= 0.5 * n) else 'noon'; R['reading'] = reading
    out.append('   the reading used below: %s' % ('the day from noon' if reading == 'noon' else 'the civil day'))
    d2 = allrows[1 if reading == 'noon' else 0]; out.append('   over all %d lines of the star, printed less modern at the passage by that reading: median %+.1f minutes, within 3 minutes of the median in %d' % (len(d2), med(d2), sum(abs(v - med(d2)) <= 3.0 for v in d2)))
    # the two stars on the same day: gamma is counted south of one dot and beta north of another 55 minutes from it, so the two distances together
    # should be the stars' difference of apparent declination less 55 minutes (and less the refraction of both): a check of signs and marks
    byd = {(r['y'], r['m'], r['d']): r for r in D['B'] if r.get('reduced') is not None and r['flag'] in USE}; sg, sb = star('G'), star('B'); k = 1 if reading == 'noon' else 0
    for lo, hi in ((1727, 1728), (1745, 1747)):
        ds = []
        for g in D['G']:
            b_ = byd.get((g['y'], g['m'], g['d']))
            if b_ is None or g.get('reduced') is None or g['flag'] not in USE or not lo <= g['y'] <= hi: continue
            dg = stars.apparent(sg, instants(sg, g['y'], g['m'], g['d'])[k])[1] / AS; db = stars.apparent(sb, instants(sb, g['y'], g['m'], g['d'])[k])[1] / AS
            refr = 58.2 * (math.tan(math.radians(abs(dg / 3600.0 - LAT))) + math.tan(math.radians(abs(db / 3600.0 - LAT))))
            ds.append((g['reduced'] + b_['reduced'], db - dg - 3300.0 - refr))
        if ds: out.append('%sBOTH STARS ON ONE DAY, %d to %d (%d days): his two reduced distances together, median %.1f; the two dots and today\'s places ask for %.1f; median of the differences %+.2f'
                          % (label, lo, hi, len(ds), med([a for a, b in ds]), med([b for a, b in ds]), med([a - b for a, b in ds])))
    for T in 'GB':
        rows = D[T]; tb = Table(T, rows, reading); y = [NORTH[T] * r['reduced'] if r.get('reduced') is not None else None for r in rows]
        used = [i for i, r in enumerate(rows) if r['flag'] in USE and y[i] is not None]; starred = [i for i, r in enumerate(rows) if r['flag'] not in USE]
        co, se, res = tb.fit(y, used); bs = tb.years_again(y, used, rng)
        R[(T, 'K')] = (co[2], se[2], bs[0][0]); R[(T, 'v')] = (co[3], se[3], bs[1][0]); R[(T, 'f')] = (co[4], se[4], bs[2][0]); R[(T, 'rms')] = rms(res); R[(T, 'n')] = len(used)
        out.append('%sSTAR %s (%s %s, HR %d): %d lines from %d to %d, %d used, %d starred' % (label, T, STAR[T][0], STAR[T][1], tb.st['hr'], len(rows), rows[0]['y'], rows[-1]['y'], len(used), len(starred)))
        out.append('  leftovers rms %.3f, largest %.2f; the fitted line %+.3f a year beside the modern precession' % (rms(res), max(abs(v) for v in res), co[1]))
        out.append('  K (constant of aberration) %.3f +- %.3f (years drawn again: spread %.3f, half the middle two thirds %.3f)' % (co[2], se[2], bs[0][0], bs[0][1]))
        out.append('  v (the eighteen-year nodding, 1 = today\'s size) %.4f +- %.4f (years drawn again: %.4f, %.4f); neither range sees a step or a wander of the zero' % (co[3], se[3], bs[1][0], bs[1][1]))
        out.append('  f (the twice-yearly nodding, 1 = today\'s size, 0 = not there) %+.3f +- %.3f (years drawn again: %.3f, %.3f)' % (co[4], se[4], bs[2][0], bs[2][1]))
        cp, sp_, rp, steps = tb.fit_periods(y, used)
        out.append('  with a constant for each of Busch\'s four periods: K %.3f +- %.3f, v %.4f +- %.4f, f %+.3f +- %.3f, leftovers %.3f; the last three periods\' constants less the first\'s: %+.2f, %+.2f, %+.2f' % (cp[0], sp_[0], cp[1], sp_[1], cp[2], sp_[2], rp, steps[0], steps[1], steps[2]))
        out.append('  the modern regressors on his dates: n_node runs from %+.2f to %+.2f, n_sun from %+.2f to %+.2f, the small terms from %+.2f to %+.2f seconds'
                   % (min(tb.node), max(tb.node), min(tb.sun), max(tb.sun), min(tb.rest), max(tb.rest)))
        # told beside
        cb, sb, rb = tb.fit(y, used, bare_line=True); out.append('  with the bare straight line in place of the modern precession: K %.3f, v %.4f, f %+.3f, leftovers %.3f' % (cb[2], cb[3], cb[4], rms(rb)))
        allr = [i for i in range(len(rows)) if y[i] is not None]
        if len(allr) > len(used):
            ca, sa_, ra = tb.fit(y, allr); out.append('  with the starred lines put in: K %.3f, v %.4f, f %+.3f, leftovers %.3f' % (ca[2], ca[3], ca[4], rms(ra)))
        nd = [i for i in used if '::' not in rows[i]['marks']]; cn, sn_, rn = tb.fit(y, nd); out.append('  without the %d lines he marked with two colons or more: K %.3f, v %.4f, f %+.3f, leftovers %.3f' % (len(used) - len(nd), cn[2], cn[3], cn[4], rms(rn)))
        other = Table(T, rows, 'civil' if reading == 'noon' else 'noon'); c2, s2, r2 = other.fit(y, used); out.append('  by the other reading of the day: K %.3f, v %.4f, f %+.3f, leftovers %.3f' % (c2[2], c2[3], c2[4], rms(r2)))
        half = [i for i in used if rows[i]['y'] <= 1731]; rest_ = [i for i in used if rows[i]['y'] > 1731]
        if len(half) > 20 and len(rest_) > 20:
            c1, s1, r1 = tb.fit(y, half); c3, s3, r3 = tb.fit(y, rest_)
            out.append('  to the end of 1731 (%d lines): K %.3f +- %.3f, f %+.3f +- %.3f; from 1732 (%d lines, mostly of late summer: they can say little of K and f): K %.3f +- %.3f, f %+.3f +- %.3f' % (len(half), c1[2], s1[2], c1[4], s1[4], len(rest_), c3[2], s3[2], c3[4], s3[4]))
        out.append('  on the scale of his "Measured" column (34 seconds a turn) K, v and f would each be %.4f times as large: K %.3f' % (1 / RATIO, co[2] / RATIO))
        # his own corrections
        rows_ok = [i for i in range(len(rows)) if rows[i].get('aber') is not None and rows[i].get('sa') is not None]
        hab = [-NORTH[T] * rows[i]['sa'] * rows[i]['aber'] for i in rows_ok]                 # northward: minus the north sign of the column, times the line's sign, times his figure
        us = [tb.u[i] for i in rows_ok]; amp = (max(parts(tb.st, tb.jd[0] + k * 365.25 / 365)[0] for k in range(365)) - min(parts(tb.st, tb.jd[0] + k * 365.25 / 365)[0] for k in range(365))) / 2.0
        coa, resa, _ = lsq([[1.0, x] for x in us], hab); out.append('  his "Aberration" column: fitted by a constant and a multiple of the modern unit aberration: multiple %.3f (so a maximum in declination of %.2f; the modern unit\'s is %.4f), leftovers %.3f' % (coa[1], coa[1] * amp, amp, rms(resa)))
        if T in HISMAX:
            d6 = [h - HISMAX[T] / amp * x for h, x in zip(hab, us)]; m6 = sum(d6) / len(d6); R['W6'] = rms([v - m6 for v in d6])
            out.append('  his "Aberration" column less the modern aberration taken at his maximum of %.1f, one constant out: rms %.3f, largest %.2f' % (HISMAX[T], R['W6'], max(abs(v - m6) for v in d6)))
        rows_n = [i for i in range(len(rows)) if rows[i].get('nut') is not None and rows[i].get('sn') is not None]
        hnu = [-NORTH[T] * rows[i]['sn'] * rows[i]['nut'] for i in rows_n]
        con, resn, _ = lsq([[1.0, tb.node[i]] for i in rows_n], hnu); R[(T, 'W7')] = rms(resn)
        out.append('  his "Nutation" column: fitted by a constant and a multiple of the modern eighteen-year nodding: multiple %.3f, leftovers %.3f, largest %.2f' % (con[1], rms(resn), max(abs(v) for v in resn)))
        if with_mean(rows):
            hm = [NORTH[T] * rows[i]['mean'] for i in used if rows[i].get('mean') is not None]; mm = sum(hm) / len(hm)
            out.append('  his own "Mean Dist." over the used lines: scatter about its mean %.3f (what his own reduction left)' % rms([v - mm for v in hm]))
    return R

def with_mean(rows): return any(r.get('mean') is not None for r in rows)

def made_up(D, rng, K0=20.4955, v0=1.0, f0=1.0, noise=0.8, season=0.0, reading='noon', sun_reading='noon', sun_noise=0.7):
    """made-up tables on his dates and flags: reduced distances from the modern reckoning with planted K, v, f, a scatter, and (season) an error that
    stays the same within each quarter of a year; his correction columns made from the modern ones at his sizes; a Sun's longitude for the planted day"""
    M = {}
    for T in 'GB':
        rows = D[T]; tb = Table(T, rows, reading); out = []; q = {}
        for i, r in enumerate(rows):
            key = (r['y'], (r['m'] - 1) // 3); q.setdefault(key, rng.gauss(0, season))
            yn = 30.0 * NORTH[T] * 3 + (-0.8 if T == 'G' else 3.0) * 0.0 + tb.mean[i] + tb.rest[i] + 0.2 * tb.t[i] + K0 * tb.u[i] + v0 * tb.node[i] + f0 * tb.sun[i] + rng.gauss(0, noise) + q[key]
            red = round(NORTH[T] * yn + (200.0 if T == 'B' else 200.0), 1)
            c, a, md, mn = tb.inst[i]; js = {'civil': c, 'noon': a, 'midday': md, 'nextnoon': mn}[sun_reading]
            sunl = round((parts(tb.st, js)[3] * 60.0 + rng.gauss(0, sun_noise))) / 60.0
            ab = 19.3 / 0.9658 * tb.u[i]; nu = 0.97 * tb.node[i]            # his columns, made up: northward aberration and nodding at sizes near his
            # the signs as the print has them: his figure carries the star north by  - NORTH x sign x figure
            rr = dict(r); rr.update(measured=round(red / RATIO, 1), reduced=red, prec=0.0, sp=1, aber=round(abs(ab), 1), sa=(1 if -NORTH[T] * ab >= 0 else -1), corr=0.0, nut=round(abs(nu), 1), sn=(1 if -NORTH[T] * nu >= 0 else -1), mean=0.0, sun=sunl % 360.0)
            out.append(rr)
        M[T] = out
    return M

def lines(out, R):
    W = {}
    def line(name, ok, text): W[name] = ok; out.append('  %-4s %s   %s' % (name, 'HOLDS' if ok else 'FAILS', text))
    n, nn, nc, four = R['W1']
    line('S', R[('G', 'rms')] < 1.2, 'gamma Draconis, leftovers of the twenty years: rms %.3f (asked: under 1.2)' % R[('G', 'rms')])
    line('W1', n > 0 and nn >= 0.75 * n, 'the day from noon is nearer in %d of %d morning lines (asked: at least three quarters)' % (nn, n))
    line('W1b', n > 0 and nc < 0.2 * n, 'the civil-day passage is the nearest of three in %d of %d (asked: fewer than a fifth)' % (nc, n))
    line('W2', 20.0 <= R[('G', 'K')][0] <= 20.4, 'gamma Draconis K %.3f (asked: 20.0 to 20.4)' % R[('G', 'K')][0])
    line('W3', 0.98 <= R[('G', 'v')][0] <= 1.08, 'gamma Draconis v %.4f (asked: 0.98 to 1.08)' % R[('G', 'v')][0])
    line('W4', 0.6 <= R[('G', 'f')][0] <= 1.4, 'gamma Draconis f %+.3f (asked: 0.6 to 1.4)' % R[('G', 'f')][0])
    line('W4b', R[('G', 'f')][1] < 0.15, 'its standard error %.3f (asked: under 0.15); by years drawn again %.3f' % (R[('G', 'f')][1], R[('G', 'f')][2]))
    line('W5', 20.4 <= R[('B', 'K')][0] <= 20.9, 'beta Draconis K %.3f (asked: 20.4 to 20.9)' % R[('B', 'K')][0])
    line('W6', R['W6'] <= 0.3, 'his aberration column against the modern at his maximum: rms %.3f (asked: 0.3 or less)' % R['W6'])
    line('W7', R[('G', 'W7')] <= 0.4, 'his nutation column against the modern eighteen-year nodding at its best size: rms %.3f (asked: 0.4 or less)' % R[('G', 'W7')])
    return W

def check():
    out = ['SELF-CHECKS on made-up tables (his dates, marks and flags; none of his figures)']
    global DRAWS
    DRAWS = 60; D = load(with_figures=False); rng = random.Random(1747); ok = True
    for T in 'GB': out.append('star %s: %d dates from %d to %d; flags %s' % (T, len(D[T]), D[T][0]['y'], D[T][-1]['y'], sorted({r['flag'] for r in D[T]})))
    # 0. the nodding by groups adds up to the whole
    st = star('G'); worst = 0.0
    for k in range(40):
        jd = stars.jd_of(1727, 8, 30) + k * 180.3; p = parts(st, jd); worst = max(worst, abs(sum(p[2].values()) - p[4]))
    out.append('the nodding by groups against the whole, over twenty years: largest difference %.5f second (the groups are reckoned with the apparent right ascension, the whole with the mean one)' % worst); ok &= worst < 0.01
    # 0b. the signs of his corrections: the first line of each table as the print has it (FIRST) must agree with the modern reckoning's sign that day
    for T in 'GB':
        tb = Table(T, D[T][:1], 'noon'); ab = -NORTH[T] * FIRST[T]['sa']; nu = -NORTH[T] * FIRST[T]['sn']
        out.append('star %s, first line (%d-%02d-%02d): the print\'s signs make his aberration carry the star %s and his nodding %s; the modern unit aberration that day is %+.3f and the eighteen-year nodding %+.2f seconds'
                   % (T, D[T][0]['y'], D[T][0]['m'], D[T][0]['d'], 'north' if ab > 0 else 'south', 'north' if nu > 0 else 'south', tb.u[0], tb.node[0]))
        ok &= (ab > 0) == (tb.u[0] > 0) and (nu > 0) == (tb.node[0] > 0)
    M = made_up(D, rng, noise=0.0, sun_noise=0.0)
    for T in 'GB': ok &= (M[T][0]['sa'], M[T][0]['sn']) == (FIRST[T]['sa'], FIRST[T]['sn'])
    out.append('the made-up tables give their first lines the print\'s signs: %s' % all((M[T][0]['sa'], M[T][0]['sn']) == (FIRST[T]['sa'], FIRST[T]['sn']) for T in 'GB'))
    # 1. planted values come back, with no scatter
    for (K0, v0, f0) in ((20.0, 1.0, 1.0), (20.6, 1.05, 0.0), (19.5, 0.9, 2.0)):
        M = made_up(D, rng, K0, v0, f0, noise=0.0, sun_noise=0.0); o2 = []; R = report(o2, M, rng)
        out.append('planted K %.2f, v %.2f, f %.1f, no scatter: gamma gives %.3f, %.4f, %+.3f; beta gives %.3f, %.4f, %+.3f; the day: %d of %d; his columns %.3f and %.3f'
                   % (K0, v0, f0, R[('G', 'K')][0], R[('G', 'v')][0], R[('G', 'f')][0], R[('B', 'K')][0], R[('B', 'v')][0], R[('B', 'f')][0], R['W1'][1], R['W1'][0], R['W6'], R[('G', 'W7')]))
        ok &= abs(R[('G', 'K')][0] - K0) < 0.02 and abs(R[('G', 'v')][0] - v0) < 0.003 and abs(R[('G', 'f')][0] - f0) < 0.05 and abs(R[('B', 'K')][0] - K0) < 0.02 and R['W1'][1] == R['W1'][0] and R['W6'] < 0.06
    # 2. scatter: how far K, v and f wander, and whether the two ranges tell it rightly, with independent errors and with errors that last a quarter of a year
    for (noise, season) in ((0.8, 0.0), (0.7, 0.4)):
        ks = {('G', q): [] for q in 'Kvf'}; ks.update({('B', q): [] for q in 'Kvf'}); ses = {('G', q): [] for q in 'Kvf'}; bss = {('G', q): [] for q in 'Kvf'}; inband = {1.0: 0, 0.0: 0}; n = 60
        for f0 in (1.0, 0.0):
            for it in range(n):
                M = made_up(D, rng, 20.4955, 1.0, f0, noise=noise, season=season); o2 = []; R = report(o2, M, rng)
                inband[f0] += 0.6 <= R[('G', 'f')][0] <= 1.4
                if f0 == 1.0:
                    for T in 'GB':
                        for q in 'Kvf': ks[(T, q)].append(R[(T, q)][0])
                    for q in 'Kvf': ses[('G', q)].append(R[('G', q)][1]); bss[('G', q)].append(R[('G', q)][2])
        sd = lambda v: math.sqrt(sum((x - sum(v) / len(v)) ** 2 for x in v) / len(v)); mean = lambda v: sum(v) / len(v)
        out.append('scatter %.1f a line and %.1f lasting a quarter of a year, %d made-up pairs of tables with f = 1 and %d with f = 0:' % (noise, season, n, n))
        for q, name in (('K', 'K'), ('v', 'v'), ('f', 'f')):
            out.append('  gamma %s: found %.3f, true spread %.3f; the standard error says %.3f, years drawn again say %.3f.   beta %s: found %.3f, true spread %.3f'
                       % (name, mean(ks[('G', q)]), sd(ks[('G', q)]), mean(ses[('G', q)]), mean(bss[('G', q)]), name, mean(ks[('B', q)]), sd(ks[('B', q)])))
        out.append('  line W4 (f between 0.6 and 1.4) holds in %d of %d tables where the twice-yearly nodding is there, and in %d of %d where it is not' % (inband[1.0], n, inband[0.0], n))
    # 3. the day: Sun's longitudes made for the civil-day passage, or for noon of the date, must not pass for the day from noon
    for sr in ('noon', 'civil', 'midday', 'nextnoon'):
        M = made_up(D, rng, noise=0.8, sun_reading=sr); o2 = []; R = report(o2, M, rng); n_, nn, nc, four = R['W1']
        out.append('Sun\'s longitudes made up for %s (scatter 0.7 minute): the day from noon nearer in %d of %d morning lines; nearest of the four: civil %d, from noon %d, noon of the date %d, noon of the next day %d; the fits would use %s'
                   % ({'noon': 'the passage in the day from noon', 'civil': 'the passage within the civil day', 'midday': 'noon of the date', 'nextnoon': 'noon of the next day'}[sr], nn, n_, four[0], four[1], four[2], four[3], 'the day from noon' if R['reading'] == 'noon' else 'the civil day'))
        ok &= {'noon': nn == n_ and R['reading'] == 'noon', 'civil': nn < 0.75 * n_ and R['reading'] == 'civil', 'midday': four[2] == n_ and R['reading'] == 'noon', 'nextnoon': four[3] == n_ and R['reading'] == 'noon'}[sr]
    # 4. the sign: gamma's table read with the sign of its mark turned round
    M = made_up(D, rng, noise=0.0); keep = NORTH['G']; NORTH['G'] = +1.0; o2 = []; R = report(o2, M, rng); NORTH['G'] = keep
    out.append('gamma\'s made-up table read as if it were counted NORTH of its mark: K %.2f, v %.2f' % (R[('G', 'K')][0], R[('G', 'v')][0])); ok &= R[('G', 'K')][0] < 0
    # 5. the words of the lines on a made-up table where every answer is known
    M = made_up(D, rng, 20.2, 1.03, 1.0, noise=0.0, sun_noise=0.0); o2 = []; R = report(o2, M, rng); W = lines(o2, R)
    want = dict(S=True, W1=True, W1b=True, W2=True, W3=True, W4=True, W4b=True, W5=False, W6=True, W7=True)
    out.append('the lines on a made-up table (K 20.2, v 1.03, f 1, no scatter; beta\'s K is 20.2 too, so W5 must fail): as planned %s' % (W == want)); ok &= W == want
    out.append('ALL SELF-CHECKS PASS' if ok else 'A SELF-CHECK FAILS')
    open(H + 'out/check.out', 'w').write('\n'.join(out) + '\n'); print('\n'.join(out)); return ok

def sealed():
    f = H + 'sheet/SHA256SUMS-wansted'
    if not (os.path.exists(f) and os.path.exists(H + 'sheet/SEALED-AT')): return False
    return subprocess.run(['sha256sum', '-c', '--quiet', f], capture_output=True).returncode == 0

class Out(list):
    def __init__(self, path): super().__init__(); self.f = open(path, 'w')
    def append(self, line): super().append(line); self.f.write(line + '\n'); self.f.flush()

def real():
    assert sealed(), 'the seal does not hold: no reckoning on his figures'
    out = Out(H + 'out/run.out'); out.append('BRADLEY\'S REDUCTION OF GAMMA AND BETA DRACONIS, THE REAL RUN (seal %s)' % open(H + 'sheet/SEALED-AT').read().strip())
    D = load(); rng = random.Random(302); R = report(out, D, rng)
    out.append('THE LINES OF THE SHEET:'); lines(out, R)
    print('\n'.join(out))

if __name__ == '__main__':
    if sys.argv[1:] == ['check']: sys.exit(0 if check() else 1)
    elif sys.argv[1:] == ['real']: real()
    else: sys.exit(__doc__)
