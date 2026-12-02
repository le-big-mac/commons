# rbuilt.py -- multisets of the row built from the text's named pairs of classes (a), (b), (d), (e): B = 3X u (3Y + 1) u {c, c, c, c}
# on Z_(3n), c = 2 modulo 3 and every residue modulo the part of n prime to 3.  Then Pi(3X, 3Y + 1) = Pi(X, Y), and the
# question is how many of the 6 |Pi| signings stay outside N'(B): can |III°| pass 65376 = 6 * 10896 in the row?
import time
import rcount

named = [
    ('(a)', 405, [0, 0, 18, 18, 81, 81, 164, 164, 244, 244, 252, 252], [0, 0, 0, 0, 165, 165, 330, 330], 10988),
    ('(b)', 405, [0, 0, 18, 18, 81, 81, 164, 164, 244, 244, 252, 252], [0, 0, 0, 0, 87, 87, 246, 246], 10896),
    ('(d)', 405, [0, 0, 27, 27, 81, 81, 84, 84, 249, 249, 378, 378], [0, 0, 0, 0, 245, 245, 325, 325], 10960),
    ('(e)', 2835, [0, 0, 84, 84, 378, 378, 1701, 1701, 1869, 1869, 2457, 2457], [0, 0, 0, 245, 1135, 1540, 2430, 2675], 11008),
    ('(c)', 81, [0, 0, 3, 3, 3, 3, 6, 6, 27, 27, 54, 54], [1, 1, 1, 1, 10, 10, 19, 19], 10896),
]
t0 = time.time()
for tag, n, X, Y, want in named:
    n3 = 3 * n
    m = n
    while m % 3 == 0:
        m //= 3
    p3 = n3 // m
    best = None
    for r in range(m):
        c = next(x for x in range(2, n3, 3) if x % m == r)
        B = [3 * x for x in X] + [(3 * y + 1) % n3 for y in Y] + [c] * 4
        R = rcount.pieces(n3, B)
        s = "%s on Z_%d, c = %d (c mod %d = %d): |Pi| %d (the text: %d), |III°| %d, 6|Pi| %d, pairs from III° %d, |N'(X)| %d; total %d; E %d, S' %d, N' %d; fails: %s" % (
            tag, n3, c, m, r, R['Pi'], want, R['IIIo'], 6 * R['Pi'], R['pairsIII'], R['NpX'], R['total'], R['E'], R['Sp'], R['Np'], R['fails'] if R['fails'] else 'none')
        print(s, flush=True)
        if best is None or R['IIIo'] > best[0]:
            best = (R['IIIo'], c, R['total'])
    print("   %s: largest |III°| over the %d places of the class of four: %d (c = %d, total %d)  [%d s]" % (tag, m, best[0], best[1], best[2], time.time() - t0), flush=True)
