# v4_scan.py -- the last replacements: the exact heavy rows with one large even class and two odd classes (all 2450
# families of F6a) at EVERY even size from 602 to 1098 and from 1302 to 4000; the largest, to stand beside 0.237066 at
# 1182 (every even size from 1100 to 1300: v2_numbers.py).  Referee l2ac formed nine leading families on these ranges.
import time
import tail_lib as tl

t0 = time.time()
N = tl.Numbers('circ', dict(tl.HYP))
fam = [(y, z) for z in range(3, 101, 2) for y in range(z, 201 - z, 2)]
best = {}
for name, rng in (('602 to 1098', range(602, 1099, 2)), ('1302 to 4000', range(1302, 4001, 2))):
    b = (0, 1, None)
    for m in rng:
        Mm = tl.M(m)
        for y, z in fam:
            k, v = tl.even_row(N, (m - y - z, y, z))
            if v * b[1] > b[0] * Mm:
                b = (v, Mm, (m - y - z, y, z))
        tl._rows.clear()
    q = -((-b[0] * 10 ** 6) // b[1])
    print('every even size from %s (%d sizes, %d families each): largest exact row 0.%06d (rounded up) at the row %s of %d; %.0f s' % (
        name, len(rng), len(fam), q, b[2], sum(b[2]), time.time() - t0), flush=True)
