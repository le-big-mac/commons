# puts the chunks of rl_p1.py together and prints the largest numbers by kind, in units of M(m)
import sys, json
from fractions import Fraction as Fr
from math import comb

files = sys.argv[1:]
tot = 0
nf = 0
best = {}
for fn in files:
    d = json.load(open(fn))
    tot += d['count']
    nf += len(d['fails'])
    for key, num, m, sp in d['best']:
        key = tuple(key)
        v = Fr(int(num), comb(m, m // 2))
        if key not in best or v > best[key][0]:
            best[key] = (v, m, tuple(sp))
    print(fn, 'sizes', d['lo'], d['hi'], 'nu', d['nu'], 'count', d['count'], 'fails', d['fails'][:5])


def dec(v):   # nearest at six places, by integers
    n = (2 * v.numerator * 10 ** 6 + v.denominator) // (2 * v.denominator)
    return '%d.%06d' % (n // 10 ** 6, n % 10 ** 6)


print('first splits in all:', tot, ' failures of (*):', nf)
for key in sorted(best):
    v, m, sp = best[key]
    print('%-5s %-4s %-2s %-7s %s  size %d  row %s' % (key[0], key[1], key[2], key[3], dec(v), m, sp))
for par, which in (('even', 'number'), ('odd', 'number'), ('odd', 'O6')):
    c = [(v, m, sp, k) for k, (v, m, sp) in best.items() if k[0] == par and k[3] == which]
    v, m, sp, k = max(c)
    print('largest', par, which, dec(v), 'size', m, 'row', sp, k[1], k[2])
