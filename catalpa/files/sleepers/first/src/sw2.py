#!/usr/bin/env python3
"""sw2.py: the St Swithin question asked again elsewhere, and the German saying of the Seven Sleepers (Siebenschlaefer, 27 June), on the
daily records of the 31 stations of the German weather service (DWD, open data, "KL" daily, historical) whose entry in the station list
begins by 1900 and which still run.  Years 1882 to 2025.  A WET DAY is a day with 1.0 mm or more (0.1 mm told beside).

 THE LEAN (the line that failed narrowly at Oxford).  For a station, a start day and a year: X = was the start day a wet day; N2 = the
   number of wet days on days 11 to 40 after it (N = on days 1 to 40).  D = the mean of N2 in the years with X less the mean in the years
   without, RECKONED WITHIN STRETCHES OF 29 YEARS (from 1882, 1911, 1940, 1969, 1998) and averaged (each stretch weighted by
   n1 n0 / (n1 + n0)).  A station's figure is the mean of D over the start days of a season (summer: June to August); the POOLED figure is
   the mean of the stations' figures.  RANGE: the years are drawn again with replacement within each stretch, THE SAME DRAW FOR EVERY
   STATION (the stations share their summers, so their figures are not so many separate witnesses); 400 draws; "give or take" = half the
   middle 68 in 100 of the draws; "clear of nought" = the middle 95 in 100 does not hold nought.
   Told beside: the same with stretches of ten years (a step in a station's way of measuring inside a long stretch makes a false lean;
   short stretches leave it less room), for winter's start days, with 0.1 mm, for the stations south of 50 N and north of 52.5 N, and
   with each station left out in turn.  Seeds: 2026 for the draws, 2027 and 2028 for the deals (rain, warmth; 2029 and 2031 with ten-year classes), 2035 for the differences.
 THE SEVEN SLEEPERS, as the weather services tell it (the period, not the day; a hit rate).  For a station and a year: E = the PERIOD of
   eleven days from 27 June to 7 July, A = the 49 days that follow (8 July to 25 August).  RAIN: a period is WET or DRY as its count of wet
   days (ties broken by its rain in mm) lies above or below the middle value of the same station's years in the same stretch of 29 years
   (a year at the middle value is left out).  WARMTH: the period's mean of the daily mean temperature, less the mean of the same period
   in the station's other years within 15 years either side, classed WARM or COOL in the same way.  A HIT is a year whose A has the class
   of its E.  A station's hit rate is hits / years classed; a group's is the mean of its stations'.  Chance gives 50 in 100.
   RANGE: the years' E-classes are dealt again among the years of each stretch, THE SAME DEAL FOR EVERY STATION; 2,000 deals; give or
   take = half the middle 68 in 100 of the deals; "clear of chance" = the rate lies outside the deals' middle 95 in 100.
   Told beside: the same with ten days left out after the period (A = 18 July to 25 August), so that a spell that straddles the
   period's end has no part; the same with the classes taken within stretches of ten years; the place of the Seven Sleepers' period
   among the 61 placings of an eleven-day period that begin on 1 June to 31 July, each with the 49 days after it; and five DIFFERENCES
   of hit rates over all stations (warmth less rain; the 49 days less ten days left out; classes within 29 years less within ten), each
   with a range of its own: the years drawn again within the stretches of 29 years, one draw for all stations and for both rates.

usage: sw2.py check    made-up records: no memory; spells; summers that lean together; a step in the measuring; years wanting; warmth with
                       a trend and with a planted persistence; how often the ranges are right.  The figures and ranges must come back.
       sw2.py pilot    the same sums on the Oxford record (already seen: the study before this one), to price the lines from something measured
       sw2.py count    the stations: years each line has; no figure of rain or warmth is printed
       sw2.py real     the German records (refuses unless the sheet is sealed)"""
import os, sys, re, math, zipfile, hashlib, datetime as dt
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '1'
sys.dont_write_bytecode = True
import numpy as np
H = os.path.expanduser; HH = H('~/swithin2/'); ZIPS = HH + 'data/dwd/zips/'; LIST = HH + 'data/dwd/stations.txt'
Y0, Y1 = 1882, 2025; NY = Y1 - Y0 + 1; YS = np.arange(Y0, Y1 + 1); L = 40; DRAWS = 400; DEALS = 2000; PLEN, ALEN, GAP = 11, 49, 10; SPAN = 15
D0 = dt.date(Y0, 1, 1).toordinal(); ND = dt.date(Y1, 12, 31).toordinal() - D0 + 1
idx = lambda y, m, d: dt.date(y, m, d).toordinal() - D0
DAYS = [(m, d) for m in range(1, 13) for d in range(1, [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31][m - 1] + 1)]
IDX = np.array([[idx(int(y), m, d) for (m, d) in DAYS] for y in YS])
E29 = np.array([1882, 1911, 1940, 1969, 1998, 2026]); E10 = np.array(list(range(1882, 2013, 10)) + [2026])
def stretch(edges): return np.searchsorted(edges, YS, side='right') - 1, len(edges) - 1
SUMMER = np.array([k for k, (m, d) in enumerate(DAYS) if m in (6, 7, 8)]); WINTER = np.array([k for k, (m, d) in enumerate(DAYS) if m in (12, 1, 2)])
SOUTH, NORTH = 50.0, 52.5
wet = lambda rain, thr: np.where(np.isnan(rain), np.nan, (rain >= thr - 1e-9).astype(float))

# ---------------- the records ----------------
def stations():
    """the station list: id -> (name, latitude, longitude, height, first day, last day)"""
    out = {}
    for line in open(LIST, encoding='latin-1').read().split('\n')[2:]:
        m = re.match(r'^(\d{5}) (\d{8}) (\d{8})\s+(-?\d+)\s+(-?[\d.]+)\s+(-?[\d.]+)\s+(.*)$', line)
        if m: out[m.group(1)] = (re.split(r'\s{2,}', m.group(7).strip())[0], float(m.group(5)), float(m.group(6)), int(m.group(4)), m.group(2), m.group(3))
    return out
def chosen():
    """the rule of the sheet: the list's entry begins on or before 1 January 1900 and ends in December 2026 (the station still runs)"""
    st = stations(); return sorted(s for s, v in st.items() if v[4] <= '19000101' and v[5] >= '20261201'), st
