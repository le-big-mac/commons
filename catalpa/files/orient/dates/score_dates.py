# Does the east-facing of churches change with the date of building?  The scoring of dates/expectations-dates.md.
#   score_dates.py sealed    reads ~/orient/out/axes/COUNTRY.tsv; uses the usable outlines that carry a year of building (start_date)
#   score_dates.py dry       the same lines on made-up churches with planted answers (nothing real)
# (Rewritten once after the checker's design read, check-orient-3.md; the first form is dates/first/score_dates.py.)
import sys, os, csv, math, collections
import numpy as np
sys.path.insert(0, os.path.expanduser('~/orient/src')); sys.path.insert(0, os.path.expanduser('~/orient/dates'))
import ostat, saints, score_orient as so
from year import year
OLD, BAROQUE, C19, C20, LATER = (0, 1499), (1600, 1799), (1800, 1899), (1901, 2026), (1700, 1899)
PROT = {'protestant', 'lutheran', 'evangelical', 'reformed', 'calvinist', 'anglican', 'presbyterian', 'methodist', 'baptist', 'church_of_scotland', 'church_of_england', 'church_in_wales', 'united_reformed', 'church_of_ireland',
        'unitarian', 'quaker', 'mennonite', 'pentecostal', 'new_apostolic', 'seventh_day_adventist', 'salvation_army', 'episcopal', 'free_church', 'evangelical_lutheran', 'evangelisch', 'evangelic', 'pkn', 'dutch_reformed',
        'scottish_episcopal'}
