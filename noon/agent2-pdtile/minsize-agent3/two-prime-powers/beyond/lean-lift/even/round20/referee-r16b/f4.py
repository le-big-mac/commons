# Referee of R16b (main copy): Lemma F on eighteen elements alone, from the definition.
# (F.4): classes (4,4,4,3,3) modulo 5 -> |N'(A) \ E(A)| <= 2, each constant on every class;
# (F.3): classes (4,4,4,4,2) -> N'(A) = (Pure \ F_0) u E(A), |Pure \ F_0| = 512.   usage: f4.py SEED SECONDS
import sys, time, random
import numpy as np
from math import gcd
import pc

seed, secs = int(sys.argv[1]), float(sys.argv[2])
rnd = random.Random(seed)
t0 = time.time()

def crt(res, mods):
    n = 1
    for m in mods: n *= m
    x = 0
    for r, m in zip(res, mods):
        M = n // m
        x += r * M * pow(M, -1, m)
    return x % n

def gen():
    sizes = rnd.choice([[4, 4, 4, 3, 3], [4, 4, 4, 3, 3], [4, 4, 4, 4, 2], [4, 4, 3, 3, 2, ], [4, 4, 4, 4, 1], [4, 3, 3, 3, 3]])
    sizes = sizes + [0] * (5 - len(sizes))
    q = rnd.choice([7, 7, 7, 11, 13, 49, 77])
    lvl = rnd.choice([1, 1, 2])
    els = []
    built = rnd.random() < 0.6
    R4 = rnd.sample(range(7), 4); R3 = [r for r in range(7) if r not in R4]
    for c, s in enumerate(sizes):
        for k in range(s):
            if built and q % 7 == 0:
                r7 = (R4[k] if s == 4 else R3[k % 3]) if rnd.random() < 0.95 else rnd.randrange(7)
                rq = r7 if q == 7 else (r7 + 7 * rnd.randrange(7) if q == 49 else crt([r7, rnd.randrange(q // 7)], [7, q // 7]))
            else:
                rq = rnd.randrange(q) if rnd.random() < 0.7 else (els[-1][1] if els else 0)
            r5 = c if lvl == 1 else 3 + 5 * c
            els.append((r5, rq))
    while len(els) < 18:
        els.append(els[rnd.randrange(len(els))])
    els = els[:18]
    n = 5 ** lvl * q
    return [crt([a, b], [5 ** lvl, q]) for a, b in els], n, 5 ** lvl, tuple(sizes)

cnt = {}; fails = 0; best = {}
while time.time() - t0 < secs:
    A, n, m5, sizes = gen()
    cl = {}
    for i, b in enumerate(A): cl.setdefault(b % m5, []).append(i)
    sz = tuple(sorted((len(v) for v in cl.values()), reverse=True))
    if len(set(b % (m5 // 5) for b in A)) != 1 or max(sz) > 4: continue
    tab = pc.bad_table(A, n)
    H = 1 << 17
    full = np.arange(H, dtype=np.int64) << 1
    divs = pc.divisors(n)
    F0 = tab[1]
    NP = pc.orr(tab, divs, H) & ~F0
    E = pc.orr(tab, [d for d in divs if d > 1 and gcd(d, 15) == 1], H) & ~F0
    Pure = tab[m5] & ~F0
    cnt[sz] = cnt.get(sz, 0) + 1
    rest = NP & ~E
    k = 2 * int(rest.sum())
    best[sz] = max(best.get(sz, 0), k)
    par = set(s % 2 for s in sz)
    ok = True
    if len(sz) == 5 and len(par) == 2:
        if k > 2: ok = False
        for h in np.nonzero(rest)[0]:
            for pos in cl.values():
                s = int(pc.sums(full[h:h + 1], pos)[0])
                if abs(s) != len(pos): ok = False
            if set(len(v) for v in cl.values()) - {3, 4}: ok = False
    if len(sz) == 5 and par == {0}:
        if (NP != (Pure | E)).any(): ok = False
        if sz == (4, 4, 4, 4, 2) and 2 * int(Pure.sum()) != 512: ok = False
    if len(sz) < 5:                                    # (F.1): no live level of 5: N' = E
        if rest.any(): ok = False
    if not ok:
        fails += 1
        print('FAIL', sz, n, A, k, flush=True)
print('seed', seed, 'seconds', round(time.time() - t0), 'failures', fails)
for s in sorted(cnt): print('COUNT', s, cnt[s], "largest |N' minus E|:", best[s])
