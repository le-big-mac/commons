"""Role R8, ADDED AFTER THE TWO REFEREES' REPORTS: the tests of test864.py and hand864.py again, with further assertions
for the statements added after the reports.  The two programs are run unchanged (their text is executed here), with
their function check18 wrapped: after every assertion of test864.check18 (G1 to G5, H1 to H4, K1 to K4), for the same
multiset B with 3-split (8,6,4):
  S1  Fact (S), signing by signing: for every signing of S' and every two classes with different sums, the pair
      (eps|C, -eps|C') lies in N'(C u C') (counted from the definition)
  S2  the sharper form of (1), signing by signing: for every signing of S' there is ONE divisor e > 1 prime to 3 at
      which all three pairs (eps|C, -eps|C') are bad; and |T_X| <= P_X, |T_Y| <= P_Y, |T_Z| <= P_Z, where P_C is the
      number of pairs of signings of the two sub-multisets that contain C, both in N', bad at one common divisor,
      agreeing on C
  R1  under one full group (4,4,4,4,2) at a level of 5: |S'| <= 16; <= 8 if n_X != 0 and n_Y = 0; <= 4 if both are not 0,
      and then T_X and T_Y are empty; |S'| + |N'| <= 560
  R2  under one full group (6,4,4,2,2): |S'| <= 136; |S'| <= 34 if n_X != 0; n_X != 0 => n_Y is 0 or 8; |S'| + |N'| <= 648
  R3  the final T18's Remark N18' (i), (ii) as used: P5 is not one of 141..159, 163..168; P5 <= 140 => |N'| <= 428;
      140 < P5 <= 256 => |N'| <= P5 + 32            (P5 = signings outside F_0 bad at a power of 5)
  R4  |III outside F_0| > 1224 => the class X of eight has 3-split (4,2,2) and the class Y of six splits at a deeper level
usage: after864.py test MODE SEED SECONDS     (the modes of test864.py)
       after864.py hand KIND SEED SECONDS     (the kinds of hand864.py)"""
import sys, types
import numpy as np
from collections import Counter
import lib18, r8lib
prog, mode, seed, secs = sys.argv[1:5]
G = {}
def idx_of(v):
    if v[0] < 0: v = [-x for x in v]
    return sum(1 << (k - 1) for k in range(1, len(v)) if v[k] < 0)
def vec_of(i, m):
    return [1] + [(-1 if (i >> (k - 1)) & 1 else 1) for k in range(1, m)]
def split3(C, n):
    j = 1
    while n % 3 ** j == 0:
        c = Counter(x % 3 ** j for x in C)
        if len(c) > 1: return j, tuple(sorted(c.values(), reverse=True))
        j += 1
    return 99, (len(C),)
