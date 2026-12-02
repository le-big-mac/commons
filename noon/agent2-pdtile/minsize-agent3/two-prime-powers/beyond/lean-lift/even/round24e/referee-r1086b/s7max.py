# Referee: can the row's best multiset (Remark B) gain signings of S' at 3^(j_0) 7 by another placement of its
# twelve pairs in the seven classes of 7, the list (4,4,4,4,4,2,2) of 7 held (so that N' keeps its 2048 at 7)?
# (1) the formula: for a placement (k_X, k_Y, k_Z) in the seven classes, the signings outside F_0 with class sums not
#     all equal whose three slices at 7 are equal: sigma_c(X) - sigma_c(Z) = alpha, sigma_c(Y) - sigma_c(Z) = beta for all c.
# (2) the exact count (all 16777216 signings, every divisor of 467775) of the multisets built with the best placements.
import sys, time, random, itertools
import numpy as np
import refcore as rc
import placeref as pr
p = pr.p

def s7(kX, kY, kZ):
    tot = 0
    for a in range(-10, 11, 2):
        for b in range(-8, 9, 2):
            if a == 0 and b == 0: continue
            dist = {0: 1}
            for x, y, z in zip(kX, kY, kZ):
                nd = {}
                for zc in range(-z, z + 1):
                    w = p(z, zc) * p(x, zc + a) * p(y, zc + b)
                    if w:
                        for s, c in dist.items(): nd[s + zc] = nd.get(s + zc, 0) + c * w
                dist = nd
                if not dist: break
            for s, c in dist.items():
                if 3 * s + 7 * a + 7 * b != 0: tot += c
    return tot

def evecs(total, caps):
    if len(caps) == 1:
        if 0 <= total <= caps[0] and total % 2 == 0: yield (total,)
        return
    for a in range(0, min(total, caps[0]) + 1, 2):
        for rest in evecs(total - a, caps[1:]): yield (a,) + rest

def crt(res, mods):
    n = 1
    for m in mods: n *= m
    x = 0
    for r, m in zip(res, mods):
        q = n // m; x += r * q * pow(q, -1, m)
    return x % n

if __name__ == '__main__':
    t0 = time.time()
    L = (4, 4, 4, 4, 4, 2, 2)
    vals = {}
    for kZ in evecs(6, L):
        rest = tuple(u - v for u, v in zip(L, kZ))
        for kY in evecs(8, rest):
            kX = tuple(u - v for u, v in zip(rest, kY))
            v = s7(kX, kY, kZ)
            if v: vals.setdefault(v, []).append((kX, kY, kZ))
    tops = sorted(vals, reverse=True)
    print('placements of the pairs in the classes of 7 under (4,4,4,4,4,2,2): values of the formula from the top:', [(v, len(vals[v])) for v in tops[:6]])
    print('  the present placement of the twelve pairs (Remark B) has', s7((2, 2, 4, 2, 0, 0, 0), (0, 0, 0, 0, 4, 2, 2), (2, 2, 0, 0, 0, 2, 0)))
    # the pairs of Z_467775 of Remark B, by class of 3
    B11 = [21303, 96552, 176915, 199505, 282125, 299376, 306200, 336610, 343630, 390745, 426954, 441051]
    n = 467775
    cl = {}
    for b in B11: cl.setdefault(b % 3, []).append(b)
    parts = sorted(cl.values(), key=len, reverse=True)
    X, Y, Z = parts; assert (len(X), len(Y), len(Z)) == (5, 4, 3)
    def total(B):
        bad = np.zeros((4096, 4096), dtype=bool); first = {}
        for d in rc.divisors(n):
            bd = rc.badat(B, d, 12); c = int((bd & ~bad).sum())
            if c: first[d] = c
            bad |= bd
        return int(bad.sum()), first
    base, first0 = total([b for b in B11 for _ in (0, 1)])
    print('the multiset of Remark B:', base, first0)
    rnd = random.Random(7); best = (base, None)
    tries = int(sys.argv[1])
    for v in tops[:3]:
        for (kX, kY, kZ) in vals[v][:2]:
            for rep in range(tries):
                # classes 0..6 with the pairs: kX[c]/2 pairs of X etc.; which pair goes where: at random
                xs = X[:]; ys = Y[:]; zs = Z[:]; rnd.shuffle(xs); rnd.shuffle(ys); rnd.shuffle(zs)
                B = []
                for c in range(7):
                    for _ in range(kX[c] // 2): b = xs.pop(); B += [crt((b % (n // 7), c), (n // 7, 7))] * 2
                    for _ in range(kY[c] // 2): b = ys.pop(); B += [crt((b % (n // 7), c), (n // 7, 7))] * 2
                    for _ in range(kZ[c] // 2): b = zs.pop(); B += [crt((b % (n // 7), c), (n // 7, 7))] * 2
                assert len(B) == 24
                t, first = total(B)
                print('  formula', v, 'placement', kX, kY, kZ, 'total', t, '(%+d)' % (t - base), 'first bad at', {d: c for d, c in first.items() if first0.get(d) != c}, sorted(B) if t > base else ''); sys.stdout.flush()
                if t > best[0]: best = (t, sorted(B))
    print('largest total:', best, '; %.0f s' % (time.time() - t0))
