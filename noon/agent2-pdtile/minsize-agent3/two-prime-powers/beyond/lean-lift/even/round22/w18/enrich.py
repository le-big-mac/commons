"""W18: from the multisets of Z_15 that exh15.py lists (one for each list of sizes modulo 5), a climb over the residues
modulo the other prime powers of m (and, with probability 0.15, modulo 5), to see whether |S' in Z| grows beyond Z_15.
Every value is an exact count (w18lib.analyse on Z_(3m)).  A count from below; it bounds nothing from above.
usage: enrich.py x y z M SECONDS SEED     (M a multiple of 5 prime to 3, e.g. 35, 175, 385, 455, 55, 65)"""
import sys, re, time, math, ast
import numpy as np
import w18lib
x, y, z, m, secs, seed = [int(a) for a in sys.argv[1:7]]
rng = np.random.default_rng(seed); n = 3 * m
lines = [l for l in open('exh15-%d%d%d.out' % (x, y, z)) if l.startswith('  (')]
structs = []
for l in lines:
    mm = re.search(r'\(\((\d+, \d+, \d+, \d+, \d+)\), \((\d+, \d+, \d+, \d+, \d+)\), \((\d+, \d+, \d+, \d+, \d+)\),', l)
    structs.append(tuple(tuple(int(a) for a in g.split(', ')) for g in mm.groups()))
pp = [q for p, q in w18lib.lib18.ppfac(m)]
def crt(r3, rm):
    for v in range(r3, n, 3):
        if v % m == rm: return v
def val(r3, rm):
    r = w18lib.analyse([crt(a, b) for a, b in zip(r3, rm)], n); return r["Z&S'"], r
t0 = time.time(); per = secs / len(structs); overall = 0
for ks in structs:
    r3 = []; r5 = []
    for r, k in enumerate(ks):
        for t in range(5): r3 += [r] * k[t]; r5 += [t] * k[t]
    best_here = -1; tstart = time.time(); nev = 0
    while time.time() - tstart < per:
        # a start: the residues modulo 5 of the structure, the residues modulo the rest of m at random with repeats
        rest = m // 5
        pool = [int(v) for v in rng.integers(0, rest, size=int(rng.integers(1, 8)))]
        rm = []
        for i in range(18):
            w = pool[int(rng.integers(len(pool)))]
            rm.append(next(v for v in range(r5[i], m, 5) if v % rest == w % rest) if math.gcd(5, rest) == 1 else (r5[i] + 5 * w) % m)
        cur, rc = val(r3, rm); nev += 1; stall = 0
        while stall < 250 and time.time() - tstart < per:
            new = list(rm)
            for _ in range(int(rng.integers(1, 3))):
                i = int(rng.integers(18)); q = pp[int(rng.integers(len(pp)))]
                if q % 5 == 0 and q == 5 and rng.random() > 0.15: continue
                tgt = int(rng.integers(q)) if rng.random() < 0.4 else rm[int(rng.integers(18))] % q
                v = new[i]
                while v % q != tgt: v = (v + m // q) % m
                new[i] = v
            if new == rm: continue
            v, r = val(r3, new); nev += 1
            if v > cur: rm, cur, rc = new, v, r; stall = 0
            elif v == cur: rm, rc = new, r; stall += 1
            else: stall += 1
        if cur > best_here:
            best_here = cur
            C = sorted(crt(a, b) for a, b in zip(r3, rm))
            if cur > overall or True:
                print('start', ks, "|S' in Z|", cur, "|S'|", rc["S'"], "N'", rc['Np'], 'n', n, C, '5:', w18lib.classes(C, 5), '7:', w18lib.classes(C, 7), '25:', w18lib.classes(C, 25) if m % 25 == 0 else '-', flush=True)
            overall = max(overall, cur)
    print('  structure', ks, 'evaluations', nev, 'best', best_here, flush=True)
print('END', (x, y, z), 'n', n, "largest |S' in Z| met", overall, 'seconds %.0f' % (time.time() - t0))