def _wrap(orig):
    def check18(B, n, tag, do14=True):
        out = orig(B, n, tag, do14)
        stat, mx, met = G['stat'], G['mx'], G['met']
        X, Y, Z = out['classes']; A = out['masks']['A']; Sm = out['masks']['S']
        BX = [B[k] for k in X]; BY = [B[k] for k in Y]; BZ = [B[k] for k in Z]
        subs = {'X': (BY + BZ, Y, Z), 'Y': (BX + BZ, X, Z), 'Z': (BX + BY, X, Y)}      # A^C with its two classes in order
        divs = [d for d in lib18.divisors(n) if d % 3 and d > 1]
        raw = {}; Np = {}
        for c, (M, _, _) in subs.items():
            m = len(M); S = lib18.signs(m); nz = r8lib.sums_of(m) != 0
            raw[c] = {d: lib18.bad_at(M, d, S) for d in divs}
            tot = np.zeros(len(S), dtype=bool)
            for d in divs: tot |= raw[c][d]
            Np[c] = tot & nz
        nX, nY, nZ = (2 * int(Np[c].sum()) for c in 'XYZ')
        tX = tY = tZ = 0
        for t in np.nonzero(Sm)[0]:
            e = A[t].astype(int)
            sums = {'X': int(e[X].sum()), 'Y': int(e[Y].sum()), 'Z': int(e[Z].sum())}
            ix = {}
            for c, (M, C1, C2) in subs.items():
                ix[c] = idx_of([int(e[k]) for k in C1] + [-int(e[k]) for k in C2])
            for c, (a, b) in (('X', ('Y', 'Z')), ('Y', ('X', 'Z')), ('Z', ('X', 'Y'))):
                if sums[a] != sums[b]:
                    assert Np[c][ix[c]], ('S1 Fact (S)', B, n, int(t), c)
            assert any(raw['X'][d][ix['X']] and raw['Y'][d][ix['Y']] and raw['Z'][d][ix['Z']] for d in divs), ('S2 common divisor', B, n, int(t))
            if sums['X'] != sums['Y'] and sums['X'] != sums['Z']: tX += 2
            if sums['Y'] != sums['X'] and sums['Y'] != sums['Z']: tY += 2
            if sums['Z'] != sums['X'] and sums['Z'] != sums['Y']: tZ += 2
            if len(set(sums.values())) == 3: stat['signings of S\' with three different sums (half count)'] += 1
        # P_C: pairs in N' x N', bad at one common divisor, agreeing on C (as whole signings: 2 for each pair of halves)
        def pairs(c1, c2, pos1, pos2):
            m1, m2 = len(subs[c1][0]), len(subs[c2][0]); cnt = 0
            for a in np.nonzero(Np[c1])[0]:
                va = vec_of(int(a), m1); pa = [va[k] for k in pos1]
                for b in np.nonzero(Np[c2])[0]:
                    vb = vec_of(int(b), m2); pb = [vb[k] for k in pos2]
                    if (pa == pb or pa == [-x for x in pb]) and any(raw[c1][d][a] and raw[c2][d][b] for d in divs): cnt += 2
            return cnt
        PX = pairs('Z', 'Y', range(0, 8), range(0, 8))            # X in X+Y and in X+Z
        PY = pairs('Z', 'X', range(8, 14), range(0, 6))           # Y in X+Y and in Y+Z
        PZ = pairs('Y', 'X', range(8, 12), range(6, 10))          # Z in X+Z and in Y+Z
        assert tX <= PX and tY <= PY and tZ <= PZ, ('S2 pairs', B, n, (tX, tY, tZ), (PX, PY, PZ))
        if 2 * PX < nY * nZ: stat['multisets with P_X below n_Y n_Z / 2'] += 1
        if 2 * PY < nX * nZ: stat['multisets with P_Y below n_X n_Z / 2'] += 1
        if 2 * PZ < nX * nY: stat['multisets with P_Z below n_X n_Y / 2'] += 1
        if tX and tX == PX: met['|T_X| = P_X with T_X not empty'] += 1
        if tY and tY == PY: met['|T_Y| = P_Y with T_Y not empty'] += 1
        if tZ and tZ == PZ: met['|T_Z| = P_Z with T_Z not empty'] += 1
        stat['eighteen through the added assertions'] += 1
        S, N, III = out['S'], out['N'], out['III']
        # R3
        P5 = np.zeros(len(A), dtype=bool)
        for i in range(1, G['pow5'](n) + 1): P5 |= lib18.bad_at(B, 5 ** i, A)
        p5 = 2 * int((P5 & (A.sum(axis=1, dtype=np.int64) != 0)).sum())
        assert not (141 <= p5 <= 159 or 163 <= p5 <= 168), ('R3 (i)', B, n, p5)
        if p5 <= 140: assert N <= 428, ('R3 (ii) low', B, n, p5, N); mx['N with at most 140 at the powers of 5'] = max(mx['N with at most 140 at the powers of 5'], N); mx['S + N with at most 140 at the powers of 5'] = max(mx['S + N with at most 140 at the powers of 5'], S + N)
        elif p5 <= 256: assert N <= p5 + 32, ('R3 (ii) mid', B, n, p5, N)
        # R4
        if III > 1224:
            jx, sx = split3(BX, n); jy, sy = split3(BY, n)
            assert sx == (4, 2, 2) and jy > jx, ('R4', B, n, III, sx, jx, jy); stat['III above 1224 (asserted: X is (4,2,2), Y splits deeper)'] += 1
        mx['III'] = max(mx['III'], III)
        og = G['one_full_group'](B, n)
        if og is not None:
            i, res = og; q = 5 ** i
            s = tuple(sum(1 for b in B if b % q == r) for r in res)
            key = 'S + N, structure %s' % (s,)
            mx[key] = max(mx[key], S + N); mx['S, structure %s' % (s,)] = max(mx['S, structure %s' % (s,)], S)
            if s == (4, 4, 4, 4, 2):
                assert S <= 16 and S + N <= 560, ('R1', B, n, S, N)
                if nX and not nY: assert S <= 8, ('R1 second case', B, n, S); stat['(4,4,4,4,2): n_X != 0, n_Y = 0'] += 1; mx['S under (4,4,4,4,2), n_X != 0, n_Y = 0'] = max(mx['S under (4,4,4,4,2), n_X != 0, n_Y = 0'], S)
                elif nX and nY: assert S <= 4 and tX == 0 and tY == 0, ('R1 third case', B, n, S, tX, tY); stat['(4,4,4,4,2): n_X != 0, n_Y != 0'] += 1; mx['S under (4,4,4,4,2), n_X != 0, n_Y != 0'] = max(mx['S under (4,4,4,4,2), n_X != 0, n_Y != 0'], S)
                else: stat['(4,4,4,4,2): n_X = 0'] += 1; mx['S under (4,4,4,4,2), n_X = 0'] = max(mx['S under (4,4,4,4,2), n_X = 0'], S)
                if S + N == 560: met['|S\'| + |N\'| = 560 under (4,4,4,4,2)'] += 1
            if s == (6, 4, 4, 2, 2):
                assert S <= 136 and S + N <= 648, ('R2', B, n, S, N)
                if nX:
                    assert S <= 34 and nY in (0, 8), ('R2 n_X != 0', B, n, S, nY)
                    stat['(6,4,4,2,2): n_X != 0 (asserted |S\'| <= 34 and n_Y in {0, 8})'] += 1
                    mx['S under (6,4,4,2,2), n_X != 0'] = max(mx['S under (6,4,4,2,2), n_X != 0'], S)
        return out
    return check18
src = open('test864.py').read()
assert src.count('\ndef matrices(') == 1
src = src.replace('\ndef matrices(', '\ncheck18 = _wrap(check18)\n\ndef matrices(', 1)
G['_wrap'] = _wrap; G['__name__'] = 'test864'
if prog == 'test':
    sys.argv = ['test864.py', mode, seed, secs]
    print('after864.py: test864.py %s %s %s with the added assertions S1, S2, R1 to R4' % (mode, seed, secs), flush=True)
    exec(compile(src, 'test864.py', 'exec'), G)
else:
    sys.argv = ['test864.py', 'none', seed, secs]
    exec(compile(src, 'test864.py', 'exec'), G)
    T = types.ModuleType('test864'); T.__dict__.update(G); sys.modules['test864'] = T
    # the Counters must be the same objects in the module and in G: they are (update copies references)
    hsrc = open('hand864.py').read()
    sys.argv = ['hand864.py', mode, seed, secs]
    print('after864.py: hand864.py %s %s %s with the added assertions S1, S2, R1 to R4' % (mode, seed, secs), flush=True)
    exec(compile(hsrc, 'hand864.py', 'exec'), {'__name__': '__main__'})
