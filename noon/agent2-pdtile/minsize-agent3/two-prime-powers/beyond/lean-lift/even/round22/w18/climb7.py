"""W18: the open case of Proposition 7: first split (6,6,6) and a union of two classes that has a signing of N' with a sum other than
+-10 (N_7 not empty).  A climb on Z_(3M), 7 | M, over all residues modulo M, for a large s_C among such multisets: the objective is
10 s_C (counted only if some union has such a signing) + 3 (number of unions with such a signing) + n_1 + n_2 + n_3.
Every value is an exact count.  A count from below; it bounds nothing from above.   usage: climb7.py M SECONDS SEED"""
import sys, time
import numpy as np
import w18lib
m, secs, seed = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3])
rng = np.random.default_rng(seed); n = 3 * m
pp = [q for p, q in w18lib.lib18.ppfac(m)]
r3 = [0] * 6 + [1] * 6 + [2] * 6
IX = [list(range(0, 6)), list(range(6, 12)), list(range(12, 18))]
def crt(a, b):
    v = a
    while v % m != b: v += 3
    return v
def val(rm):
    C = [crt(a, b) for a, b in zip(r3, rm)]
    r = w18lib.analyse(C, n)
    un = [w18lib.nprime([C[i] for i in IX[a] + IX[b]], n) for a, b in ((1, 2), (0, 2), (0, 1))]
    k7 = sum(1 for u in un if not u[2])
    return (10 * r['s'] if k7 else 0) + 3 * k7 + sum(u[0] for u in un), r, [u[0] for u in un], k7, C
t0 = time.time(); overall = -1; nev = 0; hist = {}
while time.time() - t0 < secs:
    rm = [0] * 18
    for q in pp:
        pool = [int(v) for v in rng.integers(0, q, size=int(rng.integers(2, 7)))]
        for i in range(18):
            tgt = pool[int(rng.integers(len(pool)))]
            v = rm[i]
            while v % q != tgt: v = (v + m // q) % m
            rm[i] = v
    cur, rc, ns, k7, C = val(rm); nev += 1; stall = 0
    while stall < 300 and time.time() - t0 < secs:
        new = list(rm)
        for _ in range(int(rng.integers(1, 3))):
            i = int(rng.integers(18)); q = pp[int(rng.integers(len(pp)))]
            tgt = int(rng.integers(q)) if rng.random() < 0.4 else rm[int(rng.integers(18))] % q
            v = new[i]
            while v % q != tgt: v = (v + m // q) % m
            new[i] = v
        if new == rm: continue
        v, r, ns2, k72, C2 = val(new); nev += 1
        if v > cur: rm, cur, rc, ns, k7, C = new, v, r, ns2, k72, C2; stall = 0
        elif v == cur: rm, rc, ns, k7, C = new, r, ns2, k72, C2; stall += 1
        else: stall += 1
    s = rc['s'] if k7 else -1; hist[(k7, rc['s'])] = hist.get((k7, rc['s']), 0) + 1
    if s > overall:
        overall = s
        print('s_C', rc['s'], "with", k7, "unions that have a signing of N' with a sum other than +-10; |S'|", rc["S'"], 'n_1, n_2, n_3', ns, 'n', n, sorted(C), '5:', w18lib.classes(C, 5), '7:', w18lib.classes(C, 7), 'evals', nev, 'sec %.0f' % (time.time() - t0), flush=True)
print('END n', n, 'largest s_C met with such a union:', overall, '; ends of climbs by (number of such unions, s_C):', sorted(hist.items()), '; evaluations', nev)
