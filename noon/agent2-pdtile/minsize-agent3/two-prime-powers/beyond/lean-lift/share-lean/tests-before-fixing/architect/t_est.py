"""Tests of the statements with numbers in them: ShareK (Xpairs_le), ShareL (constants, rel_small), ShareM (relw_le),
ShareN (coreSum_le), ShareO (XB1_le), ShareP (XB2_le), and of the steps of ShareR.  Exact fractions.
usage: t_est.py const | split | relw | core | xb V [random K seed]"""
import sys, os, itertools, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as Fr
from share_lib import *

mode = sys.argv[1]
def wtl(nums):
    w = Fr(1)
    for p in nums: w *= wt(p)
    return w
def subsets(xs):
    for k in range(len(xs) + 1):
        for c in itertools.combinations(xs, k): yield c

if mode == 'const':
    ok = True
    # sum_wt_gt_le: W = all odd numbers in (w, w + 60]; every other W has a smaller sum
    for w in range(3, 40, 2):
        S = sum(wt(p) for p in range(w + 2, w + 62, 2)); ok &= S <= wt(w) / 3
    print('sum_wt_gt_le, w = 3..39, W = the odd numbers in (w, w+60]:', 'holds' if ok else 'FAILS',
          '; at w = 3: sum/(wt w/3) =', float(sum(wt(p) for p in range(5, 65, 2)) / (wt(3) / 3)))
    # the hypothesis 3 <= w is needed
    print('  (without 3 <= w, at w = 1, W = {3,5,7}: sum =', sum(wt(p) for p in (3, 5, 7)), '> wt 1 / 3 =', wt(1) / 3, ')')
    W = list(range(5, 65, 2))
    S = sum(wt(p) for p in W); P1 = Fr(1); P2 = Fr(1)
    for p in W: P1 *= 1 + wt(p); P2 *= 1 + 2 * wt(p)
    print('W = the odd numbers 5..63: sum wt =', float(S), '<= 1/6:', S <= Fr(1, 6), '; prod(1+wt) =', float(P1),
          '<= 6/5:', P1 <= Fr(6, 5), '; prod(1+2wt) =', float(P2), '<= 3/2:', P2 <= Fr(3, 2))
    # every subset of the odd numbers 5..23 (1024 sets): the three bounds
    bad = 0; cntW = 0
    for Wc in subsets(list(range(5, 25, 2))):
        cntW += 1
        S = sum(wt(p) for p in Wc); P1 = Fr(1); P2 = Fr(1)
        for p in Wc: P1 *= 1 + wt(p); P2 *= 1 + 2 * wt(p)
        if not (S <= Fr(1, 6) and P1 <= Fr(6, 5) and P2 <= Fr(3, 2)): bad += 1
    print('every subset of the odd numbers 5..23:', cntW, 'sets, failures of the three bounds:', bad)
    # rel_small, rel_odd_card
    odd = list(range(1, 40, 2)); bad = 0; c = 0
    for k in (1, 2, 3):
        for M in itertools.combinations(odd, k):
            c += 1
            if rel(M) != 0: bad += 1
    print('rel_small: nonempty sets of at most 3 odd numbers below 40:', c, 'sets, with rel != 0:', bad)
    odd = list(range(1, 28, 2)); bad = 0; c = 0
    for k in (5, 7):
        for M in itertools.combinations(odd, k):
            c += 1
            if rel(M) != 0: bad += 1
    print('rel_odd_card: sets of 5 or 7 odd numbers below 28:', c, 'sets, with rel != 0:', bad)
    print('rel values: rel {} =', rel(()), ', rel {3,5,7,9} =', rel((3, 5, 7, 9)), ', rel {5,7,11,23} =', rel((5, 7, 11, 23)),
          ', rel {3,5,7,9,11,13} =', rel((3, 5, 7, 9, 11, 13)), ', rel {1,2,3} =', rel((1, 2, 3)), ', rel {0} =', rel((0,)))

