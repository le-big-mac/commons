# Does the east-facing of churches change with the date of building?  The scoring of dates/expectations-dates.md.
#   score_dates.py sealed    reads ~/orient/out/axes/COUNTRY.tsv; uses the usable outlines that carry a year of building (start_date)
#   score_dates.py dry       the same lines on made-up churches with planted answers (nothing real)
import sys, os, csv, math, collections
import numpy as np
sys.path.insert(0, os.path.expanduser('~/orient/src')); sys.path.insert(0, os.path.expanduser('~/orient/dates'))
import ostat, score_orient as so
from year import year
OLD, BAROQUE, C19, C20 = (0, 1499), (1600, 1799), (1800, 1899), (1900, 2026)
PROT = {'protestant', 'lutheran', 'evangelical', 'reformed', 'calvinist', 'anglican', 'presbyterian', 'methodist', 'baptist', 'church_of_scotland', 'church_of_england', 'church_in_wales', 'united_reformed', 'church_of_ireland',
        'unitarian', 'quaker', 'mennonite', 'pentecostal', 'new_apostolic', 'seventh_day_adventist', 'salvation_army', 'episcopal', 'free_church', 'evangelical_lutheran', 'evangelisch', 'evangelic'}
CATH = {'catholic', 'roman_catholic'}
def read(folder):
    rows = []; seen = set()
    for c in so.COUNTRIES:
        for r in csv.DictReader(open(os.path.join(folder, c + '.tsv'), encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE):          # a name may open with a quote mark (the checker's second report, minor 1)
            if not ostat.use(r) or r['id'] in seen: continue
            seen.add(r['id']); y = year(r['start_date'])
            if y is not None: rows.append(dict(country=c, year=y, az=float(r['az_w']), den=r['denomination'].strip().lower()))
    return rows
east = lambda az: float(((az >= 60) & (az < 120)).mean())
def lean(az):
    """how far the peak leans north: of the axes 10 to 40 degrees from east, those north of it less those south of it, over their sum (a flat floor adds to both alike)"""
    n = float(((az >= 50) & (az < 80)).sum()); s_ = float(((az >= 100) & (az < 130)).sum()); return (n - s_) / (n + s_) if n + s_ >= 30 else float('nan')
def within(rows, inA, inB, stat, least, ndraw=1000, seed=20261205):
    """A less B inside each country that has `least` rows or more of each, pooled with weights nA nB / (nA + nB); the range by drawing each country's rows of each set again.
    stat: a function of an array of axes.  Returns (difference, low, high, countries used, rows of A, rows of B, per country)."""
    by = collections.defaultdict(lambda: ([], []))
    for r in rows:
        if inA(r): by[r['country']][0].append(r['az'])
        elif inB(r): by[r['country']][1].append(r['az'])
    use = {c: (np.array(a), np.array(b)) for c, (a, b) in by.items() if len(a) >= least and len(b) >= least}; per = {}
    for c, (a, b) in use.items():
        sa, sb = stat(a), stat(b)
        if not (math.isnan(sa) or math.isnan(sb)): per[c] = (sa, sb, len(a), len(b))
    if not per: return None
    w = {c: per[c][2] * per[c][3] / (per[c][2] + per[c][3]) for c in per}; d0 = sum(w[c] * (per[c][0] - per[c][1]) for c in per) / sum(w.values()); rng = np.random.default_rng(seed); ds = []
    for _ in range(ndraw):
        num = den = 0.0
        for c in per:
            a, b = use[c]; sa, sb = stat(a[rng.integers(0, len(a), len(a))]), stat(b[rng.integers(0, len(b), len(b))])
            if not (math.isnan(sa) or math.isnan(sb)): num += w[c] * (sa - sb); den += w[c]
        if den > 0: ds.append(num / den)
    lo, hi = np.percentile(ds, [2.5, 97.5]); return d0, float(lo), float(hi), sorted(per), sum(v[2] for v in per.values()), sum(v[3] for v in per.values()), per
def score(rows, out=sys.stdout, ndraw=1000):
    P = lambda *a: print(*a, file=out); V = lambda ok: 'HELD' if ok else 'FAILED'; per_ = lambda p: (lambda r: p[0] <= r['year'] <= p[1])
    az = np.array([r['az'] for r in rows]); yr = np.array([r['year'] for r in rows]); P(f'usable outlines with a year of building: {len(rows)}')
    P('   period: rows, share within 30 degrees of east (a flat spread gives 0.333), offset with no model')
    for lab, (a, b) in (('to 1299', (0, 1299)), ('1300 to 1499', (1300, 1499)), ('1500 to 1599', (1500, 1599)), ('1600 to 1799', BAROQUE), ('1800 to 1899', C19), ('1900 on', C20)):
        k = (yr >= a) & (yr <= b); P(f'   {lab:14s} {int(k.sum()):6d}  {east(az[k]):.3f}  {ostat.offset_plain(az[k])[0]:+.2f}' if k.sum() >= 30 else f'   {lab:14s} {int(k.sum()):6d}  (too few)')
    def line(name, A, B, test, ask, least=100, stat=east, fmt='{:+.3f}'):
        r = within(rows, A, B, stat, least, ndraw=ndraw)
        if r is None: P(f'{name}: NOT FED  (no country with {least} rows of each)'); return None
        d, lo, hi, cs, na, nb, per = r; P(f'{name}: {V(test(d, lo, hi))}  ({fmt.format(d)} ({fmt.format(lo)} to {fmt.format(hi)}); {len(cs)} countries, {na} and {nb} rows; {ask})')
        P('      ' + '; '.join(f'{c} {fmt.format(per[c][0] - per[c][1])} ({per[c][2]}, {per[c][3]})' for c in cs)); return r
    P('\nEast share, older less newer, inside countries with 100 rows or more of each:')
    line('T1', per_(OLD), per_(C20), lambda d, lo, hi: d >= 0.15, 'built to 1499 less built 1900 on; the line asks for 0.15 or more')
    line('T2', per_(OLD), per_(C19), lambda d, lo, hi: d >= 0.10, 'built to 1499 less built 1800 to 1899; the line asks for 0.10 or more')
    line('T3', per_(OLD), per_(BAROQUE), lambda d, lo, hi: d >= 0.05, 'built to 1499 less built 1600 to 1799; the line asks for 0.05 or more')
    k = yr >= 1900; e20 = east(az[k]) if k.sum() >= 100 else float('nan')
    P(f'T4: {V(e20 > 0.40)}  (the share of all outlines built 1900 on that lie within 30 degrees of east: {e20:.3f} of {int(k.sum())}; the line asks for more than 0.40)' if k.sum() >= 100 else 'T4: NOT FED')
    P('\nThe Reformation: outlines built 1600 to 1899, Catholic less Protestant (by the denomination tag), inside countries with 50 or more of each:')
    line('T5', lambda r: 1600 <= r['year'] <= 1899 and r['den'] in CATH, lambda r: 1600 <= r['year'] <= 1899 and r['den'] in PROT, lambda d, lo, hi: d > 0 and lo > 0, 'Catholic less Protestant; the line asks for more than 0 with the low end of its range above 0', least=50)
    P('\nThe calendar: the offset with no model, built to 1499 less built 1600 to 1899, inside countries with 200 rows or more of each:')
    off = lambda a: ostat.offset_plain(a)[0]
    r6 = line('T6', per_(OLD), lambda r: 1600 <= r['year'] <= 1899, lambda d, lo, hi: d > 0 and lo > 0, 'degrees; the line asks for more than 0 with the low end of its range above 0: the older churches point further north', least=200, stat=off, fmt='{:+.2f}')
    P(f'T7: {V(r6[0] >= 2.0)}  (the same difference: {r6[0]:+.2f} degrees; the line asks for 2 or more)' if r6 else 'T7: NOT FED')
    P('\nThe lean: of the axes 10 to 40 degrees from east, north less south over their sum; built to 1499 less built 1600 to 1899, inside countries with 200 rows or more of each:')
    line('T10', per_(OLD), lambda r: 1600 <= r['year'] <= 1899, lambda d, lo, hi: d > 0 and lo > 0, 'the line asks for more than 0 with the low end of its range above 0: the older churches lean further north', least=200, stat=lean)
    P('\nTwo single countries:')
    nl = np.array([r['az'] for r in rows if r['country'] == 'netherlands' and r['year'] <= 1499]); P(f'T8: {V(east(nl) >= 0.75)}  (the Netherlands, built to 1499: {east(nl):.3f} of {len(nl)} within 30 degrees of east; the line asks for 0.75 or more)' if len(nl) >= 100 else 'T8: NOT FED')
    fr = np.array([r['az'] for r in rows if r['country'] == 'france' and 1100 <= r['year'] <= 1199]); P(f'T9: {V(east(fr) >= 0.80)}  (France, built in the twelfth century: {east(fr):.3f} of {len(fr)} within 30 degrees of east; the line asks for 0.80 or more)' if len(fr) >= 100 else 'T9: NOT FED')
def dry():
    """made-up churches: nothing planted, then planted answers that every line should see"""
    for kind in ('nothing', 'planted'):
        rng = np.random.default_rng(7); rows = []
        for c in so.COUNTRIES[:8] + ['netherlands', 'france']:
            for _ in range(2500):
                y = int(rng.choice([1150, 1400, 1550, 1700, 1850, 1950])); den = str(rng.choice(['catholic', 'protestant', '']))
                share = 0.5 if kind == 'nothing' else {1150: 0.85, 1400: 0.85, 1550: 0.7, 1700: 0.7, 1850: 0.6, 1950: 0.3}[y] - (0.15 if den == 'protestant' and 1600 <= y <= 1899 else 0)
                centre = 87.0 if kind == 'nothing' else (84.0 if y <= 1499 else 88.5)
                rows.append(dict(country=c, year=y, den=den, az=float(rng.normal(centre, 12) % 180 if rng.random() < share else rng.uniform(0, 180))))
        print(f'\n===== made-up churches, {kind} ====='); score(rows, ndraw=200)
if __name__ == '__main__':
    if sys.argv[1:] == ['sealed']: score(read(os.path.expanduser('~/orient/out/axes')))
    elif sys.argv[1:] == ['dry']: dry()
    else: print('usage: score_dates.py sealed | dry')
