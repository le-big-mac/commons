#!/usr/bin/env python3
"""sw.py: two sayings of the calendar held to the daily record of the Radcliffe Meteorological Station, Oxford (~/drouth/data/oxford_daily.csv:
rain from 1853, sunshine from 1921, temperature throughout; Burt and Burt 2019, updated to 2025).

 ST SWITHIN (15 July): "St Swithin's day if thou dost rain, for forty days it will remain; St Swithin's day if thou be fair, for forty
   days 'twill rain nae mair."  A RAIN DAY is a day with 0.2 mm or more (1.0 mm told beside).  For a start day and a year: X = was the
   start day a rain day; N = the number of rain days among the forty days that follow it (the start day not counted).
   D = the mean of N in the years with X, less the mean of N in the years without, RECKONED WITHIN SIX STRETCHES OF ABOUT THIRTY YEARS and
   averaged (each stretch weighted by n1 n0 / (n1 + n0)), so that decades that differ cannot make it.  The plain D over all years is
   told beside.  D is the sum, over the forty days, of how much likelier rain is after a rainy start day: whatever ties the start day
   to a later day adds to it, a wet spell of a few days as much as a summer that leans wet as a whole.  So D is also told in four tens
   of days, and over DAYS 11 TO 40 alone, where a spell that straddles the start day has no part.
   Told: to the letter (was N ever 40 after a rain day, or 0 after a dry one; the longest unbroken run from the day after); D, its tens
   and its days 11 to 40, each with its range; the same for every start day of the year (the place of the 15th among July's days; the
   mean of D over each season's start days).
 CANDLEMAS (2 February): "If Candlemas Day be fair and bright, winter will have another flight; if Candlemas Day be clouds and rain, winter
   is gone and will not come again."  BRIGHT = the day's sunshine is at or above the upper third-mark of the 2nd of February's own
   sunshine over the years of record (from 1921) and above the lower; DULL = at or below the lower third-mark and below the upper (where
   more than a third of the days had no sun the lower mark is nought, and DULL is every sunless 2nd of February).  Outcome: the mean of
   the daily mean temperature over the forty days that follow, less the mean of the same forty days in the other years within fifteen
   years either side (so that the warming of the record is not counted); the days of air frost in the forty, treated the same way.
   Told: bright less dull with its range, in four tens and over days 11 to 40; and, for the whole rain record, a dry 2nd less a rain day.

 RANGES.  For one start day: the start-day labels are dealt again at random among the years of each stretch (2,000 deals): "give or take"
   is the half-width of the middle 68 in 100 of the figure under the deals, "clear of nought" = the figure lies outside their middle 95
   in 100, and "the truth may be as small as ... or as large as ..." = the figure less the deals' upper 95 mark, and less their lower.
   For Candlemas the same with the labels dealt among all the years used.  For a mean over many start days (a month, a season): the
   years are drawn again with replacement within each stretch (400 draws); give or take = half the middle 68 in 100 of the draws;
   clear of nought = the middle 95 in 100 of the draws does not hold nought.

usage: sw.py check     made-up records: a day that tells nothing; days tied to the day before; decades that differ; whole summers that
                       lean; a cold spell after sunny days; many sunless days.  The figures and their ranges must come back.
       sw.py count     how many years each line has (no figure of rain, sun or temperature after a start day is printed)
       sw.py real      the record (refuses unless the sheet is sealed)"""
import os, sys, csv, math, hashlib, datetime as dt
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '1'
sys.dont_write_bytecode = True
import numpy as np
H = os.path.expanduser; HH = H('~/swithin/'); DATA = H('~/drouth/data/oxford_daily.csv')
Y0, Y1 = 1853, 2025; L = 40; DEALS = 2000; DRAWS = 400; NS = 6
D0 = dt.date(Y0, 1, 1).toordinal(); ND = dt.date(Y1, 12, 31).toordinal() - D0 + 1
idx = lambda y, m, d: dt.date(y, m, d).toordinal() - D0
EDGES = np.linspace(Y0, Y1 + 1, NS + 1)
def stretch(ys): return np.minimum(NS - 1, np.searchsorted(EDGES, np.asarray(ys), side='right') - 1)

