#!/usr/bin/env python3
"""sw3.py: a look at years nobody has looked at, to try what the curve of placings suggested in the study before this one (~/swithin2: at 30
German stations, 1882 to 2025, eleven-day periods that begin from 1 to 19 July told of the 49 days after them in 56 years of 100 by rain and
58 by warmth, periods that begin in June in 52 and 54; a look made after that run).

 THE YEARS.  (A) The same German stations BEFORE 1882: every day from 1781 to 1881 in the 31 station files (the study before used none of
   them).  Stretches of 29 years counted back from 1881 (1853, 1824, 1795) and the 14 years from 1781.  (B) Oxford, 1853 to 2025, with the
   six stretches of the Oxford study (from 1853, 1882, 1911, 1940, 1969, 1998).
 THE MEASURE (as in ~/swithin2/src/sw2.py, whose words are not repeated here).  For a station, a year and a PLACING (the eleven days that
   begin on a day from 1 June to 31 July): the period and the 49 days after it are classed above or below the middle value of the station's
   years in the same stretch, by RAIN (the count of days with 1.0 mm or more, ties broken by the amount) and by WARMTH (the mean of the
   daily mean temperature less the mean of the same days in the station's other years within 15 years either side).  A stretch with fewer
   than 8 years at a station gives no class.  A HIT is a station-year whose 49 days have the class of its period.
   A placing's RATE is hits over station-years classed, ALL STATIONS' YEARS TOGETHER (the early records are too short and too broken for a
   rate of each station; the study before took the mean of the stations' rates, and `pilot` shows both on its years).
   J = the mean of the rates of the 19 placings that begin from 1 to 19 July;  U = the mean of the 30 that begin in June;  J - U.
 RANGES.  The study before dealt the years' period-classes again among the years of a stretch.  A blank year is dealt along with the rest,
   so a dealt record pairs fewer station-years than the real one: with blank years scattered at random through a station's record the range
   of chance came out about twice too wide (the first form of this program's check); with stations that begin unevenly and then run on, as
   the real ones do, the two ways tell the same (the check, case 1; the pilot's last line).  The coin is kept because it loses no pair
   whatever the pattern.  A COIN FOR EVERY YEAR.  Where a period tells
   nothing of the days after it, a year's period-classes could as well all be the other way round (above for below at every station and
   every placing); each year's are turned over or left by a coin, ONE COIN FOR ALL STATIONS AND ALL PLACINGS of that year (2,000 times).
   Every pair stays a pair; the stations' shared weather and the placings' overlap stay as they are.  "Clear of chance" = J lies outside
   the middle 95 in 100 of the coins' J; for J - U likewise.  Beside: J and J - U with the years drawn again within the stretches (400
   draws, one draw for all).  By the checker's trials (report 129) the coin is right for one station and for warmth and about a twelfth narrow
   for the early rain, where the classes stand in short groups of years; so for the early rain the deal's range is printed beside and the
   line on "clear" (G4) wants both.
 WARMTH HAS A DAY-TO-DAY MEMORY that runs across the period's end: with nothing longer there, J by warmth with the 49 days is still about 54
   and "clear" in a fifth to a third of records.  So the lines on the LEVEL of J by warmth (G1, O4) stand on the figure with TEN DAYS LEFT
   OUT after the period; the lines on J less U stand on the 49 days (the memory lifts June's and July's alike).

usage: sw3.py check    made-up records: nothing there (how often is J called clear?); every summer leaning (J and U alike); a tie planted in
                       July alone (J above U); and the same sums as sw2's on a made-up record
       sw3.py pilot    the German stations 1882 to 2025 (already seen): the figures of ~/swithin2/after/out/looks2.out must come back
       sw3.py count    the early German years and Oxford: how many station-years each sum has; no rate is printed
       sw3.py real     the early German years and Oxford (refuses unless the sheet is sealed)"""
