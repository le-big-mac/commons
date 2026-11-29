"""Referee's test of the numbers that Lemma S quotes: usage small13.py SEED SECONDS
For r = 2, ..., 13 elements: |N| <= nu(r) (N = bad at some e prime to 3, the modulus may be divisible by 3),
|N minus 'sum 0'| <= nu'(r) for even r, |Bad| <= b(r).  Structured random multisets and short climbs."""
import sys, time, json, random
import numpy as np
from refcount import Eng, divisors
from rows26 import nu, nup, b as BB
seed, secs = int(sys.argv[1]), float(sys.argv[2]); rnd = random.Random(seed)
COMPS = [[(3, 2), (5, 1), (7, 1)], [(3, 1), (5, 2), (7, 1)], [(3, 2), (5, 1), (7, 1), (11, 1)], [(3, 1), (5, 1), (7, 1), (11, 1), (13, 1)], [(5, 2), (7, 1)],
         [(3, 3), (5, 1)], [(3, 2), (5, 2)], [(5, 1), (7, 1), (11, 1), (13, 1)], [(3, 1), (5, 1), (7, 2)], [(3, 2), (5, 1), (7, 1), (13, 1)], [(3, 1), (5, 3)], [(3, 3), (7, 1)]]
engs = {r: Eng(r, seed + r) for r in range(2, 14)}
def val(res, comps, n):
    out = 0
    for r, (p, a) in zip(res, comps):
        q = p ** a; Mq = n // q; out += r * Mq * pow(Mq, -1, q)
    return out % n
def layout(p, m):
    u = rnd.random()
    if u < 0.4 and m >= p: sizes = [m - p + 1] + [1] * (p - 1)
    elif u < 0.5: sizes = [m]
    else:
        k = rnd.randint(1, min(p, m)); sizes = [1] * k
        for _ in range(m - k): sizes[0 if rnd.random() < 0.5 else rnd.randrange(k)] += 1
    digs = rnd.sample(range(p), len(sizes)); od = list(range(m)); rnd.shuffle(od); out = [0] * m; pos = 0
    for sz, dg in zip(sizes, digs):
        for i in od[pos:pos + sz]: out[i] = dg
        pos += sz
    return out
best = {r: dict(multisets=0, N=0, Nprime=0, Bad=0, argN=None, argBad=None) for r in range(2, 14)}; fails = []; count = 0
def evaluate(res, comps, n, r):
    global count
    B = [val(x, comps, n) for x in res]; e = engs[r]; bv = e.allbad(B, n)
    N = np.zeros(e.H, bool); Bad = np.zeros(e.H, bool)
    for d, v in bv.items():
        Bad |= v
        if d % 3: N |= v
    cN, cB, cNp = 2 * int(N.sum()), 2 * int(Bad.sum()), 2 * int((N & ~bv[1]).sum()); count += 1; t = best[r]; t['multisets'] += 1
    if cN > nu[r] or cB > BB[r] or (r % 2 == 0 and cNp > nup[r]): fails.append((r, B, n, cN, cNp, cB))
    if cN > t['N']: t['N'] = cN; t['argN'] = (B, n)
    if cB > t['Bad']: t['Bad'] = cB; t['argBad'] = (B, n)
    t['Nprime'] = max(t['Nprime'], cNp)
    return dict(N=cN, Bad=cB, Np=cNp)
t0 = time.time(); k = 0
while time.time() - t0 < secs:
    r = 2 + k % 12; k += 1; comps = rnd.choice(COMPS); n = 1
    for p, a in comps: n *= p ** a
    res = [[0] * len(comps) for _ in range(r)]
    for ci, (p, a) in enumerate(comps):
        lay = layout(p, r)
        for i in range(r):
            x = lay[i]
            for lev in range(1, a): x += p ** lev * (0 if rnd.random() < 0.7 else rnd.randrange(p))
            res[i][ci] = x
    obj = rnd.choice(['N', 'Bad', 'Np'] if r % 2 == 0 else ['N', 'Bad']); cur = evaluate(res, comps, n, r)
    for _ in range(40):
        new = [x[:] for x in res]; i = rnd.randrange(r); j = rnd.randrange(r); ci = rnd.randrange(len(comps)); p, a = comps[ci]; q = p ** a; v = rnd.random()
        if v < 0.45: new[i][ci] = res[j][ci]
        elif v < 0.75: new[i][ci] = rnd.randrange(q)
        else: new[i][ci] = (res[j][ci] + rnd.randrange(1, p) * (q // p)) % q
        c2 = evaluate(new, comps, n, r)
        if c2[obj] > cur[obj] or (c2[obj] == cur[obj] and rnd.random() < 0.5): res, cur = new, c2
print(json.dumps(dict(seed=seed, seconds=round(time.time() - t0, 1), multisets=count, failures=len(fails), failure_list=[str(f) for f in fails[:20]],
                      by_size={str(r): dict(v, nu=nu[r], nuprime=nup.get(r), b=BB[r]) for r, v in best.items()}), default=str))
