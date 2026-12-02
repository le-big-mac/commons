"""the frame (Statements 1, 3, 4) on multisets of the row (20,2,2) that need not be of the list (6,6,4,4,4):
residues modulo the other primes drawn from small pools (many coincidences), split level 1 or 2.  usage: t9.py SEED SECONDS"""
import sys, time
import numpy as np
import refcount as rc, refframe as rf

seed, secs = int(sys.argv[1]), float(sys.argv[2])
rng = np.random.default_rng(seed)
t0 = time.time()
cnt = 0; ntw = 0; nS = 0; maxS = 0; nlist = 0
while time.time() - t0 < secs:
    k3 = int(rng.integers(1, 3)); j0 = int(rng.integers(1, k3 + 1))
    others = [[5, 7], [5, 7, 11], [25, 7], [5, 49], [7, 11], [5, 7, 17], [35 // 5, 13], [5, 7, 13]][int(rng.integers(8))]
    mods = [3 ** k3] + others
    low = int(rng.integers(3 ** (j0 - 1)))
    pool = int(rng.integers(2, 8))
    B = []
    for s in range(24):
        d = 0 if s < 20 else (1 if s < 22 else 2)
        hi = int(rng.integers(3 ** (k3 - j0))) if k3 > j0 else 0
        res = [low + 3 ** (j0 - 1) * d + 3 ** j0 * hi] + [int(rng.integers(min(m, pool))) * (m // min(m, pool) if rng.integers(2) else 1) % m for m in others]
        B.append(rc.crt(res, mods))
    if rng.integers(2):      # P' = P modulo the other primes (so that S can be large)
        m0 = int(np.prod(others))
        for a, b in ((20, 22), (21, 23)):
            B[b] = rc.crt([B[b] % mods[0], B[a] % m0], [mods[0], m0])
    n = int(np.prod(mods))
    r = rf.analyse(B[:20], B[20:22], B[22:], n)
    assert r['j0'] == j0
    cnt += 1
    ntw += int(r['twiceA'] > 0 or r['twiceAp'] > 0); nS += int(r['S'] > 0); maxS = max(maxS, r['S'])
    print('n=%d j0=%d pool=%d | %s | B=%s' % (n, j0, pool, rf.line(r), B), flush=True)
print('ALL ASSERTIONS HELD (Statements 1, 3, 4) on %d multisets of the row; S not empty in %d; largest |S| %d; with a value of eta or eta\' taken twice: %d; %.0f s' % (cnt, nS, maxS, ntw, time.time() - t0))
