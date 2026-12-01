# Referee's test of Remark R16: sixteen elements, signings outside sum 0 bad at some e > 1 prime to 15.
# usage: r16.py MODULUS(prime to 15) SEED SECONDS
import sys, time, random
import numpy as np
import rcount as rc

n = int(sys.argv[1]); seed = int(sys.argv[2]); secs = float(sys.argv[3])
assert n % 3 and n % 5
rnd = random.Random(seed)
m = 16
NAMED = {7: [(4,2,2,2,2,2,2), (3,1,1,1,1,1,1,1,1,1,1,1,1,1), (2,2,2,2,2,2,2,2), (10,1,1,1,1,1,1), (16,)],
         11: [(6,) + (1,) * 10, (16,), (5,) + (1,) * 10 + (1,)][:2], 13: [(4,) + (1,) * 12, (16,)]}
def sizes_for(p):
    if rnd.random() < 0.6 and p in NAMED:
        s = list(rnd.choice(NAMED[p]))
        if len(s) <= p and sum(s) == m:
            return s
    c = rnd.randint(1, min(p, m))
    out = [1] * c
    for _ in range(m - c):
        out[rnd.randrange(c)] += 1
    return out
def crt(res):
    out = [0] * m
    for q, rs in res.items():
        c = n // q; u = c * pow(c, -1, q)
        for t in range(m):
            out[t] = (out[t] + rs[t] * u) % n
    return out
def count(B):
    bad = rc.all_bad(B, n)
    f0 = rc.mask(m, bad[1])
    a = np.zeros_like(f0)
    for d in bad:
        if d > 1:
            a[bad[d]] = True
    return 2 * int((a & ~f0).sum())
t0 = time.time(); cnt = 0; best = (-1, None); hist = {}
fac = rc.factorize(n)
while time.time() - t0 < secs:
    res = {}
    for p, k in fac.items():
        s = sizes_for(p)
        if rnd.random() < 0.5:
            s.sort(reverse=True)
        else:
            rnd.shuffle(s)
        order = list(range(m))
        if rnd.random() < 0.6:
            rnd.shuffle(order)
        labs = rnd.sample(range(p), len(s))
        r = [0] * m; pos = 0
        for sz, lab in zip(s, labs):
            for t in order[pos:pos + sz]:
                r[t] = lab + (p * rnd.randrange(p) if k > 1 and rnd.random() < 0.5 else 0)
            pos += sz
        res[p ** k] = r
    B = crt(res)
    for step in range(12):
        v = count(B); cnt += 1
        assert v <= 10, (v, sorted(B))
        hist[v] = hist.get(v, 0) + 1
        if v > best[0]:
            best = (v, sorted(B))
        q = rnd.choice(list(res)); t = rnd.randrange(m)
        res[q] = list(res[q]); res[q][t] = res[q][rnd.randrange(m)]
        B = crt(res)
print('Remark R16, modulus', n, 'seed', seed, 'seconds', round(time.time() - t0), ':', cnt, 'multisets of sixteen elements; asserted for each: at most 10 signings outside sum 0 bad at a divisor > 1 (all prime to 15); none failed; largest met', best[0], 'at', best[1])
print('  values met:', dict(sorted(hist.items())))
