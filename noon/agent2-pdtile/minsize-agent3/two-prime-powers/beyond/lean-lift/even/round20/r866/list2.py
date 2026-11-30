"""R866, ADDED AFTER THE REPORTS: the lists behind Remarks E1b, E2b, E3b, E4b (the second referee's E1 to E4), formed again by
a program of mine from the class vectors only.
part(kA, kB): for a union with class vectors kA + kB (five classes), the largest number of its signings that are 'five equal class
   sums +-2' or constant and have ONE given part on the elements of B (the constant signing counted where its part is that part).
(1) exactly one union large (X u Y): |T_X| <= 22 * part(kY, kX), |T_Y| <= min(4 * nXY, 8 * part(kX, kY)), |T_Z| <= 88.
(2) both large: |T_X| <= FF + 2, |T_Y| <= min(4 * nXY, 8 * part(kX, kY)), |T_Z| <= min(4 * nXZ, 8 * part(kX, kZ)).
(3) B one full group (4,4,4,4,4): |S'| <= FF(X; Y, Z) + 2 + FF(Y; X, Z) + FF(Z; X, Y), over ALL triples of vectors.
Asserts the numbers 448, 468 and 66 and prints the lists."""
import itertools
from caseiv import C, FF, vecs, P, perms, NB
def part(kA, kB):
    """kB: the vector of the elements whose part is given; kA: the others"""
    best = 0
    ranges = [range(-kB[c], kB[c] + 1, 2) for c in range(5)]
    for s in itertools.product(*ranges):
        cnt = 0
        for u in (1, -1):
            pr = 1
            for c in range(5):
                pr *= C(kA[c], 2 * u - s[c])
                if pr == 0: break
            cnt += pr
        const = all(s[c] == kB[c] for c in range(5)) or all(s[c] == -kB[c] for c in range(5))
        best = max(best, cnt + (1 if const else 0))
    return best
def n5(pi): return 32 if max(pi) == 4 else 30
if __name__ == '__main__':
    # (1) exactly one large
    worst = {}; byw = {}
    for pi in P:
        for kX in vecs(8, pi):
            kY = tuple(a - b for a, b in zip(pi, kX))
            cX = part(kY, kX); bY = part(kX, kY); nxy = n5(pi) + 2
            tx = 22 * cX; ty = min(4 * nxy, 8 * bY); tot = tx + ty + 88
            key = tuple(sorted(pi, reverse=True)); w = kY[pi.index(6)] if 6 in pi else None
            if key not in worst or tot > worst[key][0]: worst[key] = (tot, tx, ty, cX, bY, kX, kY)
            if w is not None:
                byw[w] = max(byw.get(w, 0), tx + ty)
                m = [1, 1, 2, 3, 6, 10, 15]
                assert cX <= m[w] + 1 and bY <= (m[6 - w] + 1 if w <= 5 else 1), (kX, kY, cX, bY)
            else: assert cX <= 10
    for key, v in worst.items(): print('one large, sizes %s: largest 22*c + min(4n, 8b) + 88 = %d (|T_X| <= %d, |T_Y| <= %d; c = %d, b = %d) at kX %s kY %s' % ((key,) + v))
    print('sizes (6,2,2,2,2), by the number w of elements of Y in the class of six: largest |T_X| + |T_Y| bound:', sorted(byw.items()))
    REF = {0: 172, 1: 132, 2: 122, 3: 120, 4: 178, 5: 258, 6: 360}   # the report's table (by its formula m(w) + 1)
    assert all(byw[w] <= REF[w] for w in REF) and byw[6] == 360 == max(byw.values())
    one = max(v[0] for v in worst.values()); assert one == 448 and worst[(4, 4, 2, 2, 2)][0] <= 444
    print('EXACTLY ONE LARGE: |S\'| <= %d (asserted)' % one)
    # (2) both large
    wc = {}; n = 0; maxff_gap = 0
    for pi in P:
        for pi2 in P:
            for kX in vecs(8, tuple(min(a, b) for a, b in zip(pi, pi2))):
                kY = tuple(a - b for a, b in zip(pi, kX)); kZ = tuple(a - b for a, b in zip(pi2, kX)); n += 1
                s = tuple(sorted((a + b + c for a, b, c in zip(kX, kY, kZ)), reverse=True))
                ff = FF(kX, kY, kZ); ty = min(4 * (n5(pi) + 2), 8 * part(kX, kY)); tz = min(4 * (n5(pi2) + 2), 8 * part(kX, kZ))
                b = ff + 2 + ty + tz
                if s not in wc or b > wc[s][0]: wc[s] = (b, ff, ty, tz, kX, kY, kZ)
    top = sorted(wc.items(), key=lambda t: -t[1][0])
    print('both large: %d triples of vectors, %d vectors s; the largest FF + 2 + |T_Y| bound + |T_Z| bound by s:' % (n, len(wc)))
    for s, v in top[:8]: print('   s = %s: %d = %d + 2 + %d + %d at kX %s kY %s kZ %s; with NB(s) = %d: %d' % ((s,) + v + (NB(s), v[0] + NB(s))))
    assert sorted(set(v[0] for s, v in top), reverse=True)[:5] == [468, 306, 288, 268, 266] and top[0][0] == (12, 2, 2, 2, 2)
    assert max(v[0] + NB(s) for s, v in wc.items()) <= 2524
    print('BOTH LARGE: |S\'| <= 468, only at (12,2,2,2,2); every other s at most 306 (asserted); largest |S\'| + NB(s) = %d at %s' % max((v[0] + NB(s), s) for s, v in wc.items()))
    # (3) (4,4,4,4,4): all triples
    cnt = 0; hist = {}; arg = {}
    for kX in vecs(8, (4,) * 5):
        rem = tuple(4 - a for a in kX)
        for kY in vecs(6, rem):
            kZ = tuple(a - b for a, b in zip(rem, kY)); cnt += 1
            fx, fy, fz = FF(kX, kY, kZ), FF(kY, kX, kZ), FF(kZ, kX, kY); b = fx + 2 + fy + fz
            hist[b] = hist.get(b, 0) + 1
            canon = min(tuple(zip(*[(kX[c], kY[c], kZ[c]) for c in p])) for p in itertools.permutations(range(5)))
            arg.setdefault(b, set()).add((canon, fx, fy, fz))
    print('(4,4,4,4,4): %d triples of vectors; value of FF_X + 2 + FF_Y + FF_Z: number of triples: %s' % (cnt, sorted(hist.items())))
    mx = max(hist); assert mx == 66 and len(arg[66]) == 1 and sorted(hist)[-2] <= 34
    print('   66 only for the class of triples (kX, kY, kZ) = %s with FF_X, FF_Y, FF_Z = %s; every other triple at most %d (asserted)' % (list(arg[66])[0][0], list(arg[66])[0][1:], sorted(hist)[-2]))
    print('THE THEOREM AGAIN: |S\'| <= max(418, 448, 468) = 468; 468 + 2178 = %d, row <= %d; with Lemma N20 as returned: max(66 + 2178, 468 + 1842, 448 + 2076) = %d, row <= %d' % (468 + 2178, 27232 + 4544 + 468 + 2178, max(66 + 2178, 468 + 1842, 448 + 2076), 27232 + 4544 + max(66 + 2178, 468 + 1842, 448 + 2076)))
