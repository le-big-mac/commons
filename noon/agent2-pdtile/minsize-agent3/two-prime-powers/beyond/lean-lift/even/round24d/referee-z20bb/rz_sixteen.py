"""Referee's test of Statement 8: multisets C' of 12 to 18 elements under (H10) with three even classes of at
most six elements at the split level: Y(C') must be empty; for sixteen elements |Z| <= 2208.
usage: rz_sixteen.py SEED SECONDS"""
import sys
import time
import random
import numpy as np
from rz_lib import Counter, divisors, vp


def crt_fast(r3, m3, r5, m5, rq, mq):
    n = m3 * m5 * mq
    x = 0
    for r, mm in ((r3, m3), (r5, m5), (rq, mq)):
        M = n // mm
        if mm > 1:
            x += r * M * pow(M, -1, mm)
    return x % n


seed = int(sys.argv[1])
limit = float(sys.argv[2])
rng = random.Random(seed)


def zparts(B, n):
    ct = Counter(B, n)
    m = ct.m
    a3 = vp(n, 3)
    j1 = None
    for j in range(1, a3 + 1):
        if len(set(b % 3 ** j for b in B)) > 1:
            j1 = j
            break
    cls = {}
    for t, b in enumerate(B):
        cls.setdefault(b % 3 ** j1, []).append(t)
    K = sorted(cls.values(), key=lambda T: -len(T))
    es = divisors(n // 3 ** a3)
    ZII = np.zeros(1 << m, dtype=bool)
    ZIII = np.zeros(1 << m, dtype=bool)
    for e in es:
        mask = 0
        for d in divisors(e):
            mask |= 1 << ct.bit[d]
        nodiv = (ct.bad & np.uint64(mask)) == 0
        for j in range(1, a3 + 1):
            w = ct.has(3 ** j * e) & nodiv
            if j == j1:
                ZII |= w
            elif j > j1:
                ZIII |= w
            else:
                assert not w.any()
    a = [ct.subset_sum(T) for T in K]
    alleq = (a[0] == a[1]) & (a[1] == a[2])
    Y = ZII & ~alleq
    return tuple(len(T) for T in K), int((ZII | ZIII).sum()), int(Y.sum()), int(ZIII.sum())


SPL = {16: [(6, 6, 4)], 18: [(6, 6, 6)], 14: [(6, 6, 2), (6, 4, 4)], 12: [(6, 4, 2), (4, 4, 4)]}
REST = {8: [(4, 4), (4, 3, 1), (4, 2, 2), (3, 3, 2)], 6: [(4, 2), (3, 3), (2, 2, 2), (4, 1, 1)], 4: [(4,), (2, 2), (3, 1), (2, 1, 1)],
        2: [(2,), (1, 1)], 7: [(4, 3), (4, 2, 1), (3, 3, 1), (3, 2, 2)], 5: [(4, 1), (3, 2), (2, 2, 1), (3, 1, 1)], 3: [(3,), (2, 1), (1, 1, 1)],
        9: [(4, 4, 1), (4, 3, 2), (3, 3, 3)], 10: [(4, 4, 2), (4, 3, 3)], 1: [(1,)]}


def gen(rng):
    m3 = rng.choice([3, 3, 9])
    m5 = rng.choice([25, 25, 125])
    mq = rng.choice([1, 7, 7, 77, 49])
    n = m3 * m5 * mq
    kmax = vp(m5, 5)
    total = rng.choice([16, 16, 16, 16, 18, 14, 12])
    split = rng.choice(SPL[total])
    nD = rng.choice([10, 10, 10, 10, 9, 8])
    rest = rng.choice(REST[total - nD])
    struct = rng.choice(['b', 'b', 'c', 'c', 'a', 'near', 'rand']) if nD == 10 else 'rand'
    nl = kmax - 1
    if struct == 'a' and nl < 2:
        struct = 'b'
    if struct == 'b':
        d1 = [0, 0, 1, 1, 2, 2, 3, 3, 4, 4]
    elif struct == 'c':
        d1 = [0, 0, 0, 0, 0, 0, 1, 2, 3, 4]
    elif struct == 'a':
        d1 = [0] * 5 + [1] * 5
    elif struct == 'near':
        d1 = rng.choice([[0, 0, 0, 1, 2, 2, 3, 3, 4, 4], [0, 0, 0, 0, 0, 1, 1, 2, 3, 4], [0, 0, 0, 0, 1, 1, 2, 2, 3, 4]])
    else:
        d1 = [rng.randrange(5) for _ in range(10)]
    base = rng.randrange(mq)
    elems = []
    sev = list(range(7))
    rng.shuffle(sev)
    cnt6 = 0
    for idx in range(nD):
        dg = [d1[idx]]
        if struct == 'a':
            dg.append(idx % 5)
        while len(dg) < nl:
            dg.append(0 if rng.random() < 0.7 else rng.randrange(5))
        r = base
        if struct == 'c' and mq % 7 == 0:
            if d1[idx] == 0:
                r = (base - base % 7 + sev[cnt6]) % mq
                cnt6 += 1
            else:
                r = (base - base % 7 + sev[6]) % mq
        elif rng.random() < 0.2:
            r = rng.randrange(mq)
        elems.append([0, dg[:nl], r])
    gp = [rng.randrange(mq) for _ in range(2)]
    for ci, sz in enumerate(rest, start=1):
        dg0 = [rng.randrange(5) for _ in range(nl)]
        r0 = rng.choice(gp)
        s5 = rng.random() < 0.8
        sq = rng.random() < 0.8
        for _ in range(sz):
            elems.append([ci, dg0 if s5 else [rng.randrange(5) for _ in range(nl)], r0 if sq else rng.choice(gp)])
    slots = [t for t in range(3) for _ in range(split[t])]
    mode = rng.choice(['shuffle', 'shuffle', 'sorted'])
    if mode == 'shuffle':
        rng.shuffle(slots)
    else:
        blocks = [[t] * split[t] for t in rng.sample(range(3), 3)]
        slots = [x for b in blocks for x in b]
        if rng.random() < 0.5:
            # deal the small classes evenly over the classes of C where possible
            head = slots[:nD]
            tail = slots[nD:]
            rng.shuffle(tail)
            slots = head + tail
    B = []
    for (ci, dg, r), t in zip(elems, slots):
        r3 = t if m3 == 3 else t + 3 * rng.randrange(3)
        r5 = ci
        for lev, x in enumerate(dg):
            r5 += x * 5 ** (1 + lev)
        B.append(crt_fast(r3, m3, r5 % m5, m5, r % mq, mq))
    return n, B, (total, split, (nD,) + tuple(rest), struct)


t0 = time.time()
cnt = {}
bad = 0
maxZ = {}
while time.time() - t0 < limit:
    n, B, desc = gen(rng)
    split, Z, Y, Z3 = zparts(B, n)
    assert split == desc[1], (split, desc)
    key = (desc[0], desc[1], desc[2])
    cnt[key] = cnt.get(key, 0) + 1
    maxZ[desc[1]] = max(maxZ.get(desc[1], 0), Z)
    if Y != 0 or (desc[0] == 16 and Z > 2208):
        bad += 1
        print('VIOLATION', n, B, desc, 'Z', Z, 'Y', Y, flush=True)
tot = sum(cnt.values())
print('SUMMARY seed %d: multisets %d; violations %d; largest |Z| by 3-split %s' % (seed, tot, bad, sorted(maxZ.items())))
by = {}
for (total, split, sz), c in cnt.items():
    by[(total, split, sz[0])] = by.get((total, split, sz[0]), 0) + c
print('by (elements, 3-split, elements of D):', sorted(by.items()))
