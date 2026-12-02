# rlift2.py -- the lifts of the pair (g1) and of the pair with 11152 to twenty-four elements (3X, 3Y + 1 and four equal elements c),
# counted whole by rcount.pieces; c = 2 (and for (g1) every residue of c modulo 5).
import time
import rcount, rpairs
t0 = time.time()
n, X, Y = rpairs.NAMED['g1']
for r in range(5):
    c = next(x for x in range(2, 3 * n, 3) if x % 5 == r)
    B = [3 * x for x in X] + [(3 * y + 1) % (3 * n) for y in Y] + [c] * 4
    R = rcount.pieces(3 * n, B)
    print("(g1) lifted, Z_%d, c = %d: %s  [%d s]" % (3 * n, c, rcount.line(R), time.time() - t0), flush=True)
n, X, Y = rpairs.NAMED['big']
B = [3 * x for x in X] + [(3 * y + 1) % (3 * n) for y in Y] + [2] * 4
R = rcount.pieces(3 * n, B)
print("the pair with 11152 lifted, Z_%d, c = 2: %s  [%d s]" % (3 * n, rcount.line(R), time.time() - t0), flush=True)