def load_dwd(sid, zips=ZIPS):
    """rain (RSK, mm) and daily mean temperature (TMK) of one station as arrays over the days of 1882 to 2025; NaN where the file has -999 or no line"""
    fn = [f for f in os.listdir(zips) if f.startswith('tageswerte_KL_%s_' % sid)]; assert len(fn) == 1, (sid, fn)
    z = zipfile.ZipFile(zips + fn[0]); prod = [n for n in z.namelist() if n.startswith('produkt_klima_tag')]; assert len(prod) == 1
    rain = np.full(ND, np.nan); tmk = np.full(ND, np.nan)
    with z.open(prod[0]) as f:
        head = [c.strip() for c in f.readline().decode('latin-1').split(';')]; cd, cr, ct = head.index('MESS_DATUM'), head.index('RSK'), head.index('TMK')
        for raw in f:
            p = raw.decode('latin-1').split(';')
            if len(p) <= max(cr, ct): continue
            ds = p[cd].strip(); y = int(ds[:4])
            if y < Y0 or y > Y1: continue
            i = idx(y, int(ds[4:6]), int(ds[6:8])); r = float(p[cr]); t = float(p[ct])
            if r > -900: rain[i] = r
            if t > -900: tmk[i] = t
    return rain, tmk
def load_all():
    ids, st = chosen(); cache = HH + 'data/cache.npz'
    if os.path.exists(cache):
        c = np.load(cache)
        if list(c['ids']) == ids: return ids, st, c['rain'], c['tmk']
    R = np.empty((len(ids), ND)); T = np.empty((len(ids), ND))
    for k, s in enumerate(ids): R[k], T[k] = load_dwd(s)
    np.savez_compressed(cache, ids=np.array(ids), rain=R, tmk=T); return ids, st, R, T
def load_oxford():
    import csv
    rows = list(csv.reader(open(H('~/drouth/data/oxford_daily.csv'), encoding='utf-8-sig', errors='replace'))); h = [c.strip() for c in rows[0]]
    col = lambda name: next(i for i, c in enumerate(h) if c.startswith(name)); cy, cm, cd, ct, cr = col('YYYY'), col('MM'), col('DD'), col('Daily Tmean'), col('Rainfall mm 1 dpl no traces')
    rain = np.full(ND, np.nan); tmk = np.full(ND, np.nan); f = lambda x: float(x) if x.strip() not in ('', '-') else np.nan
    for r in rows[1:]:
        try: y, m, d = int(r[cy]), int(r[cm]), int(r[cd])
        except ValueError: continue
        if Y0 <= y <= Y1: i = idx(y, m, d); rain[i] = f(r[cr]); tmk[i] = f(r[ct])
    return rain, tmk

# ---------------- the lean ----------------
def tables(flag, cols, L=L):
    """for every year and each start day of cols: X (the start day's flag), N (flagged days among days 1 to L after it), N2 (among days 11 to L); NaN where a day of the window is wanting"""
    C = np.concatenate([[0.0], np.cumsum(np.nan_to_num(flag))]); M = np.concatenate([[0], np.cumsum(np.isnan(flag))]); I = IDX[:, cols]
    ok = I + L < ND; Ic = np.minimum(I, ND - 1 - L); ok &= (M[Ic + L + 1] - M[Ic]) == 0
    return np.where(ok, flag[Ic], np.nan), np.where(ok, C[Ic + L + 1] - C[Ic + 1], np.nan), np.where(ok, C[Ic + L + 1] - C[Ic + 11], np.nan)
def D_days(X, N, S, NS, wy=None):
    """D within the stretches for every start day at once (as in the program of the study before this one); wy = how often each year is taken"""
    ok = ~np.isnan(X); w = np.ones(X.shape[0]) if wy is None else wy; x = np.where(ok, X, 0.0); n = np.where(ok, N, 0.0); num = np.zeros(X.shape[1]); den = np.zeros(X.shape[1])
    for s in range(NS):
        k = S == s; W = (w[k])[:, None] * ok[k]; s1 = (W * x[k]).sum(0); s0 = (W * (1 - x[k])).sum(0)
        with np.errstate(invalid='ignore', divide='ignore'):
            d = (W * x[k] * n[k]).sum(0) / s1 - (W * (1 - x[k]) * n[k]).sum(0) / s0; ww = s1 * s0 / (s1 + s0)
        good = (s1 > 0) & (s0 > 0); num += np.where(good, ww * d, 0.0); den += np.where(good, ww, 0.0)
    with np.errstate(invalid='ignore', divide='ignore'): return num / den
def draw_years(rng, S, NS):
    w = np.zeros(len(S))
    for s in range(NS):
        g = np.where(S == s)[0]; w[g] = np.bincount(rng.integers(0, len(g), len(g)), minlength=len(g))
    return w
def lean(TAB, edges, draws, seed, joint=True):
    """TAB: for each station (X, N, N2) over a season's start days.  Returns the stations' figures [station, (whole, late)] and the same under draws of the years (joint: one draw for all stations)"""
    S, NS = stretch(edges)
    def figs(ws):
        out = np.empty((len(TAB), 2))
        for s, (X, N, N2) in enumerate(TAB):
            with np.errstate(invalid='ignore'): out[s, 0] = np.nanmean(D_days(X, N, S, NS, ws[s])); out[s, 1] = np.nanmean(D_days(X, N2, S, NS, ws[s]))
        return out
    base = figs([None] * len(TAB)); rng = np.random.default_rng(seed); dr = np.empty((draws, len(TAB), 2))
    for k in range(draws):
        if joint: w = draw_years(rng, S, NS); ws = [w] * len(TAB)
        else: ws = [draw_years(rng, S, NS) for _ in TAB]
        dr[k] = figs(ws)
    return base, dr
def rng_of(v, d):
    q = np.percentile(d, [2.5, 16, 84, 97.5]); return dict(v=float(v), half=float((q[2] - q[1]) / 2), lo=float(q[0]), hi=float(q[3]), clear=bool(q[0] > 0 or q[3] < 0))
def tellr(r, unit=''): return '%+.3f%s, give or take %.3f (the draws\' middle 95 in 100: %+.3f to %+.3f; %s)' % (r['v'], unit, r['half'], r['lo'], r['hi'], 'CLEAR of nought' if r['clear'] else 'not clear of nought')