if mode == 'split':
    # Xpairs_le: both sides are sums over (Y, M) of terms >= 0, so it holds for every Q iff for every M ⊆ Y, M nonempty:
    #   #{(T, T') odd, odd, different, union Y, symmetric difference M} <= 2^(#M - 1)   (when rel M > 0, wtS Y > 0)
    for n in (1, 2, 3, 4, 5, 6):
        N = 1 << n; cntp = {}
        for T in range(N):
            if not popc(T) & 1: continue
            for T2 in range(N):
                if T2 != T and popc(T2) & 1: cntp[(T | T2, T ^ T2)] = cntp.get((T | T2, T ^ T2), 0) + 1
        bad = 0; eq = 0; tot = 0
        for Y in range(N):
            M = Y
            while M:
                tot += 1; c = cntp.get((Y, M), 0)
                if c > 2 ** (popc(M) - 1): bad += 1
                if c == 2 ** (popc(M) - 1): eq += 1
                M = (M - 1) & Y
        print('split count, sets of', n, 'numbers: pairs (Y, M), M nonempty:', tot, '; with more than 2^(#M-1) pairs:', bad,
              '; with exactly 2^(#M-1):', eq)
    # the statement itself, by its definitions, for Q = Bad of every graph and for random Q
    random.seed(5)
    for V in ([3, 5, 7, 9], [3, 5, 11, 13], [1, 2, 3, 4], [2, 3, 5, 7, 8], [3, 5, 7, 9, 11]):
        n = len(V); N = 1 << n; relM = [rel([V[i] for i in bits(M)]) for M in range(N)]
        bad = 0; c = 0; eq = 0
        def sides(Q, g):
            X = Fr(0)
            for T in range(N):
                if not popc(T) & 1: continue
                for T2 in range(N):
                    if T2 != T and popc(T2) & 1 and Q(T | T2, T ^ T2):
                        X += g.wtS[T | T2] * relM[T ^ T2] / 2 ** popc(T ^ T2)
            Z = Fr(0)
            for Y in range(N):
                M = Y
                while M:
                    if Q(Y, M): Z += g.wtS[Y] * relM[M]
                    M = (M - 1) & Y
            return X, Z
        gl = list(all_graphs(n)) if n <= 4 else random.sample(list(all_graphs(n)), 60)
        for code, nb in gl:
            g = G(V, nb); X, Z = sides(g.bad, g); c += 1
            if X > Z / 2: bad += 1
            if X == Z / 2: eq += 1
        g = G(V, [0] * n)
        for _ in range(40):
            tbl = {}
            def Q(Y, M):
                if (Y, M) not in tbl: tbl[(Y, M)] = random.random() < 0.5
                return tbl[(Y, M)]
            X, Z = sides(Q, g); c += 1
            if X > Z / 2: bad += 1
            if X == Z / 2: eq += 1
        print('Xpairs_le on', V, ':', c, 'predicates Q (Bad of graphs, and random), failures:', bad, ', equalities:', eq)

def signed_dp(items):
    """items: list of (number, [(coefficient, weight), ...]); returns dict signed sum -> total weight"""
    d = {0: Fr(1)}
    for x, opts in items:
        new = {}
        for k, c in d.items():
            for co, w in opts:
                kk = k + co * x; new[kk] = new.get(kk, 0) + c * w
        d = new
    return d
def relw_dp(R, W):
    d = signed_dp([(x, [(0, Fr(1)), (1, Fr(1)), (-1, Fr(1))]) for x in R] +
                  [(x, [(0, Fr(1)), (1, wt(x)), (-1, wt(x))]) for x in W])
    return d.get(0, 0) - 1
def relw_def(R, W):
    tot = Fr(0)
    for M in subsets(sorted(set(R) | set(W))):
        if M: tot += rel(M) * wtl([x for x in M if x not in R])
    return tot
def core_dp(R, W):
    d = signed_dp([(x, [(0, Fr(1)), (1, Fr(1)), (-1, Fr(1))]) for x in R] +
                  [(x, [(0, 1 + wt(x)), (1, wt(x)), (-1, wt(x))]) for x in W])
    e = Fr(1)
    for x in W: e *= 1 + wt(x)
    return d.get(0, 0) - e
def core_def(R, W):
    tot = Fr(0)
    for Z in subsets(W):
        inner = 0
        for M in subsets(sorted(set(R) | set(Z))):
            if M: inner += rel(M)
        tot += wtl(Z) * inner
    return tot