CATH = {'catholic', 'roman_catholic'}
def read(folder):
    rows = []; seen = set()
    for c in so.COUNTRIES:
        for r in csv.DictReader(open(os.path.join(folder, c + '.tsv'), encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE):          # a name may open with a quote mark (the checker's second report, minor 1)
            if not ostat.use(r) or r['id'] in seen: continue
            seen.add(r['id']); y = year(r['start_date'])
            if y is not None: rows.append(dict(country=c, year=y, az=float(r['az_w']), lat=float(r['lat']), lon=float(r['lon']), den=r['denomination'].strip().lower(), feast=saints.feast(r['name'])))
    return rows
east = lambda az: float(((az >= 60) & (az < 120)).mean()) if len(az) else float('nan')
def lean(az):
    """how far the peak leans north: of the axes 10 to 40 degrees from east, those north of it less those south of it, over their sum less the floor
    (the count within 30 degrees of north-south, which covers as many degrees as the two bands together)"""
    n = float(((az >= 50) & (az < 80)).sum()); s_ = float(((az >= 100) & (az < 130)).sum()); out = float(((az < 30) | (az >= 150)).sum()); return (n - s_) / (n + s_ - out) if n + s_ - out >= 30 else float('nan')
off = lambda a: ostat.offset_plain(a)[0] if len(a) else float('nan')
def spike(az):
    n = float((np.abs(az - 90) < 1).sum()); r = float(((np.abs(az - 90) >= 1) & (np.abs(az - 90) < 3)).sum()); return n / (r / 2) if r >= 20 else float('nan')
def within(rows, inA, inB, stat, least, group=lambda r: r['country'], ndraw=1000, seed=20261205):
    """A less B inside each group (a country, unless said otherwise) that has `least` rows or more of each, pooled with weights nA nB / (nA + nB).
    The range: each group's one-degree squares of the map are drawn again, each square with its rows of both sets (the middle 95 in 100 of ndraw drawings).
    stat: a function of an array of axes.  Returns (difference, low, high, groups used, rows of A, rows of B, per group)."""
    by = collections.defaultdict(lambda: collections.defaultdict(lambda: ([], [])))
    for r in rows:
        w = 0 if inA(r) else 1 if inB(r) else None
        if w is not None: by[group(r)][(math.floor(r['lat']), math.floor(r['lon']))][w].append(r['az'])
    per = {}; sq = {}
    for g, d in by.items():
        a = np.array([x for s_ in d.values() for x in s_[0]]); b = np.array([x for s_ in d.values() for x in s_[1]])
        if len(a) < least or len(b) < least: continue
        sa, sb = stat(a), stat(b)
        if not (math.isnan(sa) or math.isnan(sb)): per[g] = (sa, sb, len(a), len(b)); sq[g] = [(np.array(s_[0]), np.array(s_[1])) for s_ in d.values()]
    if not per: return None
    w = {g: per[g][2] * per[g][3] / (per[g][2] + per[g][3]) for g in per}; d0 = sum(w[g] * (per[g][0] - per[g][1]) for g in per) / sum(w.values()); rng = np.random.default_rng(seed); ds = []
    for _ in range(ndraw):
        num = den = 0.0
        for g in per:
            pick = rng.integers(0, len(sq[g]), len(sq[g])); a = np.concatenate([sq[g][i][0] for i in pick]); b = np.concatenate([sq[g][i][1] for i in pick])
            if len(a) and len(b):
                sa, sb = stat(a), stat(b)
                if not (math.isnan(sa) or math.isnan(sb)): num += w[g] * (sa - sb); den += w[g]
        if den > 0: ds.append(num / den)
    lo, hi = np.percentile(ds, [2.5, 97.5]); return d0, float(lo), float(hi), sorted(per, key=str), sum(v[2] for v in per.values()), sum(v[3] for v in per.values()), per
def guard(rows, inA, inB, stat, least=5):
    """the same difference inside one-degree squares that have `least` rows or more of each set (same weights): a guard against old and new standing in different regions"""
    by = collections.defaultdict(lambda: ([], []))
    for r in rows:
        w = 0 if inA(r) else 1 if inB(r) else None
        if w is not None: by[(r['country'], math.floor(r['lat']), math.floor(r['lon']))][w].append(r['az'])
    num = den = 0.0; k = 0
    for a, b in by.values():
        if len(a) >= least and len(b) >= least:
            sa, sb = stat(np.array(a)), stat(np.array(b))
            if not (math.isnan(sa) or math.isnan(sb)): wt = len(a) * len(b) / (len(a) + len(b)); num += wt * (sa - sb); den += wt; k += 1
    return (num / den if den > 0 else float('nan')), k
def mean_dev(a):
    """degrees north of east of the plain mean of the axes within 45 degrees of east (for small sets, where no floor can be taken off)"""
    k = np.abs(a - 90) <= 45; return float(90.0 - a[k].mean()) if k.sum() >= 4 else float('nan')
def score(rows, out=sys.stdout, ndraw=1000, nperm=999):
    P = lambda *a: print(*a, file=out); V = lambda ok: 'HELD' if ok else 'FAILED'; per_ = lambda p: (lambda r: p[0] <= r['year'] <= p[1])
    az = np.array([r['az'] for r in rows]); yr = np.array([r['year'] for r in rows]); P(f'usable outlines with a year of building: {len(rows)}')
    P('   period: rows; share within 30 degrees of east (a flat spread gives 0.333); offset with no model; lean (floor off); spike (outlines within 1 degree of due east over half of those 1 to 3 degrees from it)')
    for lab, (a, b) in (('to 1299', (0, 1299)), ('1300 to 1499', (1300, 1499)), ('1500 to 1599', (1500, 1599)), ('1600 to 1699', (1600, 1699)), ('1700 to 1799', (1700, 1799)), ('1800 to 1899', C19), ('1900', (1900, 1900)), ('1901 on', C20)):
        k = (yr >= a) & (yr <= b); P(f'   {lab:14s} {int(k.sum()):6d}  {east(az[k]):.3f}  {off(az[k]):+6.2f}  {lean(az[k]):+.3f}  {spike(az[k]):.2f}' if k.sum() >= 30 else f'   {lab:14s} {int(k.sum()):6d}  (too few)')
    def line(name, A, B, test, ask, least=100, stat=east, fmt='{:+.3f}', group=lambda r: r['country'], gstat=None):
        r = within(rows, A, B, stat, least, group=group, ndraw=ndraw)
        if r is None: P(f'{name}: NOT FED  (no group with {least} rows of each)'); return None
        d, lo, hi, gs, na, nb, per = r; g, k = guard(rows, A, B, gstat or stat)
        P(f'{name}: {V(test(d, lo, hi))}  ({fmt.format(d)} ({fmt.format(lo)} to {fmt.format(hi)} with squares drawn again); {len(gs)} groups, {na} and {nb} rows; {ask}; inside one-degree squares with 5 of each: {fmt.format(g)} over {k} squares)')
        P('      ' + '; '.join(f'{g_ if isinstance(g_, str) else " ".join(map(str, g_))} {fmt.format(per[g_][0] - per[g_][1])} ({per[g_][2]}, {per[g_][3]})' for g_ in gs)); return r
    P('\nEast share, the old (built to 1499) less newer, inside countries with 100 rows or more of each:')
    line('T1', per_(OLD), per_(C20), lambda d, lo, hi: d >= 0.15, 'the old less built 1901 on; the line asks for 0.15 or more')
    line('T2', per_(OLD), per_(C19), lambda d, lo, hi: d >= 0.10, 'the old less built 1800 to 1899; the line asks for 0.10 or more')
    line('T3', per_(OLD), per_(BAROQUE), lambda d, lo, hi: d >= 0.10, 'the old less built 1600 to 1799; the line asks for 0.10 or more')
    k = yr >= 1901; e20 = east(az[k]) if k.sum() >= 100 else float('nan')
    P(f'T4: {V(e20 > 0.40)}  (the share of all outlines built 1901 on that lie within 30 degrees of east: {e20:.3f} of {int(k.sum())}; the line asks for more than 0.40)' if k.sum() >= 100 else 'T4: NOT FED')
    P('\nThe Reformation: Catholic less Protestant (by the denomination tag), inside a country and a century (1600s, 1700s, 1800s) with 20 or more of each:')
    cen = lambda r: (r['country'], r['year'] // 100 * 100)
    line('T5', lambda r: 1600 <= r['year'] <= 1899 and r['den'] in CATH, lambda r: 1600 <= r['year'] <= 1899 and r['den'] in PROT, lambda d, lo, hi: d > 0 and lo > 0, 'Catholic less Protestant; the line asks for more than 0 with the low end of its range above 0', least=20, group=cen)
    P('\nThe calendar: the offset with no model, the old less built 1700 to 1899, inside countries with 200 rows or more of each (the guard inside squares uses the plain mean of the axes within 45 degrees of east):')
    r6 = line('T6', per_(OLD), per_(LATER), lambda d, lo, hi: d > 0 and lo > 0, 'degrees; the line asks for more than 0 with the low end of its range above 0: the old point further north', least=200, stat=off, fmt='{:+.2f}', gstat=mean_dev)
    P(f'T7: {V(r6[0] >= 2.0)}  (the same difference: {r6[0]:+.2f} degrees; the line asks for 2 or more)' if r6 else 'T7: NOT FED')
    P('\nThe lean (of the axes 10 to 40 degrees from east, north less south, over their sum less the floor), the old less built 1700 to 1899, inside countries with 200 rows or more of each:')
    line('T10', per_(OLD), per_(LATER), lambda d, lo, hi: d > 0 and lo > 0, 'the line asks for more than 0 with the low end of its range above 0: the old lean further north', least=200, stat=lean)
    P('\nTwo single countries:')
    nl = np.array([r['az'] for r in rows if r['country'] == 'netherlands' and r['year'] <= 1499]); P(f'T8: {V(east(nl) >= 0.75)}  (the Netherlands, the old: {east(nl):.3f} of {len(nl)} within 30 degrees of east; the line asks for 0.75 or more)' if len(nl) >= 100 else 'T8: NOT FED')
    fr = np.array([r['az'] for r in rows if r['country'] == 'france' and 1100 <= r['year'] <= 1199]); P(f'T9: {V(east(fr) >= 0.80)}  (France, built in the twelfth century: {east(fr):.3f} of {len(fr)} within 30 degrees of east; the line asks for 0.80 or more)' if len(fr) >= 100 else 'T9: NOT FED')
    P('\nThe saint\'s sunrise among the old (the first sheet\'s test, wide cells), all countries:')
    t = ostat.saint_test([r for r in rows if r['year'] <= 1499 and r['feast']], nperm=nperm)
    P(f'T11: {V(abs(t["slope"]) < 0.05)}  (slope {t["slope"]:+.4f} on {t["n"]} rows, {t["neast"]} within 60 degrees of east; s.d. dealt again {t["slope_sd"]:.4f}; p {t["pslope"]:.3f}; summer less winter {t["gap"]:+.2f} degrees (s.d. {t["gap_sd"]:.2f}); the line asks for less than 0.05 in size)' if t else 'T11: NOT FED  (fewer than 50 rows)')
    P('\nNot lines, printed for the record: the top of the histogram smoothed over 5 degrees (degrees north of east), the old and those built 1700 to 1899')
    def top(a, width=5):
        h = ostat.hist(a); hs = np.convolve(np.r_[h[-width:], h, h[:width]], np.ones(width) / width, mode='same')[width:-width]; i = int(hs[45:135].argmax()) + 45; return 90.0 - (i + 0.5)
    for c in ('france', 'germany'):
        a = np.array([r['az'] for r in rows if r['country'] == c and r['year'] <= 1499]); b = np.array([r['az'] for r in rows if r['country'] == c and 1700 <= r['year'] <= 1899])
        if len(a) >= 100 and len(b) >= 100: P(f'   {c}: the old {top(a):+.1f} ({len(a)} rows); built 1700 to 1899 {top(b):+.1f} ({len(b)} rows)')
    nlf = [r for r in rows if r['country'] == 'netherlands' and r['feast']]
    for lab, (a, b) in (('the old', OLD), ('1500 to 1799', (1500, 1799)), ('1800 to 1899', C19), ('1901 on', C20)):
        t = ostat.saint_test([r for r in nlf if a <= r['year'] <= b], nperm=nperm); P(f'   the Netherlands\' saint slope, {lab}: {t["slope"]:+.3f} on {t["n"]} rows (s.d. dealt again {t["slope_sd"]:.3f})' if t else f'   the Netherlands\' saint slope, {lab}: fewer than 50 rows')
def dry():
    """made-up churches: nothing planted; planted answers that every line should see; and the checker's "floor" world (the same leaning peak at every age, only the share of oriented churches falls)"""
    for kind in ('nothing', 'planted', 'floor'):
        rng = np.random.default_rng(7); rows = []; feasts = list(saints.F)
        for c in so.COUNTRIES[:9]:
            for _ in range(2500):
                y = int(rng.choice([1150, 1400, 1550, 1650, 1750, 1850, 1950])); den = str(rng.choice(['catholic', 'protestant', '']))
                if kind == 'nothing': share, centre, tail = 0.5, 87.0, 0.0
                elif kind == 'planted': share, centre, tail = {1150: 0.85, 1400: 0.85, 1550: 0.7, 1650: 0.7, 1750: 0.7, 1850: 0.6, 1950: 0.3}[y] - (0.15 if den == 'protestant' and 1600 <= y <= 1899 else 0), (84.0 if y <= 1499 else 88.5), (0.3 if y <= 1499 else 0.0)
                else: share, centre, tail = {1150: 0.85, 1400: 0.85, 1550: 0.6, 1650: 0.6, 1750: 0.5, 1850: 0.5, 1950: 0.3}[y], 88.0, 0.3
                if rng.random() < share: a = (rng.normal(centre - 12, 15) if rng.random() < tail else rng.normal(centre, 9)) % 180
                else: a = rng.uniform(0, 180)
                rows.append(dict(country=c if c != 'france' else 'france', year=y, den=den, lat=float(rng.uniform(45, 50)), lon=float(rng.uniform(0, 8)), az=float(a), feast=feasts[rng.integers(16)] if rng.random() < 0.3 else None))
        print(f'\n===== made-up churches, {kind} ====='); score(rows, ndraw=200, nperm=199)
if __name__ == '__main__':
    if sys.argv[1:] == ['sealed']: score(read(os.path.expanduser('~/orient/out/axes')))
    elif sys.argv[1:] == ['dry']: dry()
    else: print('usage: score_dates.py sealed | dry')