import os, sys, re, zipfile, hashlib, datetime as dt
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '1'
sys.dont_write_bytecode = True
import numpy as np
H = os.path.expanduser; HH = H('~/swithin3/'); ZIPS = H('~/swithin2/data/dwd/zips/'); PLEN, ALEN, GAP, SPAN, THR, DEALS, DRAWS = 11, 49, 10, 15, 1.0, 2000, 400
PLACES = [((dt.date(2001, 6, 1) + dt.timedelta(k)).month, (dt.date(2001, 6, 1) + dt.timedelta(k)).day) for k in range(61)]
JUL = np.arange(PLACES.index((7, 1)), PLACES.index((7, 19)) + 1); JUN = np.arange(0, PLACES.index((6, 30)) + 1); K27 = PLACES.index((6, 27)); K7 = PLACES.index((7, 7))
class Era:
    def __init__(s, y0, y1, edges):
        s.Y0, s.Y1 = y0, y1; s.YS = np.arange(y0, y1 + 1); s.NY = len(s.YS); s.D0 = dt.date(y0, 1, 1).toordinal(); s.ND = dt.date(y1, 12, 31).toordinal() - s.D0 + 1
        s.E = np.array(edges); s.S = np.searchsorted(s.E, s.YS, side='right') - 1; s.NS = len(edges) - 1; assert s.S.min() == 0 and s.S.max() == s.NS - 1
    def idx(s, y, m, d): return dt.date(int(y), m, d).toordinal() - s.D0
EARLY = Era(1781, 1881, [1781, 1795, 1824, 1853, 1882]); OXF = Era(1853, 2025, [1853, 1882, 1911, 1940, 1969, 1998, 2026]); LATE = Era(1882, 2025, [1882, 1911, 1940, 1969, 1998, 2026])

def wsum(a, start, n):
    ND = len(a); C = np.concatenate([[0.0], np.cumsum(np.nan_to_num(a))]); M = np.concatenate([[0], np.cumsum(np.isnan(a))]); ok = start + n <= ND; s = np.minimum(start, ND - n)
    return np.where(ok & ((M[s + n] - M[s]) == 0), C[s + n] - C[s], np.nan)
def anomaly(v, YS):
    out = np.full(len(v), np.nan); good = ~np.isnan(v)
    for k in np.where(good)[0]:
        sel = good & (np.abs(YS - YS[k]) <= SPAN) & (YS != YS[k])
        if sel.sum() >= 5: out[k] = v[k] - v[sel].mean()
    return out
def classes(key, S, NS):
    c = np.zeros(len(key), np.int8)
    for s in range(NS):
        k = (S == s) & ~np.isnan(key)
        if k.sum() >= 8: c[k] = np.sign(key[k] - np.median(key[k])).astype(np.int8)
    return c
def tables(era, R, T, gap=0):
    """the classes of every placing, station and year: (cE, cA) by rain and by warmth, each of shape (61, stations, years)"""
    ns = len(R); out = [np.zeros((61, ns, era.NY), np.int8) for _ in range(4)]
    for s in range(ns):
        fl = np.where(np.isnan(R[s]), np.nan, (R[s] >= THR - 1e-9).astype(float))
        for p, (m, d) in enumerate(PLACES):
            i0 = np.array([era.idx(y, m, d) for y in era.YS]); a0 = i0 + PLEN + gap; an = ALEN - gap
            out[0][p, s] = classes(wsum(fl, i0, PLEN) * 1000 + wsum(R[s], i0, PLEN), era.S, era.NS); out[1][p, s] = classes(wsum(fl, a0, an) * 1000 + wsum(R[s], a0, an), era.S, era.NS)
            out[2][p, s] = classes(anomaly(wsum(T[s], i0, PLEN) / PLEN, era.YS), era.S, era.NS); out[3][p, s] = classes(anomaly(wsum(T[s], a0, an) / an, era.YS), era.S, era.NS)
    return (out[0], out[1]), (out[2], out[3])
def rate61(cE, cA, w=None, by='years'):
    """each placing's rate: hits over station-years classed in both (by='years'), or the mean of the stations' rates, stations with 30 or more years (by='stations')"""
    v = (cE != 0) & (cA != 0); h = (cE == cA) & v
    if w is not None: v = v * w[None, None, :]; h = h * w[None, None, :]
    with np.errstate(invalid='ignore', divide='ignore'):
        if by == 'years': return h.sum((1, 2)) / v.sum((1, 2))
        keep = ((cE != 0) & (cA != 0)).sum(2) >= 30; r = np.where(keep, h.sum(2) / np.maximum(v.sum(2), 1e-9), np.nan); return np.nanmean(r, axis=1)
