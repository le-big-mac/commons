#!/usr/bin/env python3
"""Bradley's two tables of 1728 (gamma Draconis, eta Ursae Majoris) and his list of greatest changes, held to a modern reckoning.

usage: bradley.py check     self-checks on made-up tables (no figure of his is used beyond the dates): writes out/check.out
       bradley.py real      the reckoning on his figures; refuses unless the seal holds: writes out/run.out

WHAT THE LETTER SAYS (read in the machine text and held to the scan, sheet/held-to-scan.md), and what follows for the reckoning:
- First table: "This Star appeared farthest North about September 7th, 1727 ... The following Table shews how much more
  Southerly the Star was found to be by Observation in several Parts of the Year, and likewise how much more Southerly it
  ought to be according to the Hypothesis." So northward displacement = MINUS the printed figure.
- Second table (eta Ursae Majoris): "farthest South about the 17th Day of January 1728 ... how much more Northerly it was
  found". So northward displacement = PLUS the printed figure.
- "in all the Observations hereafter mentioned, I have made an Allowance for the Change of the Star's Declination on Account
  of the Precession of the Equinox, upon Supposition that the Alteration from this Cause is proportional to the Time ... I
  have deduced the real annual Alteration of Declination of each Star from the Observations themselves". So a straight line
  in time, with the yearly change he FOUND, is already out of his figures: with precession went the star's own motion and
  the part of nutation that runs like a straight line over the year. What is left of the slow change is its bend.
- Nothing is said of the calendar: England kept the old style in 1727-28 (eleven days behind), and the table writes 1728 from
  January. Dates are read as old style; line B3 tries the other reading.
- His constant: "I will therefore suppose that it is 40''1/2": the half is 20.25.

THE RECKONINGS (northward displacement y = c + K u + slow part; u = aberration in declination for a constant of one second):
  A  (chief, the letter's words): the modern slow change (precession, the star's motion, nutation) with the straight line
     through its values at the table's first date and one year (365.25 days) later taken out
  L  (the sheet's words, taken to the letter): nutation and the star's motion put in whole, precession not
  N  nothing put in      P  everything put in (precession too; NOT a reading of his figures, which have his allowance out)
  F  nothing put in, and a straight line in time fitted      B  the bend put in as in A, and a straight line fitted beside it
  H  (eta Ursae Majoris only) the modern slow change put in whole, less HIS yearly change as the letter prints it: "20'' more
     Southerly in September 1728, than in September 1727" (p. 659)
A line of the sheet about the fit is counted as held only if it holds by A and by L. By the dates alone K by L stands a fixed
amount from K by A (the check prints it), because L leaves in a straight line that his allowance took out.
A supposes that the yearly change he took out equals the modern one; B and H are told beside it for that reason.
- p. 656: "It would be too tedious to set down the whole Series of my Observations; I will therefore make Choice only of such
  as are most proper for my present Purpose": the dates are a choice out of some seventy and fifty.
"""
import os, sys, math, random, hashlib, subprocess
sys.path.insert(0, os.path.expanduser('~/maskelyne/src'))
import stars
H = os.path.expanduser('~/bradley/')
stars.LON = 0.03                    # Wanstead, degrees east (the minute of time this is uncertain by moves nothing)
LAT = 51.0 + 34.5 / 60.0            # Wanstead, for the guard only
AS = stars.AS; KMOD = stars.KAPPA; KHIS = 20.25; OS = 11
MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
SIGN = {'G': -1.0, 'E': +1.0}
STAR = {'G': ('gamma', 'Dra'), 'E': ('eta', 'UMa')}
REF = {'G': (1727, 9, 7), 'E': (1728, 1, 17)}          # his "farthest North about September 7th, 1727"; "farthest South about the 17th Day of January 1728"
# his list of greatest changes in the running text (pp. 654-655): name, constellation, seconds, his words, and the "maximum" he draws from it
LIST = [('35', 'Cam', 19.0, "19'' more Northerly about the Beginning of March than in September", 40.2),
        ('eta', 'UMa', 36.0, "36'' more Southerly about the Middle of January than in July", 40.4),
        ('tau', 'Per', 25.0, "25'' more Northerly about the End of December than on the 29th of July following (NOT a whole swing, by his words)", 41.0),
        ('alpha', 'Per', 23.0, "23'' more Northerly at the beginning of January than in July", 40.2),
        ('alpha', 'Cas', 34.0, "34'' more Northerly about the End of December than in June", 40.8),
        ('beta', 'Dra', 39.0, "39'' more Northerly in the beginning of September than in March", 40.2),
        ('alpha', 'Aur', 16.0, "about 16'' more Southerly in August than in February", 40.0)]
