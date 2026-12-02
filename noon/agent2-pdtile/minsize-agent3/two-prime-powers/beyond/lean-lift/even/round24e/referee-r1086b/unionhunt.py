# Referee: |N'| of multisets of fourteen and of sixteen elements that are NOT one full group of even sizes
# at a level of 5 (the named kinds), built and annealed to make |N'| big.  Exact counts by refcore.
import sys, time, random
import numpy as np
import refcore as rc

def crt(res, mods):
    n = 1
    for m in mods: n *= m
    x = 0
    for r, m in zip(res, mods):
        q = n // m
        x += r * q * pow(q, -1, m)
    return x % n

def nprime_count(el, n):
    m = len(el); h = m // 2
    out = np.zeros((1 << h, 1 << (m - h)), dtype=bool)
    for e in rc.divisors(n):
        if e > 1:
            out |= rc.badat(el, e, h)
    S1 = rc.signs(h).sum(axis=1); S2 = rc.signs(m - h).sum(axis=1)
    out &= (S1[:, None] + S2[None, :]) != 0
    return int(out.sum())

def named(el, n):
    # one full group at a level of 5 with five even sizes
    i = 1
    while n % 5 ** i == 0:
        if len(set(b % 5 ** (i - 1) for b in el)) == 1:
            cl = {}
            for b in el: cl[b % 5 ** i] = cl.get(b % 5 ** i, 0) + 1
            if len(cl) == 5 and all(v % 2 == 0 for v in cl.values()):
                return True
        i += 1
    return False

def anneal(m, mods, steps, seed, start=None, T0=1.5):
    rnd = random.Random(seed)
    n = 1
    for q in mods: n *= q
    if start is None:
        st = [[rnd.randrange(q) for q in mods] for _ in range(m)]
        # push towards coincidences: half of the elements copy another
        for t in range(m // 2, m):
            st[t] = list(st[rnd.randrange(m // 2)])
    else:
        st = [list(x) for x in start]
    def val(s):
        el = [crt(x, mods) for x in s]
        if named(el, n): return -1, el
        return nprime_count(el, n), el
    cur, el = val(st)
    while cur < 0:
        st[rnd.randrange(m)][0] = rnd.randrange(mods[0]); cur, el = val(st)
    best = cur; bestel = el; counted = 1
    for k in range(steps):
        new = [list(x) for x in st]
        r = rnd.random(); t = rnd.randrange(m); c = rnd.randrange(len(mods))
        if r < 0.45:
            new[t][c] = rnd.randrange(mods[c])
        elif r < 0.8:
            u = rnd.randrange(m); new[t][c] = new[u][c]
        elif r < 0.9:
            u = rnd.randrange(m); new[t] = list(new[u])
        else:
            u = rnd.randrange(m); new[t][c], new[u][c] = new[u][c], new[t][c]
        v, e2 = val(new); counted += 1
        if v < 0: continue
        T = T0 * (1 - k / steps) + 0.05
        if v >= cur or rnd.random() < np.exp((v - cur) / T):
            st, cur = new, v
            if v > best: best, bestel = v, e2
    return best, sorted(bestel), counted, n

def built():
    out = []
    # T14's Remark N14' multiset on Z_385
    out.append(('T14 Remark N14′ multiset', [1, 75, 78, 105, 135, 150, 170, 230, 232, 275, 305, 309, 310, 345], 385))
    # (5,1,1,1,1) and (1^5) at level 2 of 5 with (2^7) at 7: N_5 = 20 with N_7c = 2 ?
    mods = (25, 7)
    d5 = [0, 0, 0, 0, 0, 5, 10, 15, 20, 1, 6, 11, 16, 21]
    d7 = [0, 0, 1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6]
    out.append(('(5,1^4) with (1^5) at 25, (2^7) at 7', [crt((a, b), mods) for a, b in zip(d5, d7)], 175))
    d7b = [0, 1, 2, 3, 4, 0, 1, 2, 3, 5, 5, 6, 6, 4]
    out.append(('(5,1^4) with (1^5) at 25, another (2^7) at 7', [crt((a, b), mods) for a, b in zip(d5, d7b)], 175))
    # sixteen: (7,1,1,1,1) with (1^5) at level 2 of 5, (4,2^6) at 7
    d5 = [0] * 7 + [5, 10, 15, 20] + [1, 6, 11, 16, 21]
    d7 = [0, 0, 0, 0, 1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6]
    out.append(('sixteen: (7,1^4) with (1^5) at 25, (4,2^6) at 7', [crt((a, b), mods) for a, b in zip(d5, d7)], 175))
    d7 = [0, 1, 2, 3, 4, 5, 6, 0, 0, 0, 1, 1, 2, 3, 4, 5]
    out.append(('sixteen: (7,1^4) with (1^5) at 25, mixed at 7', [crt((a, b), mods) for a, b in zip(d5, d7)], 175))
    # sixteen: one full group (10,1^6) at 7 with ten elements spread in two classes of 5 and the six single in one
    mods = (5, 7)
    d7 = [0] * 10 + [1, 2, 3, 4, 5, 6]
    for d5 in ([0, 1, 2, 3, 4] * 2 + [0] * 6, [1, 1, 2, 2, 3, 3, 4, 4, 0, 0] + [0] * 6, [1, 2, 3, 4] * 2 + [0, 0] + [0] * 6,
               [1, 2, 3, 4, 1, 2, 3, 4, 1, 2] + [0] * 6):
        out.append(('sixteen: (10,1^6) at 7 with 5-digits %s' % d5, [crt((a, b), mods) for a, b in zip(d5, d7)], 35))
    return out

if __name__ == '__main__':
    mode = sys.argv[1]
    t0 = time.time()
    if mode == 'built':
        for name, el, n in built():
            print(name, 'Z_%d' % n, sorted(el), 'named kind:', named(el, n), "|N'| =", nprime_count(el, n)); sys.stdout.flush()
    else:
        m = int(sys.argv[2]); mods = tuple(int(x) for x in sys.argv[3].split(',')); steps = int(sys.argv[4]); seeds = [int(x) for x in sys.argv[5].split(',')]
        tl = float(sys.argv[6]) if len(sys.argv) > 6 else 1e9
        allbest = -1; total = 0
        start = None
        if mode.startswith('from'):
            from math import gcd
            name, el0, n0 = built()[int(mode[4:])]
            start = [[b % gcd(q, n0) for q in mods] for b in el0]
            assert len(el0) == m
            print('start:', name, 'Z_%d' % n0)
        for sd in seeds:
            if time.time() - t0 > tl: print('time limit: stopped before seed', sd); break
            b, el, c, n = anneal(m, mods, steps, sd, start=start, T0=(0.6 if start else 1.5))
            total += c; allbest = max(allbest, b)
            print('anneal m=%d Z_%d seed %d: %d multisets counted, largest |N\'| of a multiset not of the named kinds: %d at %s' % (m, n, sd, c, b, el)); sys.stdout.flush()
        print('m=%d moduli %s: %d multisets counted in all; largest %d; %.0f s' % (m, mods, total, allbest, time.time() - t0))