def stats(r): return np.array([r[JUL].mean(), r[JUN].mean(), r[JUL].mean() - r[JUN].mean(), r.mean(), r.max(), r[K27], r[K7]])
NAMES = ['J, placings beginning 1 to 19 July', 'U, placings beginning in June', 'J less U', 'the mean of the 61', 'the best of the 61', 'the placing of 27 June', 'the placing of 7 July']
def judge(era, cE, cA, seed, by='years', deals=DEALS, draws=DRAWS, how='coins'):
    rng = np.random.default_rng(seed); gs = [np.where(era.S == s)[0] for s in range(era.NS)]; base = stats(rate61(cE, cA, by=by)); dl = np.empty((deals, 7)); dr = np.empty((draws, 7))
    for k in range(deals):
        if how == 'coins': dl[k] = stats(rate61(cE * rng.choice(np.array([-1, 1], np.int8), era.NY)[None, None, :], cA, by=by))
        else:          # the study before's way: the years dealt again within the stretches (told beside in the check and the pilot)
            p = np.arange(era.NY)
            for g in gs: p[g] = g[rng.permutation(len(g))]
            dl[k] = stats(rate61(cE[:, :, p], cA, by=by))
    for k in range(draws):
        w = np.zeros(era.NY)
        for g in gs: w[g] = np.bincount(rng.integers(0, len(g), len(g)), minlength=len(g))
        dr[k] = stats(rate61(cE, cA, w, by=by))
    q = np.percentile(dl, [2.5, 97.5], axis=0); qd = np.nanpercentile(dr, [2.5, 97.5], axis=0)
    return dict(v=base, lo=q[0], hi=q[1], dlo=qd[0], dhi=qd[1], share=np.mean(dl >= base[None, :], axis=0), clear=(base < q[0]) | (base > q[1]), n=int(((cE[K7] != 0) & (cA[K7] != 0)).sum()))
def tell(P, word, r):
    P('   %s (station-years classed for the placing of 7 July: %d)' % (word, r['n']))
    for i, nm in enumerate(NAMES):
        P('     %-36s %+6.1f | chance alone (the coins\' middle 95 in 100): %+.1f to %+.1f; %s; share of coins as high %.4f | the years drawn again: %+.1f to %+.1f' % (nm + ':', 100 * r['v'][i], 100 * r['lo'][i], 100 * r['hi'][i], 'CLEAR of chance' if r['clear'][i] else 'not clear', r['share'][i], 100 * r['dlo'][i], 100 * r['dhi'][i]))

# ---------------- the records ----------------
def ids31(): return sorted(re.match(r'tageswerte_KL_(\d{5})_', f).group(1) for f in os.listdir(ZIPS))
def load_dwd(era):
    cache = HH + 'data/cache-%d-%d.npz' % (era.Y0, era.Y1); ids = ids31(); assert len(ids) == 31
    if os.path.exists(cache):
        c = np.load(cache)
        if list(c['ids']) == ids: return ids, c['rain'], c['tmk']
    R = np.full((31, era.ND), np.nan); T = np.full((31, era.ND), np.nan)
    for k, sid in enumerate(ids):
        fn = [f for f in os.listdir(ZIPS) if f.startswith('tageswerte_KL_%s_' % sid)]; z = zipfile.ZipFile(ZIPS + fn[0]); prod = [n for n in z.namelist() if n.startswith('produkt_klima_tag')]; assert len(fn) == 1 and len(prod) == 1
        with z.open(prod[0]) as f:
            head = [c.strip() for c in f.readline().decode('latin-1').split(';')]; cd, cr, ct = head.index('MESS_DATUM'), head.index('RSK'), head.index('TMK')
            for raw in f:
                p = raw.decode('latin-1').split(';')
                if len(p) <= max(cr, ct): continue
                ds = p[cd].strip(); y = int(ds[:4])
                if y < era.Y0 or y > era.Y1: continue
                i = era.idx(y, int(ds[4:6]), int(ds[6:8])); r = float(p[cr]); t = float(p[ct])
                if r > -900: R[k, i] = r
                if t > -900: T[k, i] = t
    np.savez_compressed(cache, ids=np.array(ids), rain=R, tmk=T); return ids, R, T