# ---------------- the Seven Sleepers ----------------
def wsum(a, start, n):
    """the sum of a over the n days from each start; NaN where a day is wanting"""
    C = np.concatenate([[0.0], np.cumsum(np.nan_to_num(a))]); M = np.concatenate([[0], np.cumsum(np.isnan(a))]); ok = start + n <= ND; s = np.minimum(start, ND - n)
    return np.where(ok & ((M[s + n] - M[s]) == 0), C[s + n] - C[s], np.nan)
def anomaly(v, span=SPAN):
    out = np.full(len(v), np.nan); good = ~np.isnan(v)
    for k in np.where(good)[0]:
        sel = good & (np.abs(YS - YS[k]) <= span) & (YS != YS[k])
        if sel.sum() >= 5: out[k] = v[k] - v[sel].mean()
    return out
def classes(key, S, NS):
    """+1 above, -1 below the middle value of the key among the years of its stretch; 0 at the middle value, where the key is wanting, or in a stretch with fewer than 8 years"""
    c = np.zeros(len(key), int)
    for s in range(NS):
        k = (S == s) & ~np.isnan(key)
        if k.sum() >= 8: c[k] = np.sign(key[k] - np.median(key[k])).astype(int)
    return c
def period_classes(rain, tmk, thr, m, d, gap=0, edges=E29):
    """for one station: the classes of the period of PLEN days from (m, d) and of the days after it (ALEN days, the first gap of them left out), by rain and by warmth"""
    S, NS = stretch(edges); i0 = np.array([idx(int(y), m, d) for y in YS]); fl = wet(rain, thr); a0 = i0 + PLEN + gap; an = ALEN - gap
    kE = wsum(fl, i0, PLEN) * 1000 + wsum(rain, i0, PLEN); kA = wsum(fl, a0, an) * 1000 + wsum(rain, a0, an)
    tE = anomaly(wsum(tmk, i0, PLEN) / PLEN); tA = anomaly(wsum(tmk, a0, an) / an)
    return classes(kE, S, NS), classes(kA, S, NS), classes(tE, S, NS), classes(tA, S, NS)
def rates(cE, cA):
    """each station's hit rate (rows: stations; columns: years); NaN with fewer than 30 years classed in both"""
    v = (cE != 0) & (cA != 0); n = v.sum(1); h = ((cE == cA) & v).sum(1)
    with np.errstate(invalid='ignore', divide='ignore'): return np.where(n >= 30, h / np.maximum(n, 1), np.nan), n
def deal(cE, cA, deals, seed, joint=True, edges=E29):
    """the stations' hit rates, and the same with the years' E-classes dealt again among the years of each stretch (joint: one deal for all stations)"""
    S, NS = stretch(edges); base, n = rates(cE, cA); rng = np.random.default_rng(seed); out = np.empty((deals, cE.shape[0])); groups = [np.where(S == s)[0] for s in range(NS)]
    def perm():
        p = np.arange(NY)
        for g in groups: p[g] = g[rng.permutation(len(g))]
        return p
    for k in range(deals):
        if joint: out[k] = rates(cE[:, perm()], cA)[0]
        else: out[k] = rates(np.array([row[perm()] for row in cE]), cA)[0]
    return base, n, out
def rate_draws(pairs, draws, seed):
    """the mean over the stations of the hit rate, for each pair (cE, cA) of class tables, with the years drawn again within the stretches of 29 years (one draw for all stations and all pairs)"""
    S, NS = stretch(E29); rng = np.random.default_rng(seed); out = np.empty((draws, len(pairs))); keep = [rates(cE, cA)[1] >= 30 for cE, cA in pairs]
    for k in range(draws):
        w = draw_years(rng, S, NS)
        for j, (cE, cA) in enumerate(pairs):
            v = ((cE != 0) & (cA != 0)) * w[None, :]; h = (cE == cA) * v
            with np.errstate(invalid='ignore', divide='ignore'): out[k, j] = np.nanmean((h.sum(1) / v.sum(1))[keep[j]])
    return out
def rate_of(base, dl, ix):
    with np.errstate(invalid='ignore'): v = float(np.nanmean(base[ix])); d = np.nanmean(dl[:, ix], axis=1)
    q = np.percentile(d, [2.5, 16, 84, 97.5]); return dict(v=v, half=float((q[2] - q[1]) / 2), lo=float(q[0]), hi=float(q[3]), clear=bool(v < q[0] or v > q[3]))
def tellh(r): return '%.1f in 100, give or take %.1f (chance alone, the deals\' middle 95 in 100: %.1f to %.1f; %s)' % (100 * r['v'], 100 * r['half'], 100 * r['lo'], 100 * r['hi'], 'CLEAR of chance' if r['clear'] else 'not clear of chance')
PLACES = [((dt.date(2001, 6, 1) + dt.timedelta(k)).month, (dt.date(2001, 6, 1) + dt.timedelta(k)).day) for k in range(61)]; K27 = PLACES.index((6, 27))
def placings(R, T, thr):
    """the group's hit rate (all stations given), by rain and by warmth, for each of the 61 placings of the period"""
    out = np.empty((61, 2))
    for k, (m, d) in enumerate(PLACES):
        cl = [period_classes(R[s], T[s], thr, m, d) for s in range(len(R))]
        with np.errstate(invalid='ignore'): out[k, 0] = np.nanmean(rates(np.array([c[0] for c in cl]), np.array([c[1] for c in cl]))[0]); out[k, 1] = np.nanmean(rates(np.array([c[2] for c in cl]), np.array([c[3] for c in cl]))[0])
    return out