if mode in ('relw', 'core'):
    f_dp, f_def, bound = (relw_dp, relw_def, Fr(145, 192)) if mode == 'relw' else (core_dp, core_def, Fr(29, 32))
    # the fast count agrees with the definition on small cases
    random.seed(3); agree = 0; c = 0
    for _ in range(25):
        R = sorted(random.sample(range(3, 16, 2), 3)); W = [x for x in range(5, 18, 2) if x not in R]
        W = sorted(random.sample(W, random.randint(0, min(5 if mode == 'core' else 6, len(W)))))
        c += 1; agree += f_dp(R, W) == f_def(R, W)
    print(mode, ': definition against the signed count on', c, 'random small cases: agree in', agree)
    # every R of three odd numbers 3..31, W = all the other odd numbers 5..61 (the sum grows with W)
    worst = (Fr(0), None); c = 0; fails = 0
    for R in itertools.combinations(range(3, 22, 2), 3):
        W = [x for x in range(5, 42, 2) if x not in R]
        v = f_dp(R, W); c += 1
        if v > bound: fails += 1
        if v > worst[0]: worst = (v, R)
    print(mode, ': R = every 3 of the odd numbers 3..21, W = the other odd numbers 5..41:', c, 'cases, above', bound, ':', fails,
          '; largest:', float(worst[0]), 'at R =', worst[1])
    # smaller W too (W = the odd numbers 5..B without R)
    for B in (7, 9, 11, 15, 21):
        worst = (Fr(0), None)
        for R in itertools.combinations(range(3, 22, 2), 3):
            W = [x for x in range(5, B + 1, 2) if x not in R]; v = f_dp(R, W)
            if v > worst[0]: worst = (v, R)
        print('   W within 5..%d: largest %s at R = %s' % (B, float(worst[0]), worst[1]))
    # R with the number 1 (not allowed by the hypothesis): how large
    worst = (Fr(0), None)
    for R in itertools.combinations(range(1, 20, 2), 3):
        if 1 not in R: continue
        W = [x for x in range(5, 42, 2) if x not in R]; v = f_dp(R, W)
        if v > worst[0]: worst = (v, R)
    print('   (outside the hypothesis, R containing 1: largest', float(worst[0]), 'at R =', worst[1], ')')

if mode == 'xb':
    V = [int(x) for x in sys.argv[2].split(',')]; n = len(V); N = 1 << n
    relM = [rel([V[i] for i in bits(M)]) for M in range(N)]
    if 'random' in sys.argv:
        K = int(sys.argv[sys.argv.index('random') + 1]); random.seed(int(sys.argv[sys.argv.index('random') + 2]))
        pairs = list(itertools.combinations(range(n), 2)); gl = []
        for k in range(K):
            nb = [0] * n
            if k < len(pairs): chosen = [pairs[k]]                    # the single edges first
            elif k == len(pairs): chosen = pairs                      # the complete graph
            else:
                pr = random.random() ** 2; chosen = [e for e in pairs if random.random() < pr]
            for (i, j) in chosen: nb[i] |= 1 << j; nb[j] |= 1 << i
            gl.append((k, nb))
    else: gl = list(all_graphs(n))
    w1 = w2 = wt_ = Fr(0); f1 = f2 = f3 = 0; c = 0; at1 = at2 = att = None
    for code, nb in gl:
        g = G(V, nb); c += 1
        W3 = sum(g.wtS[T] for T in range(N) if popc(T) == 3 and not g.indep[T])
        Wnon = sum(g.wtS[T] for T in range(N) if popc(T) & 1 and not g.indep[T])
        X1 = X2 = XB = Fr(0)
        for Y in range(N):
            M = Y; ni = not g.indep[Y]
            while M:
                r = relM[M]
                if r:
                    b2 = g.bad2(Y, M)
                    if ni: X1 += g.wtS[Y] * r
                    if b2: X2 += g.wtS[Y] * r
                    if ni or b2: XB += g.wtS[Y] * r
                M = (M - 1) & Y
        if X1 > Fr(87, 32) * W3: f1 += 1
        if X2 > Fr(29, 32) * W3: f2 += 1
        if not (XB <= X1 + X2 and XB <= 4 * Wnon and W3 <= Wnon): f3 += 1
        if W3 > 0:
            if X1 / W3 > w1: w1 = X1 / W3; at1 = nb
            if X2 / W3 > w2: w2 = X2 / W3; at2 = nb
            if XB / (4 * Wnon) > wt_: wt_ = XB / (4 * Wnon); att = nb
    print('XB1_le, XB2_le on', V, ('random ' + sys.argv[sys.argv.index('random') + 1]) if 'random' in sys.argv else 'every graph', ':',
          c, 'graphs; XB1 > 87/32 W3:', f1, '; XB2 > 29/32 W3:', f2, '; steps of file R failing:', f3,
          '; largest XB1/W3 =', float(w1), ', XB2/W3 =', float(w2), ', XYM(Bad)/(4 Wnon) =', float(wt_))

