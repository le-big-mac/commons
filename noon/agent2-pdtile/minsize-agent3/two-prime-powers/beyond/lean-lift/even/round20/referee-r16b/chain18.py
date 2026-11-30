# Referee of R16b (main copy): the referee's own fact for EIGHTEEN elements (report, part 5), tested from the definition:
# for a signing outside F_0, the divisors e' > 1 prime to 15 with top levels live at which it is bad form a chain
# under divisibility, and its sum is +-14 if the largest prime of such an e' is 7 (then e' is a power of 7),
# +-4 or +-18 if it is 11, +-6 if it is 13.  usage: chain18.py SEED SECONDS
import sys, time, random
import numpy as np
from math import gcd
import pc, pc as _pc
sys.path.insert(0, 'fb')
import exlib

seed, secs = int(sys.argv[1]), float(sys.argv[2])
rnd = random.Random(seed)
t0 = time.time()
A18 = [924, 847, 133, 420, 707, 994, 280, 567, 854, 140, 427, 714, 715, 429, 143, 858, 572, 286]
AX = [1925, 3850, 2135, 420, 3710, 1995, 280, 3570, 1855, 140, 3430, 1715, 715, 1430, 3146, 4862, 1573, 3289]

def crt(res, mods):
    n = 1
    for m in mods: n *= m
    x = 0
    for r, m in zip(res, mods):
        M = n // m
        x += r * M * pow(M, -1, m)
    return x % n

def gen():
    z = rnd.random()
    if z < 0.25:                                  # copy B's eighteen, disturbed
        A = A18[:]
        for _ in range(rnd.randrange(0, 3)):
            A[rnd.randrange(18)] = rnd.randrange(1001)
        return A, 1001, 'A18~'
    if z < 0.4:                                   # ((1^11); 7) at level 2 of 11, the seven outside in one subclass
        s = rnd.randrange(7)
        G = [crt([s if rnd.random() < 0.9 else rnd.randrange(7), 11 * k + 0], [7, 121]) for k in range(11)]
        u = rnd.randrange(11)
        U = [crt([r if rnd.random() < 0.9 else rnd.randrange(7), 11 * u + 1], [7, 121]) for r in range(7)]
        return G + U, 847, '(1^11);7'
    if z < 0.6:                                   # (8,1^10) or (6,1^10)+2 at 11 with a structure of 7 on the big class
        s = rnd.randrange(7)
        big = rnd.choice([8, 6])
        res7 = {8: [s, s, 0, 1, 2, 3, 4, 5, 6], 6: [0, 1, 2, 3, 4, 5, 6]}[big]
        res7 = [r for r in res7]
        if big == 8: res7.remove(s)                # eight elements: two at s and the six others
        else: res7.remove(s)
        T = [crt([r, 0], [7, 11]) for r in res7]
        S = [crt([s if rnd.random() < 0.93 else rnd.randrange(7), k], [7, 11]) for k in range(1, 11)]
        rest = 18 - len(T) - len(S)
        extra = [rnd.choice(T + S) for _ in range(rest)]
        return T + S + extra, 77, '(%d,1^10)' % big
    if z < 0.8:                                   # (6,1^12) at 13
        s = rnd.randrange(7)
        res7 = [r for r in range(7) if r != s]
        T = [crt([r, 0], [7, 13]) for r in res7]
        S = [crt([s if rnd.random() < 0.93 else rnd.randrange(7), k], [7, 13]) for k in range(1, 13)]
        if rnd.random() < 0.5:
            return T + S, 91, '(6,1^12)'
        T = [crt([x % 7, x % 13, rnd.randrange(11)], [7, 13, 11]) for x in T]
        c = rnd.randrange(11)
        S = [crt([x % 7, x % 13, c if rnd.random() < 0.9 else rnd.randrange(11)], [7, 13, 11]) for x in S]
        return T + S, 1001, '(6,1^12) with 11'
    if z < 0.9:                                   # A_X disturbed (it has 5 in the modulus)
        A = AX[:]
        for _ in range(rnd.randrange(0, 2)):
            A[rnd.randrange(18)] = rnd.randrange(5005)
        return A, 5005, 'A_X~'
    n = rnd.choice([77, 91, 1001, 539])
    base = [rnd.randrange(n) for _ in range(rnd.randrange(8, 13))]
    return [rnd.choice(base) for _ in range(18)], n, 'rand'

cnt = {}; fail = 0; sums_seen = {7: set(), 11: set(), 13: set()}
while time.time() - t0 < secs:
    A, n, kind = gen()
    tab = pc.bad_table(A, n)
    divs = [d for d in pc.divisors(n) if d > 1 and gcd(d, 15) == 1 and pc.top_live(A, d)]
    cnt[kind] = cnt.get(kind, 0) + 1
    if not divs: continue
    M = np.array([tab[d] & ~tab[1] for d in divs])
    cols = np.nonzero(M.any(axis=0))[0]
    if len(cols) == 0: continue
    s = 18 - 2 * pc.popc(cols << 1)
    lp = [max(exlib.factor(d)) for d in divs]
    kinds_here = set()
    for j, h in enumerate(cols):
        ds = [divs[t] for t in range(len(divs)) if M[t, h]]
        ds.sort()
        chain = all(ds[b] % ds[a] == 0 for a in range(len(ds)) for b in range(a + 1, len(ds)))
        ok = chain
        for d in ds:
            q = max(exlib.factor(d))
            kinds_here.add(q)
            sums_seen.setdefault(q, set()).add(abs(int(s[j])))
            if q == 7 and abs(s[j]) != 14: ok = False
            if q == 11 and abs(s[j]) not in (4, 18): ok = False
            if q == 13 and abs(s[j]) != 6: ok = False
            if q > 13: ok = False
        if not ok:
            fail += 1
            print('FAIL', kind, n, A, 'signing', int(h) << 1, 'divisors', ds, 'sum', int(s[j]), flush=True)
    for q in kinds_here:
        cnt[(kind, 'with kind %d' % q)] = cnt.get((kind, 'with kind %d' % q), 0) + 1
print('seed', seed, 'seconds', round(time.time() - t0), 'failures', fail)
for k in sorted(cnt, key=str): print('COUNT', k, cnt[k])
print('sums met by largest prime:', {q: sorted(v) for q, v in sums_seen.items()})