# ---------------- the whole reckoning for a set of stations ----------------
def reckon(R, T, lat, names, out, thr=1.0, draws=DRAWS, deals=DEALS, seed=2026):
    P = out.append; ns = len(R); res = {}
    fl = [wet(R[s], thr) for s in range(ns)]; TS = [tables(f, SUMMER) for f in fl]; k77 = list(SUMMER).index(DAYS.index((7, 7)))
    n77 = np.array([int(np.sum(~np.isnan(t[0][:, k77]))) for t in TS]); used = np.where(n77 >= 60)[0]; res['used'] = used
    P('   stations given: %d; used (60 or more years with the start day 7 July and its forty days on record): %d%s' % (ns, len(used), '' if len(used) == ns else '; LEFT OUT: ' + ', '.join(names[s] for s in range(ns) if s not in used)))
    south = np.array([k for k, s in enumerate(used) if lat[s] < SOUTH], int); north = np.array([k for k, s in enumerate(used) if lat[s] >= NORTH], int); res['south'], res['north'] = south, north
    P('   of the stations used: south of %.0f N: %d; north of %.1f N: %d' % (SOUTH, len(south), NORTH, len(north)))
    # the lean
    b, d = lean([TS[s] for s in used], E29, draws, seed); res['summer'] = (b, d)
    whole = rng_of(b[:, 0].mean(), d[:, :, 0].mean(1)); late = rng_of(b[:, 1].mean(), d[:, :, 1].mean(1)); early = rng_of((b[:, 0] - b[:, 1]).mean(), (d[:, :, 0] - d[:, :, 1]).mean(1)); res['whole'], res['late'], res['early'] = whole, late, early
    P('   THE LEAN, summer\'s start days, wet day %.1f mm, stretches of 29 years, pooled over the stations used:' % thr)
    P('     days 11 to 40: ' + tellr(late)); P('     days 1 to 40:  ' + tellr(whole)); P('     days 1 to 10:  ' + tellr(early))
    res['npos'] = int(np.sum(b[:, 1] > 0)); P('     stations with the figure of days 11 to 40 above nought: %d of %d; the stations\' figures from %+.3f to %+.3f, the middle one %+.3f' % (res['npos'], len(used), b[:, 1].min(), b[:, 1].max(), np.median(b[:, 1])))
    if len(used) > 2:      # each station left out in turn: the pooled figure and its verdict without it
        lo = [rng_of(np.delete(b[:, 1], k).mean(), np.delete(d[:, :, 1], k, axis=1).mean(1)) for k in range(len(used))]; vv = [r['v'] for r in lo]; res['loo'] = lo
        P('     each station left out in turn: the pooled figure of days 11 to 40 from %+.3f (without %s) to %+.3f (without %s); clear of nought in %d of the %d' % (min(vv), names[used[int(np.argmin(vv))]], max(vv), names[used[int(np.argmax(vv))]], sum(r['clear'] for r in lo), len(lo)))
    if len(south) and len(north):
        sn = rng_of(b[south, 1].mean() - b[north, 1].mean(), d[:, south, 1].mean(1) - d[:, north, 1].mean(1)); res['sn'] = sn
        P('     south %+.3f, north %+.3f; south less north: ' % (b[south, 1].mean(), b[north, 1].mean()) + tellr(sn))
    b10, _ = lean([TS[s] for s in used], E10, 0, seed); res['late10'] = float(b10[:, 1].mean()); P('     with stretches of ten years: days 11 to 40 %+.3f; days 1 to 40 %+.3f' % (b10[:, 1].mean(), b10[:, 0].mean()))
    TW = [tables(fl[s], WINTER) for s in used]; bw, dw = lean(TW, E29, draws, seed)        # the same seed: the same draws of the years as for summer
    wl = rng_of(bw[:, 1].mean(), dw[:, :, 1].mean(1)); sw_ = rng_of(b[:, 1].mean() - bw[:, 1].mean(), d[:, :, 1].mean(1) - dw[:, :, 1].mean(1)); res['winter'], res['sw'] = wl, sw_
    P('     winter\'s start days, days 11 to 40: ' + tellr(wl)); P('     summer less winter (days 11 to 40): ' + tellr(sw_))
    T01 = [tables(wet(R[s], 0.1), SUMMER) for s in used]; b01, d01 = lean(T01, E29, draws, seed); l01 = rng_of(b01[:, 1].mean(), d01[:, :, 1].mean(1)); res['late01'] = l01
    P('     with a wet day at 0.1 mm, days 11 to 40: ' + tellr(l01))
    # the Seven Sleepers
    hit = {}
    for tag, gap in (('adjacent', 0), ('gap', GAP)):
        cl = [period_classes(R[s], T[s], thr, 6, 27, gap) for s in used]
        hit[tag, 'rain'] = deal(np.array([c[0] for c in cl]), np.array([c[1] for c in cl]), deals, seed + 1); hit[tag, 'warm'] = deal(np.array([c[2] for c in cl]), np.array([c[3] for c in cl]), deals, seed + 2)
    res['hit'] = hit; allk = np.arange(len(used)); G = [('all', allk)] + ([('south', south), ('north', north)] if len(south) and len(north) else [])
    P('   THE SEVEN SLEEPERS: the period 27 June to 7 July and the 49 days after it; years classed, a station: %d to %d (rain), %d to %d (warmth)' % (hit['adjacent', 'rain'][1].min(), hit['adjacent', 'rain'][1].max(), hit['adjacent', 'warm'][1].min(), hit['adjacent', 'warm'][1].max()))
    for kind, word in (('rain', 'RAIN'), ('warm', 'WARMTH')):
        for tag, word2 in (('adjacent', 'the 49 days'), ('gap', 'ten days left out')):
            base, n, dl = hit[tag, kind]
            for g, ix in G:
                r = rate_of(base, dl, ix); res['h', kind, tag, g] = r; P('     %s, %s, %s stations: ' % (word, word2, g) + tellh(r))
            if len(G) == 3:
                dd = np.nanmean(dl[:, south], axis=1) - np.nanmean(dl[:, north], axis=1); v = float(np.nanmean(base[south]) - np.nanmean(base[north])); q = np.percentile(dd, [2.5, 97.5]); res['hsn', kind, tag] = v
                P('     %s, %s: south less north %+.1f in 100 (chance alone: %+.1f to %+.1f)' % (word, word2, 100 * v, 100 * q[0], 100 * q[1]))
    cl = [period_classes(R[s], T[s], thr, 6, 27, 0, E10) for s in used]      # the same with the classes taken within stretches of ten years (a step or a drift in the measuring inside a long stretch makes false hits)
    for kind, word, j in (('rain', 'RAIN', 0), ('warm', 'WARMTH', 2)):
        base, n, dl = deal(np.array([c[j] for c in cl]), np.array([c[j + 1] for c in cl]), deals, seed + 3 + j, edges=E10); r = rate_of(base, dl, allk); res['h10', kind] = r
        P('     %s, the 49 days, classes taken within stretches of ten years, all stations: ' % word + tellh(r))
    # differences of hit rates (all stations), each with a range of its own: the years drawn again, one draw for all stations and for both rates
    C = {}
    for tag, gap, edges in (('adj', 0, E29), ('gap', GAP, E29), ('ten', 0, E10)):
        cl = [period_classes(R[s], T[s], thr, 6, 27, gap, edges) for s in used]; C[tag, 'rain'] = (np.array([c[0] for c in cl]), np.array([c[1] for c in cl])); C[tag, 'warm'] = (np.array([c[2] for c in cl]), np.array([c[3] for c in cl]))
    keys = [('adj', 'rain'), ('adj', 'warm'), ('gap', 'rain'), ('gap', 'warm'), ('ten', 'rain'), ('ten', 'warm')]; rd = rate_draws([C[k] for k in keys], draws, seed + 9)
    with np.errstate(invalid='ignore'): bs = [float(np.nanmean(rates(*C[k])[0])) for k in keys]
    P('     DIFFERENCES of hit rates, all stations, each with its own range (the years drawn again, one draw for all stations and both rates):')
    for name, i, j in (('warmth less rain (the 49 days)', 1, 0), ('rain: the 49 days less ten days left out', 0, 2), ('warmth: the 49 days less ten days left out', 1, 3), ('rain: classes within 29 years less within ten', 0, 4), ('warmth: classes within 29 years less within ten', 1, 5)):
        q = np.percentile(rd[:, i] - rd[:, j], [2.5, 97.5]); v = bs[i] - bs[j]; res['diff', name] = (v, float(q[0]), float(q[1]))
        P('       %s: %+.1f in 100 (the draws\' middle 95 in 100: %+.1f to %+.1f; %s)' % (name, 100 * v, 100 * q[0], 100 * q[1], 'does not hold nought' if q[0] > 0 or q[1] < 0 else 'holds nought'))
    pl = placings(R[used], T[used], thr); res['pl'] = pl
    for j, word in ((0, 'RAIN'), (1, 'WARMTH')):
        rank = 1 + int(np.sum(pl[:, j] > pl[K27, j])); res['rank', j] = rank
        P('     %s: the 61 placings of the period (starting 1 June to 31 July), all stations: hit rates from %.1f to %.1f, the middle one %.1f; the Seven Sleepers\' placing has %.1f and is number %d of 61 from the top' % (word, 100 * pl[:, j].min(), 100 * pl[:, j].max(), 100 * np.median(pl[:, j]), 100 * pl[K27, j], rank))
    return res

