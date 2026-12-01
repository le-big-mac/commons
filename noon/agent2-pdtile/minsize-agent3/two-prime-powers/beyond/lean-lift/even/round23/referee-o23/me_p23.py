# The main referee's check of Corollary P23's cases (moduli prime to 5 or prime to 7), with the counter cb_lib.Count.
import sys, random, time
import numpy as np
from cb_lib import Count, divisors, cnt

t0 = time.time()
seed = int(sys.argv[1]); secs = float(sys.argv[2])
rnd = random.Random(seed)

def vp(n, p):
    v = 0
    while n % p == 0:
        n //= p; v += 1
    return v

def heavy(B, n, p):
    for i in range(1, vp(n, p) + 1):
        if len(set(b % p ** (i - 1) for b in B)) == 1:
            cl = {}
            for b in B:
                cl[b % p ** i] = cl.get(b % p ** i, 0) + 1
            s = sorted(cl.values())
            if len(s) == p and s[:-1] == [1] * (p - 1) and s[-1] >= 2:
                return True
    return False

def crt(res, n):
    # res: dict prime power -> residue ; returns x modulo n
    for x in range(n):
        if all(x % q == r for q, r in res.items()):
            return x

stats = {}; mx = {}
def rec(k, v):
    mx[k] = max(mx.get(k, 0), v)
nm = 0
while time.time() - t0 < secs:
    n = rnd.choice([21, 147, 231, 63, 3003, 15, 75, 165, 45, 2145])
    pps = []
    x = n
    for p in (3, 5, 7, 11, 13):
        v = vp(n, p)
        if v:
            pps.append((p, p ** v))
    split3 = rnd.random() < 0.75
    # residues per prime power
    cols = {}
    for p, q in pps:
        if p == 3:
            if split3:
                base = [0] * 21 + [1, 2]
            else:
                base = [rnd.randrange(3) for _ in range(23)]
            cols[q] = [(b + 3 * rnd.randrange(q // 3)) % q if q > 3 else b for b in base]
        else:
            mode = rnd.random()
            if p in (5, 7) and mode < 0.5:
                big = rnd.randrange(p); others = [r for r in range(p) if r != big]
                pos = rnd.sample(range(23), p - 1)
                col = [big] * 23
                for o, j in zip(others, pos):
                    col[j] = o
                if q > p:
                    col = [c + p * rnd.choice([0, 0, 0, rnd.randrange(q // p)]) for c in col]
            else:
                pool = [rnd.randrange(q) for _ in range(rnd.choice([2, 3, 5, 8]))]
                col = [rnd.choice(pool) if rnd.random() < 0.85 else rnd.randrange(q) for _ in range(23)]
            cols[q] = col
    table = {}
    B = []
    for j in range(23):
        key = tuple(cols[q][j] for _, q in pps)
        if key not in table:
            table[key] = crt({q: cols[q][j] for _, q in pps}, n)
        B.append(table[key])
    cls = {}
    for b in B:
        cls.setdefault(b % 3, []).append(b)
    sizes = sorted((len(v) for v in cls.values()), reverse=True)
    is2111 = sizes == [21, 1, 1]
    if is2111:
        Cc = [v for v in cls.values() if len(v) == 21][0]
        us = [v[0] for v in cls.values() if len(v) == 1]
        Bo = Cc + us
    else:
        Bo = B
    CB = Count(Bo, n)
    allbad = np.zeros(CB.size, dtype=bool)
    for d in divisors(n):
        if d > 1:
            allbad |= CB.bad(d)
    total = cnt(allbad)
    no5 = n % 5 != 0
    h5 = heavy(Bo, n, 5); h7 = heavy(Bo, n, 7)
    assert total <= (758974 if no5 else 895110), (n, Bo, total)
    if not is2111:
        # the first split modulo 3 may be at a higher level on moduli with 9; the rows hold for every split other than (21,1,1)
        if vp(n, 3) == 1 or sizes != [23]:
            assert total <= (614456 if no5 else 750048), (n, Bo, total)
            k = 'no5 other split' if no5 else 'no7 other split'
        else:
            k = 'one class modulo 3 on a modulus with 9 (only the whole bound asserted)'
        stats[k] = stats.get(k, 0) + 1; rec(k + ': count', total)
    else:
        D = Bo[:22]
        CD = Count(D, n)
        e_part = n // 3 ** vp(n, 3)
        ND = np.zeros(CD.size, dtype=bool)
        F0 = CD.bad_items(CD.all_items, 1)
        for e in divisors(e_part):
            if e > 1:
                ND |= CD.bad(e)
        ND &= ~F0
        nd = cnt(ND)
        if no5:
            if h7:
                k = 'no5 (21,1,1) heavy at 7'
                p7 = np.zeros(CD.size, dtype=bool)
                for a in range(1, vp(n, 7) + 1):
                    p7 |= CD.bad(7 ** a)
                assert not (p7 & ~F0).any(), (n, Bo)
                assert nd <= 432, (n, Bo, nd)
                assert total <= 758974
            else:
                k = 'no5 (21,1,1) not heavy at 7'
                assert nd <= 1968, (n, Bo, nd)
                assert total <= 750908, (n, Bo, total)
        else:
            if h5:
                k = 'no7 (21,1,1) heavy at 5'
                assert nd <= 432, (n, Bo, nd)
                assert total <= 895110
            else:
                k = 'no7 (21,1,1) not heavy at 5'
                assert nd <= 10364, (n, Bo, nd)
                assert total <= 866146, (n, Bo, total)
        stats[k] = stats.get(k, 0) + 1; rec(k + ': count', total); rec(k + ": |N'(D)|", nd)
    nm += 1
print('Corollary P23, seed %d, %.0f s: multisets %d ; by kind %s ; largest met %s ; ASSERTED: the count at most the number of its case '
      '(758974 / 750908 / 614456 on moduli prime to 5; 895110 / 866146 / 750048 on moduli prime to 7), |N\'(D)| at most 432 / 1968 / 432 / 10364, '
      'and for (21,1,1) heavy at 7 on a modulus prime to 5: no signing of D outside sum 0 bad at a power of 7. No assertion failed.' % (
          seed, time.time() - t0, nm, dict(sorted(stats.items())), dict(sorted(mx.items()))), flush=True)
