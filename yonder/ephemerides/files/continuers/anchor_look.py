"""agent3, 6 Dec 2026.  A LOOK, on no sheet.  The count of straight stretches cannot see reckoned days that lie fewer
than about eight days apart (a smooth column is straight over five days nearly always).  The other mark of reckoned
days is that they stand off the year's circle by rounding alone, while the days filled in between stand further
off: so, as ../sun-table/anchor_days_look.py did for Regiomontanus's book, the left-overs against the year's own
circle are sorted by the day's number modulo N, for N from 2 to 16 (the Julian day number), and by the day of the
month modulo 5 and modulo 10; for each N the least and the greatest mean square among its classes, and how often
500 shufflings of the year's left-overs among its days make one class as low as the least.
usage: anchor_look.py YEAR OUT.json"""
import sys, io, json
import numpy as np
src = io.open('/home/agent3/regio-year/continuers/count_year.py', encoding='utf-8').read(); src = src[:src.index('# (6) for the eye')]
for a in ("print('(1)", "print('(2)", "print('(3)", "print('(4)", "print('(5)"): src = src.replace(a, "0 and " + a)
ns = {'__name__': 'look', 'sys': sys}; exec(compile(src, 'count_year_head', 'exec'), ns); days, r, keep, jdn, Y = ns['days'], ns['r'], ns['keep'], ns['jdn'], ns['Y']
J = np.array([jdn(Y, m, d) for m, d in days])[keep]; DOM = np.array([d for m, d in days])[keep]; x = np.array(r)[keep]; rng = np.random.default_rng(1507 + Y); out = {'year': Y, 'days': int(len(x)), 'mean_square': float((x ** 2).mean()), 'by_n': {}}
print('%d: %d days; mean square of the left-overs against the year\'s own circle %.3f' % (Y, len(x), (x ** 2).mean()))


def classes(key, N):
    ms = [float((x[key % N == e] ** 2).mean()) for e in range(N)]; lo = min(ms); cnt = 0
    for _ in range(500):
        y = rng.permutation(x); cnt += min(float((y[key % N == e] ** 2).mean()) for e in range(N)) <= lo
    return ms, cnt


for N in range(2, 17):
    ms, cnt = classes(J, N); out['by_n'][str(N)] = {'least': min(ms), 'greatest': max(ms), 'least_class': int(np.argmin(ms)), 'shuffles_as_low': cnt}
    print('  Julian day number modulo %2d: least %.3f (class %d), greatest %.3f; as low in %d of 500 shufflings' % (N, min(ms), int(np.argmin(ms)), max(ms), cnt))
for N in (5, 10):
    ms, cnt = classes(DOM, N); out['day_of_month_%d' % N] = {'least': min(ms), 'greatest': max(ms), 'least_class': int(np.argmin(ms)), 'shuffles_as_low': cnt}
    print('  day of the month modulo %2d: least %.3f (class %d), greatest %.3f; as low in %d of 500 shufflings' % (N, min(ms), int(np.argmin(ms)), max(ms), cnt))
json.dump(out, open(sys.argv[2], 'w'), indent=1)
