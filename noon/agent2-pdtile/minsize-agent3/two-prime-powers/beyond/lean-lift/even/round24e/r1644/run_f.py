"""Role R1644, test run (f): the placements in which A = B \\ Z and A' = B \\ Y are full groups (10,4,2,2,2) or
(12,2,2,2,2) with a second level of 5 in the large class (T20's sets T(A, i), T''): the terms 6*t(a) + 6*t(a') of
Lemma S.  Z_42525, the best multiset's 3-parts.  Every statement is ASSERTED by cnt1644.analyse.
usage: run_f.py seed"""
import sys, random
import cnt1644, arith1644 as ar
rnd = random.Random(int(sys.argv[1]))
def crt(res, mods):
    n = 1
    for m in mods: n *= m
    x = 0
    for r, m in zip(res, mods):
        q = n // m; x += r * q * pow(q, -1, m)
    return x % n
X = [978, 3165, 3189, 3402, 3648, 5112, 5850, 8319]
C3 = [x % 243 for x in X for _ in (0, 1)]; C7 = [x % 7 for x in X for _ in (0, 1)]
Y3 = 3646 % 243; Z3 = 8021 % 243
def case(name, s, y, z, digC, digY, digZ, seven):
    def lay(vec, dig):
        out = []
        for t in range(5):
            d = dig.get(t, [0] * vec[t]); assert len(d) == vec[t], (name, t)
            out += [t + 5 * x for x in d]
        return out
    c = [st - yt - zt for st, yt, zt in zip(s, y, z)]
    c25, y25, z25 = lay(c, digC), lay(y, digY), lay(z, digZ)
    r7 = (C7 + [6] * 8) if seven == 'best' else [rnd.randrange(7) for _ in range(24)]
    mods = [243, 25, 7]
    B = [crt([a, b, d], mods) for a, b, d in zip(C3 + [Y3] * 4 + [Z3] * 4, c25 + y25 + z25, r7)]
    r = cnt1644.analyse(243 * 25 * 7, B[:16], B[16:20], B[20:], name + ', 7:' + seven)
    return r
mx = 0
for seven in ('best', 'rand'):
    for r in (
        case('f1 (14,4,2,2,2), both in the fourteen, A and A\' (10,4,2,2,2) with the ten as (2,2,2,2,2)', (14,4,2,2,2), (4,0,0,0,0), (4,0,0,0,0), {0: [0,0,1,1,2,2]}, {0: [3,3,4,4]}, {0: [3,3,4,4]}, seven),
        case('f2 (16,2,2,2,2), both in the sixteen, A and A\' (12,2,2,2,2) with the twelve as (4,2,2,2,2)', (16,2,2,2,2), (4,0,0,0,0), (4,0,0,0,0), {0: [0,0,0,0,1,1,2,2]}, {0: [3,3,4,4]}, {0: [3,3,4,4]}, seven),
        case('f3 (12,4,4,2,2), two and two in the twelve and a four, the ten of A as (2,2,2,2,2)', (12,4,4,2,2), (2,2,0,0,0), (2,2,0,0,0), {0: [0,0,1,1,2,2,3,3]}, {0: [4,4]}, {0: [4,4]}, seven),
        case('f4 (10,4,4,4,2), two and two in two fours, the ten in C as (2,2,2,2,2)', (10,4,4,4,2), (0,2,2,0,0), (0,2,2,0,0), {0: [0,0,1,1,2,2,3,3,4,4]}, {}, {}, seven),
        case('f5 (12,6,2,2,2), two and two in the twelve and the six, the ten of A as (2,2,2,2,2)', (12,6,2,2,2), (2,2,0,0,0), (2,2,0,0,0), {0: [0,0,1,1,2,2,3,3]}, {0: [4,4]}, {0: [4,4]}, seven),
        case('f6 (16,2,2,2,2), both in the sixteen, the twelve of A as (2,2,2,2,2) and two', (16,2,2,2,2), (4,0,0,0,0), (4,0,0,0,0), {0: [0,0,1,1,2,2,0,0]}, {0: [3,3,4,4]}, {0: [3,3,4,4]}, seven),
        case('f7 (14,4,2,2,2), both in the fourteen, Y and Z laid differently', (14,4,2,2,2), (4,0,0,0,0), (4,0,0,0,0), {0: [0,0,1,1,2,2]}, {0: [3,3,4,4]}, {0: [0,1,3,4]}, seven)):
        mx = max(mx, r.get('S_other', 0))
print('run (f): 14 multisets, every assertion passed; largest "other" met: %d' % mx)
