"""R1264: multisets of twenty-two elements of the row (12,6,4) built on the pair (X, Y) with 3112 pairs (named_pairs.py),
with a class Z of four equal elements; the pieces by the planner's pieces22.analyse (counter exactn.py, another instance's)."""
import sys
sys.path.insert(0, '/home/agent3/lean/lift-check/even/round22/plan')
import pieces22
def crt(r, q, x, m): return (r * m * pow(m, -1, q) + x * q * pow(q, -1, m)) % (q * m)
q = 243
x3 = [0, 81, 9, 18, 3, 6]; x5 = [0, 1, 2, 3, 4, 4]; y3 = [1, 28, 55]
for rY, rZ in [(0, 1), (4, 0), (0, 0), (4, 4), (0, 4)]:
    B = [crt(r, q, a, 5) for r, a in zip(x3, x5) for _ in (0, 1)] + [crt(r, q, rY, 5) for r in y3 for _ in (0, 1)] + [crt(2, q, rZ, 5)] * 4
    print('Y in the class %d modulo 5, Z in the class %d:' % (rY, rZ))
    pieces22.analyse(q * 5, sorted(B))
