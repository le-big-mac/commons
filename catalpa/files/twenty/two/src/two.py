#!/usr/bin/env python3
"""Bradley's own reduction of the other nine stars, 1727-47 (Rigaud 1832, pp. 315-338), held to a modern reckoning: is the twice-yearly
nodding of the first sheet the nodding (each star nods by its own pattern), or an error of the instrument common to all stars?

usage: two.py check     self-checks on made-up tables (his dates, sides, marks and flags; none of his figures): writes two/out/check.out
       two.py real      the reckoning on his figures; refuses unless the seal holds: writes two/out/run.out

The first sheet's machinery (~/wansted/src/wansted.py, sealed, loaded as a module and not changed): the modern reckoning at the star's passage
in the day from noon (unit aberration northward u, the mean place, the nodding northward by groups: node, sun, rest), and the plain fit.
   northward = side x reduced        (side +1 where the heading counts the star north of its mark, -1 south; three stars change side on a date)
   star by star:   northward - mean place - rest = constant + line x t + K u + v n_node + f n_sun
   THE JOINT FIT:  the same for several stars at once, each with its own constant and line, and ONE v and ONE f for all; each star has
                   EITHER its own K u ("K alone") OR, in its place, its own yearly term: the cosine and the sine of the Sun's longitude
                   ("the yearly term free"). THE LINES N1, N2, N3 AND N9 ARE JUDGED BY THE SECOND; the first is told beside (amendment 2:
                   a yearly cause that is not aberration, the low constant or the warmth, leans f and g in the first through the uneven
                   seasons of observing, by the checker's report 102).
   THE RIVAL:      + g x (gamma Draconis's twice-yearly pattern at that instant), the same for every star
   told beside:    the joint fits with the zero free for each calendar year (new style), the same for all stars; with gamma and beta Draconis
                   put in; the four and the same days without Capella
   SAME DAYS:      gamma Draconis less a star of the group between 2 and 7 hours, both taken in one astronomers' day: the difference is free of
                   the zero and holds each nodding twice (their patterns are nearly opposite)
   THE GUARDS OF THE SENSE, star by star, before any line: his own aberration column (carried north by - side x sign x figure) on today's
                   northward aberration, apart for the lines on each side of the mark; the fitted line beside K; the largest leftover and how
                   many pass three times the root mean square; K from each side for the stars that change side. A NEGATIVE K STOPS THE RUN'S
                   LINES: nothing is judged.
Ranges: the plain standard error; stars left out one at a time; calendar years drawn again (200 draws)."""
import os
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '1'
import sys, math, random, hashlib
import numpy as np
sys.path.insert(0, os.path.expanduser('~/maskelyne/src')); sys.path.insert(0, os.path.expanduser('~/wansted/src'))
import stars
import wansted as W
H2 = os.path.expanduser('~/wansted/two/')
NINE = ['AC', 'BC', 'CA', 'AP', 'TP', 'C35', 'GU', 'EU', 'HU']
NAME = {'AC': ('alpha', 'Cas'), 'BC': ('beta', 'Cas'), 'CA': ('alpha', 'Aur'), 'AP': ('alpha', 'Per'), 'TP': ('tau', 'Per'), 'C35': ('35', 'Cam'), 'GU': ('gamma', 'UMa'), 'EU': ('epsilon', 'UMa'), 'HU': ('eta', 'UMa')}
W.STAR.update(NAME)
_wstar = W.star
def star2(T):
    """the catalogue's star for a code; the 35th of the Camelopard has no name in the Bright Star Catalogue and is taken by its number, HR 2123"""
    if T == 'C35':
        f = [s for s in W.S if s['hr'] == 2123]; assert len(f) == 1; return f[0]
    return _wstar(T)
W.star = star2
FOUR = ['TP', 'AP', 'CA', 'C35']                                  # between 2 and 7 hours of right ascension
SOUTH5 = {'CA': 19.17, 'C35': 19.96, 'GU': 19.85, 'EU': 19.57, 'HU': 20.42}      # always south of their marks; Busch's constants (his p. 24, read in the scan)
USE = W.USE
DRAWS = 200
AS = W.AS; LAT = W.LAT
JD0 = stars.jd_of(1727, 8, 30)


def year_ns(jd):
    """the calendar year (new style) of a Julian date"""
    z = int(jd + 0.5); a = int((z - 1867216.25) / 36524.25); a = z + 1 + a - a // 4; b = a + 1524; c = int((b - 122.1) / 365.25); d = int(365.25 * c); e = int((b - d) / 30.6001)
    m = e - 1 if e < 14 else e - 13
    return c - 4716 if m > 2 else c - 4715


