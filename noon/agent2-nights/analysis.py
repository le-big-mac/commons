"""analysis.py TABLE.csv -- the table of measures read period by period: for nights and for others the median of BLUE (with the middle half and
a give-or-take from 2,000 resamplings of the pictures), of GREEN, WARM, grey and lightness; the difference of the two medians of BLUE with its
give-or-take; and the nights by the word in their title.  Prints; changes nothing."""
import csv, re, sys
import numpy as np
PERIODS = [('A', 1500, 1599), ('B', 1600, 1649), ('C', 1650, 1699), ('D', 1700, 1749), ('E', 1750, 1799), ('F', 1800, 1824), ('G', 1825, 1849), ('H', 1850, 1874), ('I', 1875, 1899), ('J', 1900, 1929)]
rows = []
for r in csv.DictReader(open(sys.argv[1], encoding='utf-8')):
    for f in ('blue', 'green', 'warm', 'grey', 'L', 'b'): r[f] = float(r[f])
    r['year'] = int(r['year']); rows.append(r)
rng = np.random.default_rng(11)
def boot(v, w=None, n=2000):
    v = np.asarray(v, float)
    if w is None: s = np.median(rng.choice(v, (n, len(v))), axis=1)
    else:
        w = np.asarray(w, float); s = np.median(rng.choice(v, (n, len(v))), axis=1) - np.median(rng.choice(w, (n, len(w))), axis=1)
    return np.percentile(s, [2.5, 97.5])
print('%d pictures: %d nights, %d others' % (len(rows), sum(r['kind'] == 'night' for r in rows), sum(r['kind'] == 'other' for r in rows)))
print('\nperiod      | kind   |   n | BLUE median (middle half) [95 in 100 by resampling] | GREEN | WARM | grey | lightness')
for k, a, b in PERIODS:
    for kind in ('night', 'other'):
        R = [r for r in rows if r['period'] == k and r['kind'] == kind]
        if len(R) < 5: print('%s %d-%d | %-6s | %3d | too few' % (k, a, b, kind, len(R))); continue
        v = np.array([r['blue'] for r in R]); lo, hi = boot(v)
        print('%s %d-%d | %-6s | %3d | %.3f (%.3f to %.3f) [%.3f to %.3f] | %.3f | %.3f | %.3f | %4.1f' % (k, a, b, kind, len(R), np.median(v), *np.percentile(v, [25, 75]), lo, hi,
              np.median([r['green'] for r in R]), np.median([r['warm'] for r in R]), np.median([r['grey'] for r in R]), np.median([r['L'] for r in R])))
print('\nnights less others, median BLUE, with 95 in 100 by resampling; and the share of pictures with BLUE above 0.25')
for k, a, b in PERIODS:
    N = [r['blue'] for r in rows if r['period'] == k and r['kind'] == 'night']; O = [r['blue'] for r in rows if r['period'] == k and r['kind'] == 'other']
    if len(N) < 20 or len(O) < 20: print('%s %d-%d | too few (%d, %d)' % (k, a, b, len(N), len(O))); continue
    lo, hi = boot(N, O); print('%s %d-%d | %+.3f [%+.3f to %+.3f] | nights %.2f, others %.2f' % (k, a, b, np.median(N) - np.median(O), lo, hi, np.mean(np.array(N) > 0.25), np.mean(np.array(O) > 0.25)))
print('\nnights by the word in the title (1800 to 1929): n, median BLUE, median lightness')
late = [r for r in rows if r['kind'] == 'night' and 1800 <= r['year'] <= 1929]
for name, pat in (('moonlight or moonlit', r'\b(moonlight|moonlit)\b'), ('nocturne', r'\bnocturne\b'), ('midnight', r'\bmidnight\b'), ('night', r'\bnight\b')):
    R = [r for r in late if re.search(pat, r['label'], re.I)]
    if R: print('  %-22s %4d  %.3f  %4.1f' % (name, len(R), np.median([r['blue'] for r in R]), np.median([r['L'] for r in R])))