# the same list by the dates his words name, told beside and not counted: the star, the later-named or earlier-named dates as (year, month, day)
# old style at which it stood further NORTH and further SOUTH. "Beginning" is taken as the 4th, "Middle" the 15th, "End" the 28th, a month
# alone the 15th; September to December in 1727, the other months in 1728.
WORDS = {('35', 'Cam'): ((1728, 3, 4), (1727, 9, 15)), ('eta', 'UMa'): ((1728, 7, 15), (1728, 1, 15)), ('tau', 'Per'): ((1727, 12, 28), (1728, 7, 29)),
         ('alpha', 'Per'): ((1728, 1, 4), (1728, 7, 15)), ('alpha', 'Cas'): ((1727, 12, 28), (1728, 6, 15)), ('beta', 'Dra'): ((1727, 9, 4), (1728, 3, 15)),
         ('alpha', 'Aur'): ((1728, 2, 15), (1728, 8, 15))}
GAMMA = 39.0                        # gamma Draconis itself: "39'' more Southerly in the Beginning of March, than in September" (maximum 40.4)

S = stars.load_bsc()
# "the 35th Camelopard. Hevelii in Mr. Flamsteed's Catalogue", "almost opposite to gamma Draconis": the catalogue in hand carries no Flamsteed
# number for it. Taken as HR 2123 (6h 04.5m, +51 34.4 at 2000, magnitude 6.45; today within Auriga's borders), which is what I remember "35
# Camelopardalis" to be. Three other faint stars stand within half a degree and half an hour of it (HR 2003, 2045, 2188): the check prints
# what each would give, and the amplitude is the same to a few hundredths of a second.
BYHR = {('35', 'Cam'): 2123}
def star(name, con):
    if (name, con) in BYHR:
        f = [x for x in S if x['hr'] == BYHR[(name, con)]]
    else:
        f = stars.find(S, name, con)
    assert len(f) == 1, (name, con, [x['hr'] for x in f]); return f[0]

def passage(st, y, m, d, shift=OS):
    """Julian date of the star's passage of the meridian of Wanstead on the civil day y-m-d, the date read as old style (shift 11) or new (0)"""
    return stars.transit_jd(st, y, m, d + shift, reckoning='civil')

def parts(st, jd):
    """unit aberration in declination, and the slow parts northward, all in seconds: (u, mean place, nutation)"""
    p = stars.apparent(st, jd, parts=True)
    return p['aber'] / AS / KMOD, p['mean_dec'] / AS, p['nut'] / AS

def mean_place_no_precession(st, jd):
    """the star's own motion in declination since the first date is all that the mean place keeps when precession is left out"""
    return st['pmde'] * (jd - 2451545.0) / 365.25

def lsq(X, y):
    """least squares by normal equations: X a list of rows; returns coefficients, leftovers, and the inverse of the normal matrix"""
    n = len(X[0]); N = [[sum(r[i] * r[j] for r in X) for j in range(n)] for i in range(n)]; b = [sum(r[i] * v for r, v in zip(X, y)) for i in range(n)]
    M = [N[i][:] + [1.0 if i == j else 0.0 for j in range(n)] + [b[i]] for i in range(n)]
    for i in range(n):
        p = max(range(i, n), key=lambda k: abs(M[k][i])); M[i], M[p] = M[p], M[i]
        q = M[i][i]; M[i] = [v / q for v in M[i]]
        for k in range(n):
            if k != i:
                f = M[k][i]; M[k] = [a - f * c for a, c in zip(M[k], M[i])]
    co = [M[i][-1] for i in range(n)]; inv = [M[i][n:2 * n] for i in range(n)]
    res = [v - sum(c * x for c, x in zip(co, r)) for r, v in zip(X, y)]
    return co, res, inv

rms = lambda r: math.sqrt(sum(v * v for v in r) / len(r))

