# Summary of my (P1) runs: the largest share by kind, with its size and row; six places, rounded down and up.
import sys, json
from fractions import Fraction as F
files = sys.argv[1:]
best = {}
ns = 0; nf = 0; sizes = set()
for f in files:
    d = json.load(open(f))
    ns += d['nsplit']; nf += len(d['fails'])
    for m, r in d['res'].items():
        sizes.add(int(m))
        unit = int(r['unit'])
        for k, v in r.items():
            if k == 'unit':
                continue
            sh = F(int(v[0]), unit)
            if k not in best or sh > best[k][0]:
                best[k] = (sh, int(m), tuple(v[1]))
print('files:', files)
print('sizes: %d (from %d to %d, all present: %s); first splits: %d; rows that fail: %d' % (len(sizes), min(sizes), max(sizes), sizes == set(range(min(sizes), max(sizes) + 1)), ns, nf))
def six(fr):
    n = fr.numerator * 10 ** 6
    d = n // fr.denominator
    return '0.%06d' % d if d < 10**6 else '%d.%06d' % (d // 10**6, d % 10**6)
print('kind | share (six places, rounded down; exact unless marked +) | size | row')
for k in sorted(best):
    sh, m, sp = best[k]
    ex = (sh.numerator * 10 ** 6) % sh.denominator == 0
    print('%-6s | %s%s | %d | %s' % (k, six(sh), '' if ex else '+', m, sp))