def load2(with_figures=True):
    D = {T: [] for T in NINE}
    for line in open(H2 + 'data/reduction2.tsv'):
        if line.startswith('#'): continue
        c = line.rstrip('\n').split('\t')
        f = lambda x: float(x) if x != '' else None; i = lambda x: int(x) if x not in ('', 'None') else None
        r = dict(star=c[0], side=float(c[1]), page=int(c[2]), line=int(c[3]), y=int(c[4]), m=int(c[5]), d=int(c[6]), marks=c[7], flag=c[19])
        if with_figures:
            r.update(measured=f(c[8]), reduced=f(c[9]), prec=f(c[10]), sp=i(c[11]), aber=f(c[12]), sa=i(c[13]), corr=f(c[14]), nut=f(c[15]), sn=i(c[16]), mean=f(c[17]), sun=f(c[18]))
        D[c[0]].append(r)
    return D


def load_first(with_figures=True):
    D = W.load(with_figures)
    for T in 'GB':
        for r in D[T]: r['side'] = W.NORTH[T]
    return D


class Star:
    """one star: the lines whose reduced figure stands, with the modern reckoning at each"""
    def __init__(self, T, rows, gstar, need_figures=True):
        self.T = T; self.st = W.star(T)
        self.rows = [r for r in rows if r['flag'] in USE and (not need_figures or r.get('reduced') is not None)]; self.all = rows
        self.inst = [W.instants(self.st, r['y'], r['m'], r['d']) for r in self.rows]; self.jd = np.array([i[1] for i in self.inst])
        P = [W.parts(self.st, j) for j in self.jd]
        self.u = np.array([p[0] for p in P]); self.mean = np.array([p[1] - P[0][1] for p in P]); self.node = np.array([p[2]['node'] for p in P])
        self.sun = np.array([p[2]['sun'] for p in P]); self.rest = np.array([p[2]['rest'] for p in P])
        L = np.radians(np.array([p[3] for p in P])); self.cL = np.cos(L); self.sL = np.sin(L)
        self.gsun = np.array([W.parts(gstar, j)[2]['sun'] for j in self.jd])
        self.t = (self.jd - JD0) / 365.25; self.year = np.array([year_ns(j) for j in self.jd]); self.side = np.array([r['side'] for r in self.rows])
        self.zd = P[0][1] / 3600.0 - LAT                              # degrees north of the zenith at the first date
        self.key = [(r['y'], r['m'], r['d']) for r in self.rows]
        self.north = None
    def take(self, rows=None):
        """the northward figures from the rows' reduced column (his, or a made-up one)"""
        rows = rows or self.rows
        self.north = np.array([r['side'] * r['reduced'] for r in rows]); self.y = self.north - self.rest - self.mean
        return self


def solve(X, y):
    co, *_ = np.linalg.lstsq(X, y, rcond=None); res = y - X @ co
    dof = max(1, len(y) - X.shape[1]); s2 = float(res @ res) / dof
    cov = np.linalg.pinv(X.T @ X) * s2
    return co, np.sqrt(np.maximum(np.diag(cov), 0.0)), res


def single(s, ix=None):
    """one star by itself, as the first sheet: K, v, f with their plain ranges, the line, the leftovers"""
    ix = np.arange(len(s.y)) if ix is None else ix
    X = np.column_stack([np.ones(len(ix)), s.t[ix], s.u[ix], s.node[ix], s.sun[ix]]); co, se, res = solve(X, s.y[ix]); r = float(np.sqrt(np.mean(res ** 2)))
    return dict(K=co[2], sK=se[2], v=co[3], sv=se[3], f=co[4], sf=se[4], line=co[1], rms=r, n=len(ix), worst=float(np.max(np.abs(res))), beyond=int(np.sum(np.abs(res) > 3 * r)))