class Table:
    def __init__(self, T, dates, shift=OS):
        self.T = T; self.st = star(*STAR[T]); self.dates = dates
        self.jd = [passage(self.st, y, m, d, shift) for (y, m, d) in dates]
        P = [parts(self.st, j) for j in self.jd]
        self.u = [p[0] for p in P]; self.t = [(j - self.jd[0]) / 365.25 for j in self.jd]
        full = [p[1] + p[2] for p in P]; nut = [p[2] for p in P]
        j0 = self.jd[0]; a0 = sum(parts(self.st, j0)[1:]); a1 = sum(parts(self.st, j0 + 365.25)[1:])
        self.slow = {'A': [f - a0 - (a1 - a0) * t for f, t in zip(full, self.t)],
                     'L': [n - nut[0] + (mean_place_no_precession(self.st, j) - mean_place_no_precession(self.st, j0)) for n, j in zip(nut, self.jd)],
                     'N': [0.0] * len(dates), 'P': [f - full[0] for f in full], 'F': [0.0] * len(dates)}
        self.slow['B'] = self.slow['A']
        if T == 'E':                         # his own allowance: 20 seconds a year southward taken out, so that much a year is put back northward
            self.slow['H'] = [f - full[0] + 20.0 * t for f, t in zip(full, self.t)]
        self.nut = nut; self.full = full
    def fit(self, y, how, leave=None):
        """y: northward displacement; returns K, leftovers (over the dates used), and the other coefficients"""
        idx = [i for i in range(len(y)) if i != leave]
        X = [[1.0, self.u[i]] + ([self.t[i]] if how in 'FB' else []) for i in idx]
        co, res, inv = lsq(X, [y[i] - self.slow[how][i] for i in idx])
        return co[1], res, co
    def se(self, y, how):
        """the standard error of K from the leftovers of that fit (the scatter the figures themselves show; n less the unknowns)"""
        X = [[1.0, self.u[i]] + ([self.t[i]] if how in 'FB' else []) for i in range(len(y))]
        co, res, inv = lsq(X, [y[i] - self.slow[how][i] for i in range(len(y))])
        return math.sqrt(sum(v * v for v in res) / (len(y) - len(X[0])) * inv[1][1])
    def factor(self, y, line=False):
        """y = c + K u + f * (the bend of the slow change, reckoning A's part) [+ a straight line]: f is 1 if the bend is in his figures and 0 if not.
        The leftovers with the bend put in are smaller than with nothing put in exactly when f is above one half: B7 and f are one piece of evidence."""
        X = [[1.0, self.u[i], self.slow['A'][i]] + ([self.t[i]] if line else []) for i in range(len(y))]
        co, res, inv = lsq(X, y); s2 = sum(v * v for v in res) / (len(y) - len(X[0]))
        return co[2], math.sqrt(s2 * inv[2][2]), co[1], res

def extreme_date(st, y0, want):
    """the old-style date within a year from 1 July y0 on which the aberration carries the star farthest north (want=+1) or south (-1)"""
    best = None
    for k in range(366):
        jd = stars.jd_of(y0, 7, 1 + k) + 0.5; u = parts(st, jd)[0] * want
        if best is None or u > best[0]: best = (u, jd)
    return best[1]

