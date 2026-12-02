"""R1284, after the referees' reports: the finer count of the 3-split (7,5) in case (C3) of Lemma A128 (R1264's count
in its proof of Lemma A22 (C2b); referee r1284a checked its premise), ASSERTED on pairs of that case.
t_pairs.py is used unchanged (its generator and its analyse); only its two tables for (7,5) are replaced here before a
pair is analysed: sub-case (iii) reads min(10080, 5040 + 72 M_Y) + 168 |O(Y)|, that is 8592, 8112, 6816, 6336, 6384, 6048
for (6,2), (4,2,2), (5,3), (3,3,2), (6,1,1), (4,3,1), and the 3-split has 10080.
ASSERTED for every pair: all that t_pairs.py asserts, with these numbers; and for X of 3-split (7,5) the premise:
with a_N, a_S the numbers of the signings of III(X) outside F_0 whose part on X_5 has five equal signs, has sum +-3:
a_N <= 56, a_N + a_S <= 128, and no other part occurs.
usage: t_pairs75.py family seed seconds     family: x75 | top"""
import sys, random, time
import numpy as np
import t_pairs as T
import r1284lib as L

MY = {(4, 2, 2): 24, (6, 2): 40, (5, 3): 6, (4, 3, 1): 0, (3, 3, 2): 4}
OT = {(4, 2, 2): 8, (6, 2): 4, (5, 3): 8, (4, 3, 1): 6, (3, 3, 2): 6}
NEW = {k: min(144 * 70, 72 * 70 + 72 * MY[k]) + 168 * OT[k] for k in MY}
NEW[(6, 1, 1)] = max(72 * 70 + 72 * (8 - o) + 168 * o for o in range(9))
assert NEW == {(4, 2, 2): 8112, (6, 2): 8592, (5, 3): 6816, (3, 3, 2): 6336, (6, 1, 1): 6384, (4, 3, 1): 6048}
T.SUB75 = NEW; T.C3TAB[(7, 5)] = 10080
assert max(max(NEW.values()), 5488, 10080) == 10080


def premise(n, X):
    jX, cX = L.split(X, n)
    if tuple(len(c) for c in cX) != (7, 5): return None
    sg = L.signs(12); tot = sg.sum(axis=1); s5 = sg[:, cX[1]].sum(axis=1)
    iii = np.zeros(4096, dtype=bool)
    for d in L.divisors(n):
        if L.v3(d) > jX: iii |= L.bad_at(X, d, sg)
    iii &= tot != 0
    aN = int((iii & (np.abs(s5) == 5)).sum()); aS = int((iii & (np.abs(s5) == 3)).sum())
    assert aN + aS == int(iii.sum()), ('another part on X_5', n, X)
    assert aN <= 56 and aN + aS <= 128, ('premise', n, X, aN, aS)
    return aN, aS


if __name__ == '__main__':
    family, seed, secs = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
    rng = random.Random(seed); t0 = time.time(); cnt = 0; n75 = 0; stat = {}; maxN = maxS = maxNS = 0
    while time.time() - t0 < secs:
        n, X, Y = T.gen(family, rng)
        case, sub, P, bound, nN, oS, oY, nW = T.analyse(n, X, Y)
        cnt += 1
        pr = premise(n, X)
        if pr is None: continue
        n75 += 1; maxN = max(maxN, pr[0]); maxS = max(maxS, pr[1]); maxNS = max(maxNS, sum(pr))
        if case.startswith('C3'):
            s = stat.setdefault(case + sub, [0, -1, 0])
            s[0] += 1
            if P > s[1]: s[1], s[2] = P, bound
    print('family %s, seed %d: %d pairs (X, Y) counted exactly, %d of them with X of 3-split (7,5), no assertion failed; largest a_N met: %d (allowed 56), largest a_S met: %d, largest a_N + a_S met: %d (allowed 128)' % (family, seed, cnt, n75, maxN, maxS, maxNS))
    print('case with the finer numbers | pairs of classes | largest |Pi| met | its number')
    for key in sorted(stat): print('%s | %d | %d | %d' % (key, stat[key][0], stat[key][1], stat[key][2]))
    print('%d s' % (time.time() - t0))