def load_oxford(era):
    import csv
    rows = list(csv.reader(open(H('~/drouth/data/oxford_daily.csv'), encoding='utf-8-sig', errors='replace'))); h = [c.strip() for c in rows[0]]
    col = lambda name: next(i for i, c in enumerate(h) if c.startswith(name)); cy, cm, cd, ct, cr = col('YYYY'), col('MM'), col('DD'), col('Daily Tmean'), col('Rainfall mm 1 dpl no traces')
    rain = np.full(era.ND, np.nan); tmk = np.full(era.ND, np.nan); f = lambda x: float(x) if x.strip() not in ('', '-') else np.nan
    for r in rows[1:]:
        try: y, m, d = int(r[cy]), int(r[cm]), int(r[cd])
        except ValueError: continue
        if era.Y0 <= y <= era.Y1: i = era.idx(y, m, d); rain[i] = f(r[cr]); tmk[i] = f(r[ct])
    return rain[None, :], tmk[None, :]

# ---------------- made-up records ----------------
STARTS = [1781, 1830, 1831, 1854, 1859, 1862, 1867, 1869, 1870, 1873]      # ten stations that begin as unevenly as the real ones do (92, 51, 50, 27, 22, 19, 14, 12, 11, 8 years)
def made_up(rng, era, starts=STARTS, p=0.30, r=0.0, sig=0.0, from_july=False, tpers=0.0, share=0.9):
    """Stations on record from their start year to the era's end.  Wet days: a chance p_y of the year and persistence r from day to day; on each day a station has the
    state of ONE COMMON chain with chance `share`, else of its own (so the stations share their days).  p_y = p + sig * z_y; from_july: the year's own chance holds from
    1 July on only (before it every year has p), so that a period in July is tied to its 49 days and a period in June hardly.  Warmth: day-to-day memory 0.8, shared
    likewise, and a year's own offset (sd tpers; from 1 July on only if from_july)."""
    nst = len(starts); yr = np.array([dt.date.fromordinal(era.D0 + i).year for i in range(era.ND)]) - era.Y0; doy = np.array([dt.date.fromordinal(era.D0 + i).timetuple().tm_yday for i in range(era.ND)])
    on = (doy >= 182) if from_july else np.ones(era.ND, bool); py = np.clip(p + sig * rng.standard_normal(era.NY)[yr] * on, 0.02, 0.98)
    U = rng.random((nst + 1, era.ND)); w = np.zeros((nst + 1, era.ND)); prev = (U[:, 0] < py[0]).astype(float); w[:, 0] = prev
    for t in range(1, era.ND): prev = (U[:, t] < py[t] + r * (prev - py[t])).astype(float); w[:, t] = prev
    wet = np.where(rng.random((nst, era.ND)) < share, w[nst][None, :], w[:nst]); rain = np.where(wet > 0.5, 1.0 + np.round(rng.exponential(4.0, (nst, era.ND)), 1), 0.0)
    e = rng.standard_normal((nst + 1, era.ND)) * 1.8; noise = np.zeros((nst + 1, era.ND)); cur = rng.standard_normal(nst + 1) * 3.0
    for t in range(era.ND): cur = 0.8 * cur + e[:, t]; noise[:, t] = cur
    tmk = 9.0 - 9.0 * np.cos(2 * np.pi * (doy - 20) / 365.25)[None, :] + (tpers * rng.standard_normal(era.NY)[yr] * on)[None, :] + np.sqrt(share) * noise[nst][None, :] + np.sqrt(1 - share) * noise[:nst]
    for s, y0 in enumerate(starts): k = yr + era.Y0 < y0; rain[s, k] = np.nan; tmk[s, k] = np.nan
    return rain, tmk