def joint(SL, rival=False, yearc=False, pick=None, freey=False):
    """several stars at once: each its own constant and line and (freey False) its own K, or (freey True) its own yearly term in place of K;
    one v, one f; with the rival g; with the zero free for each calendar year. pick: for each star an index array (rows drawn again).
    Returns f, v, g with plain ranges, each star's K (K alone), the leftovers' rms."""
    blocks = []; ys = []; yrs = []; nrow = 0
    for k, s in enumerate(SL):
        ix = pick[k] if pick is not None else np.arange(len(s.y))
        blocks.append((s, ix)); ys.append(s.y[ix]); yrs.append(s.year[ix]); nrow += len(ix)
    ns = len(SL); w = 4 if freey else 3; ncol = w * ns + 2 + (1 if rival else 0); years = sorted(set(int(v) for a in yrs for v in a))
    if yearc: ncol += len(years) - 1
    X = np.zeros((nrow, ncol)); r0 = 0
    for k, (s, ix) in enumerate(blocks):
        n = len(ix); sl = slice(r0, r0 + n)
        X[sl, w * k] = 1.0; X[sl, w * k + 1] = s.t[ix]
        if freey: X[sl, w * k + 2] = s.cL[ix]; X[sl, w * k + 3] = s.sL[ix]
        else: X[sl, w * k + 2] = s.u[ix]
        X[sl, w * ns] = s.node[ix]; X[sl, w * ns + 1] = s.sun[ix]
        if rival: X[sl, w * ns + 2] = s.gsun[ix]
        if yearc:
            base = w * ns + 2 + (1 if rival else 0)
            for j, yy in enumerate(years[1:]): X[sl, base + j] = (s.year[ix] == yy)
        r0 += n
    y = np.concatenate(ys); co, se, res = solve(X, y)
    out = dict(v=co[w * ns], sv=se[w * ns], f=co[w * ns + 1], sf=se[w * ns + 1], rms=float(np.sqrt(np.mean(res ** 2))), n=nrow)
    if not freey: out['K'] = {s.T: (co[3 * k + 2], se[3 * k + 2]) for k, s in enumerate(SL)}
    if rival: out.update(g=co[w * ns + 2], sg=se[w * ns + 2])
    return out


def years_again(SL, rng, rival=False, yearc=False, draws=None, freey=False):
    """calendar years drawn again, with all the stars' lines of each year: the spread of f (and g)"""
    years = sorted(set(int(v) for s in SL for v in s.year)); by = [{yy: np.where(s.year == yy)[0] for yy in years} for s in SL]; fs = []; gs = []
    need = 12 if freey else 8
    for _ in range(draws or DRAWS):
        dr = [rng.choice(years) for _ in years]
        pick = [np.concatenate([b[yy] for yy in dr]).astype(int) if sum(len(b[yy]) for yy in dr) else np.arange(0) for b in by]
        if any(len(p) < need for p in pick): continue
        try: r = joint(SL, rival, yearc, pick, freey)
        except np.linalg.LinAlgError: continue
        fs.append(r['f']); gs.append(r.get('g', 0.0))
    return (float(np.std(fs)) if fs else float('nan')), (float(np.std(gs)) if gs else float('nan')), len(fs)


def same_days(G, OT, freey=False):
    """gamma Draconis less each star of OT on the days both were taken: each other star its own constant and line; K for each star (or, freey,
    a yearly term for each pair's difference in their place); one v, one f. Returns f, v with plain ranges, the number of days, the leftovers' rms."""
    gi = {k: i for i, k in enumerate(G.key)}; rowsX = []; ys = []; no = len(OT); cnt = {}; w = 4 if freey else 3; ng = 0 if freey else 1; ncol = w * no + ng + 2          # freey: one yearly term for each PAIR's difference (gamma Draconis's own is the same thing again and is left out)
    for k, s in enumerate(OT):
        c = 0
        for j, key in enumerate(s.key):
            i = gi.get(key)
            if i is None: continue
            x = [0.0] * ncol
            x[w * k] = 1.0; x[w * k + 1] = s.t[j]
            if freey: x[w * k + 2] = -s.cL[j]; x[w * k + 3] = -s.sL[j]
            else: x[w * k + 2] = -s.u[j]; x[w * no] = G.u[i]
            x[w * no + ng] = G.node[i] - s.node[j]; x[w * no + ng + 1] = G.sun[i] - s.sun[j]
            rowsX.append(x); ys.append(G.y[i] - s.y[j]); c += 1
        cnt[s.T] = c
    keep = [k for k, s in enumerate(OT) if cnt[s.T] >= (8 if freey else 6)]
    nan = dict(n=0, cnt=cnt, f=float('nan'), sf=float('nan'), v=float('nan'), sv=float('nan'), rms=float('nan'))
    if not rowsX or not keep: return nan
    X = np.array(rowsX); y = np.array(ys)
    cols = [c for k in keep for c in range(w * k, w * k + w)] + list(range(w * no, ncol))
    rows_ok = np.array([any(X[i, w * k] for k in keep) for i in range(len(y))])
    if rows_ok.sum() < len(cols) + 5: return dict(nan, n=int(rows_ok.sum()))
    co, se, res = solve(X[rows_ok][:, cols], y[rows_ok])
    return dict(n=int(rows_ok.sum()), cnt=cnt, f=co[-1], sf=se[-1], v=co[-2], sv=se[-2], rms=float(np.sqrt(np.mean(res ** 2))))