# ---------------- made-up records ----------------
def made_up(rng, nst=8, p=0.30, r=0.30, sig=0.0, share=1.0, step=None, tpers=0.0, trend=0.0, split=False, wanting=()):
    """nst stations.  Wet days by a chain: chance p_y of the year, persistence r from day to day; p_y = p + sig * z, z = sqrt(share) * common + sqrt(1 - share) * own.
    step = (year, dp): the chance rises by dp from that year on (a change in the measuring).  split: the chance before 8 July and after it are drawn apart (the
    stations still share each), so that nothing ties the period to the days after.  Warmth: a yearly cycle, a trend per year from 1970, a year's own offset
    (sd tpers, shared like z), and day-to-day noise that remembers (0.8).  wanting: (station, year from, year to) left blank."""
    yr = np.array([dt.date.fromordinal(D0 + i).year for i in range(ND)]) - Y0; doy = np.array([dt.date.fromordinal(D0 + i).timetuple().tm_yday for i in range(ND)])
    def z(): return math.sqrt(share) * rng.standard_normal(NY)[None, :] + math.sqrt(1 - share) * rng.standard_normal((nst, NY))
    z1 = z(); z2 = z() if split else z1; late = (doy >= 189)[None, :]
    py = p + sig * np.where(late, z2[:, yr], z1[:, yr])
    if step: py = py + np.where(yr[None, :] + Y0 >= step[0], step[1], 0.0)
    py = np.clip(py, 0.02, 0.98); U = rng.random((nst, ND)); w = np.zeros((nst, ND)); prev = (U[:, 0] < py[:, 0]).astype(float); w[:, 0] = prev
    for t in range(1, ND): prev = (U[:, t] < py[:, t] + r * (prev - py[:, t])).astype(float); w[:, t] = prev
    rain = np.where(w > 0.5, 1.0 + np.round(rng.exponential(4.0, (nst, ND)), 1), np.where(rng.random((nst, ND)) < 0.15, np.round(rng.uniform(0.1, 0.9, (nst, ND)), 1), 0.0))
    off = tpers * z(); e = rng.standard_normal((nst, ND)) * 3.0 * math.sqrt(1 - 0.64); noise = np.zeros((nst, ND)); cur = rng.standard_normal(nst) * 3.0
    for t in range(ND): cur = 0.8 * cur + e[:, t]; noise[:, t] = cur
    tmk = 9.0 - 9.0 * np.cos(2 * math.pi * (doy - 20) / 365.25)[None, :] + trend * np.maximum(0, yr + Y0 - 1970)[None, :] + off[:, yr] + noise
    for s, a, b in wanting:
        k = (yr + Y0 >= a) & (yr + Y0 <= b); rain[s, k] = np.nan; tmk[s, k] = np.nan
    return rain, tmk
def truth_hit(rng, p, r, sig, gap, tpers, years=40000):
    """what the hit rates would be with endless years: the same chain and the same warmth for the 60 days from 27 June, classed at the middle value of all the years"""
    py = np.clip(p + sig * rng.standard_normal(years), 0.02, 0.98); n = PLEN + ALEN; U = rng.random((years, n)); w = np.zeros((years, n)); prev = (rng.random(years) < py).astype(float)
    for t in range(n): prev = (U[:, t] < py + r * (prev - py)).astype(float); w[:, t] = prev
    amt = np.where(w > 0.5, 1.0 + rng.exponential(4.0, (years, n)), 0.0); kE = w[:, :PLEN].sum(1) * 1000 + amt[:, :PLEN].sum(1); kA = w[:, PLEN + gap:].sum(1) * 1000 + amt[:, PLEN + gap:].sum(1)
    cur = rng.standard_normal(years) * 3.0; noise = np.zeros((years, n)); e = rng.standard_normal((years, n)) * 3.0 * 0.6
    for t in range(n): cur = 0.8 * cur + e[:, t]; noise[:, t] = cur
    tt = tpers * rng.standard_normal(years)[:, None] + noise; tE = tt[:, :PLEN].mean(1); tA = tt[:, PLEN + gap:].mean(1)
    return float(np.mean(np.sign(kE - np.median(kE)) == np.sign(kA - np.median(kA)))), float(np.mean(np.sign(tE - np.median(tE)) == np.sign(tA - np.median(tA))))