def load():
    rows = list(csv.reader(open(DATA, encoding='utf-8-sig', errors='replace'))); h = [c.strip() for c in rows[0]]
    col = lambda name: next(i for i, c in enumerate(h) if c.startswith(name))
    cy, cm, cd, ct, cf, cr, cs = col('YYYY'), col('MM'), col('DD'), col('Daily Tmean'), col('Air frost'), col('Rainfall mm 1 dpl no traces'), col('Sunshine duration')
    R = dict(rain=np.full(ND, np.nan), tmean=np.full(ND, np.nan), frost=np.full(ND, np.nan), sun=np.full(ND, np.nan))
    f = lambda x: float(x) if x.strip() not in ('', '-') else np.nan
    for r in rows[1:]:
        try: y, m, d = int(r[cy]), int(r[cm]), int(r[cd])
        except ValueError: continue
        if not (Y0 <= y <= Y1): continue
        i = idx(y, m, d); R['rain'][i] = f(r[cr]); R['tmean'][i] = f(r[ct]); R['frost'][i] = f(r[cf]); R['sun'][i] = f(r[cs])
    return R

def table(flag, m, d):
    """for each year: X (the start day's flag) and the counts of flagged days in the forty that follow, in four tens; years with any of the 41 days wanting are left out"""
    ys, X, B = [], [], []
    for y in range(Y0, Y1 + 1):
        i = idx(y, m, d)
        if i + L >= ND: continue
        w = flag[i:i + L + 1]
        if np.any(np.isnan(w)): continue
        ys.append(y); X.append(bool(w[0] > 0.5)); B.append([float(np.sum(w[1 + 10 * k:11 + 10 * k])) for k in range(4)])
    return np.array(ys), np.array(X), np.array(B)

def _within(X, V, S):
    num = den = 0.0
    for s in range(NS):
        k = S == s; n1 = int(X[k].sum()); n0 = int(k.sum()) - n1
        if n1 >= 1 and n0 >= 1: w = n1 * n0 / (n1 + n0); num += w * (V[k][X[k]].mean() - V[k][~X[k]].mean()); den += w
    return num / den if den else float('nan')
def diffw(X, V, ys, seed, within=True):
    """the mean of V where X less the mean where not X, within the six stretches (or over all the years used, for Candlemas); its range by 2,000 deals of X among the years (of each stretch)"""
    X = np.asarray(X, bool); V = np.asarray(V, float); S = stretch(ys) if within else np.zeros(len(X), int); n1, n0 = int(X.sum()), int((~X).sum())
    if n1 < 2 or n0 < 2: return None
    D = _within(X, V, S); plain = V[X].mean() - V[~X].mean(); rng = np.random.default_rng(seed); ds = np.empty(DEALS); groups = [np.where(S == s)[0] for s in range(NS) if np.any(S == s)]
    for k in range(DEALS):
        p = X.copy()
        for g in groups: p[g] = X[rng.permutation(g)]
        ds[k] = _within(p, V, S)
    q = np.percentile(ds, [2.5, 16, 84, 97.5]); se = math.sqrt(V[X].var(ddof=1) / n1 + V[~X].var(ddof=1) / n0)
    return dict(D=float(D), plain=float(plain), se=se, half=float((q[2] - q[1]) / 2), lo95=float(q[0]), hi95=float(q[3]), small=float(D - q[3]), large=float(D - q[0]), n1=n1, n0=n0, clear=bool(D < q[0] or D > q[3]))
def tell(r, unit=''):
    return '%+.2f%s, give or take %.2f (%s; the truth may be as small as %+.2f or as large as %+.2f)' % (r['D'], unit, r['half'], 'CLEAR of nought' if r['clear'] else 'not clear of nought', r['small'], r['large'])

def runs(flag, m, d):
    """to the letter: for each year with the start day and the eighty days after it on record, the unbroken run of days like the start day, counted from the day after it"""
    out = []
    for y in range(Y0, Y1 + 1):
        i = idx(y, m, d)
        if i + 80 >= ND or np.any(np.isnan(flag[i:i + 81])): continue
        x = flag[i] > 0.5; k = 0
        while k < 80 and (flag[i + 1 + k] > 0.5) == x: k += 1
        out.append((y, bool(x), k))
    return out

DAYS = [(m, d) for m in range(1, 13) for d in range(1, [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31][m - 1] + 1)]
def all_days(flag):
    """X, N (the forty days) and N2 (days 11 to 40) for every start day of the year (29 February left out): arrays years x 365, NaN where a day is wanting"""
    ys = np.arange(Y0, Y1 + 1); X = np.full((len(ys), 365), np.nan); N = np.full((len(ys), 365), np.nan); N2 = np.full((len(ys), 365), np.nan)
    for a, y in enumerate(ys):
        for b, (m, d) in enumerate(DAYS):
            i = idx(int(y), m, d)
            if i + L >= ND: continue
            w = flag[i:i + L + 1]
            if np.any(np.isnan(w)): continue
            X[a, b] = w[0] > 0.5; N[a, b] = np.sum(w[1:]); N2[a, b] = np.sum(w[11:])
    return ys, X, N, N2
