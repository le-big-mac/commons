# Test (c): count() (tree counter for towers of 5 with 7, listed new signings at 11 and 13) against count_vec()
# (all vectors of sign sums, decided by reduction modulo Phi_d) on structured multisets of 16 to 28 elements in pairs:
# nested lists at 5 (two or three levels), a list at 7, sometimes lists at 11 or 13, random arrangements.
# usage: python -B test_c.py SEED COUNT
import sys, random, time
import nlib
from s_lists import parts_exact

rng = random.Random(int(sys.argv[1]))
count = int(sys.argv[2])
t0 = time.time()
tot = nz = fails = 0
big = 0
while tot < count:
    h = rng.choice([8, 9, 10, 11, 12, 13, 14])     # pairs
    levels = rng.choice([2, 2, 3])
    extra = rng.choice([[7], [7], [7, 11], [7, 13], [11], []])
    P = [5 ** levels] + extra
    n = 1
    for p in P:
        n *= p
    # tower digits of the h pairs
    digs = [[0, 0, 0] for _ in range(h)]
    idx = list(range(h))
    for lev in range(levels):
        if len(idx) < 5 and rng.random() < 0.7:
            break
        k = rng.choice([c for c in (5, 5, 5, 3, 2) if c <= len(idx)] or [1])
        lst = rng.choice(list(parts_exact(len(idx), k)))
        pos = 0
        for c, s in enumerate(lst):
            for i in idx[pos:pos + s]:
                digs[i][lev] = c
            pos += s
        idx = idx[:lst[0]]
    cols = []
    for p in extra:
        if h >= p and rng.random() < 0.8:
            lst = rng.choice(list(parts_exact(h, p)))
            col = [c for c, s in enumerate(lst) for _ in range(s)]
        else:
            col = [rng.randrange(p) for _ in range(h)]
        rng.shuffle(col)
        cols.append(col)
    els = [nlib.crt([d[0] + 5 * d[1] + 25 * d[2]] + [c[i] for c in cols], P) for i, d in enumerate(digs)]
    els = els + els
    res, mult = nlib.to_resmult(els, n)
    N = 1
    for c in mult:
        N *= c + 1
    if N > 3000000:
        continue
    v1 = nlib.count(n, res, mult)
    v2 = nlib.count_vec(n, res, mult)
    tot += 1
    nz += (v2 != 0)
    big = max(big, v2)
    if v1 != v2:
        fails += 1
        print('FAIL n=%d res=%s mult=%s count()=%d count_vec()=%d' % (n, res, mult, v1, v2), flush=True)
print('test (c): %d structured multisets in pairs (16 to 28 elements; moduli 25, 125, 175, 875, 275, 1375, 1925, 2275, 9625, 11375), %d with N\' != 0, largest count %d, failures %d  [%.0f s]' % (
    tot, nz, big, fails, time.time() - t0))
