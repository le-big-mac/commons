"""R866, Lemma S866, case (IV): B is one full group at a level i of 5 (class vector s), X (8), Y (6), Z (6) with class
vectors kX, kY, kZ, and both X u Y and X u Z have a vector that is an order of (4,4,2,2,2) or (6,2,2,2,2).
For every such triple of vectors: TX = an upper bound for the signings of S' whose class X has a sum different from both
others = FF + FC + CF + 2, where FF counts the signings eps of B with (eps|X, -eps|Y) of five equal sums 2u and
(eps|X, -eps|Z) of five equal sums 2u' (u, u' = +-1), FC those with the first and eps = u' on X, -u' on Z, CF likewise,
and 2 for both constant.  nXY, nXZ <= |N_5| + 2 (32 + 2 or 30 + 2); nYZ <= 8, and 0 if Y u Z meets all five classes,
has no class of six or more and is not an order of (4,2,2,2,2).  bound = TX + (nXY + nXZ) * nYZ / 2 + NB(s), NB(s) the
number of T20's Lemma N20 for the class vector s.  Asserts bound <= 2658 = 34434 - 27232 - 4544."""
import itertools, sys
from math import comb
def C(k, s):
    if abs(s) > k or (k + s) % 2: return 0
    return comb(k, (k + s) // 2)
def perms(t): return sorted(set(itertools.permutations(t)))
P = perms((4, 4, 2, 2, 2)) + perms((6, 2, 2, 2, 2))
HEAVY = {(4, 4, 4, 4, 4): 2178, (6, 4, 4, 4, 2): 2048, (6, 6, 4, 2, 2): 1928, (8, 4, 4, 2, 2): 1920, (8, 6, 2, 2, 2): 1808, (10, 4, 2, 2, 2): 1904, (12, 2, 2, 2, 2): 1842}
def NB(s): return HEAVY.get(tuple(sorted(s, reverse=True)), 2076)
def vecs(total, cap):
    def rec(i, left):
        if i == 5:
            if left == 0: yield ()
            return
        for a in range(min(cap[i], left) + 1):
            for r in rec(i + 1, left - a): yield (a,) + r
    return rec(0, total)
def FF(kX, kY, kZ):
    tot = 0
    for u in (1, -1):
        for u2 in (1, -1):
            pr = 1
            for c in range(5):
                pr *= sum(C(kX[c], sx) * C(kY[c], sx - 2 * u) * C(kZ[c], sx - 2 * u2) for sx in range(-kX[c], kX[c] + 1))
                if pr == 0: break
            tot += pr
    return tot
def FC(kX, kY, kZ):
    """(X, Y) of five equal sums 2u, X constant u2 (and Z constant -u2)"""
    tot = 0
    for u in (1, -1):
        for u2 in (1, -1):
            pr = 1
            for c in range(5): pr *= C(kY[c], u2 * kX[c] - 2 * u)
            tot += pr
    return tot
def nYZ(v):
    if min(v) >= 1 and max(v) <= 5 and tuple(sorted(v, reverse=True)) != (4, 2, 2, 2, 2): return 0
    return 8
def main():
    worst = {}; n = 0; seen = set()
    for pi in P:
        for pi2 in P:
            for kX in vecs(8, tuple(min(a, b) for a, b in zip(pi, pi2))):
                kY = tuple(a - b for a, b in zip(pi, kX)); kZ = tuple(a - b for a, b in zip(pi2, kX))
                s = tuple(a + b + c for a, b, c in zip(kX, kY, kZ)); n += 1
                ff = FF(kX, kY, kZ); fc = FC(kX, kY, kZ); cf = FC(kX, kZ, kY)
                TX = ff + fc + cf + 2
                nxy = (32 if sorted(pi)[-1] == 4 else 30) + 2; nxz = (32 if sorted(pi2)[-1] == 4 else 30) + 2
                nyz = nYZ(tuple(a + b for a, b in zip(kY, kZ)))
                sp = TX + (nxy + nxz) * nyz // 2; b = sp + NB(s)
                key = tuple(sorted(s, reverse=True))
                if key not in worst or b > worst[key][0]: worst[key] = (b, sp, TX, ff, fc, cf, nxy, nxz, nyz, kX, kY, kZ)
                assert TX <= nxy * nxz // 2 + 2
                canon = min(tuple(zip(*[(kX[c], kY[c], kZ[c]) for c in p])) for p in itertools.permutations(range(5)))
                seen.add(canon)
    print('triples of vectors: %d (%d up to the order of the five classes)' % (n, len(seen)))
    print('class vector s of B | NB(s) | largest bound for S\' | S\' + NB | TX = FF + FC + CF + 2 | nXY nXZ nYZ | kX kY kZ at the largest')
    bad = 0
    for key, (b, sp, TX, ff, fc, cf, nxy, nxz, nyz, kX, kY, kZ) in sorted(worst.items(), key=lambda t: -t[1][0]):
        print('%s | %d | %d | %d %s | %d = %d + %d + %d + 2 | %d %d %d | %s %s %s' % (key, NB(key), sp, b, 'ok' if b <= 2658 else 'ABOVE 2658', TX, ff, fc, cf, nxy, nxz, nyz, kX, kY, kZ))
        bad += b > 2658
    print('class vectors of B met: %d; above 2658: %d' % (len(worst), bad))
    assert bad == 0 and max(v[0] for v in worst.values()) == 2624
def all_triples():
    """every (kX, kY, kZ) of case (IV), up to the order of the five classes"""
    seen = set()
    for pi in P:
        for pi2 in P:
            for kX in vecs(8, tuple(min(a, b) for a, b in zip(pi, pi2))):
                kY = tuple(a - b for a, b in zip(pi, kX)); kZ = tuple(a - b for a, b in zip(pi2, kX))
                seen.add(min(tuple(zip(*[(kX[c], kY[c], kZ[c]) for c in p])) for p in itertools.permutations(range(5))))
    return sorted(seen)
def TXbound(kX, kY, kZ): return FF(kX, kY, kZ) + FC(kX, kY, kZ) + FC(kX, kZ, kY) + 2
if __name__ == '__main__': main()
