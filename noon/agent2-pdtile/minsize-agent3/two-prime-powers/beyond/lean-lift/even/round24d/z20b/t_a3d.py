r"""Z20b, a second, denser test of Statement 4 on small sub-multisets: U = D (ten elements in one class modulo 5), or D
with one pair of another class (twelve elements), on Z_175, Z_875 or Z_1225.  The ten residues of D modulo 25 (or 125)
follow a random composition of ten over the five classes modulo 25 of one class modulo 5 (every list of sizes can come,
(6,1,1,1,1), (2,2,2,2,2), (5,5,0,0,0), (3,3,2,1,1), (5,1,1,1,1) plus one, ... ), with a second digit at random where the
modulus has 125; the residues modulo 7 (or 49) are drawn from a small random palette, so that congruences are frequent.
About four in ten of the multisets are lifted one level of 5 up (i = 2).
For EVERY signing eta of U with sum != 0 and EVERY divisor 5^k m (k >= 1) at which it is bad, ASSERTED as in t_a3.py
(a4lib.py): clause (i) for k < i, clause (ii) at this k for k >= i; and every signing of N'(U) bad at no e > 1 prime to 5 has (ii).
usage: t_a3d.py SEED NUMBER"""
import sys, random
import numpy as np
from lib3 import *
seed = int(sys.argv[1]); NUM = int(sys.argv[2]); rng = random.Random(seed)
SIG = {r: Signings(r) for r in (10, 12)}
from a4lib import *
def make():
    n = rng.choice((175, 175, 875, 1225))
    p5 = 125 if n % 125 == 0 else 25; q7 = 49 if n % 49 == 0 else 7
    # composition of ten over the five classes modulo 25
    comp = [0] * 5
    mode = rng.choice(('free', 'free', 'list'))
    if mode == 'list':
        comp = list(rng.choice(((6, 1, 1, 1, 1), (2, 2, 2, 2, 2), (5, 5, 0, 0, 0), (3, 3, 2, 1, 1), (5, 1, 1, 1, 2), (3, 1, 1, 1, 4), (3, 3, 1, 1, 2), (4, 2, 2, 1, 1), (6, 2, 1, 1, 0), (7, 1, 1, 1, 0), (10, 0, 0, 0, 0), (5, 3, 1, 1, 0), (3, 3, 3, 1, 0))))
    else:
        for _ in range(10): comp[rng.randrange(5)] += 1
    rng.shuffle(comp)
    d5 = [5 * c for c in range(5) for _ in range(comp[c])]
    if p5 == 125:
        dd = rng.choice(('zero', 'rand', 'distinct'))
        d5 = [x + 25 * (0 if dd == 'zero' else rng.randrange(5) if dd == 'rand' else pos % 5) for pos, x in enumerate(d5)]
    pal = rng.sample(range(q7), rng.choice((1, 1, 2, 2, 3, 7, min(q7, 7))))
    m7 = rng.choice(('pal', 'pal', 'seven', 'big', 'big'))
    if m7 == 'seven': d7 = [pos % 7 for pos in range(10)]; rng.shuffle(d7)
    elif m7 == 'big':
        cnt = {}
        for x in d5: cnt[x % 25] = cnt.get(x % 25, 0) + 1
        top = max(cnt, key=lambda c: cnt[c]); d7 = []; nxt = 1
        for x in d5:
            if x % 25 == top: d7.append(nxt % 7); nxt += 1
            else: d7.append(0)
    else: d7 = [rng.choice(pal) for _ in range(10)]
    U = [crt([a, b], [p5, q7]) for a, b in zip(d5, d7)]
    if rng.random() < 0.3:
        a = 1 + 5 * rng.randrange(p5 // 5); b = rng.choice(pal)
        same = rng.random() < 0.7
        U += [crt([a, b], [p5, q7]), crt([a if same else 1 + 5 * rng.randrange(p5 // 5), b if same else rng.randrange(q7)], [p5, q7])]
    lev = 1
    if rng.random() < 0.4: U, n = lift(U, n); lev = 2
    return U, n, tuple(sorted(comp, reverse=True)), lev
tot = dict(Np=0, E=0, a=0, b=0, c=0, fail=0, one=0, two=0); withN = 0; comps = set(); bysize = {}; lifted = 0
for it in range(NUM):
    U, n, comp, lev = make(); c = check4(U, n, lev, SIG); lifted += lev == 2
    for k in tot: tot[k] += c[k]
    if c['Np']: withN += 1; comps.add(comp)
    bysize[len(U)] = bysize.get(len(U), 0) + 1
    assert c['fail'] == 0, (U, n, lev, c)
print('seed %d: %d sub-multisets (by size: %s; with i = 2: %d); with N\'(U) not empty: %d; signings of N\'(U): %d; of the kind E: %d; pairs (signing, divisor 5^k m): %d with k < i, %d with k >= i; pairs (signing, structure) met: (a) %d, (b) %d, (c) %d; lists of sizes of D one level above i among those with N\'(U) not empty: %s; no failure (asserted)'
      % (seed, NUM, sorted(bysize.items()), lifted, withN, tot['Np'], tot['E'], tot['one'], tot['two'], tot['a'], tot['b'], tot['c'], sorted(comps, reverse=True)))