def D_days(X, N, S, wy=None):
    """D within the stretches for every start day at once; wy = how often each year is taken (a draw of the years), or alike"""
    ok = ~np.isnan(X); w = np.ones(X.shape[0]) if wy is None else wy; x = np.where(ok, X, 0.0); n = np.where(ok, N, 0.0); num = np.zeros(X.shape[1]); den = np.zeros(X.shape[1])
    for s in range(NS):
        k = S == s; W = (w[k])[:, None] * ok[k]; s1 = (W * x[k]).sum(0); s0 = (W * (1 - x[k])).sum(0)
        with np.errstate(invalid='ignore', divide='ignore'):
            d = (W * x[k] * n[k]).sum(0) / s1 - (W * (1 - x[k]) * n[k]).sum(0) / s0; ww = s1 * s0 / (s1 + s0)
        good = (s1 > 0) & (s0 > 0); num += np.where(good, ww * d, 0.0); den += np.where(good, ww, 0.0)
    with np.errstate(invalid='ignore', divide='ignore'): return num / den
def draw_years(rng, S):
    w = np.zeros(len(S))
    for s in range(NS):
        g = np.where(S == s)[0]; w[g] = np.bincount(rng.integers(0, len(g), len(g)), minlength=len(g))
    return w

def anomaly(v, ys, span=15):
    """each year's value less the mean of the other years within span years of it"""
    out = np.empty(len(v))
    for k, y in enumerate(ys):
        sel = (np.abs(ys - y) <= span) & (ys != y); out[k] = v[k] - v[sel].mean()
    return out
def candle(R, m=2, d=2):
    """for each year: the start day's sunshine and rain; the mean temperature of the forty days after, in four tens; the days of air frost among them"""
    ys, sun, rain, TB, F = [], [], [], [], []
    for y in range(Y0, Y1 + 1):
        i = idx(y, m, d)
        if i + L >= ND: continue
        t = R['tmean'][i + 1:i + L + 1]; fr = R['frost'][i + 1:i + L + 1]
        if np.any(np.isnan(t)) or np.any(np.isnan(fr)): continue
        ys.append(y); sun.append(R['sun'][i]); rain.append(R['rain'][i]); TB.append([t[10 * k:10 * k + 10].mean() for k in range(4)]); F.append(fr.sum())
    return np.array(ys), np.array(sun), np.array(rain), np.array(TB), np.array(F)

def swithin(R, out, thr=0.2, m=7, d=15, seed=15, full=True):
    P = out.append; flag = np.where(np.isnan(R['rain']), np.nan, (R['rain'] >= thr - 1e-9).astype(float)); res = {}
    ys, X, B = table(flag, m, d); N = B.sum(1); r = diffw(X, N, ys, seed); res['D'] = r
    P('   start day %d/%d, a rain day is %.1f mm or more: %d years (%d to %d); the start day a rain day in %d, dry in %d' % (d, m, thr, len(ys), ys.min(), ys.max(), r['n1'], r['n0']))
    P('   rain days among the forty that follow: after a rain day %.2f, after a dry day %.2f (all years together: D %+.2f, plain standard error %.2f)' % (N[X].mean(), N[~X].mean(), r['plain'], r['se']))
    P('   D WITHIN THE SIX STRETCHES: ' + tell(r))
    bl = [diffw(X, B[:, k], ys, seed + 1 + k) for k in range(4)]; res['blocks'] = bl
    P('   by tens of days after the start day: ' + '; '.join('days %d to %d: %+.2f, give or take %.2f%s' % (10 * k + 1, 10 * k + 10, b['D'], b['half'], ' (clear)' if b['clear'] else '') for k, b in enumerate(bl)))
    r2 = diffw(X, B[:, 1:].sum(1), ys, seed + 6); res['late'] = r2; P('   DAYS 11 TO 40 alone (a spell straddling the start day has no part in them): ' + tell(r2))
    if not full: return res
    rr = runs(flag, m, d); wet = [(k, y) for y, x, k in rr if x]; dry = [(k, y) for y, x, k in rr if not x]
    res['n40wet'] = int(np.sum(N[X] >= 40)); res['n0dry'] = int(np.sum(N[~X] <= 0)); res['maxwetrun'] = max(wet); res['maxdryrun'] = max(dry); res['Nmax_wet'] = (float(N[X].max()), int(ys[X][np.argmax(N[X])])); res['Nmin_dry'] = (float(N[~X].min()), int(ys[~X][np.argmin(N[~X])]))
    P('   TO THE LETTER: years with all forty days rain days after a rain day: %d of %d; with none of the forty a rain day after a dry day: %d of %d' % (res['n40wet'], r['n1'], res['n0dry'], r['n0']))
    P('   the most rain days in the forty after a rain day: %d (%d); the fewest after a dry day: %d (%d); the longest unbroken run of rain days from the day after a rain day: %d (%d); of dry days from the day after a dry day: %d (%d); the runs are counted in %d years (those with eighty days after the start day on record)' % (res['Nmax_wet'] + res['Nmin_dry'] + res['maxwetrun'] + res['maxdryrun'] + (len(rr),)))
    return res

