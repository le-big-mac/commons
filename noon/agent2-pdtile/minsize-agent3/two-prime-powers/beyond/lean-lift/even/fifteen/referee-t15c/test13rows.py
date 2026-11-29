"""Thirteen elements against rows13.py: usage test13rows.py SEED SECONDS.  A 3-split other than (11,1,1) built in, the other
primes by structure or at random, short climbs towards a larger count; N, II, III from the definition against the columns."""
import sys, time, json, random
import numpy as np
from refcount import Eng, vp, split3
from rows13 import ROWS13
seed, secs = int(sys.argv[1]), float(sys.argv[2]); rnd = random.Random(seed); M = 13; eng = Eng(M, seed)
COMPS = [[(3, 2), (5, 1), (7, 1)], [(3, 2), (5, 1), (7, 1), (11, 1)], [(3, 2), (5, 1), (7, 1), (11, 1), (13, 1)], [(3, 3), (5, 1), (7, 1)], [(3, 2), (5, 2), (7, 1)], [(3, 3), (5, 1)], [(3, 2), (5, 1), (7, 1), (11, 1), (13, 1)]]
def val(res, comps, n):
    out = 0
    for r, (p, a) in zip(res, comps):
        q = p ** a; Mq = n // q; out += r * Mq * pow(Mq, -1, q)
    return out % n
def layout(p, od):
    u = rnd.random()
    if u < 0.45 and M >= p: sizes = [M - p + 1] + [1] * (p - 1)
    elif u < 0.55: sizes = [M]
    else:
        k = rnd.randint(2, min(p, 8)); sizes = [1] * k
        for _ in range(M - k): sizes[0 if rnd.random() < 0.5 else rnd.randrange(k)] += 1
    digs = rnd.sample(range(p), len(sizes)); out = {}; pos = 0
    for sz, dg in zip(sizes, digs):
        for i in od[pos:pos + sz]: out[i] = dg
        pos += sz
    return out
SPL = list(ROWS13); best = {s: [0, 0, 0, 0, 0] for s in SPL}; count = 0; fails = []; t0 = time.time(); k = 0
def ev(res, comps, n, split):
    global count
    B = [val(x, comps, n) for x in res]; bv = eng.allbad(B, n); j0, sp, parts = split3(B, n); assert sp == split, (sp, split)
    N = np.zeros(eng.H, bool); II = np.zeros(eng.H, bool); III = np.zeros(eng.H, bool); T = np.zeros(eng.H, bool)
    for d, v in bv.items():
        j = vp(d, 3); T |= v
        if j == 0: N |= v
        elif j0 is not None and j == j0: II |= v
        elif j0 is not None and j > j0: III |= v
    c = [2 * int(x.sum()) for x in (N, II, III, T)]; R = ROWS13[split]; count += 1; e = best[split]; e[0] += 1
    if c[0] > R[0] or c[1] > R[1] or c[2] > R[2] or c[3] > R[4] or (T & ~(N | II | III)).any() or (len(split) == 2 and (II & ~N).any()): fails.append((split, B, n, c))
    for i in range(4): e[i + 1] = max(e[i + 1], c[i])
    return c[3]
while time.time() - t0 < secs:
    split = SPL[k % len(SPL)]; k += 1; comps = rnd.choice(COMPS); n = 1
    for p, a in comps: n *= p ** a
    A = comps[0][1]; order = list(range(M)); rnd.shuffle(order); cls = []; pos = 0
    for c in split: cls.append(order[pos:pos + c]); pos += c
    res = [[0] * len(comps) for _ in range(M)]; digs = rnd.sample(range(3), len(split))
    if len(split) == 1:
        r0 = rnd.randrange(3 ** A)
        for i in range(M): res[i][0] = r0
    else:
        for t, C in enumerate(cls):
            common = rnd.randrange(3 ** (A - 1)); u = rnd.random()
            for i in C: res[i][0] = digs[t] + 3 * common
            if u < 0.5 and len(C) >= 3:
                x, y = rnd.sample(C, 2); oth = [z for z in range(3) if z != common % 3]
                res[x][0] = digs[t] + 3 * (common - common % 3 + oth[0]); res[y][0] = digs[t] + 3 * (common - common % 3 + oth[1])
            elif u < 0.7:
                for i in C: res[i][0] = digs[t] + 3 * rnd.randrange(3 ** (A - 1))
    for ci in range(1, len(comps)):
        p, a = comps[ci]; od = list(range(M)) if rnd.random() < 0.5 else [i for C in cls for i in C]
        if rnd.random() < 0.6: rnd.shuffle(od)
        lay = layout(p, od)
        for i in range(M): res[i][ci] = lay[i] + (p * rnd.randrange(p) if a > 1 and rnd.random() < 0.3 else 0)
    cur = ev(res, comps, n, split)
    for _ in range(40):
        new = [x[:] for x in res]; i = rnd.randrange(M); j = rnd.randrange(M); u = rnd.random()
        if u < 0.2: new[i][1:], new[j][1:] = res[j][1:], res[i][1:]
        else:
            ci = rnd.randrange(1, len(comps)); p, a = comps[ci]; new[i][ci] = res[j][ci] if rnd.random() < 0.6 else rnd.randrange(p ** a)
        c = ev(new, comps, n, split)
        if c >= cur: res, cur = new, c
print(json.dumps(dict(seed=seed, seconds=round(time.time() - t0, 1), multisets=count, failures=len(fails), failure_list=[str(f) for f in fails[:10]],
                      rows={str(s): dict(multisets=v[0], N=v[1], II=v[2], III=v[3], total=v[4], allowed=ROWS13[s]) for s, v in best.items()})))