def os_date(jd):
    """the old-style calendar date of a Julian date (to the day)"""
    z = int(jd + 0.5) - OS; a = z + 32044; b = (4 * a + 3) // 146097; c = a - 146097 * b // 4; d = (4 * c + 3) // 1461; e = c - 1461 * d // 4; m = (5 * e + 2) // 153
    return (100 * b + d - 4800 + m // 10, m + 3 - 12 * (m // 10), e - (153 * m + 2) // 5 + 1)

def guard(T, out):
    """the star must pass within the sector's reach of Wanstead's zenith, and the modern reckoning must put its farthest point within five days of the date he names"""
    st = star(*STAR[T]); y, m, d = REF[T]; jref = passage(st, y, m, d)
    zd = parts(st, jref)[1] / 3600.0 - LAT
    je = extreme_date(st, 1727, +1 if T == 'G' else -1); off = je - jref
    out.append('guard %s: HR %d, %.2f degrees %s of the zenith of Wanstead; farthest %s by the modern reckoning on %d-%02d-%02d old style, %+.0f days from the date he names'
               % (T, st['hr'], abs(zd), 'north' if zd > 0 else 'south', 'north' if T == 'G' else 'south', *os_date(je), off))
    return abs(zd) < 6.25 and abs(off) <= 5

def amplitude(st, jd):
    """the amplitude of the aberration in declination for a constant of one second (half the whole swing)"""
    us = [parts(st, jd + k * 365.25 / 72)[0] for k in range(72)]
    return (max(us) - min(us)) / 2.0

def load():
    D = {'G': [], 'E': []}
    for line in open(H + 'data/tables.tsv'):
        if line.startswith('#'): continue
        T, k, y, m, d, o, h = line.rstrip('\n').split('\t'); D[T].append(((int(y), MONTHS.index(m) + 1, int(d)), float(o), float(h)))
    return D

def report(out, D, shift=OS, label=''):
    """every figure of the sheet, for tables given as his are; returns the dictionary of the lines' figures"""
    R = {}
    for T in 'GE':
        tb = Table(T, [r[0] for r in D[T]], shift); y = [SIGN[T] * r[1] for r in D[T]]; h = [SIGN[T] * r[2] for r in D[T]]
        out.append('%sTABLE %s (%s %s, HR %d), %d dates' % (label, T, STAR[T][0], STAR[T][1], tb.st['hr'], len(y)))
        for how in 'ALNPFB' + ('H' if T == 'E' else ''):
            K, res, co = tb.fit(y, how); R[(T, how)] = (K, rms(res))
            out.append('  %s: K %7.3f +- %.3f   leftovers rms %5.3f   largest %5.2f%s%s' % (how, K, tb.se(y, how), rms(res), max(abs(v) for v in res), ('   fitted line %+.2f a year' % co[2]) if how in 'FB' else '',
                       '   (not a reading of his figures: it leaves in the yearly change he took out)' if how == 'P' else ''))
        out.append('  (each +- is the standard error by the leftovers themselves and supposes errors that do not hang together from date to date)')
        Ks = [tb.fit(y, 'A', leave=i)[0] for i in range(len(y))]
        out.append('  A with each date left out in turn: K from %.3f to %.3f' % (min(Ks), max(Ks))); R[(T, 'loo')] = (min(Ks), max(Ks))
        f, se, Kf, res = tb.factor(y); R[(T, 'f')] = (f, se)
        out.append('  the bend of the slow change with a free factor: f %+.2f +- %.2f (K %.3f, leftovers rms %.3f); the bend itself runs from %+.2f to %+.2f seconds'
                   % (f, se, Kf, rms(res), min(tb.slow['A']), max(tb.slow['A'])))
        f2, se2, Kf2, res2 = tb.factor(y, line=True); R[(T, 'fline')] = (f2, se2)
        out.append('  the same with a straight line fitted beside it: f %+.2f +- %.2f (K %.3f, leftovers rms %.3f)' % (f2, se2, Kf2, rms(res2)))
        out.append('  nutation in declination from the first date to the last: %+.2f seconds (the whole slow change %+.2f)' % (tb.nut[-1] - tb.nut[0], tb.full[-1] - tb.full[0]))
        R[(T, 'nut')] = tb.nut[-1] - tb.nut[0]
        # his column "by the hypothesis" beside the modern aberration with his own constant
        d5 = [hv - KHIS * u for hv, u in zip(h, tb.u)]; m5 = sum(d5) / len(d5); r5 = [v - m5 for v in d5]; R[(T, 'hyp')] = rms(r5)
        out.append('  his "by the hypothesis" less 20.25 times the modern unit aberration, one constant taken out: rms %.3f, largest %.2f%s' % (rms(r5), max(abs(v) for v in r5), '   (B5 is judged on this table alone)' if T == 'G' else ''))
        K5, res5, _ = tb.fit(h, 'N'); out.append('  the constant his own "by the hypothesis" column asks for: %.3f (leftovers rms %.3f)' % (K5, rms(res5)))
        oh = [a - b for a, b in zip(y, h)]; out.append('  his two columns: observation less hypothesis rms %.3f' % rms(oh))
        out.append('  date (as printed), northward by observation, leftover by A, by N, the bend, nutation since the first date:')
        _, ra, _ = tb.fit(y, 'A'); _, rn, _ = tb.fit(y, 'N')
        for i, r in enumerate(D[T]):
            out.append('    %d-%02d-%02d  %6.1f  %+5.2f  %+5.2f  %+5.2f  %+5.2f' % (r[0] + (y[i], ra[i], rn[i], tb.slow['A'][i], tb.nut[i] - tb.nut[0])))
    return R

def other_stars(out, LISTX, quiet=False):
    """line B6: his greatest changes beside twice the modern amplitude; beside it, told and not counted, each figure by the dates of his words.
    quiet: for the check's dry run on a made-up list, so that no modern figure of the real list is printed before the seal"""
    d = []; dd = []; rows = []
    for name, con, obs, words, hismax in LISTX:
        st = star(name, con); jd = passage(st, 1728, 1, 1); a = amplitude(st, jd); mod = 2 * KMOD * a
        n, s_ = WORDS[(name, con)]; dated = KMOD * (parts(st, passage(st, *n))[0] - parts(st, passage(st, *s_))[0])
        rows.append((name, con, st['hr'], obs, mod, obs - mod, obs / a, hismax, dated, obs - dated)); d.append(obs - mod); dd.append(obs - dated)
    if not quiet:
        for r in rows:
            out.append('  %-5s %s (HR %4d): he found %5.1f; twice the modern amplitude %6.2f; difference %+5.2f; his figure asks for a maximum of %5.2f (he says %4.1f); between the dates of his words %6.2f, difference %+5.2f' % r)
    out.append('  B6 by the sheet\'s rule (all seven, each against twice the amplitude): rms %.3f' % rms(d))
    out.append('  told beside: each against the modern change between the dates of his words: rms %.3f; twice the amplitude with tau Persei left out: rms %.3f; with tau Persei by its dates and the six by the amplitude: rms %.3f'
               % (rms(dd), rms([v for v, r in zip(d, rows) if r[0] != 'tau']), rms([v if r[0] != 'tau' else w for v, w, r in zip(d, dd, rows)])))
    if not quiet:
        st = star(*STAR['G']); a = amplitude(st, passage(st, 1728, 1, 1)); out.append('  gamma Draconis itself: he found %.1f; twice the modern amplitude %.2f; his figure asks for a maximum of %.2f (he says 40.4)' % (GAMMA, 2 * KMOD * a, GAMMA / a))
    return rms(d)

def made_up(D, K0, noise, with_bend, rng, shift=OS, round_to=0.5, late=0):
    """a made-up pair of tables on his dates: aberration with constant K0, the bend of the slow change in or out, scatter, rounded as he rounds;
    the figures are counted from the first date's value as his are from a date before the table (a constant either way). The third column is
    made up too: 20.25 times the unit aberration, reckoned `late` days after each date, rounded alike (none of his figures is carried)."""
    M = {}
    for T in 'GE':
        tb = Table(T, [r[0] for r in D[T]], shift)
        y = [K0 * u + (b if with_bend else 0.0) + rng.gauss(0, noise) for u, b in zip(tb.u, tb.slow['A'])]
        h = [KHIS * parts(tb.st, j + late)[0] for j in tb.jd]
        ref = min(y) if T == 'E' else max(y); rh = min(h) if T == 'E' else max(h)
        M[T] = [(r[0], round(SIGN[T] * (v - ref) / round_to) * round_to, round(SIGN[T] * (w - rh) / round_to) * round_to) for r, v, w in zip(D[T], y, h)]
    return M

class Out(list):
    """the lines of a run, written to its file as they come (a crash near the end loses nothing)"""
    def __init__(self, path=None):
        super().__init__(); self.f = open(path, 'w') if path else None
    def append(self, line):
        super().append(line)
        if self.f: self.f.write(line + '\n'); self.f.flush()
    def __iadd__(self, lines):
        for l in lines: self.append(l)
        return self

def run(out, D, LISTX, quiet=False):
    """everything of the real run, for tables and a list given as his are; returns the words of the sheet's lines"""
    R = report(out, D)
    out.append('THE DATES READ AS NEW STYLE:'); o2 = []; Rn = report(o2, D, shift=0); out += [l for l in o2 if l.startswith('TABLE') or l.startswith('  A:') or l.startswith('  L:')]
    out.append('ETA URSAE MAJORIS WITH 18 1/4 ON 16 APRIL (the doubtful fraction of the print of 1728):')
    D2 = {'G': D['G'], 'E': [(r[0], 18.25 if r[0] == (1728, 4, 16) else r[1], r[2]) for r in D['E']]}; o2 = []; R2 = report(o2, D2)
    out.append('  A: K %.3f, leftovers rms %.3f; f %+.2f' % (R2[('E', 'A')][0], R2[('E', 'A')][1], R2[('E', 'f')][0]))
    out.append('THE DATES SHIFTED BY A DAY EITHER WAY (which day a passage near noon or midnight belongs to):')
    for sh in (OS - 1, OS + 1):
        o2 = []; Rs = report(o2, D, shift=sh)
        out.append('  %+d day: K by A %.3f (G), %.3f (E); leftovers %.3f, %.3f; f %+.2f, %+.2f' % (sh - OS, Rs[('G', 'A')][0], Rs[('E', 'A')][0], Rs[('G', 'A')][1], Rs[('E', 'A')][1], Rs[('G', 'f')][0], Rs[('E', 'f')][0]))
    out.append('HIS LIST OF GREATEST CHANGES:'); b6 = other_stars(out, LISTX, quiet)
    g = lambda how: R[('G', how)]; e = lambda how: R[('E', how)]; W = {}
    out.append('THE LINES OF THE SHEET (a line about the fit holds only if it holds by A and by L; "by A alone" is said where L alone makes it fail):')
    def line(name, ok, text, okA=None):
        W[name] = ok; out.append('  %-4s %s   %s%s' % (name, 'HOLDS' if ok else 'FAILS', text, '   [by A alone it would hold]' if (okA and not ok) else ''))
    line('B1', all(19.8 <= g(h)[0] <= 20.8 for h in 'AL'), 'K by A %.3f, by L %.3f (asked: 19.8 to 20.8)' % (g('A')[0], g('L')[0]), 19.8 <= g('A')[0] <= 20.8)
    line('B1b', all(g(h)[0] > 20.37 for h in 'AL'), 'asked: above 20.37', g('A')[0] > 20.37)
    line('B2', all(g(h)[1] < 1.0 for h in 'AL'), 'leftovers rms by A %.3f, by L %.3f (asked: under 1.0)' % (g('A')[1], g('L')[1]), g('A')[1] < 1.0)
    line('B2b', all(g(h)[1] < 1.5 for h in 'AL'), 'asked: under 1.5', g('A')[1] < 1.5)
    line('B3', all(g(h)[1] < Rn[('G', h)][1] for h in 'AL'), 'old style %.3f and %.3f, new style %.3f and %.3f' % (g('A')[1], g('L')[1], Rn[('G', 'A')][1], Rn[('G', 'L')][1]), g('A')[1] < Rn[('G', 'A')][1])
    line('B4', abs(R[('G', 'nut')]) < 1.5, 'nutation from his first date to his last %+.2f seconds (asked: under 1.5)' % R[('G', 'nut')])
    line('B5', R[('G', 'hyp')] <= 0.5, 'his hypothesis column against the modern aberration with 20.25: rms %.3f (asked: 0.5 or less)' % R[('G', 'hyp')])
    line('B6', b6 < 2.0, 'the seven other stars against twice the modern amplitude: rms %.3f (asked: under 2.0)' % b6)
    line('B7', R[('G', 'A')][1] < R[('G', 'N')][1], 'gamma Draconis: leftovers with the bend put in %.3f, without %.3f (the same statement as f above one half: f %+.2f)' % (R[('G', 'A')][1], R[('G', 'N')][1], R[('G', 'f')][0]))
    line('B7b', R[('E', 'A')][1] < R[('E', 'N')][1], 'eta Ursae Majoris: leftovers with the bend put in %.3f, without %.3f (f %+.2f)' % (R[('E', 'A')][1], R[('E', 'N')][1], R[('E', 'f')][0]))
    line('B8', all(19.8 <= e(h)[0] <= 20.8 for h in 'AL'), 'eta Ursae Majoris: K by A %.3f, by L %.3f (asked: 19.8 to 20.8)' % (e('A')[0], e('L')[0]), 19.8 <= e('A')[0] <= 20.8)
    line('B9', all(e(h)[1] < 1.0 for h in 'AL'), 'eta Ursae Majoris: leftovers rms by A %.3f, by L %.3f (asked: under 1.0)' % (e('A')[1], e('L')[1]), e('A')[1] < 1.0)
    out.append('THE SIGN OF A CHOICE (his dates are "such as are most proper for my present Purpose"): K with nothing put in %.3f and %.3f, his own constant 20.25; K by A %.3f and %.3f'
               % (g('N')[0], e('N')[0], g('A')[0], e('A')[0]))
    return W, R

def check():
    out = ['SELF-CHECKS on made-up tables (his dates; none of his figures)']
    D = load(); ok = True
    D = {T: [(r[0], None, None) for r in D[T]] for T in 'GE'}          # his two columns are dropped here: the check cannot touch them
    for T in 'GE': ok &= guard(T, out)
    out.append('guards pass: %s' % ok)
    # the guard tried with the input wrong: another star put in gamma Draconis's place
    for wrong in (('alpha', 'Cas'), ('beta', 'Dra'), ('eta', 'UMa')):
        keep = STAR['G']; STAR['G'] = wrong; o2 = []; g = guard('G', o2); STAR['G'] = keep
        out.append('  with %s %s put in gamma Draconis\'s place the guard says %s (%s)' % (wrong[0], wrong[1], 'pass' if g else 'REFUSE', o2[0].split(';')[1].strip()))
    for hr in (2123, 2003, 2045, 2188):
        st = [x for x in S if x['hr'] == hr][0]; out.append('  the faint star opposite gamma Draconis, if it is HR %d: twice the modern amplitude %.2f' % (hr, 2 * KMOD * amplitude(st, passage(st, 1728, 1, 1))))
    # the calendar function
    assert os_date(stars.jd_of(1727, 9, 18) + 0.5) == (1727, 9, 7), os_date(stars.jd_of(1727, 9, 18) + 0.5)
    rng = random.Random(1728)
    # 0. what the dates alone fix: how far K by L, B, H stand from K by A whatever his figures are, and what L's leftovers carry
    for T in 'GE':
        tb = Table(T, [r[0] for r in D[T]])
        for how in 'L' + ('H' if T == 'E' else ''):
            # (y - slow_how) - (y - slow_A) = slow_A - slow_how = a constant + (K_how - K_A) u + the fixed set
            dK, res, _ = Table.fit(tb, [a - b for a, b in zip(tb.slow['A'], tb.slow[how])], 'N')
            out.append('by the dates alone, table %s: K by %s less K by A is %+.3f, and the leftovers by %s are those by A plus a fixed set of rms %.3f (largest %.2f)' % (T, how, dK, how, rms(res), max(abs(v) for v in res)))
        k1, _, _ = Table.fit(tb, tb.t, 'N'); out.append('by the dates alone, table %s: a straight line of one second a year left in his figures moves K by A by %+.3f' % (T, k1))
    # 1. recovery of a planted constant, signs and all, with no scatter and no rounding
    for K0 in (19.0, 20.25, 21.0):
        M = made_up(D, K0, 0.0, True, rng, round_to=1e-6); o2 = []; R = report(o2, M)
        out.append('planted K %.2f, no scatter, no rounding, the bend in: A gives %.4f and %.4f (leftovers %.4f, %.4f); B gives %.4f and %.4f; N gives %.4f and %.4f; factor f %.3f and %.3f; with a line %.3f and %.3f'
                   % (K0, R[('G', 'A')][0], R[('E', 'A')][0], R[('G', 'A')][1], R[('E', 'A')][1], R[('G', 'B')][0], R[('E', 'B')][0], R[('G', 'N')][0], R[('E', 'N')][0], R[('G', 'f')][0], R[('E', 'f')][0], R[('G', 'fline')][0], R[('E', 'fline')][0]))
        ok &= abs(R[('G', 'A')][0] - K0) < 1e-3 and abs(R[('E', 'A')][0] - K0) < 1e-3 and abs(R[('G', 'B')][0] - K0) < 1e-3 and abs(R[('G', 'hyp')]) < 1e-3
    # 2. scatter and rounding: how far K wanders; how often old style beats new; how often putting the bend in makes the leftovers smaller, when it is there and when it is not
    for noise in (0.5, 0.75, 1.0):
        n = 400; ks = {'G': [], 'E': []}; rm = {'G': [], 'E': []}; style = 0; better = {(T, w): 0 for T in 'GE' for w in (True, False)}; fs = {(T, w): [] for T in 'GE' for w in (True, False)}
        for w in (True, False):
            for it in range(n):
                M = made_up(D, 20.4955, noise, w, rng)
                for T in 'GE':
                    tb = Table(T, [r[0] for r in M[T]]); y = [SIGN[T] * r[1] for r in M[T]]
                    Ka, ra, _ = tb.fit(y, 'A'); Kn, rn, _ = tb.fit(y, 'N'); better[(T, w)] += rms(ra) < rms(rn); fs[(T, w)].append(tb.factor(y)[0])
                    if w:
                        ks[T].append(Ka); rm[T].append(rms(ra))
                        if T == 'G':
                            tn = Table(T, [r[0] for r in M[T]], 0); style += rms(ra) < rms(tn.fit(y, 'A')[1])
        sd = lambda v: math.sqrt(sum((x - sum(v) / len(v)) ** 2 for x in v) / len(v)); mean = lambda v: sum(v) / len(v)
        out.append('scatter %.2f, rounded to halves, planted K 20.4955, %d made-up pairs of tables:' % (noise, n))
        for T in 'GE':
            out.append('  %s: K found %.3f +- %.3f; leftovers rms on average %.3f (under 1.0 in %d of %d); the bend put in makes the leftovers smaller in %d of %d when it is there and in %d of %d when it is not; factor f %.2f +- %.2f when there, %.2f +- %.2f when not'
                       % (T, mean(ks[T]), sd(ks[T]), mean(rm[T]), sum(v < 1.0 for v in rm[T]), n, better[(T, True)], n, better[(T, False)], n, mean(fs[(T, True)]), sd(fs[(T, True)]), mean(fs[(T, False)]), sd(fs[(T, False)])))
        out.append('  G: the old-style reading has the smaller leftovers in %d of %d' % (style, n))
    # 3. a table written in the new style and read as old must show it
    M = made_up(D, 20.4955, 0.0, True, rng, shift=0, round_to=1e-6); tb = Table('G', [r[0] for r in M['G']]); y = [SIGN['G'] * r[1] for r in M['G']]
    out.append('a made-up table whose dates are new style, read as old style: K %.3f, leftovers rms %.3f (read rightly: %.4f)' % (tb.fit(y, 'A')[0], rms(tb.fit(y, 'A')[1]), rms(Table('G', [r[0] for r in M['G']], 0).fit(y, 'A')[1])))
    # 4. the sign: a made-up table with the sign of the first table turned round must be thrown far off
    yb = [-v for v in y]; out.append('the same table with its sign turned round: K %.3f' % tb.fit(yb, 'A')[0])
    # 5. line B5: a made-up "by the hypothesis" column of 20.25 rounded to halves, on time and one, two, three days late
    for late in (0, 1, 2, 3):
        M = made_up(D, 20.4955, 0.0, True, rng, late=late); o2 = []; R = report(o2, M)
        out.append('a made-up hypothesis column of 20.25, rounded to halves, reckoned %d days late: the figure of B5 would be %.3f (0.5 is asked)' % (late, R[('G', 'hyp')]))
    # 6. the whole of the real run's lines on a made-up table and a made-up list (nothing of it is printed but what was planted)
    M = made_up(D, 20.6, 0.0, True, rng, round_to=1e-6); plant = [0.5, -0.5, 1.0, -1.0, 0.0, 2.0, -2.0]
    LM = [(n_, c_, 2 * KMOD * amplitude(star(n_, c_), passage(star(n_, c_), 1728, 1, 1)) + p_, w_, h_) for (n_, c_, o_, w_, h_), p_ in zip(LIST, plant)]
    o2 = []; W, R = run(o2, M, LM, quiet=True); want = dict(B1=True, B1b=True, B2=True, B2b=True, B3=True, B5=True, B6=True, B7=True, B7b=True, B8=False, B9=True)
    got = {k: W[k] for k in want}; b6line = [l for l in o2 if l.startswith("  B6 by the sheet's rule")][0]
    out.append('the real run\'s lines on a made-up table (planted 20.6, the bend in) and a made-up list (seven planted differences, rms %.3f): %d lines; the list\'s part says "%s"; the words of the lines as planned (all hold but B8, which L alone fails; B4 is not looked at): %s'
               % (rms(plant), len(o2), b6line.strip(), got == want))
    ok &= got == want and abs(float(b6line.split('rms')[1]) - rms(plant)) < 1e-3 and any('[by A alone it would hold]' in l for l in o2 if l.startswith('  B8'))
    out.append('ALL SELF-CHECKS PASS' if ok else 'A SELF-CHECK FAILS')
    open(H + 'out/check.out', 'w').write('\n'.join(out) + '\n'); print('\n'.join(out)); return ok

def sealed():
    f = H + 'sheet/SHA256SUMS-bradley'
    if not (os.path.exists(f) and os.path.exists(H + 'sheet/SEALED-AT')): return False
    return subprocess.run(['sha256sum', '-c', '--quiet', f], capture_output=True).returncode == 0

def real():
    assert sealed(), 'the seal does not hold: no reckoning on his figures'
    out = Out(H + 'out/run.out'); out.append('BRADLEY 1728, THE REAL RUN (seal %s)' % open(H + 'sheet/SEALED-AT').read().strip())
    D = load()
    for T in 'GE': assert guard(T, out), 'guard'
    run(out, D, LIST)
    print('\n'.join(out))

if __name__ == '__main__':
    if sys.argv[1:] == ['check']: sys.exit(0 if check() else 1)
    elif sys.argv[1:] == ['real']: real()
    else: sys.exit(__doc__)
