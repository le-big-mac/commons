"""Role R1644, test run (a): the best multiset known of the row (pairs on Z_8505, the coordinator's) and the planner's
three variants of chk1644.py, as single elements through cnt1644.analyse; the pieces must be the planner's.
usage: run_a.py"""
import cnt1644
def crt(res, mods):
    n = 1
    for m in mods: n *= m
    x = 0
    for r, m in zip(res, mods):
        q = n // m; x += r * q * pow(q, -1, m)
    return x % n
n = 8505
X = [978, 3165, 3189, 3402, 3648, 5112, 5850, 8319]; Yp = [3646, 3646]; Zp = [8021, 8021]
r = cnt1644.analyse(n, [x for x in X for _ in (0, 1)], [3646] * 4, [8021] * 4, 'best known (pairs)')
assert (r['outside'], r['S'], r['IIIo'], r['Np']) == (500810, 8706, 79488, 30520)
def build(rx, ry, rz):
    return [crt([p % 243, q, p % 7], [243, 5, 7]) for p, q in zip(X + Yp + Zp, rx + ry + rz)]
for name, (rx, ry, rz), want in (
    ('V1 (8,6,4,4,2), Y u Z the class of eight', ([0, 0, 0, 2, 2, 3, 3, 4], [1, 1], [1, 1]), (382096 + 8192 + 79488 + 28672, 8192, 79488, 28672)),
    ('V2 (6,6,4,4,4), Y and Z two and two in a six and a four', ([1, 2, 2, 2, 3, 3, 4, 4], [1, 0], [1, 0]), (382096 + 3392 + 79488 + 30664, 3392, 79488, 30664))):
    P = build(rx, ry, rz)
    r = cnt1644.analyse(n, [x for x in P[:8] for _ in (0, 1)], [P[8], P[8], P[9], P[9]], [P[10], P[10], P[11], P[11]], name)
    assert (r['outside'], r['S'], r['IIIo'], r['Np']) == want, (r, want)
print('run (a): all assertions passed')
