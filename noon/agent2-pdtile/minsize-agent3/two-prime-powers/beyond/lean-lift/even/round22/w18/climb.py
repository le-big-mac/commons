"""W18: a climb for a large s_C (signings of S' with a witness at the split level) among multisets of eighteen elements of Z_(3M)
with classes of sizes x, y, z modulo 3 and ANY residues modulo M (no structure put in): random starts from small pools of residues,
moves of one or two elements modulo one prime power of M; the objective is 10 s_C + n_X + n_Y + n_Z (the numbers |N'| of the three
unions lead the climb where s_C is still 0).  Every value is an exact count.  A count from below; it bounds nothing from above.
usage: climb.py x y z M SECONDS SEED"""
import sys, time, math
import numpy as np
import w18lib
x, y, z, m, secs, seed = [int(a) for a in sys.argv[1:7]]
rng = np.random.default_rng(seed); n = 3 * m
pp = [q for p, q in w18lib.lib18.ppfac(m)]
r3 = [0] * x + [1] * y + [2] * z
IX = [list(range(0, x)), list(range(x, x + y)), list(range(x + y, 18))]
def crt(a, b):
    v = a
    while v % m != b: v += 3
    return v
def val(rm):
    C = [crt(a, b) for a, b in zip(r3, rm)]
    r = w18lib.analyse(C, n)
    ns = [w18lib.nprime([C[i] for i in IX[a] + IX[b]], n)[0] for a, b in ((1, 2), (0, 2), (0, 1))]
    return 10 * r['s'] + sum(ns), r, ns, C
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
    cur, rc, ns, C = val(rm); nev += 1; stall = 0
    while stall < 300 and time.time() - t0 < secs:
        new = list(rm)
        for _ in range(int(rng.integers(1, 3))):
            i = int(rng.integers(18)); q = pp[int(rng.integers(len(pp)))]
            tgt = int(rng.integers(q)) if rng.random() < 0.4 else rm[int(rng.integers(18))] % q
            v = new[i]
            while v % q != tgt: v = (v + m // q) % m
            new[i] = v
        if new == rm: continue
        v, r, ns2, C2 = val(new); nev += 1
        if v > cur: rm, cur, rc, ns, C = new, v, r, ns2, C2; stall = 0
        elif v == cur: rm, rc, ns, C = new, r, ns2, C2; stall += 1
        else: stall += 1
    s = rc['s']; hist[s] = hist.get(s, 0) + 1
    if s > overall:
        overall = s
        print('s_C', s, "|S'|", rc["S'"], "N'", rc['Np'], 'n_X, n_Y, n_Z', ns, 'n', n, sorted(C), '5:', w18lib.classes(C, 5), '25:', w18lib.classes(C, 25) if m % 25 == 0 else '-', '7:', w18lib.classes(C, 7) if m % 7 == 0 else '-', 'evals', nev, 'sec %.0f' % (time.time() - t0), flush=True)
print('END', (x, y, z), 'n', n, 'largest s_C met', overall, '; ends of climbs by s_C:', sorted(hist.items()), '; evaluations', nev)