if mode == 'addr':
    # ShareO (XB1_cover), ShareP (XB2_cover), ShareU (addr1_le, addr2_le): the address sums by their definitions
    # (coreSum by the signed count core_dp, which agrees with the definition: see t_est_core.out)
    V = [int(x) for x in sys.argv[2].split(',')]; n = len(V); N = 1 << n
    relM = [rel([V[i] for i in bits(M)]) for M in range(N)]
    if 'random' in sys.argv:
        K = int(sys.argv[sys.argv.index('random') + 1]); random.seed(int(sys.argv[sys.argv.index('random') + 2]))
        pairs = list(itertools.combinations(range(n), 2)); gl = []
        for k in range(K):
            nb = [0] * n
            if k < len(pairs): chosen = [pairs[k]]
            elif k == len(pairs): chosen = pairs
            else:
                pr = random.random() ** 2; chosen = [e for e in pairs if random.random() < pr]
            for (i, j) in chosen: nb[i] |= 1 << j; nb[j] |= 1 << i
            gl.append((k, nb))
    else: gl = list(all_graphs(n))
    cache = {}
    def core(R, W):
        k = (tuple(sorted(R)), tuple(sorted(W)))
        if k not in cache: cache[k] = core_dp(list(k[0]), list(k[1]))
        return cache[k]
    f = {'XB1_cover': 0, 'addr1_le': 0, 'XB2_cover': 0, 'addr2_le': 0}; c = 0
    r = {'XB1/addr1': Fr(0), 'addr1/W3': Fr(0), 'XB2/addr2': Fr(0), 'addr2/W3': Fr(0)}
    first = None
    for code, nb in gl:
        g = G(V, nb); c += 1
        W3 = sum(g.wtS[T] for T in range(N) if popc(T) == 3 and not g.indep[T])
        X1 = X2 = Fr(0)
        for Y in range(N):
            M = Y; ni = not g.indep[Y]
            while M:
                rr = relM[M]
                if rr:
                    if ni: X1 += g.wtS[Y] * rr
                    if g.bad2(Y, M): X2 += g.wtS[Y] * rr
                M = (M - 1) & Y
        a1 = Fr(0)
        for T in range(N):
            if popc(T) == 3 and not g.indep[T]:
                Tn = [V[i] for i in bits(T)]
                for s in Tn:
                    a1 += g.wtS[T] * core(Tn, [x for x in V if x > s and x not in Tn])
        a2 = Fr(0)
        for wi in range(n):
            for yi in range(n):
                if not (V[wi] < V[yi] and nb[wi] >> yi & 1): continue
                for si in range(n):
                    if si == wi or si == yi: continue
                    for y2 in range(n):
                        if not (V[wi] < V[y2] and y2 != yi and y2 != si): continue
                        R = [V[yi], V[y2], V[si]]
                        a2 += wt(R[0]) * wt(R[1]) * wt(R[2]) * core(R, [x for x in V if x > V[si] and x != V[yi] and x != V[y2]])
        if first is None and W3 > 0: first = (nb, X1, a1, X2, a2, W3)
        f['XB1_cover'] += X1 > a1; f['addr1_le'] += a1 > Fr(87, 32) * W3
        f['XB2_cover'] += X2 > a2; f['addr2_le'] += a2 > Fr(29, 32) * W3
        if a1 > 0: r['XB1/addr1'] = max(r['XB1/addr1'], X1 / a1)
        if a2 > 0: r['XB2/addr2'] = max(r['XB2/addr2'], X2 / a2)
        if W3 > 0: r['addr1/W3'] = max(r['addr1/W3'], a1 / W3); r['addr2/W3'] = max(r['addr2/W3'], a2 / W3)
    print('addresses on', V, ('random ' + sys.argv[sys.argv.index('random') + 1]) if 'random' in sys.argv else 'every graph', ':', c,
          'graphs; failures:', f, '; largest ratios:', {k: float(v) for k, v in r.items()})
    if 'show' in sys.argv: print('  first graph with an edge:', first)