def check():
    out = []; P = out.append; rng = np.random.default_rng(31); lat8 = np.array([47.8, 48.5, 49.2, 50.5, 51.0, 52.6, 53.5, 54.0]); nm = ['made-up %d' % k for k in range(8)]
    P('sw2.py check: made-up records of 8 stations, 1882 to 2025 (a wet day in 30 of 100 days unless said)')
    P('1. NO MEMORY (each day by itself).  Expected: every lean figure near nought; every hit rate near 50.')
    R, T = made_up(rng, r=0.0); reckon(R, T, lat8, nm, out, draws=120, deals=400)
    P('2. SPELLS (a wet day makes the next likelier by 0.30; nothing longer).  Expected: days 1 to 10 near +%.3f, days 11 to 40 near nought; the rain hit rate a little above 50 with the 49 days (%.1f with endless years), near 50 with ten days left out (%.1f).' % (0.3 / 0.7, 100 * truth_hit(rng, 0.3, 0.3, 0.0, 0, 0.0)[0], 100 * truth_hit(rng, 0.3, 0.3, 0.0, GAP, 0.0)[0]))
    R, T = made_up(rng, r=0.3); reckon(R, T, lat8, nm, out, draws=120, deals=400)
    th0 = truth_hit(rng, 0.3, 0.3, 0.05, 0, 0.8); th1 = truth_hit(rng, 0.3, 0.3, 0.05, GAP, 0.8)
    P('3. SUMMERS THAT LEAN TOGETHER (each year\'s chance of a wet day its own, spread 0.05, the same at every station; spells as in 2; each year\'s warmth its own, spread 0.8 degree).  Expected: days 11 to 40 near +%.3f (30 x 0.05^2 / (0.3 x 0.7)); hit rates with endless years: rain %.1f (ten days left out %.1f), warmth %.1f (%.1f).' % (30 * 0.0025 / 0.21, 100 * th0[0], 100 * th1[0], 100 * th0[1], 100 * th1[1]))
    R, T = made_up(rng, r=0.3, sig=0.05, tpers=0.8); r3 = reckon(R, T, lat8, nm, out, draws=120, deals=400)
    P('4. ARE THE RANGES RIGHT WHEN THE STATIONS SHARE THEIR SUMMERS?  24 records as in 3: the pooled figure of days 11 to 40 from record to record, against the give or take the draws tell.')
    vals, halfj, halfi = [], [], []
    for k in range(24):
        R, T = made_up(rng, r=0.3, sig=0.05); TS = [tables(wet(R[s], 1.0), SUMMER) for s in range(8)]; b, d = lean(TS, E29, 100, 100 + k); vals.append(b[:, 1].mean()); halfj.append(rng_of(0, d[:, :, 1].mean(1))['half'])
        if k < 6: b2, d2 = lean(TS, E29, 100, 200 + k, joint=False); halfi.append(rng_of(0, d2[:, :, 1].mean(1))['half'])
    P('     the 24 pooled figures: mean %+.3f (planted +%.3f), spread from record to record %.3f; the give or take told by the draws: %.3f with one draw for all stations (the program\'s way), %.3f with a draw for each station by itself (six records; too narrow, as it must be)' % (np.mean(vals), 30 * 0.0025 / 0.21, np.std(vals, ddof=1), np.mean(halfj), np.mean(halfi)))
    P('5. A STEP IN THE MEASURING (from 1925 every station finds 20 more wet days in 100; no lean at all).  Expected: a false lean with stretches of 29 years (about +%.3f: one stretch of five holds the step, 14 years before it and 15 after), less with stretches of ten years (about +%.3f: one stretch of fourteen, 3 years before and 7 after).' % (30 * (14 * 15 / 29 ** 2 * 0.04) / 0.2406 / 5, 30 * (0.21 * 0.04) / 0.2464 / 14))
    R, T = made_up(rng, r=0.3, step=(1925, 0.20)); reckon(R, T, lat8, nm, out, draws=120, deals=400)
    P('6. YEARS WANTING (as 3, but two stations blank from 1940 to 1950, one beginning in 1936, and one with only 1970 to 2025).  Expected: the last left out by the rule of 60 years; the figures as in 3.')
    R, T = made_up(rng, r=0.3, sig=0.05, tpers=0.8, wanting=((0, 1940, 1950), (5, 1940, 1950), (3, 1882, 1935), (7, 1882, 1969))); r6 = reckon(R, T, lat8, nm, out, draws=120, deals=400)
    P('7. WARMTH WITH A TREND AND NOTHING ELSE (0.04 degree a year from 1970; no year has a warmth of its own; rain with no memory, as in 1).  Expected: the warmth hit rate a little above 50 by the day-to-day memory alone (%.1f with endless years; %.1f with ten days left out), the trend adding nothing; rain as in 1 (nullcal.py holds the rain figures of such records to their ranges over 240 records).' % (100 * truth_hit(rng, 0.3, 0.0, 0.0, 0, 0.0)[1], 100 * truth_hit(rng, 0.3, 0.0, 0.0, GAP, 0.0)[1]))
    R, T = made_up(rng, r=0.0, trend=0.04); reckon(R, T, lat8, nm, out, draws=60, deals=400)
    P('8. ARE THE DEALS RIGHT WHEN THE STATIONS SHARE THEIR WEATHER BUT NOTHING TIES THE PERIOD TO THE DAYS AFTER?  60 records: each year\'s chance of a wet day its own and the same at every station (spread 0.08), drawn apart for the days before 8 July and after.  Expected: "clear of chance" in about 5 records of 100 with one deal for all stations.')
    cj = ci = 0
    for k in range(60):
        R, T = made_up(rng, r=0.3, sig=0.08, split=True); cl = [period_classes(R[s], T[s], 1.0, 6, 27) for s in range(8)]; cE = np.array([c[0] for c in cl]); cA = np.array([c[1] for c in cl])
        b, n, dl = deal(cE, cA, 300, 300 + k); cj += rate_of(b, dl, np.arange(8))['clear']; b, n, dl = deal(cE, cA, 300, 400 + k, joint=False); ci += rate_of(b, dl, np.arange(8))['clear']
    P('     called clear of chance: %d of 60 with one deal for all stations (the program\'s way); %d of 60 with a deal for each station by itself' % (cj, ci))
    P('9. THE LINES JUDGED AND THE TABLE OF THE STATIONS (30 made-up stations, 8 of them south and 7 north, summers leaning together as in 3; one station short of years).  Expected: 29 used; the lean lines hold as the figures above them say; and with one station alone the lines of south and north are not counted.')
    lat30 = np.array([47.8, 48.0, 49.0, 49.0, 49.5, 49.5, 49.97, 49.99] + [50.4 + 0.13 * k for k in range(15)] + [52.5, 53.0, 53.5, 53.6, 53.7, 54.0, 54.4]); nm30 = ['made-up %d' % k for k in range(30)]
    R, T = made_up(rng, nst=30, r=0.3, sig=0.05, tpers=0.8, wanting=((29, 1882, 1994),)); r9 = reckon(R, T, lat30, nm30, out, draws=60, deals=300); lines(r9, out)
    R1, T1 = made_up(rng, nst=1, r=0.3, sig=0.05, tpers=0.8); o1 = []; r1 = reckon(R1, T1, np.array([51.0]), ['made-up alone'], o1, draws=40, deals=200); lines(r1, o1); P('   one station alone: ' + ' | '.join(l.strip() for l in o1 if 'NOT COUNTED' in l))
    P('10. THE READER OF THE SERVICE\'S FILES (a made-up file in the layout of the real ones: the header line as the service writes it; a day of 1881, a day of 2026, a short line, -999 for rain on one day and for warmth on another).  Expected: 3 days of rain and 3 of warmth read, each on its own day, the RSK column and not the RSKF beside it.')
    import tempfile
    with tempfile.TemporaryDirectory() as td:
        head = 'STATIONS_ID;MESS_DATUM;QN_3;  FX;  FM;QN_4; RSK;RSKF; SDK;SHK_TAG;  NM; VPM;  PM; TMK; UPM; TXK; TNK; TGK;eor\r\n'
        row = lambda d, rsk, tmk: '      99999;%s;-999;-999;-999;    1;%7.1f;   6;-999;-999;-999;-999;-999;%7.1f;-999;-999;-999;-999;eor\r\n' % (d, rsk, tmk)
        body = head + row('18811231', 9.9, 9.9) + row('18820101', 1.5, -2.0) + row('19450627', -999, 15.5) + '      99999;19450628;eor\r\n' + row('20000229', 0.0, 3.3) + row('20251231', 12.3, -999) + row('20260101', 7.7, 7.7)
        with zipfile.ZipFile(td + '/tageswerte_KL_99999_18811231_20260101_hist.zip', 'w') as z: z.writestr('Metadaten_Geographie_99999.txt', 'x'); z.writestr('produkt_klima_tag_18811231_20260101_99999.txt', body)
        rr, tt = load_dwd('99999', td + '/')
    gr = [(i, rr[i]) for i in np.where(~np.isnan(rr))[0]]; gt = [(i, tt[i]) for i in np.where(~np.isnan(tt))[0]]
    okr = gr == [(idx(1882, 1, 1), 1.5), (idx(2000, 2, 29), 0.0), (idx(2025, 12, 31), 12.3)] and gt == [(idx(1882, 1, 1), -2.0), (idx(1945, 6, 27), 15.5), (idx(2000, 2, 29), 3.3)]
    P('     rain read on %d days, warmth on %d: %s' % (len(gr), len(gt), 'as expected' if okr else 'NOT as expected'))
    ratio = np.mean(halfj) / np.std(vals, ddof=1)
    ok = abs(r3['late']['v'] - 0.357) < 3.2 * r3['late']['half'] and abs(r6['late']['v'] - 0.357) < 3.2 * r6['late']['half'] and len(r6['used']) == 7 and cj <= 8 and 0.8 < ratio < 1.25 and len(r9['used']) == 29 and okr and any('NOT COUNTED' in l for l in o1)
    P('CHECK ' + ('PASSED' if ok else 'FAILED') + ' (case 3 and case 6 within 3.2 give-or-takes of the planted lean; seven stations used in case 6; at most 8 of 60 called clear in case 8; the draws\' give or take within 0.8 to 1.25 of the spread from record to record: %.2f; 29 stations used in case 9; the lines of south and north not counted for a station alone; the made-up file read as expected)' % ratio)
    return out