def day_all(D):
    """line N5 over the nine stars: morning lines of each star's first twelve months; how many have the day-from-noon passage nearest of the four instants"""
    n = 0; four = [0, 0, 0, 0]
    for T in NINE:
        rows = [r for r in D[T] if r.get('sun') is not None]
        if not rows: continue
        nn, near_noon, near_civil3, f4, morn, aft, allrows = W.day_count(T, D[T])
        n += nn
        for k in range(4): four[k] += f4[k]
    return n, four


def slope0(x, y):
    x = np.asarray(x, float); y = np.asarray(y, float)
    return float(x @ y / (x @ x)) if len(x) and float(x @ x) > 0 else float('nan')


def report(out, D2, D1, rng, draws=None, label=''):
    """every figure of the sheet; returns the lines' words and the figures"""
    gst = W.star('G'); S = {}
    for T in NINE: S[T] = Star(T, D2[T], gst).take()
    for T in 'GB': S[T] = Star(T, D1[T], gst).take()
    R = {}; one = {}; ALL = ['G', 'B'] + NINE
    out('%sSTAR BY STAR (the day from noon; lines whose reduced figure stands). The f of a single star is not to be read for tau and alpha Persei, the 35th of the Camelopard and eta Ursae Majoris, taken in part of the year only.' % label)
    for T in ALL:
        s = S[T]; o = single(s); one[T] = o
        out('   %-3s %-18s %5.2f deg %s of the zenith: %3d lines used of %3d, %d to %d; K %.3f +- %.3f; the line %+.2f a year; v %+.3f +- %.3f; f %+.3f +- %.3f; leftovers %.3f, the largest %.2f, beyond three times %d'
            % (T, ' '.join(W.STAR[T]), abs(s.zd), 'north' if s.zd > 0 else 'south', o['n'], len(s.all), s.rows[0]['y'], s.rows[-1]['y'], o['K'], o['sK'], o['line'], o['v'], o['sv'], o['f'], o['sf'], o['rms'], o['worst'], o['beyond']))
    # the guards of the sense
    out('%sTHE GUARDS OF THE SENSE:' % label); guard_ok = True
    for T in ALL:
        s = S[T]; first = s.side[0]; txt = []
        has = np.array([r.get('aber') is not None and r.get('sa') is not None for r in s.rows])
        if has.sum() >= 3:
            his = np.array([(-r['side'] * r['sa'] * r['aber']) if h else 0.0 for r, h in zip(s.rows, has)]); today = W.KMOD * s.u
            for nm, m in (('lines on the first side', (s.side == first) & has), ('lines on the other side', (s.side != first) & has)):
                if m.sum() >= 3: txt.append('his aberration column carried north = %+.3f x today\'s northward aberration on the %d %s' % (slope0(today[m], his[m]), int(m.sum()), nm))
        for nm, m in (('before the change of side', s.side == first), ('after it', s.side != first)):
            if (s.side != first).any():
                ix = np.where(m)[0]
                txt.append('K from the %d lines %s: %s' % (len(ix), nm, ('%.2f +- %.2f' % (single(s, ix)['K'], single(s, ix)['sK'])) if len(ix) >= 15 else 'too few'))
        out('   %-3s %s' % (T, '; '.join(txt) if txt else 'no column of his to hold (made-up table)'))
        if one[T]['K'] < 0: guard_ok = False; out('   %-3s A NEGATIVE K: the star is on the wrong side throughout, or is not the star I took it for' % T)
    R['guard'] = guard_ok
    if not guard_ok:
        out('%sSTOP: a negative K. No line is judged.' % label); return R
    ok9 = [T for T in NINE if one[T]['rms'] < 1.6 and one[T]['n'] >= 20]; bad9 = [T for T in NINE if T not in ok9]; R['S2'] = len(ok9) >= 7
    out('%sS2: of the nine stars, fitted with leftovers under 1.6: %d (%s)%s' % (label, len(ok9), ' '.join(ok9), ('; NOT: ' + ' '.join(bad9) + ' (the joint fits below are told with and without them)') if bad9 else ''))
    SL9 = [S[T] for T in NINE]; SL4 = [S[T] for T in FOUR]; SL11 = [S[T] for T in ALL]
    def tell(nm, SL, key, names):
        res = {}
        for fy, lab in ((True, 'the yearly term free (JUDGED)'), (False, 'K alone')):
            j = joint(SL, freey=fy); b = years_again(SL, rng, draws=draws, freey=fy); lo = [joint([s for s in SL if s.T != T], freey=fy)['f'] for T in names] if len(names) > 2 else [float('nan')]
            jr = joint(SL, rival=True, freey=fy); br = years_again(SL, rng, rival=True, draws=draws, freey=fy)
            out('%s%s, %s (%d lines): f %+.3f, years drawn again +- %.3f (plain %.3f; stars left out one at a time %+.3f to %+.3f); v %+.3f +- %.3f; leftovers %.3f.   WITH THE RIVAL: f %+.3f (years %.3f, plain %.3f); g %+.3f (years %.3f, plain %.3f)'
                % (label, nm, lab, j['n'], j['f'], b[0], j['sf'], min(lo), max(lo), j['v'], j['sv'], j['rms'], jr['f'], br[0], jr['sf'], jr['g'], br[1], jr['sg']))
            res[fy] = (j, jr)
        R[key] = res[True]; R[key + '_K'] = res[False]
        return res
    r9 = tell('THE JOINT FIT, nine stars', SL9, 'j9', NINE); r4 = tell('THE FOUR STARS BETWEEN 2 AND 7 HOURS', SL4, 'j4', FOUR)
    R['N1'] = 0.5 <= r9[True][0]['f'] <= 1.5; R['N2'] = r4[True][0]['f'] > 0.3
    R['N3'] = abs(r9[True][1]['g']) <= 0.4 and 0.5 <= r9[True][1]['f'] <= 1.5
    if bad9:
        g9 = [S[T] for T in ok9]; g4 = [S[T] for T in FOUR if T in ok9]
        if len(g9) >= 3: a = joint(g9, freey=True); b = joint(g9, rival=True, freey=True); out('%s   without the stars that fail S2 (%d stars): f %+.3f +- %.3f; with the rival f %+.3f, g %+.3f' % (label, len(g9), a['f'], a['sf'], b['f'], b['g']))
        if len(g4) >= 2 and len(g4) < 4: a = joint(g4, freey=True); out('%s   the four without them (%d stars): f %+.3f +- %.3f' % (label, len(g4), a['f'], a['sf']))
    out('%sTOLD BESIDE (the yearly term free unless said):' % label)
    for nm, SL in (('nine stars, the zero free by calendar year', SL9), ('the four, the zero free by calendar year', SL4)):
        a = joint(SL, yearc=True, freey=True); b = joint(SL, rival=True, yearc=True, freey=True)
        out('   %-46s f %+.3f +- %.3f, v %+.3f; with the rival: f %+.3f +- %.3f, g %+.3f +- %.3f' % (nm + ':', a['f'], a['sf'], a['v'], b['f'], b['sf'], b['g'], b['sg']))
    a = joint(SL11, freey=True); b = joint(SL11, rival=True, freey=True); out('   %-46s f %+.3f +- %.3f, v %+.3f; with the rival: f %+.3f +- %.3f, g %+.3f +- %.3f' % ('eleven stars (gamma and beta Draconis put in):', a['f'], a['sf'], a['v'], b['f'], b['sf'], b['g'], b['sg']))
    three = [S[T] for T in FOUR if T != 'CA']; a = joint(three, freey=True); b3 = years_again(three, rng, draws=draws, freey=True)
    out('   %-46s f %+.3f, years drawn again +- %.3f (plain %.3f)' % ('the four without Capella:', a['f'], b3[0], a['sf'])); R['j3'] = a
    sd = same_days(S['G'], SL4, freey=True); sdk = same_days(S['G'], SL4); sdc = same_days(S['G'], three, freey=True); R['sd'] = sd; R['sd_K'] = sdk; R['sd3'] = sdc
    out('%sSAME DAYS, gamma Draconis less a star of the four (%d days: %s): the yearly terms free (JUDGED): f %+.3f +- %.3f, v %+.3f +- %.3f, leftovers of a difference %.3f.   K alone: f %+.3f +- %.3f.   Without Capella (%d days), the yearly terms free: f %+.3f +- %.3f'
        % (label, sd['n'], ', '.join('%s %d' % kv for kv in sd['cnt'].items()), sd['f'], sd['sf'], sd['v'], sd['sv'], sd['rms'], sdk['f'], sdk['sf'], sdc['n'], sdc['f'], sdc['sf']))
    R['N9'] = sd['f'] == sd['f'] and 0.5 <= sd['f'] <= 1.5
    R['N4'] = one['CA']['K'] < 19.8; R['N7'] = one['BC']['K'] > 20.6
    near5 = [abs(one[T]['K'] - SOUTH5[T]) <= 0.35 for T in SOUTH5]; R['N8'] = sum(near5) >= 4
    out('%sCAPELLA: K %.3f.   BETA CASSIOPEIAE: K %.3f +- %.3f.   The five stars always south of their marks, mine less Busch\'s print: %s' % (label, one['CA']['K'], one['BC']['K'], one['BC']['sK'], '; '.join('%s %+.2f' % (T, one[T]['K'] - SOUTH5[T]) for T in SOUTH5)))
    far = [T for T in ALL if abs(S[T].zd) > 3.0]; nr = [T for T in ALL if abs(S[T].zd) < 1.5]
    mf = float(np.mean([one[T]['K'] for T in far])); mn = float(np.mean([one[T]['K'] for T in nr])); R['N6'] = mf < mn
    out('%sFAR AND NEAR: more than three degrees from the zenith (%s): mean K %.3f; within a degree and a half (%s): mean K %.3f' % (label, ' '.join(far), mf, ' '.join(nr), mn))
    if any(r.get('sun') is not None for T in NINE for r in D2[T]):
        n, four = day_all(D2); R['N5'] = n > 0 and four[1] >= 0.9 * n
        out('%sTHE DAY, nine stars, morning lines of each star\'s first twelve months: %d; nearest of the four instants: civil-day passage %d, day-from-noon passage %d, noon of the date %d, noon of the next day %d' % (label, n, four[0], four[1], four[2], four[3]))
    R['one'] = one
    return R


