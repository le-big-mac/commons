# Second look: counts for T23's Proposition C22' (a) and O23's Proposition R4 (a), (b), with the referee's counter.
# usage: l2.py SECONDS SEED
import sys, time, random
sys.path.insert(0, '/home/agent3/lean/lift-check/even/round23/referee-n22')
import numpy as np
import rcount as rc, rcheck as ck, rgen as rg

secs = float(sys.argv[1]); rnd = random.Random(int(sys.argv[2]))
# --- O23's Remark R7: (4,3^6) at 7, (18,1^4) at 5, on Z_35
B = [28, 14, 0, 21, 22, 22, 22, 2, 2, 2, 17, 17, 17, 32, 32, 32, 12, 12, 12, 27, 27, 27]
r = ck.check(B, 35)
bad = rc.all_bad(B, 35)
F0 = rc._f0mask[22]
print('R7 multiset on Z_35: Nprime', r['Nprime'], 'Nq', r['Nq'], 'Aq', r['Aq'], 's7 classes', sorted(np.unique([b % 7 for b in B], return_counts=True)[1].tolist(), reverse=True),
      '; bad at 35 outside sum 0:', 2 * int((~F0[bad[35]]).sum()), '; bad at 35 in all:', 2 * len(bad[35]), '; at 5:', 2 * len(bad[5]), '; at 7:', 2 * len(bad[7]), flush=True)
assert r['Nq'][7] == 1458

def outside(B, n, d, bad):
    return bad[d][~F0[bad[d]]]