SEAS = {'winter': (12, 1, 2), 'spring': (3, 4, 5), 'summer': (6, 7, 8), 'autumn': (9, 10, 11)}
def year_round(R, out, thr=0.2, seed=715):
    P = out.append; flag = np.where(np.isnan(R['rain']), np.nan, (R['rain'] >= thr - 1e-9).astype(float))
    ys, X, N, N2 = all_days(flag); S = stretch(ys); Dd = D_days(X, N, S); D2 = D_days(X, N2, S); july = [k for k, (m, d) in enumerate(DAYS) if m == 7]; k15 = DAYS.index((7, 15))
    order = sorted(july, key=lambda k: -Dd[k]); rank = order.index(k15) + 1
    P('   every start day of July (D within the stretches): from %+.2f to %+.2f, the middle one %+.2f; the 15th has %+.2f and is number %d of 31 from the top; days of July with D above nought: %d of 31' % (Dd[july].min(), Dd[july].max(), np.median(Dd[july]), Dd[k15], rank, int(np.sum(Dd[july] > 0))))
    ks = {s: [k for k, (m, d) in enumerate(DAYS) if m in ms] for s, ms in SEAS.items()}; ks['July'] = july
    rng = np.random.default_rng(seed); dr = {s: ([], []) for s in ks}; dsw = ([], [])
    for _ in range(DRAWS):
        w = draw_years(rng, S); a = D_days(X, N, S, w); b = D_days(X, N2, S, w)
        for s in ks: dr[s][0].append(np.nanmean(a[ks[s]])); dr[s][1].append(np.nanmean(b[ks[s]]))
        dsw[0].append(np.nanmean(a[ks['summer']]) - np.nanmean(a[ks['winter']])); dsw[1].append(np.nanmean(b[ks['summer']]) - np.nanmean(b[ks['winter']]))
    def rng_of(v, draws):
        q = np.percentile(draws, [2.5, 16, 84, 97.5]); return dict(D=float(v), half=float((q[2] - q[1]) / 2), lo95=float(q[0]), hi95=float(q[3]), clear=bool(q[0] > 0 or q[3] < 0))
    res = dict(rank=rank, d15=float(Dd[k15]), julypos=int(np.sum(Dd[july] > 0)), whole={}, late={})
    for s in ('July', 'summer', 'autumn', 'winter', 'spring'):
        res['whole'][s] = rng_of(np.nanmean(Dd[ks[s]]), dr[s][0]); res['late'][s] = rng_of(np.nanmean(D2[ks[s]]), dr[s][1]); a, b = res['whole'][s], res['late'][s]
        P('   the mean of D over the start days of %-7s the forty days %+.2f, give or take %.2f (the draws\' middle 95 in 100: %+.2f to %+.2f); days 11 to 40 alone %+.2f, give or take %.2f (%+.2f to %+.2f; %s)' % (s + ':', a['D'], a['half'], a['lo95'], a['hi95'], b['D'], b['half'], b['lo95'], b['hi95'], 'CLEAR of nought' if b['clear'] else 'not clear of nought'))
    res['sw'] = rng_of(res['whole']['summer']['D'] - res['whole']['winter']['D'], dsw[0]); res['sw2'] = rng_of(res['late']['summer']['D'] - res['late']['winter']['D'], dsw[1])
    P('   summer less winter: the forty days %+.2f, give or take %.2f (%+.2f to %+.2f); days 11 to 40 alone %+.2f, give or take %.2f (%+.2f to %+.2f)' % (res['sw']['D'], res['sw']['half'], res['sw']['lo95'], res['sw']['hi95'], res['sw2']['D'], res['sw2']['half'], res['sw2']['lo95'], res['sw2']['hi95']))
    return res