def check():
    out = []; P = out.append; rng = np.random.default_rng(3); era = EARLY
    P('sw3.py check: made-up records in the early era (1781 to 1881, four stretches); ten stations that begin in %s and share 0.9 of their days (the checker\'s fit to the late German years: 0.95 by rain, 0.87 by warmth)' % ', '.join(str(y) for y in STARTS))
    P('1. NOTHING THERE (no memory at all by rain; warmth with its day-to-day memory of 0.8 and nothing longer), 60 records.  Expected: by rain J near 50 and "clear of chance" in about 5 records of 100 with a coin for every year.  By warmth the day-to-day memory runs across the period\'s end and lifts J above 50 with the 49 days (so "J above 50 and clear" is no test of a longer tie there), and hardly with ten days left out; it lifts June\'s and July\'s rates alike, so J less U stays near nought.')
    cj = cd = cw = cw49 = cw10 = 0; js = []; hc = []; hp = []; jw = []; jg = []
    for k in range(60):
        R, T = made_up(rng, era); (rE, rA), (wE, wA) = tables(era, R, T); a = judge(era, rE, rA, 10 + k, deals=300, draws=2); b = judge(era, wE, wA, 100 + k, deals=300, draws=2)
        (_, _), (gE, gA) = tables(era, R, T, GAP); g = judge(era, gE, gA, 500 + k, deals=300, draws=2)
        cj += bool(a['clear'][0]); cd += bool(a['clear'][2]); cw += bool(b['clear'][2]); js.append(a['v'][0]); hc.append((a['hi'][0] - a['lo'][0]) / 3.92); cw49 += bool(b['clear'][0] and b['v'][0] > 0.5); cw10 += bool(g['clear'][0] and g['v'][0] > 0.5); jw.append(b['v'][0]); jg.append(g['v'][0])
        if k < 12: c = judge(era, rE, rA, 200 + k, deals=300, draws=2, how='deal'); hp.append((c['hi'][0] - c['lo'][0]) / 3.92)
    P('     rain: J over the 60 records: mean %.1f, spread %.1f; the coins tell a spread of %.1f; the years dealt again tell %.1f (12 records).  J called clear in %d of 60 (coins); J less U in %d of 60.' % (100 * np.mean(js), 100 * np.std(js, ddof=1), 100 * np.mean(hc), 100 * np.mean(hp), cj, cd))
    P('     warmth: J with the 49 days %.1f on average, clear and above 50 in %d of 60 records; with ten days left out %.1f, clear and above in %d of 60.  J less U (the 49 days) called clear in %d of 60.' % (100 * np.mean(jw), cw49, 100 * np.mean(jg), cw10, cw))
    ok1 = cj <= 8 and cd <= 8 and cw <= 8 and cw10 <= 8 and 0.75 < np.mean(hc) / np.std(js, ddof=1) < 1.3
    P('2. EVERY SUMMER LEANING, June and July alike (the year\'s chance its own, spread 0.06; warmth its own, spread 1.0).  Expected: J and U both above 50 and alike.')
    R, T = made_up(rng, era, sig=0.06, tpers=1.0); (rE, rA), (wE, wA) = tables(era, R, T); a2 = judge(era, rE, rA, 2, deals=600, draws=100); tell(P, 'RAIN', a2); tell(P, 'WARMTH', judge(era, wE, wA, 3, deals=600, draws=100))
    P('3. A TIE FROM 1 JULY ON ONLY (the same, but before 1 July every year is alike), 30 records.  Expected: J above U; how often each is called clear tells what such records can show.')
    n = np.zeros(4, int); vals = []
    for k in range(30):
        R, T = made_up(rng, era, sig=0.06, from_july=True, tpers=1.0); (rE, rA), (wE, wA) = tables(era, R, T); a = judge(era, rE, rA, 300 + k, deals=300, draws=2); b = judge(era, wE, wA, 400 + k, deals=300, draws=2)
        n += np.array([a['clear'][0] and a['v'][0] > 0.5, a['v'][2] > 0, b['clear'][0] and b['v'][0] > 0.5, b['v'][2] > 0]); vals.append([a['v'][0], a['v'][1], b['v'][0], b['v'][1]])
    v = 100 * np.mean(vals, axis=0); P('     rain: J %.1f and U %.1f on average; J clear and above 50 in %d of 30 records; J above U in %d.  Warmth: J %.1f and U %.1f; J clear in %d; J above U in %d.' % (v[0], v[1], n[0], n[1], v[2], v[3], n[2], n[3]))
    P('4. THE SAME SUMS AS sw2\'s (a made-up record of 12 stations in the late era through both programs; the mean of the stations\' rates at every placing).  Expected: no difference.')
    sys.path.insert(0, H('~/swithin2/src')); import sw2
    R, T = sw2.made_up(np.random.default_rng(8), nst=12, r=0.3, sig=0.05, tpers=0.8, wanting=((2, 1900, 1930),)); (rE, rA), (wE, wA) = tables(LATE, R, T); mine = rate61(rE, rA, by='stations'); minew = rate61(wE, wA, by='stations'); theirs = sw2.placings(R, T, 1.0)
    dmax = float(max(np.nanmax(np.abs(mine - theirs[:, 0])), np.nanmax(np.abs(minew - theirs[:, 1])))); P('     the largest difference over 61 placings, rain and warmth: %.6f' % dmax)
    ok = ok1 and dmax < 1e-9 and n[1] >= 20 and n[3] >= 20 and abs(a2['v'][2]) < 0.08
    P('CHECK ' + ('PASSED' if ok else 'FAILED') + ' (case 1: at most 8 of 60 called clear for J and J less U by rain, J less U by warmth and J by warmth with ten days left out, and the coins\' spread within 0.75 to 1.3 of the spread from record to record; case 2: J less U within 8 in 100 of nought; case 3: J above U in 20 or more of 30 records by rain and by warmth; case 4: no difference from sw2)'); return out
