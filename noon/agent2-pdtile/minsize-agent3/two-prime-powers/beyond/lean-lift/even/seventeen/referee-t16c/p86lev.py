# Referee, second look: Remark P86' as worded, against exact counts.  For pairs (C of eight, K of six) on one modulus:
# the number of pairs of bad signings at one common divisor, not both of sum 0, by the relation of the split levels
# and by whether O_8, O_6 are empty.  Z_9: every multiset that contains 0; other moduli: random or built.
import sys, time, random, math, itertools
sys.path.insert(0, '/home/agent3/lean/lift-check/even/seventeen/referee-t16c')
import rflib as L
import numpy as np
from collections import Counter
secs = float(sys.argv[1]); rng = random.Random(int(sys.argv[2])); t0 = time.time()
def pattern(B, n):
    A = L.analyse(list(B), n, half=False); S = A['S']; sums = S.sum(axis=1)
    ds = sorted(A['bm']); code = np.zeros(len(S), dtype=np.int64)
    for i, d in enumerate(ds): code |= (A['bm'][d].astype(np.int64) << i)
    keep = code != 0
    c = Counter(zip(code[keep].tolist(), (sums[keep] == 0).tolist()))
    hasO = any((not z) for (m, z) in c)
    return (tuple(sorted(c.items())), A['j0'] if A['j0'] is not None else 99, hasO), A['sizes']
def ppowers(n):
    out = []; p = 3
    while n > 1:
        if n % p == 0:
            q = 1
            while n % p == 0: n //= p; q *= p
            out.append(q)
        p += 2
    return out
def crt(res, mods):
    n = math.prod(mods); x = 0
    for r, m in zip(res, mods):
        M = n // m; x += r * M * pow(M, -1, m)
    return x % n
def rand_multiset(n, m):
    k = rng.random()
    if k < 0.4:
        pool = [rng.randrange(n) for _ in range(rng.randint(2, 6))]; return [rng.choice(pool) for _ in range(m)]
    pp = ppowers(n); pools = [rng.sample(range(q), min(q, rng.randint(1, 5))) for q in pp]; B = []
    while len(B) < m:
        x = crt([rng.choice(pl) for pl in pools], pp); B.append(x)
        if rng.random() < 0.4 and len(B) < m: B.append(x)
    return B
best = {}; fails = 0; npairs = 0
def run(n, PC, PK):
    global fails, npairs
    for (pc, jc, oc), (BC, spc) in PC.items():
        for (pk, jk, ok), (BK, spk) in PK.items():
            v = 0
            for (m1, z1), c1 in pc:
                for (m2, z2), c2 in pk:
                    if (m1 & m2) and not (z1 and z2): v += c1 * c2
            npairs += 1
            rel = 'j6=j8' if jk == jc else ('j6>j8' if jk > jc else 'j6<j8')
            both = oc and ok
            key = (rel, 'both non-empty' if both else 'one of O_8, O_6 empty')
            if v > best.get(key, (0,))[0]: best[key] = (v, n, sorted(BC), sorted(BK))
            lim = {'j6=j8': 128, 'j6>j8': 208, 'j6<j8': 204}[rel] if both else 160
            if v > lim:
                fails += 1; print('FAILURE', key, v, n, sorted(BC), sorted(BK), flush=True)
PC = {}; PK = {}
for rest in itertools.combinations_with_replacement(range(9), 7):
    p, sp = pattern((0,) + rest, 9); PC.setdefault(p, ((0,) + rest, sp))
for rest in itertools.combinations_with_replacement(range(9), 5):
    p, sp = pattern((0,) + rest, 9); PK.setdefault(p, ((0,) + rest, sp))
run(9, PC, PK); print('Z_9, every multiset that contains 0: patterns', len(PC), len(PK), 'pairs of patterns so far', npairs, flush=True)
mods = [27, 45, 81, 135, 63, 243]
share = (secs - (time.time() - t0)) / len(mods)
for n in mods:
    t1 = time.time(); PC = {}; PK = {}; cnt = 0
    while time.time() - t1 < share * 0.7:
        B = rand_multiset(n, 8); p, sp = pattern(B, n); PC.setdefault(p, (B, sp))
        B = rand_multiset(n, 6); p, sp = pattern(B, n); PK.setdefault(p, (B, sp)); cnt += 1
    run(n, PC, PK); print('Z_%d, random or built: %d multisets of each size, patterns %d and %d' % (n, cnt, len(PC), len(PK)), flush=True)
print('pairs of patterns in all:', npairs, '; failures against Remark P86\' (both non-empty: 128, 208, 204 by levels; one empty: 160):', fails)
for key in sorted(best): print('  largest for', key, ':', best[key])
print('seconds %.0f' % (time.time() - t0))