def candlemas(R, out, seed=2):
    P = out.append; ys, sun, rain, TB, F = candle(R); res = {}; T = TB.mean(1)
    A = anomaly(T, ys); AF = anomaly(F, ys); AB = np.column_stack([anomaly(TB[:, k], ys) for k in range(4)]); AL = anomaly(TB[:, 1:].mean(1), ys)
    hs = ~np.isnan(sun); lo, hi = np.percentile(sun[hs], [100 / 3, 200 / 3]); bright = hs & (sun >= hi) & (sun > lo); dull = hs & (sun <= lo) & (sun < hi); use = bright | dull
    P('   2 February with sunshine on record: %d years (%d to %d), %d of them with no sun; DULL: %.1f hours or less (%d years); BRIGHT: %.1f hours or more (%d years)' % (int(hs.sum()), ys[hs].min(), ys[hs].max(), int(np.sum(sun[hs] <= 0)), lo, int(dull.sum()), hi, int(bright.sum())))
    r = diffw(bright[use], A[use], ys[use], seed, within=False); res['T'] = r
    if r is None: P('   no figure: a group has fewer than two years')
    else:
        P('   the forty days after (to 13 or 14 March), mean temperature against the neighbouring years: after a bright day %+.2f, after a dull day %+.2f; BRIGHT LESS DULL: %s (plain standard error %.2f)' % (A[bright].mean(), A[dull].mean(), tell(r, ' degrees'), r['se']))
        bl = [diffw(bright[use], AB[use, k], ys[use], seed + 1 + k, within=False) for k in range(4)]; res['blocks'] = bl
        P('   by tens of days: ' + '; '.join('days %d to %d: %+.2f, give or take %.2f%s' % (10 * k + 1, 10 * k + 10, b['D'], b['half'], ' (clear)' if b['clear'] else '') for k, b in enumerate(bl)))
        rl = diffw(bright[use], AL[use], ys[use], seed + 5, within=False); res['late'] = rl; P('   days 11 to 40 alone: ' + tell(rl, ' degrees'))
        rf = diffw(bright[use], AF[use], ys[use], seed + 7, within=False); res['F'] = rf; P('   days of air frost in the forty, against the neighbouring years: bright less dull ' + tell(rf, ' days'))
    hr = ~np.isnan(rain); dry = hr & (rain < 0.2 - 1e-9); rr = diffw(dry[hr], A[hr], ys[hr], seed + 9, within=False); res['dry'] = rr
    P('   the whole rain record (%d years, %d to %d): a dry 2 February (%d years) less a rain day (%d): %s' % (int(hr.sum()), ys[hr].min(), ys[hr].max(), rr['n1'], rr['n0'], tell(rr, ' degrees')))
    bl2 = [diffw(dry[hr], AB[hr, k], ys[hr], seed + 11 + k, within=False) for k in range(4)]; res['dryblocks'] = bl2
    P('   by tens of days: ' + '; '.join('days %d to %d: %+.2f, give or take %.2f%s' % (10 * k + 1, 10 * k + 10, b['D'], b['half'], ' (clear)' if b['clear'] else '') for k, b in enumerate(bl2)))
    rl2 = diffw(dry[hr], AL[hr], ys[hr], seed + 16, within=False); res['drylate'] = rl2; P('   days 11 to 40 alone: ' + tell(rl2, ' degrees'))
    return res