# ---------------- the modes ----------------
def lines(res, out):
    P = out.append; n = len(res['used']); late = res['late']; h = lambda kind, tag, g: res['h', kind, tag, g]
    def L_(tag, ok, text): P('   %-3s %s   %s' % (tag, 'HOLDS' if ok else 'FAILS', text))
    P('THE LINES')
    L_('L1', late['clear'] and late['v'] > 0, 'THE LEAN: the pooled figure of days 11 to 40 (summer) is above nought and clear of it: %+.3f (%+.3f to %+.3f)' % (late['v'], late['lo'], late['hi']))
    L_('L2', 0.10 <= late['v'] <= 0.35, 'and lies between +0.10 and +0.35 wet days in thirty: %+.3f' % late['v'])
    L_('L3', res['npos'] >= 0.7 * n, 'at least 70 in 100 of the stations used have their own figure above nought: %d of %d' % (res['npos'], n))
    L_('L4', res['sw']['v'] > 0, 'summer\'s pooled figure is larger than winter\'s: summer less winter %+.3f (%+.3f to %+.3f)' % (res['sw']['v'], res['sw']['lo'], res['sw']['hi']))
    L_('L5', res['winter']['clear'] and res['winter']['v'] > 0, 'winter\'s pooled figure is above nought and clear of it: %+.3f (%+.3f to %+.3f)' % (res['winter']['v'], res['winter']['lo'], res['winter']['hi']))
    if late['v'] > 0: L_('L6', res['late10'] >= 0.5 * late['v'], 'with stretches of ten years the pooled figure keeps half its size or more: %+.3f of %+.3f' % (res['late10'], late['v']))
    else: P('   L6  NOT COUNTED (the pooled figure is not above nought)')
    L_('L7', 0.5 <= res['early']['v'] <= 1.0, 'days 1 to 10: the pooled figure lies between +0.5 and +1.0 wet days: %+.3f' % res['early']['v'])
    if 'sn' not in res: P('   L8, S1, S2, S4, S5, S6, S7  NOT COUNTED (no station south of %.0f N or none north of %.1f N)' % (SOUTH, NORTH))
    else: L_('L8', res['sn']['v'] > 0, 'the south\'s figure of days 11 to 40 is larger than the north\'s: south less north %+.3f (%+.3f to %+.3f)' % (res['sn']['v'], res['sn']['lo'], res['sn']['hi']))
    L_('L9', res['late01']['v'] > 0 and res['late01']['clear'], 'with a wet day at 0.1 mm the pooled figure is above nought and clear: %+.3f (%+.3f to %+.3f)' % (res['late01']['v'], res['late01']['lo'], res['late01']['hi']))
    if 'sn' in res:
        r = h('rain', 'adjacent', 'south'); L_('S1', r['v'] < 0.60, 'RAIN, the south: the hit rate is below 60 in 100: %.1f' % (100 * r['v']))
        L_('S2', r['clear'] and r['v'] > 0.5, 'RAIN, the south: above 50 and clear of chance: %.1f (chance alone %.1f to %.1f)' % (100 * r['v'], 100 * r['lo'], 100 * r['hi']))
    r = h('rain', 'adjacent', 'all'); L_('S3', r['clear'] and r['v'] > 0.5, 'RAIN, all stations: above 50 and clear of chance: %.1f (chance alone %.1f to %.1f)' % (100 * r['v'], 100 * r['lo'], 100 * r['hi']))
    if 'sn' in res:
        L_('S4', res['hsn', 'rain', 'adjacent'] > 0, 'RAIN: the south\'s hit rate is above the north\'s: south less north %+.1f in 100' % (100 * res['hsn', 'rain', 'adjacent']))
        r = h('warm', 'adjacent', 'south'); L_('S5', r['clear'] and r['v'] > 0.5, 'WARMTH, the south: above 50 and clear of chance: %.1f (chance alone %.1f to %.1f)' % (100 * r['v'], 100 * r['lo'], 100 * r['hi']))
        L_('S6', 0.55 <= r['v'] <= 0.65, 'WARMTH, the south: between 55 and 65 in 100: %.1f' % (100 * r['v']))
        L_('S7', res['hsn', 'warm', 'adjacent'] > 0, 'WARMTH: the south\'s hit rate is above the north\'s: south less north %+.1f in 100' % (100 * res['hsn', 'warm', 'adjacent']))
    g = h('warm', 'gap', 'all'); L_('S8', g['clear'] and g['v'] > 0.5, 'WARMTH, all stations, ten days left out after the period: above 50 and clear of chance: %.1f (chance alone %.1f to %.1f)' % (100 * g['v'], 100 * g['lo'], 100 * g['hi']))
    L_('S9', res['rank', 0] > 6, 'RAIN: the Seven Sleepers\' placing is not among the top six of the 61: number %d' % res['rank', 0])
    L_('S10', res['rank', 1] > 6, 'WARMTH: the Seven Sleepers\' placing is not among the top six of the 61: number %d' % res['rank', 1])
