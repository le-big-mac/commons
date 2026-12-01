"""score2.py TABLE.csv -- score the second sealed sheet (expectations-2.md) by the letter, from the table of measures with rows of kind night,
other and land.  `score2.py --made-up` scores two made-up worlds (the ruler for these rules)."""
import csv, sys
import numpy as np
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from score1 import PERIODS, period, spearman
ODDS = {1: .70, 2: .40, 3: .80, 4: .88, 5: .75, 6: .62, 7: .60}
def score(rows):
    K = {kind: [r for r in rows if r['kind'] == kind] for kind in ('night', 'other', 'land')}
    cnt = {kind: {k: sum(period(r['year']) == k for r in K[kind]) for k, _, _ in PERIODS} for kind in K}
    ok = lambda ks, a='night', b='land': all(cnt[a][k] >= 20 and cnt[b][k] >= 20 for k in ks)
    med = lambda kind, ks, f: float(np.median([r[f] for r in K[kind] if period(r['year']) in ks]))
    V = lambda c: 'HELD' if c else 'FAILED'; out = {}
    ks = [k for k in 'BCE' if ok(k)]
    out[1] = (V(all(med('land', k, 'blue') > med('night', k, 'blue') for k in ks)), 'median BLUE, LAND and nights: ' + '; '.join('%s %.3f %.3f' % (k, med('land', k, 'blue'), med('night', k, 'blue')) for k in ks)) if ks else ('NOT JUDGED', 'none of B, C, E counts')
    out[2] = (V(med('night', 'IJ', 'blue') > med('land', 'IJ', 'blue')), '1875-1929, median BLUE: nights %.3f, LAND %.3f' % (med('night', 'IJ', 'blue'), med('land', 'IJ', 'blue'))) if ok('IJ') else ('NOT JUDGED', 'I or J does not count')
    ks = [k for k, _, _ in PERIODS if ok(k, 'land', 'other')]
    out[3] = (V(all(med('land', k, 'blue') > med('other', k, 'blue') for k in ks)), 'median BLUE, LAND and others: ' + '; '.join('%s %.3f %.3f' % (k, med('land', k, 'blue'), med('other', k, 'blue')) for k in ks)) if ks else ('NOT JUDGED', 'no period counts')
    ks = [k for k, _, _ in PERIODS if ok(k)]
    out[4] = (V(all(med('night', k, 'L') < med('land', k, 'L') for k in ks)), 'median L, nights and LAND: ' + '; '.join('%s %.0f %.0f' % (k, med('night', k, 'L'), med('land', k, 'L')) for k in ks)) if ks else ('NOT JUDGED', 'no period counts')
    rho = spearman([r['year'] for r in K['land']], [r['blue'] for r in K['land']]) if len(K['land']) >= 40 else None
    out[5] = (V(rho > 0), 'Spearman of year and BLUE over %d of LAND: %+.3f' % (len(K['land']), rho)) if rho is not None else ('NOT JUDGED', 'too few')
    if ok('BCIJ'):
        late = med('night', 'IJ', 'blue') - med('land', 'IJ', 'blue'); early = med('night', 'BC', 'blue') - med('land', 'BC', 'blue'); out[6] = (V(late > early), 'nights less LAND, median BLUE: 1600-1699 %+.3f; 1875-1929 %+.3f' % (early, late))
    else: out[6] = ('NOT JUDGED', 'a period does not count')
    ks = [k for k, _, _ in PERIODS if ok(k)]
    out[7] = (V(all(med('land', k, 'blue') >= 0.10 for k in ks)), 'LAND median BLUE by period: ' + '; '.join('%s %.3f (%d)' % (k, med('land', k, 'blue'), cnt['land'][k]) for k in ks)) if ks else ('NOT JUDGED', 'no period counts')
    return out
def tally(out):
    held = [i for i in out if out[i][0] == 'HELD']; failed = [i for i in out if out[i][0] == 'FAILED']; nj = [i for i in out if out[i][0] == 'NOT JUDGED']; judged = held + failed
    return '%d of %d judged statements held (the odds add up to %.1f; Brier score %.3f); failed: %s; not judged: %s' % (len(held), len(judged), sum(ODDS[i] for i in judged), sum((ODDS[i] - (i in held)) ** 2 for i in judged) / max(1, len(judged)), failed or 'none', nj or 'none')
if __name__ == '__main__':
    if sys.argv[1] == '--made-up':
        rng = np.random.default_rng(5)
        def world(name, f):
            rows = []
            for k, a, b in PERIODS[1:]:
                for kind in ('night', 'other', 'land'):
                    for j in range(60):
                        y = int(rng.integers(a, b + 1)); m, L0 = f(kind, y); rows.append(dict(kind=kind, year=y, blue=float(np.clip(rng.normal(m, 0.08), 0, 1)), L=L0 + rng.normal(0, 6)))
            out = score(rows); print('WORLD: ' + name)
            for i in sorted(out): print('  %d %-10s %s' % (i, out[i][0], out[i][1][:140]))
            print('  ' + tally(out)); return out
        t = lambda y: (y - 1600) / 330
        w1 = world('skies always blue by day; nights brown, then blue after 1800', lambda kind, y: {'night': (0.03 + 0.5 * max(0, (y - 1800) / 130), 25), 'land': (0.30 + 0.05 * t(y), 55), 'other': (0.08, 40)}[kind])
        w2 = world('nights like landscapes at every date', lambda kind, y: {'night': (0.25, 50), 'land': (0.25, 50), 'other': (0.25, 50)}[kind])
        print('RULER: held in the first world %s; in the second %s' % ([i for i in w1 if w1[i][0] == 'HELD'], [i for i in w2 if w2[i][0] == 'HELD']))
    else:
        rows = []
        for r in csv.DictReader(open(sys.argv[1], encoding='utf-8')):
            for f in ('blue', 'green', 'warm', 'grey', 'L', 'b'): r[f] = float(r[f])
            r['year'] = int(r['year']); rows.append(r)
        out = score(rows)
        for i in sorted(out): print('%d. %-10s (odds %.2f) %s' % (i, out[i][0], ODDS[i], out[i][1]))
        print(tally(out))