def lines(S, S1, SO, YR, C, out):
    def line(tag, held, text): out.append('   %-3s %s   %s' % (tag, 'NOT JUDGED' if held is None else ('HOLDS' if held else 'FAILS'), text))
    line('A1', S['n40wet'] == 0, 'never forty rain days after a rainy St Swithin: %d such years' % S['n40wet'])
    line('A2', S['n0dry'] == 0, 'never forty dry days after a dry St Swithin: %d such years' % S['n0dry'])
    line('A3', S['maxwetrun'][0] < 15 and S['maxdryrun'][0] < 30, 'the longest run of rain days from the day after a rainy one %d (asked: under 15); of dry days after a dry one %d (asked: under 30)' % (S['maxwetrun'][0], S['maxdryrun'][0]))
    D = S['D']; line('B1', D['D'] > 0, 'D of the 15th is above nought: %+.2f' % D['D'])
    line('B2', D['clear'] and D['D'] > 0, 'and clear of nought: %+.2f, the deals\' middle 95 in 100 %+.2f to %+.2f' % (D['D'], D['lo95'], D['hi95']))
    line('B3', 0.5 <= D['D'] <= 3.5, 'D of the 15th between +0.5 and +3.5 rain days in forty: %+.2f' % D['D'])
    line('B4', S1['D']['D'] > 0, 'the same with 1.0 mm for a rain day: D above nought: %+.2f, give or take %.2f' % (S1['D']['D'], S1['D']['half']))
    b = [x['D'] for x in S['blocks']]; line('B5', b[0] > 0.5 * D['D'] and D['D'] > 0, 'D of the 15th is above nought and more than half of it lies in the first ten days: %+.2f of %+.2f' % (b[0], D['D']))
    line('B6', not S['blocks'][3]['clear'], 'days 31 to 40 after the 15th, taken alone, are not clear of nought: %+.2f, give or take %.2f' % (S['blocks'][3]['D'], S['blocks'][3]['half']))
    line('B7', YR['rank'] > 3, 'the 15th is not among the three largest of July\'s 31 start days: number %d' % YR['rank'])
    line('B8', YR['julypos'] >= 24, 'D is above nought for at least 24 of July\'s 31 start days: %d' % YR['julypos'])
    line('B9', YR['sw']['D'] > 0, 'the mean D of summer\'s start days is larger than winter\'s (the forty days): summer less winter %+.2f (the draws\' middle 95 in 100 %+.2f to %+.2f)' % (YR['sw']['D'], YR['sw']['lo95'], YR['sw']['hi95']))
    line('B10', SO['D']['D'] > 0, 'the old-style day (26 July): D above nought: %+.2f, give or take %.2f' % (SO['D']['D'], SO['D']['half']))
    ls = YR['late']['summer']; line('B11', ls['clear'] and ls['D'] > 0, 'SUMMER LEANS: the mean over summer\'s start days of D on days 11 to 40 is above nought and clear of it: %+.2f (the draws\' middle 95 in 100 %+.2f to %+.2f)' % (ls['D'], ls['lo95'], ls['hi95']))
    line('B12', 0.3 <= ls['D'] <= 1.3, 'and lies between +0.3 and +1.3 rain days in thirty: %+.2f' % ls['D'])
    lw = YR['late']['winter']; line('B13', lw['clear'] and lw['D'] > 0, 'the same for winter\'s start days is above nought and clear of it: %+.2f (%+.2f to %+.2f)' % (lw['D'], lw['lo95'], lw['hi95']))
    T = C.get('T'); F = C.get('F')
    line('C1', None if T is None else T['D'] < 0, 'after a bright Candlemas the forty days are colder than after a dull one: ' + ('no figure' if T is None else 'bright less dull %+.2f degrees' % T['D']))
    line('C2', None if T is None else (T['clear'] and T['D'] < 0), 'and clear of nought: ' + ('no figure' if T is None else '%+.2f, the deals\' middle 95 in 100 %+.2f to %+.2f' % (T['D'], T['lo95'], T['hi95'])))
    line('C3', None if F is None else F['D'] > 0, 'more days of air frost (against the neighbouring years) after a bright one: ' + ('no figure' if F is None else '%+.2f days, give or take %.2f' % (F['D'], F['half'])))
    line('C4', C['dry']['D'] < 0, 'the whole rain record: colder after a dry 2 February than after a rain day: %+.2f degrees' % C['dry']['D'])
    line('C5', C['dry']['clear'] and C['dry']['D'] < 0, 'and clear of nought: %+.2f, the deals\' middle 95 in 100 %+.2f to %+.2f' % (C['dry']['D'], C['dry']['lo95'], C['dry']['hi95']))
    db = [x['D'] for x in C['dryblocks']]; line('C6', db[0] < 0 and abs(db[3]) < abs(db[0]), 'what a dry 2 February tells fades: days 1 to 10 are below nought (%+.2f) and days 31 to 40 nearer nought (%+.2f)' % (db[0], db[3]))

def report(R, out):
    P = out.append
    P('ST SWITHIN, 15 July'); S = swithin(R, out)
    P('  with 1.0 mm or more for a rain day:'); S1 = swithin(R, out, thr=1.0, seed=115, full=False)
    P('  the old-style day, 26 July (the 15th of July of the calendar in which the saying grew up):'); SO = swithin(R, out, d=26, seed=126, full=False)
    P('  every start day of the year:'); YR = year_round(R, out)
    P('CANDLEMAS, 2 February'); C = candlemas(R, out)
    P('THE LINES OF THE SHEET:'); lines(S, S1, SO, YR, C, out)
    return S, S1, SO, YR, C