def sealed():
    f = HH + 'sheet/SHA256SUMS'
    if not (os.path.exists(f) and os.path.exists(HH + 'sheet/SEALED')): return False
    for line in open(f):
        h, p = line.split(None, 1); p = p.strip(); p = p if p.startswith('/') else HH + p
        if not os.path.exists(p) or hashlib.sha256(open(p, 'rb').read()).hexdigest() != h: return False
    return True
def group(lat): return 'south' if lat < SOUTH else ('north' if lat >= NORTH else 'middle')
def count():
    out = []; P = out.append; ids, st, R, T = load_all(); S, NS = stretch(E29)
    P('sw2.py count: the %d stations of the rule (the list\'s entry begins by 1 January 1900 and the station still runs); years 1882 to 2025; no figure of rain or warmth is printed' % len(ids))
    P('   id     station                      lat    group   height  years with 7 July and its forty days (rain) | first, last | years with the period and its 49 days: rain, warmth')
    k77 = list(SUMMER).index(DAYS.index((7, 7))); i0 = np.array([idx(int(y), 6, 27) for y in YS]); nu = 0
    for k, s in enumerate(ids):
        X = tables(wet(R[k], 1.0), SUMMER)[0][:, k77]; have = ~np.isnan(X); pr = ~np.isnan(wsum(R[k], i0, PLEN + ALEN)); pt = ~np.isnan(wsum(T[k], i0, PLEN + ALEN)); nu += have.sum() >= 60
        P('   %s  %-28s %5.2f  %-6s  %5d   %3d%s | %s, %s | %3d, %3d' % (s, st[s][0][:28], st[s][1], group(st[s][1]), st[s][3], have.sum(), '' if have.sum() >= 60 else ' (LEFT OUT)', YS[have].min() if have.any() else '-', YS[have].max() if have.any() else '-', pr.sum(), pt.sum()))
    P('   stations that the rule of 60 years keeps: %d' % nu)
    return out
def pilot():
    out = []; P = out.append; rain, tmk = load_oxford()
    P('sw2.py pilot: the same sums on the Oxford record, 1882 to 2025 (a record already seen; one station, so no south or north, and the ranges are one station\'s)')
    reckon(rain[None, :], tmk[None, :], np.array([51.76]), ['Oxford'], out, seed=77); return out
def real():
    assert sealed(), 'the sheet is not sealed (or a sealed file has changed): no figure of the German records before the seal'
    out = []; P = out.append; ids, st, R, T = load_all(); lat = np.array([st[s][1] for s in ids]); names = [st[s][0] for s in ids]
    P('sw2.py real: the %d stations, 1882 to 2025; a wet day is 1.0 mm or more' % len(ids)); res = reckon(R, T, lat, names, out); used = res['used']; b = res['summer'][0]
    P('   THE STATIONS (days 11 to 40, summer; then the rain hit rate and the warmth hit rate of the Seven Sleepers\' period with its 49 days):')
    hr = res['hit']['adjacent', 'rain'][0]; hw = res['hit']['adjacent', 'warm'][0]
    for k, s in enumerate(used): P('     %s  %-28s %5.2f  %-6s  %+.3f   %5.1f  %5.1f' % (ids[s], names[s][:28], lat[s], group(lat[s]), b[k, 1], 100 * hr[k], 100 * hw[k]))
    lines(res, out); return out
if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else ''
    out = dict(check=check, pilot=pilot, count=count, real=real)[mode]()
    print('\n'.join(out))
