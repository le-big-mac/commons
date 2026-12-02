# Referee's count of the multisets of Remark B, by rblib and s24lib (all 2^24 signings, every divisor).
# usage: remb.py n  x1,x2,...,x12   (twelve pairs: each element twice)
import sys, time
from s24lib import *
n = int(sys.argv[1]); P = [int(x) for x in sys.argv[2].split(',')]
assert len(P) == 12 and all(0 <= x < n for x in P)
B = [x for x in P for _ in (0, 1)]
t0 = time.time()
j0, cl = split3(B, n)
parts = sorted(cl.values(), key=lambda v: -len(v))
print("Z_%d = %s; split level %d, sizes %s" % (n, factor(n), j0, [len(v) for v in parts]))
X, Y, Z = parts
def tree(A, q, name):
    i = 1
    while n % q**i == 0:
        c = {}
        for a in A: c[a % q**i] = c.get(a % q**i, 0) + 1
        print("   %s: classes modulo %d^%d: %s" % (name, q, i, sorted(c.values(), reverse=True)))
        i += 1
for nm, A in (("X", X), ("Y", Y), ("Z", Z)): tree(A, 3, nm)
for q in (5, 7, 11):
    if n % q == 0: tree(B, q, "B")
if n % 5 == 0:
    g = group5(B, n); i = g[0]; res = sorted(g[1])
    for nm, A in (("X", X), ("Y", Y), ("Z", Z)): print("   %s over the classes of B modulo 5^%d: %s" % (nm, i, [sum(1 for a in A if a % 5**i == r) for r in res]))
o = analyse(X, Y, Z, n)
print("   bad signings: %d of 16777216; outside F_0: %d" % (o['all'], o['tot']))
print("   |E| = %d, |S'| = %d (S_X %d, S_Y %d, S_Z %d, D %d), |III deg| = %d, |N'(B)| = %d; sum of the four: %d" % (o['E'], o['S'], o['SX'], o['SY'], o['SZ'], o['D'], o['IIIo'], o['Np'], o['E'] + o['S'] + o['IIIo'] + o['Np']))
print("   overlaps: E with III deg %d, E with N' %d, S' with III deg %d, S' with N' %d" % (o['E_IIIo'], o['E_Np'], o['S_IIIo'], o['S_Np']))
print("   III outside F_0: %d (of them in N'(B): %d)" % (o['IIIF0'], o['IIIF0_Np']))
print("   n_XY = %d, n_XZ = %d, n_YZ = %d; X u Y large: %s; X u Z large: %s; list of B: %s, heavy %s" % (o['nXY'], o['nXZ'], o['nYZ'], o['lXY'], o['lXZ'], o['s'], o['heavy']))
if 'ff' in o: print("   FF = %d, S_X outside FF: %d, N'(X u Y) outside Pure_i: %d, N'(X u Z) outside Pure_i: %d, bound of (c) for |S'|: %d" % (o['ff'], o['sxo'], o['oXY'], o['oXZ'], o['bound']))
print("   every clause of Statement C (cover, |E|, E in II), Lemma S1266 and the bounds of Theorem R1266 ASSERTED; %.0f s" % (time.time() - t0))
