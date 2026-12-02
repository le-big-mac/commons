"""the frame (Statements 1, 3, 4) on built multisets of the row that are NOT of the list (6,6,4,4,4): other sizes at 5
(heavy and not heavy), the record's structures at 7 and 11 or random ones, split level 1 or 2.  usage: t10.py SEED SECONDS"""
import sys, time
import numpy as np
import refcount as rc, refframe as rf, build

seed, secs = int(sys.argv[1]), float(sys.argv[2])
rng = np.random.default_rng(seed)
t0 = time.time()
SIZ = [(8, 4, 4, 4, 4), (10, 4, 4, 4, 2), (6, 6, 6, 4, 2), (8, 6, 4, 4, 2), (7, 6, 4, 4, 3), (7, 5, 4, 4, 4), (9, 5, 4, 3, 3), (12, 4, 4, 2, 2), (5, 5, 5, 5, 4), (8, 8, 4, 2, 2)]
cnt = 0; ntw = 0; nS = 0; maxS = 0; by = {}
while time.time() - t0 < secs:
    sizes = SIZ[cnt % len(SIZ)]
    while True:
        fixed = tuple(int(x) for x in rng.integers(5, size=4))
        if rng.integers(2):
            fixed = (fixed[0], fixed[0], fixed[0], fixed[0]) if rng.integers(2) else (fixed[0], fixed[1], fixed[0], fixed[1])
        rest = list(sizes)
        for f in fixed:
            rest[f] -= 1
        if min(rest) >= 0:
            break
    build.SIZES5 = list(sizes)
    build.PLACE['free'] = [fixed]
    k3 = int(rng.integers(1, 3)); j0 = int(rng.integers(1, k3 + 1))
    m7 = ['rand', 'rec', 'rec', 'rec2', 'recsplit'][int(rng.integers(5))]
    m11 = [None, 'rec', 'rand'][int(rng.integers(3))]
    C, P, Pp, n = build.make(rng, 'free', k3=k3, j0=j0, a5=1, i5=1, mode7=m7, b7=1, mode11=m11, eqpair=bool(rng.integers(4) > 0), pairsC=bool(rng.integers(2)))
    r = rf.analyse(C, P, Pp, n)
    assert r['j0'] == j0
    cnt += 1
    ntw += int(r['twiceA'] > 0 or r['twiceAp'] > 0); nS += int(r['S'] > 0); maxS = max(maxS, r['S'])
    b = by.setdefault(sizes, [0, 0]); b[0] += 1; b[1] = max(b[1], r['S'])
    print('sizes at 5 %s pairs %s n=%d j0=%d m7=%s m11=%s | %s | B=%s' % (sizes, fixed, n, j0, m7, m11, rf.line(r), C + P + Pp), flush=True)
print('by sizes at 5 (multisets, largest |S|):', by)
print('ALL ASSERTIONS HELD (Statements 1, 3, 4) on %d multisets of the row not of the list; S not empty in %d; largest |S| %d; with a value of eta or eta\' taken twice: %d; %.0f s' % (cnt, nS, maxS, ntw, time.time() - t0))