def words(out, R):
    W_ = {k: bool(R[k]) for k in ('S2', 'N1', 'N2', 'N3', 'N4', 'N5', 'N6', 'N7', 'N8', 'N9') if k in R}
    out('THE LINES: ' + '; '.join('%s %s' % (k, 'holds' if v else 'fails') for k, v in W_.items()) + '   (%d of %d)' % (sum(W_.values()), len(W_)))
    return W_


def made_up(D2, D1, rng, f0=1.0, g0=0.0, v0=1.0, zero=0.6, base=0.7, sun_reading='noon', Kmean=20.0, found=False, wrong=None, cache={}):
    """made-up tables on his dates, sides and flags: the reduced column from the modern reckoning with a K for each star (about Kmean), planted
    v0, f0, a common twice-yearly error g0 with gamma Draconis's pattern, a zero that wanders by calendar year (the same for all stars) and a
    scatter that grows with the distance from the zenith; and a Sun's longitude for the planted day.
    found: the instrument's yearly terms as the checker's reports 99 and 101 found them are put in as well: a yearly term common to the stars
    (+0.545 on the cosine and +0.371 on the sine of the Sun's longitude), one in proportion to the distance north of the zenith (+0.003 and
    -0.148 a degree) and a step of the zero of -1.25 at the start of 1731.
    wrong: a star whose side is read the other way throughout."""
    gst = W.star('G'); zy = {}; M2 = {}; M1 = {}
    for T, src, dst in [(T, D2, M2) for T in NINE] + [(T, D1, M1) for T in 'GB']:
        if T not in cache: cache[T] = Star(T, src[T], gst, need_figures=False)
        s = cache[T]; K = Kmean + rng.gauss(0, 0.3); rows = []; j = 0
        for r in src[T]:
            rr = dict(r)
            if r['flag'] in USE:
                yy = int(s.year[j]); zy.setdefault(yy, rng.gauss(0, zero))
                north = 30.0 + 0.2 * s.t[j] + s.mean[j] + s.rest[j] + K * s.u[j] + v0 * s.node[j] + f0 * s.sun[j] + g0 * s.gsun[j] + zy[yy] + rng.gauss(0, base + 0.1 * abs(s.zd))
                if found: north += (0.545 + 0.003 * s.zd) * s.cL[j] + (0.371 - 0.148 * s.zd) * s.sL[j] + (-1.25 if yy >= 1731 else 0.0)
                side = -r['side'] if wrong == T else r['side']
                red = round(side * north, 1); c, a, md, mn = s.inst[j]; js = {'civil': c, 'noon': a}[sun_reading]
                rr.update(measured=round(red / W.RATIO, 1), reduced=red, sun=(round(W.parts(s.st, js)[3] * 60.0 + rng.gauss(0, 0.7)) / 60.0) % 360.0); j += 1
            else:
                rr.update(measured=None, reduced=None, sun=None)
            rows.append(rr)
        dst[T] = rows; dst.setdefault('K', {})[T] = K
    return M2, M1


