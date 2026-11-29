"""Remark F' (4), the second referee's numbers for other sizes: eleven elements with ((3,2,2,2,2); 0) and twelve elements with
((3,3,2,2,2); 0) at the first live level i of 5.  The event L_(5,i) (bad at 5^i 3^j for some j >= 0) is counted from the
definition over all signings with first sign + and set against 19/1024 (eleven) and 25/2048 (twelve).
usage: testsmall5.py M SEED SECONDS"""
import sys, time, random, json
import numpy as np
from lib13 import *
m, seed, secs = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]); rng = random.Random(seed)
S = {11: (3, 2, 2, 2, 2), 12: (3, 3, 2, 2, 2)}[m]
allowed = {11: 19, 12: 25}[m]          # half counts: 19/1024 of 2048 signings is 38, 25/2048 of 4096 is 50
st = dict(m=m, multisets=0, nonempty=0, largest=0, hist={}, seed=seed, failures=0)
MOD = [15, 45, 45, 135, 75, 225, 105, 315, 405]
t0 = time.time(); bymod = {}
while time.time() - t0 < secs:
    n = rng.choice(MOD); f = factor(n)
    idx = list(range(m)); rng.shuffle(idx); parts = []; pos = 0
    for r in S: parts.append(idx[pos:pos + r]); pos += r
    lev = rng.randint(0, f[5] - 1); digs = rng.sample(range(5), 5); cols = {5: {}}
    for part, dg in zip(parts, digs):
        for i in part: cols[5][i] = dg * 5 ** lev
    q3 = 3 ** f[3]; kind = rng.random()
    if kind < 0.4: cols[3] = tree_digits(rng, range(m), 3, f[3], rng.randint(0, f[3] - 1), 0.2)
    elif kind < 0.8:
        pool = rng.sample(range(q3), min(q3, rng.choice([2, 3, 3, 4])))
        cols[3] = {i: rng.choice(pool) for i in range(m)}
    else:
        # each class of two elements on one residue or on two, the classes of three spread over a group of 3
        base = rng.randrange(q3); step = q3 // 3; cols[3] = {}
        for part in parts:
            if len(part) == 2:
                a_ = (base + step * rng.randrange(3)) % q3; b_ = a_ if rng.random() < 0.7 else (base + step * rng.randrange(3)) % q3
                cols[3][part[0]] = a_; cols[3][part[1]] = b_
            else:
                for t, i in enumerate(part): cols[3][i] = (base + step * (t if rng.random() < 0.8 else rng.randrange(3))) % q3
    for p in f:
        if p not in (3, 5): cols[p] = tree_digits(rng, range(m), p, f[p], 0, 0.5)
    ps = list(f); B = [crt([cols[p][i] for p in ps], [p ** f[p] for p in ps]) for i in range(m)]
    lv = live(B, n, 5); i5 = lev + 1
    assert min(lv) == i5 and [(s, R) for s, R, _ in lv[i5]] == [(S, 0)], ('structure', B, n)
    divs = [5 ** i5 * 3 ** j for j in range(f[3] + 1)]
    bv = badvecs(B, n, divs); L = np.zeros(1 << (m - 1), bool)
    for d in divs: L |= bv[d]
    h = int(L.sum())
    assert h <= allowed, ("Remark F' (4)", m, B, n, h)
    st['multisets'] += 1; st['nonempty'] += h > 0; st['largest'] = max(st['largest'], 2 * h); st['hist'][str(2 * h)] = st['hist'].get(str(2 * h), 0) + 1
    bymod[n] = bymod.get(n, 0) + 1
st['by_modulus'] = bymod; st['seconds'] = round(time.time() - t0, 1); st['allowed'] = 2 * allowed
print(json.dumps(st, sort_keys=True))