def pilot():
    out = []; P = out.append; sys.path.insert(0, H('~/swithin2/src')); import sw2
    ids, st, R, T = sw2.load_all(); fl = [sw2.wet(R[s], 1.0) for s in range(len(ids))]; k77 = list(sw2.SUMMER).index(sw2.DAYS.index((7, 7))); used = np.array([s for s in range(len(ids)) if int(np.sum(~np.isnan(sw2.tables(fl[s], sw2.SUMMER)[0][:, k77]))) >= 60])
    P('sw3.py pilot: the %d German stations of the study before, 1882 to 2025 (years already seen).  With the mean of the stations\' rates the figures of looks2.out must come back (rain: J 56.3, U 52.1, the mean of the 61 53.3, the best 57.6; warmth: 58.4, 53.9, 55.8, 61.4).' % len(used))
    (rE, rA), (wE, wA) = tables(LATE, R[used], T[used])
    for by, word in (('stations', 'the mean of the stations\' rates (as in the study before)'), ('years', 'all stations\' years together (as in this study)')):
        P('  ' + word + ':'); tell(P, 'RAIN', judge(LATE, rE, rA, 21, by=by)); tell(P, 'WARMTH', judge(LATE, wE, wA, 22, by=by))
    a = judge(LATE, rE, rA, 23, by='stations', how='deal'); P('  the study before\'s yardstick beside the coins (rain, the mean of the stations\' rates): J\'s range of chance with the years dealt again: %.1f to %.1f' % (100 * a['lo'][0], 100 * a['hi'][0]))
    return out
def count():
    out = []; P = out.append
    P('sw3.py count: how many station-years each sum has (no rate is printed)')
    for era, word, load in ((EARLY, 'THE GERMAN STATIONS, 1781 to 1881', lambda: load_dwd(EARLY)[1:]), (OXF, 'OXFORD, 1853 to 2025', lambda: load_oxford(OXF))):
        R, T = load(); (rE, rA), (wE, wA) = tables(era, R, T)
        for kind, cE, cA in (('rain', rE, rA), ('warmth', wE, wA)):
            v = (cE != 0) & (cA != 0); per = v.sum((1, 2)); yrs = v[K7].any(0); stn = v[K7].sum(1)
            P('   %s, %s: station-years classed, a placing: %d to %d (7 July: %d; June\'s placings %d on average, 1 to 19 July\'s %d); for 7 July: %d stations with any, their years: %s; different years %d (%s to %s); by stretch: %s' % (word, kind, per.min(), per.max(), per[K7], per[JUN].mean(), per[JUL].mean(), int((stn > 0).sum()), ' '.join(str(int(x)) for x in sorted(stn[stn > 0], reverse=True)), int(yrs.sum()), era.YS[yrs].min() if yrs.any() else '-', era.YS[yrs].max() if yrs.any() else '-', ', '.join('%d: %d' % (era.E[s], v[K7][:, era.S == s].sum()) for s in range(era.NS))))
    return out
def sealed():
    f = HH + 'sheet/SHA256SUMS'
    if not (os.path.exists(f) and os.path.exists(HH + 'sheet/SEALED')): return False
    for line in open(f):
        h, p = line.split(None, 1); p = p.strip(); p = p if p.startswith('/') else HH + p
        if not os.path.exists(p) or hashlib.sha256(open(p, 'rb').read()).hexdigest() != h: return False
    return True