def made_up(rng, tie=0.0, lean=0.0, step=0.0, cold=0.0, sunless=0.2):
    """a made-up record of the same length.  Rain days: each calendar day's chance (a third in summer, more in winter); with tie, a day is tied to the day before (a chain whose long-run chance is unchanged); with lean, each year's summer has a chance of its own (whole summers lean); with step, the first 60 years' chance is lower by step and the rest higher.  Temperature: a daily wander about a yearly wave; with cold, the ten days after a sunny 2 February are colder by that much.  Sunshine on 2 February only: none in the share `sunless` of years."""
    R = dict(rain=np.zeros(ND), tmean=np.zeros(ND), frost=np.zeros(ND), sun=np.full(ND, np.nan)); t = 0.0; wet = False
    for y in range(Y0, Y1 + 1):
        s = rng.normal(0, lean) if lean else 0.0; i0 = idx(y, 1, 1); n = (dt.date(y, 12, 31) - dt.date(y, 1, 1)).days + 1; sunny = False; st = (-step if y < Y0 + 60 else step)
        for k in range(n):
            doy = k / 365.25; p = 0.42 + 0.08 * math.cos(2 * math.pi * doy) + st; summer = 150 <= k <= 250
            p = min(0.95, max(0.02, p + (s if summer else 0.0))); pp = p + tie * (1 - p) if wet else p - tie * p
            wet = rng.random() < pp; R['rain'][i0 + k] = 2.0 if wet else 0.0
            t = 0.8 * t + rng.normal(0, 1.8); base = 10.5 - 6.5 * math.cos(2 * math.pi * (doy - 0.05))
            if k == 32: R['sun'][i0 + k] = 0.0 if rng.random() < sunless else abs(rng.normal(2.5, 2.0)) + 0.1; sunny = R['sun'][i0 + k] > 3.0
            else: R['sun'][i0 + k] = 0.0
            extra = -cold if (sunny and 33 <= k <= 42) else 0.0
            R['tmean'][i0 + k] = base + t + extra; R['frost'][i0 + k] = 1.0 if R['tmean'][i0 + k] < 1.0 else 0.0
    return R

def check():
    out = []; P = out.append; ok = True; rng = np.random.default_rng(1853); global DEALS, DRAWS
    keep = (DEALS, DRAWS); DEALS, DRAWS = 500, 100
    def many(n, **kw):
        ds, late, cl, hw, pl = [], [], 0, [], []
        for _ in range(n):
            o = []; S = swithin(made_up(rng, **kw), o, full=False); ds.append(S['D']['D']); late.append(S['late']['D']); cl += S['D']['clear']; hw.append(S['D']['half']); pl.append(S['D']['plain'])
        return np.array(ds), np.array(late), cl, np.mean(hw), np.array(pl)
    ds, late, cl, hw, pl = many(40)
    P('1. A day tells nothing of the next (40 made-up records of %d years, 500 deals each): D mean %+.2f, spread %.2f, the printed give or take %.2f; called clear in %d of 40 (two would be right); days 11 to 40: mean %+.2f' % (Y1 - Y0 + 1, ds.mean(), ds.std(), hw, cl, late.mean())); ok &= abs(ds.mean()) < 0.25 and 0.75 < ds.std() / hw < 1.3 and cl <= 6
    ds, late, cl, hw, pl = many(20, tie=0.3)
    P('2. Days tied to the day before by 0.3 and nothing else (20 records): D mean %+.2f (reasoning asks +0.43); days 11 to 40: mean %+.2f (asks nought)' % (ds.mean(), late.mean())); ok &= 0.15 < ds.mean() < 0.75 and abs(late.mean()) < 0.3
    ds, late, cl, hw, pl = many(20, step=0.08)
    P('3. Decades that differ (the chance of rain 0.08 lower in the first 60 years, 0.08 higher after) and nothing else (20 records): the plain D mean %+.2f; D within the stretches mean %+.2f (asks nought)' % (pl.mean(), ds.mean())); ok &= pl.mean() > 0.6 and abs(ds.mean()) < 0.35
    ds, late, cl, hw, pl = many(20, lean=0.10)
    exp = 40 * 0.10 ** 2 / (0.342 * 0.658); P('4. Whole summers lean (each summer\'s chance moved by a draw of spread 0.10; 20 records): D mean %+.2f (asks about %+.2f); days 11 to 40: mean %+.2f (asks about %+.2f); D called clear in %d of 20' % (ds.mean(), exp, late.mean(), 0.75 * exp, cl)); ok &= abs(ds.mean() - exp) < 0.6 and abs(late.mean() - 0.75 * exp) < 0.5 and cl >= 8
    d1, dl, nj = [], [], 0
    for _ in range(12):
        o = []; C = candlemas(made_up(rng, cold=1.0), o); d1.append(C['blocks'][0]['D']); dl.append(C['late']['D'])
    P('5. The ten days after a sunny 2 February a degree colder (12 records): bright less dull over days 1 to 10: mean %+.2f (asks about -1 times the share of the bright that are "sunny"); over days 11 to 40: mean %+.2f (asks nought)' % (np.mean(d1), np.mean(dl))); ok &= -1.3 < np.mean(d1) < -0.5 and abs(np.mean(dl)) < 0.3
    for share in (0.45, 0.8):
        o = []; C = candlemas(made_up(rng, sunless=share), o); o2 = []; S = swithin(made_up(rng), o2); YRfake = dict(rank=5, julypos=20, sw=dict(D=0.1, lo95=-0.1, hi95=0.3), late=dict(summer=dict(D=0.1, lo95=-0.1, hi95=0.3, clear=False), winter=dict(D=0.1, lo95=-0.1, hi95=0.3, clear=False)))
        o3 = []; lines(S, S, S, YRfake, C, o3); c1 = [l for l in o3 if l.strip().startswith('C1')][0]
        P('6. %d in 100 of the 2nd Februaries sunless: %s | line C1 prints: %s' % (round(100 * share), o[0].strip()[:150], ' '.join(c1.split()[:3]))); ok &= ('NOT JUDGED' in c1) == (C['T'] is None)
    DRAWS = 40; o = []; report(made_up(rng, tie=0.3, lean=0.05), o); P('7. The whole report runs on a made-up record (its figures are of the made-up record and are not printed here): %d lines' % len(o)); ok &= len(o) > 40
    DEALS, DRAWS = keep
    P('check %s' % ('passed' if ok else 'FAILED')); open(HH + 'out/check.out', 'w').write('\n'.join(out) + '\n'); print('\n'.join(out)); return ok