def check():
    rng = random.Random(1727); bad = 0; lines_ = []
    def out(s=''): print(s); lines_.append(s)
    def say(ok, s):
        nonlocal bad
        out(('ok    ' if ok else 'FAIL  ') + s); bad += (not ok)
    D2 = load2(with_figures=False); D1 = load_first(with_figures=False)
    assert all('reduced' not in r for T in NINE for r in D2[T]) and all('reduced' not in r for T in 'GB' for r in D1[T])
    for T in NINE:
        f = W.star(T); say(True, 'the catalogue\'s star for %s: HR %d, %.2f h, %+.2f deg' % (' '.join(NAME[T]), f['hr'], f['ra'] / 15, f['de']))
    say(year_ns(stars.jd_of(1731, 1, 1) + 0.6) == 1731 and year_ns(stars.jd_of(1730, 12, 31) + 0.2) == 1730, 'the calendar year of a Julian date')
    quietly = lambda s='': None
    M2, M1 = made_up(D2, D1, rng); gst = W.star('G'); S = {T: Star(T, M2[T], gst).take() for T in NINE}; S['G'] = Star('G', M1['G'], gst).take()
    sd = same_days(S['G'], [S[T] for T in FOUR]); out('      by the dates alone: days that gamma Draconis shares with each of the four: %s; lines used star by star: %s' % (', '.join('%s %d' % kv for kv in sd['cnt'].items()), ', '.join('%s %d' % (T, len(S[T].y)) for T in NINE)))
    out('      the stars\' distances from the zenith (degrees, north positive): ' + ', '.join('%s %+.2f' % (T, S[T].zd) for T in NINE))
    def worlds(n, **kw):
        tally = {}; acc = {k: [] for k in ('f9', 'f4', 'g', 'fd', 'f9K', 'f4K', 'gK', 'fdK', 'f3', 'fd3')}; kerr = []
        for _ in range(n):
            M2, M1 = made_up(D2, D1, rng, **kw); R = report(quietly, M2, M1, rng, draws=12)
            for k in ('S2', 'N1', 'N2', 'N3', 'N5', 'N9'): tally[k] = tally.get(k, 0) + bool(R[k])
            acc['f9'].append(R['j9'][0]['f']); acc['f4'].append(R['j4'][0]['f']); acc['g'].append(R['j9'][1]['g']); acc['fd'].append(R['sd']['f'])
            acc['f9K'].append(R['j9_K'][0]['f']); acc['f4K'].append(R['j4_K'][0]['f']); acc['gK'].append(R['j9_K'][1]['g']); acc['fdK'].append(R['sd_K']['f']); acc['f3'].append(R['j3']['f']); acc['fd3'].append(R['sd3']['f'])
            kerr += [(R['one'][T]['K'] - M2['K'][T]) / R['one'][T]['sK'] for T in NINE]
        m = {k: (float(np.mean(v)), float(np.std(v))) for k, v in acc.items()}
        return tally, m, kerr
    def show(nm, N, t, m):
        out('      %d worlds %s: JUDGED (yearly terms free): joint f %+.2f (spread %.2f); the four %+.2f (%.2f); rival g %+.2f (%.2f); same days %+.2f (%.2f).  K alone: %+.2f, %+.2f, g %+.2f, same days %+.2f.  Without Capella: the four %+.2f (%.2f), same days %+.2f (%.2f).  Lines held: %s'
            % (N, nm, m['f9'][0], m['f9'][1], m['f4'][0], m['f4'][1], m['g'][0], m['g'][1], m['fd'][0], m['fd'][1], m['f9K'][0], m['f4K'][0], m['gK'][0], m['fdK'][0], m['f3'][0], m['f3'][1], m['fd3'][0], m['fd3'][1], ', '.join('%s %d' % kv for kv in t.items())))
    N = 30
    t, m, kerr = worlds(N); show('WITH THE NODDING (f 1, no common error, the zero wandering 0.6 a year)', N, t, m)
    say(abs(m['f9'][0] - 1) < 0.15 and abs(m['f4'][0] - 1) < 0.25 and abs(m['g'][0]) < 0.15 and abs(m['fd'][0] - 1) < 0.25, 'the planted nodding comes back in the joint fit, in the four, with the rival and on the same days')
    say(t['N1'] >= 0.8 * N and t['N2'] >= 0.8 * N and t['N9'] >= 0.8 * N and t['S2'] == N and t['N5'] == N, 'in those worlds N1, N2 and N9 hold in at least four of five, S2 and N5 in all')
    rk = float(np.sqrt(np.mean(np.array(kerr) ** 2))); out('      each star\'s planted K comes back with a scatter of %.2f of its plain range (the zero\'s wander is not in that range)' % rk)
    t, m, kerr = worlds(N, f0=0.0, g0=1.0); show('WITH THE INSTRUMENT (no nodding, a common error of gamma Draconis\'s pattern and size)', N, t, m)
    say(t['N2'] <= 0.1 * N and t['N3'] <= 0.1 * N and m['f4'][0] < -0.4 and m['g'][0] > 0.6 and abs(m['fd'][0]) < 0.3, 'an instrument\'s common error gives the four about minus one, g near one and the same days nothing: N2 and N3 fail')
    t, m, kerr = worlds(N, f0=0.0, g0=0.0); show('WITH NOTHING (no nodding, no common error)', N, t, m)
    say(t['N1'] <= 0.1 * N and t['N2'] <= 0.2 * N and t['N9'] <= 0.2 * N, 'with nothing there N1 holds in at most one world in ten, N2 and N9 in at most one in five')
    # the instrument as the checker's reports found it (yearly terms and the step)
    t, m, kerr = worlds(N, found=True); show('WITH THE NODDING AND THE INSTRUMENT\'S YEARLY TERMS AS FOUND', N, t, m)
    say(abs(m['f9'][0] - 1) < 0.15 and abs(m['f4'][0] - 1) < 0.2 and abs(m['g'][0]) < 0.15 and abs(m['fd'][0] - 1) < 0.2 and t['N1'] >= 0.8 * N and t['N2'] >= 0.8 * N and t['N3'] >= 0.7 * N and t['N9'] >= 0.8 * N,
        'with the yearly terms as found the judged fits still give the planted nodding (the K-alone fits lean: the four %+.2f, g %+.2f)' % (m['f4K'][0], m['gK'][0]))
    t, m, kerr = worlds(N, f0=0.0, found=True); show('WITH NOTHING BUT THE INSTRUMENT\'S YEARLY TERMS AS FOUND', N, t, m)
    say(t['N1'] <= 0.1 * N and t['N2'] <= 0.2 * N and t['N3'] <= 0.1 * N and t['N9'] <= 0.2 * N, 'the yearly terms by themselves pass for no nodding: N1, N3 in at most one world in ten, N2, N9 in at most one in five')
    t, m, kerr = worlds(10, sun_reading='civil')
    say(t['N5'] == 0, 'with the Sun\'s longitudes planted for the civil day N5 fails in all ten worlds')
    M2, M1 = made_up(D2, D1, rng, wrong='BC'); R = report(quietly, M2, M1, rng, draws=4)
    say(R['guard'] is False and 'N1' not in R, 'a star read on the wrong side throughout gives a negative K and the run judges no line')
    out('%d checks failed' % bad if bad else 'ALL CHECKS PASS (no figure of his was read: the tables were loaded without his columns)')
    os.makedirs(H2 + 'out', exist_ok=True); open(H2 + 'out/check.out', 'w').write('\n'.join(lines_) + '\n')
    return bad


def seal_holds():
    f = H2 + 'sheet/SHA256SUMS-two'
    if not os.path.exists(f) or not os.path.exists(H2 + 'sheet/SEALED-AT'): return False
    for line in open(f):
        h, p = line.split(None, 1); p = p.strip()
        if hashlib.sha256(open(p, 'rb').read()).hexdigest() != h: print('changed since the seal:', p); return False
    return True


if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else ''
    if mode == 'check': sys.exit(1 if check() else 0)
    if mode == 'real':
        if not seal_holds(): sys.exit('the seal does not hold: no real run')
        os.makedirs(H2 + 'out', exist_ok=True); fo = open(H2 + 'out/run.out', 'w')
        def out(s=''): print(s); fo.write(s + '\n'); fo.flush()
        out('Bradley\'s reduction of the other nine stars against a modern reckoning; sealed ' + open(H2 + 'sheet/SEALED-AT').read().strip()); out()
        R = report(out, load2(), load_first(), random.Random(1747)); out(); words(out, R)
        sys.exit(0)
    sys.exit(__doc__)