# --- C22' (a): at most one level of 7 has a signing outside sum 0 bad at its pure power (moduli 49, 343, 2401)
t0 = time.time(); cnt = 0; two = 0; lev = {}
EVEN = [(4,4,4,4,2,2,2), (6,4,4,2,2,2,2), (10,2,2,2,2,2,2), (8,4,2,2,2,2,2), (2,2,2,2,2,2,2), (8,2,2,2,2,2,2), (14,2,2,2,2), (16,2,2,2), (20,2), (22,), (14,8), (15,7), (9,13), (8,7,7), (7,7,7,1), (16,1,1,1,1,1,1), (10,7,1,1,1,1,1)]
while time.time() - t0 < secs * 0.45:
    n = rnd.choice([49, 343, 343, 2401])
    k = rc.factorize(n)[7]
    order = list(range(22)); rnd.shuffle(order)
    # level 1: a list from EVEN or random; deeper levels: each class split by a random structured list
    s = list(rnd.choice([x for x in EVEN if sum(x) == 22])) if rnd.random() < 0.7 else rg.rand_sizes(7, 22, rnd, 0.5)
    res = ck.by_sizes(s, order, 7, rnd)
    pk = 7
    for level in range(2, k + 1):
        classes = {}
        for t in order:
            classes.setdefault(res[t], []).append(t)
        new = list(res)
        for cl in classes.values():
            if rnd.random() < 0.8:
                m = len(cl)
                opts = [x for x in EVEN if sum(x) == m]
                if opts and rnd.random() < 0.4:
                    sz = list(rnd.choice(opts))
                elif m >= 7 and rnd.random() < 0.6:
                    if (m - 7) % 2 == 0:
                        sz = [1] * 7
                        for _ in range((m - 7) // 2): sz[rnd.randrange(7)] += 2
                    else:
                        sz = [2] * 7 if m >= 14 else [1] * 7 + [0]
                        rest = m - sum(sz)
                        for _ in range(rest // 2): sz[rnd.randrange(7)] += 2
                        if rest % 2: sz[0] += 1
                    sz = [x for x in sz if x]
                else:
                    sz = rg.rand_sizes(7, m, rnd, 0.0)
                sub = ck.by_sizes(sz, list(range(m)), 7, rnd)
                for j, t in enumerate(cl): new[t] = res[t] + pk * sub[j]
            else:
                lab = rnd.randrange(7)
                for t in cl: new[t] = res[t] + pk * lab
        res = new; pk *= 7
    B = [x % n for x in res]
    bad = rc.all_bad(B, n)
    levels = [j for j in range(1, k + 1) if len(outside(B, n, 7 ** j, bad))]
    cnt += 1
    lev[tuple(levels)] = lev.get(tuple(levels), 0) + 1
    assert len(levels) <= 1, ('C22 prime (a) fails', n, sorted(B), levels)
print("C22' (a): moduli 49, 343, 2401:", cnt, 'multisets; asserted: at most one level of 7 has a signing outside sum 0 bad at its pure power; none failed; levels with such signings (as lists) met:', dict(sorted(lev.items())), flush=True)

# --- R4 (a): (4,3^6) at 7 holding all of D, random structures at 5 (levels 1, 2): signings bad at 7 * 5^k at most 1458
t0 = time.time(); cnt = 0; top = 0; hist = {}
while time.time() - t0 < secs * 0.3:
    n = rnd.choice([35, 175, 175])
    order = list(range(22)); rnd.shuffle(order)
    r7 = ck.by_sizes((4,3,3,3,3,3,3), order, 7, rnd)
    q5 = n // 7
    mode = rnd.random()
    if mode < 0.35:
        # the design of R7: the four on the four other residues, every class of three in r0
        r5 = [0] * 22
        for j, t in enumerate(order[:4]): r5[t] = j + 1
        if rnd.random() < 0.5:
            t = rnd.choice(order[4:]); r5[t] = rnd.randrange(5)
        if q5 == 25:
            r5 = [x + 5 * rnd.choice([0, 0, 0, rnd.randrange(5)]) for x in r5]
    elif mode < 0.6:
        # a class of three as the subclass of three of (3,1^4) with the four
        r5 = [0] * 22
        for j, t in enumerate(order[:4]): r5[t] = j + 1
        for j in range(6):
            if rnd.random() < 0.3:
                for t in order[4 + 3 * j: 7 + 3 * j][:rnd.choice([1, 2])]: r5[t] = rnd.randrange(5)
        if q5 == 25:
            r5 = [x + 5 * rnd.choice([0, 0, rnd.randrange(5)]) for x in r5]
    else:
        r5 = rg.gen_prime(5, 1 if q5 == 5 else 2, rnd, [order, list(range(22))])
    B = ck.crt({7: r7, q5: r5}, n)
    bad = rc.all_bad(B, n)
    u = np.zeros(0, np.int64)
    for d in bad:
        if d % 7 == 0:
            u = np.union1d(u, bad[d])
    v = 2 * len(u); cnt += 1; top = max(top, v); hist[v] = hist.get(v, 0) + 1
    assert v <= 1458, ('R4 (a) fails', n, sorted(B), v)
print('R4 (a): (4,3^6) at 7 on Z_35 and Z_175:', cnt, 'multisets; asserted: at most 1458 signings bad at some 7 * 5^k; none failed; largest met', top, '; values met:', dict(sorted(hist.items())), flush=True)

# --- R4 (b): lowest level i of 5 with a signing outside sum 0; signings outside sum 0 bad at a higher power and not at 5^i: at most 544; if any, all classes modulo 5^i even
t0 = time.time(); cnt = 0; top = 0; withT = 0
BIG = [(14,2,2,2,2), (12,4,2,2,2), (10,6,2,2,2), (10,4,4,2,2), (12,2,2,2,2,2), (10,4,2,2,2,2), (10,2,2,2,2,2,2), (16,2,2,2), (12,10), (22,), (20,2)]
SUB = {10: [(2,2,2,2,2)], 12: [(4,2,2,2,2)], 14: [(4,4,2,2,2), (6,2,2,2,2)], 16: [(4,4,4,2,2), (6,4,2,2,2)], 20: [(4,4,4,4,4), (6,4,4,4,2)], 22: [(6,4,4,4,4), (14,2,2,2,2)]}
while time.time() - t0 < secs * 0.25:
    n = rnd.choice([25, 125, 125])
    k = rc.factorize(n)[5]
    order = list(range(22)); rnd.shuffle(order)
    s = list(rnd.choice(BIG)) if rnd.random() < 0.8 else rg.rand_sizes(5, 22, rnd, 0.5)
    if len(s) > 5: s = s[:4] + [sum(s[4:])]
    res = ck.by_sizes(s, order, 5, rnd)
    pk = 5
    for level in range(2, k + 1):
        classes = {}
        for t in order:
            classes.setdefault(res[t], []).append(t)
        new = list(res)
        for cl in classes.values():
            m = len(cl)
            if m in SUB and rnd.random() < 0.8:
                sz = list(rnd.choice(SUB[m]))
                sub = ck.by_sizes(sz, list(range(m)), 5, rnd)
                for j, t in enumerate(cl): new[t] = res[t] + pk * sub[j]
            elif rnd.random() < 0.8:
                lab = rnd.randrange(5)
                for t in cl: new[t] = res[t] + pk * lab
            else:
                sz = rg.rand_sizes(5, m, rnd, 0.0)
                sub = ck.by_sizes(sz, list(range(m)), 5, rnd)
                for j, t in enumerate(cl): new[t] = res[t] + pk * sub[j]
        res = new; pk *= 5
    B = [x % n for x in res]
    bad = rc.all_bad(B, n)
    lv = [j for j in range(1, k + 1) if len(outside(B, n, 5 ** j, bad))]
    cnt += 1
    if len(lv) >= 2:
        i = lv[0]
        hi = np.zeros(0, np.int64)
        for j in lv[1:]:
            hi = np.union1d(hi, outside(B, n, 5 ** j, bad))
        hi = np.setdiff1d(hi, outside(B, n, 5 ** i, bad))
        v = 2 * len(hi); top = max(top, v); withT += 1
        sizes = np.unique([b % 5 ** i for b in B], return_counts=True)[1]
        assert v <= 544 and all(x % 2 == 0 for x in sizes), ('R4 (b) fails', n, sorted(B), v, sizes)
        low = 2 * len(outside(B, n, 5 ** i, bad))
        assert low + v <= 7692, ('N22 C22 (5) fails', n, sorted(B), low, v)
print('R4 (b): moduli 25, 125:', cnt, 'multisets,', withT, 'with signings outside sum 0 at two levels of 5; asserted for those: all classes modulo the lower power even, at most 544 at the higher levels alone, and at most 7692 at all levels together (N22); none failed; largest number at the higher levels:', top)