def count():
    R = load(); out = []; P = out.append
    flag = np.where(np.isnan(R['rain']), np.nan, 1.0); ys, X, B = table(flag, 7, 15); P('15 July with the day and the forty after it on record: %d years (%d to %d); in the six stretches: %s' % (len(ys), ys.min(), ys.max(), ' '.join(str(int(np.sum(stretch(ys) == s))) for s in range(NS))))
    P('the stretches begin in: ' + ' '.join(str(int(math.ceil(e))) for e in EDGES[:-1]))
    ys2 = table(flag, 7, 26)[0]; P('26 July: %d years' % len(ys2)); P('with eighty days after 15 July on record (the runs): %d years' % len(runs(flag, 7, 15)))
    ysa, Xa, Na, N2a = all_days(flag); P('every start day: years on record from %d to %d' % (int(np.nanmin(np.sum(~np.isnan(Xa), 0))), int(np.nanmax(np.sum(~np.isnan(Xa), 0)))))
    yc, sun, rain, TB, F = candle(R); P('2 February with the forty days\' temperature on record: %d years (%d to %d); with the day\'s sunshine: %d (%d to %d); with the day\'s rain: %d' % (len(yc), yc.min(), yc.max(), int(np.sum(~np.isnan(sun))), yc[~np.isnan(sun)].min(), yc[~np.isnan(sun)].max(), int(np.sum(~np.isnan(rain)))))
    open(HH + 'out/count.out', 'w').write('\n'.join(out) + '\n'); print('\n'.join(out))

def sealed():
    f = HH + 'sheet/SHA256SUMS'
    if not (os.path.exists(f) and os.path.exists(HH + 'sheet/SEALED')): return False
    for line in open(f):
        h, p = line.split(None, 1); p = p.strip(); p = p if p.startswith('/') else os.path.join(HH, p)
        if not os.path.exists(p) or hashlib.sha256(open(p, 'rb').read()).hexdigest() != h: print('changed since the seal:', p); return False
    return True

def real():
    assert sealed(), 'the seal does not hold: no reckoning on the record'
    R = load(); out = ['TWO SAYINGS OF THE CALENDAR AT OXFORD, %d TO %d: THE REAL RUN (sealed %s)' % (Y0, Y1, open(HH + 'sheet/SEALED').read().strip())]
    report(R, out); open(HH + 'out/run.out', 'w').write('\n'.join(out) + '\n'); print('\n'.join(out))

if __name__ == '__main__':
    if sys.argv[1:] == ['check']: sys.exit(0 if check() else 1)
    elif sys.argv[1:] == ['count']: count()
    elif sys.argv[1:] == ['real']: real()
    else: sys.exit(__doc__)