def real():
    assert sealed(), 'the sheet is not sealed (or a sealed file has changed)'
    out = []; P = out.append; res = {}
    P('sw3.py real: years not looked at before')
    for tag, era, word, load, seed in (('G', EARLY, 'THE GERMAN STATIONS, 1781 to 1881', lambda: load_dwd(EARLY)[1:], 1781), ('O', OXF, 'OXFORD, 1853 to 2025', lambda: load_oxford(OXF), 1853)):
        R, T = load(); P(word)
        for gap, gw in ((0, 'the 49 days'), (GAP, 'ten days left out')):
            (rE, rA), (wE, wA) = tables(era, R, T, gap); res[tag, 'rain', gap] = judge(era, rE, rA, seed + gap); res[tag, 'warm', gap] = judge(era, wE, wA, seed + gap + 1)
            tell(P, 'RAIN, ' + gw, res[tag, 'rain', gap]); tell(P, 'WARMTH, ' + gw, res[tag, 'warm', gap])
            if tag == 'G' and gap == 0: res['G', 'rain', 'deal'] = judge(era, rE, rA, seed + 50, how='deal'); P('   RAIN, the 49 days, with the years dealt again within the stretches (the study before\'s yardstick; the coins are about a twelfth narrow for the early rain by the checker\'s trials): J\'s range of chance %.1f to %.1f; J less U\'s %+.1f to %+.1f' % (100 * res['G', 'rain', 'deal']['lo'][0], 100 * res['G', 'rain', 'deal']['hi'][0], 100 * res['G', 'rain', 'deal']['lo'][2], 100 * res['G', 'rain', 'deal']['hi'][2]))
    P('THE LINES')
    def L_(tag, ok, text): P('   %-3s %s   %s' % (tag, 'HOLDS' if ok else 'FAILS', text))
    f = lambda r, i: '%.1f (chance alone %.1f to %.1f)' % (100 * r['v'][i], 100 * r['lo'][i], 100 * r['hi'][i]); g = lambda r: '%+.1f (chance alone %+.1f to %+.1f)' % (100 * r['v'][2], 100 * r['lo'][2], 100 * r['hi'][2])
    r = res['G', 'warm', GAP]; L_('G1', r['v'][0] > 0.5 and r['clear'][0], 'the early German years, WARMTH, ten days left out: J is above 50 and clear of chance: ' + f(r, 0)); r = res['G', 'warm', 0]; L_('G2', r['v'][2] > 0, 'the early German years, WARMTH: J is above U: ' + g(r))
    r = res['G', 'rain', 0]; d = res['G', 'rain', 'deal']; L_('G3', r['v'][0] > 0.5, 'the early German years, RAIN: J is above 50: ' + f(r, 0)); L_('G4', r['v'][0] > 0.5 and r['clear'][0] and d['clear'][0], 'the early German years, RAIN: J is above 50 and clear of chance, by the coins and by the years dealt again: ' + f(r, 0) + '; the deal: %.1f to %.1f' % (100 * d['lo'][0], 100 * d['hi'][0]))
    r = res['O', 'rain', 0]; L_('O1', r['v'][2] > 0, 'Oxford, RAIN: J is above U: ' + g(r)); L_('O2', r['v'][0] > 0.5 and r['clear'][0], 'Oxford, RAIN: J is above 50 and clear of chance: ' + f(r, 0))
    r = res['O', 'warm', 0]; L_('O3', r['v'][2] > 0, 'Oxford, WARMTH: J is above U: ' + g(r)); r = res['O', 'warm', GAP]; L_('O4', r['v'][0] > 0.5 and r['clear'][0], 'Oxford, WARMTH, ten days left out: J is above 50 and clear of chance: ' + f(r, 0))
    n = sum(res[t, k, 0]['v'][2] > 0 for t in 'GO' for k in ('rain', 'warm')); L_('B1', n >= 3, 'J is above U in at least three of the four (the early German years and Oxford, by rain and by warmth): %d of 4' % n)
    return out
if __name__ == '__main__':
    print('\n'.join(dict(check=check, pilot=pilot, count=count, real=real)[sys.argv[1]]()))
