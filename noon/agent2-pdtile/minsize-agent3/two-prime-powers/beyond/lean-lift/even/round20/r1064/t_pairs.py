r"""R1064, test of Lemma A on the two classes alone: for a multiset X of ten and a multiset Y of six elements on Z_n
(n = 3^K * m), the pairs (eta, kappa) that the PROOF of Lemma A counts: eta bad at d and kappa bad at d for one common d
with 3 | d (the classes are taken with j_0 = 0), NOT both bad at the part e of d prime to 3, and s(eta) + s(kappa) != 0.
(Every signing of III° gives such a pair; so this set contains the pairs of the lemma.)
ASSERTED for every (X, Y): the facts on the classes as in t_iii.py (|O(Y)| <= 2 at ONE value of v_3; |Z_>=(Y)| by the
3-split; |O(X)| <= 40; |O*(X)| <= Statement O10+; |II(X)| <= 252 + |N'(X)|; |N'(X)| <= 2), and the number of pairs is at most
  (C1)  20*|O*(X)|                                              if O(Y) is empty,
  (C2a) 2*(252 + |N'(X)|) + |Z_>=(Y)|*(|O*(X)| + |N'(X)|)       if O(Y) is not empty and v_Y <= j_X,
  (C2b) the number of the 3-split of X                          if O(Y) is not empty and v_Y > j_X,
with the actual values of |O*(X)|, |N'(X)|, |Z_>=(Y)|; and at most 828.
Lemma A+: the subset P+ of the pairs with NO common divisor prime to 3 at which both parts are bad (it contains the pairs of
III° when the class of four is one element four times) has at most the same numbers, with
  (C2a) 2*(252 + |N'(X)|) + |Z_>=(Y)|*|O*(X)| + min(2, |Z_>=(Y)|)*|N'(X)|, and at most 824 (asserted; lines 'P+').
usage: t_pairs.py SEED SECONDS"""
import sys, time, random
import numpy as np
import lib20, an, t_iii
def all_signs(m):
    idx = np.arange(1 << m, dtype=np.int64)
    return (1 - 2 * ((idx[:, None] >> np.arange(m)[None, :]) & 1)).astype(np.int64)
SX, SY = all_signs(10), all_signs(6)
def bad_all(C, n, S):
    out = {}
    for d in lib20.divisors(n):
        if d == 1: out[d] = (S.sum(axis=1) == 0)
        else: out[d] = ~np.any(S @ lib20.elem_vecs(C, d) != 0, axis=1)
    return out
def pairs(X, Y, n):
    bx, by = bad_all(X, n, SX), bad_all(Y, n, SY)
    M = np.zeros((1024, 64), dtype=bool)
    for d in bx:
        if d % 3: continue
        e = d
        while e % 3 == 0: e //= 3
        M |= np.outer(bx[d], by[d]) & ~np.outer(bx[e], by[e])
    nz = (SX.sum(axis=1)[:, None] + SY.sum(axis=1)[None, :]) != 0
    M &= nz
    Q = np.zeros((1024, 64), dtype=bool); G = np.zeros((1024, 64), dtype=bool)
    for d in bx:
        if d % 3: G |= np.outer(bx[d], by[d])
        else: Q |= np.outer(bx[d], by[d])
    Q &= ~G & nz                                       # the set P+: bad at one common d with 3 | d, at no common divisor prime to 3
    assert not (Q & ~M).any()
    return int(M.sum()), int(Q.sum())
def bound(fx, fy):
    if fy['O'] == 0: return 'C1', 20 * fx['Ostar']
    assert len(fy['vO']) == 1
    vY = min(fy['vO'])
    if vY <= fx['j']: return 'C2a Y=' + str(fy['sp']), 2 * (252 + fx['Np']) + fy['Zge'] * (fx['Ostar'] + fx['Np'])
    return 'C2b X=' + str(fx['sp']), t_iii.CASE2B[fx['sp']]
def check(X, Y, n, stats):
    fx = t_iii.class_facts(X, n); fy = t_iii.class_facts(Y, n)
    assert fy['O'] <= 2 and len(fy['vO']) <= 1 and fy['Zge'] <= t_iii.ZGE[fy['sp']] and (fy['O'] == 0 or fy['Zge'] <= 8), (Y, n, fy)
    assert fx['O'] <= 40 and fx['Ostar'] <= t_iii.O10[fx['sp']] and fx['Np'] <= 2 and fx['II'] <= 252 + fx['Np'] and fx['N'] <= 254, (X, n, fx)
    case, num = bound(fx, fy); c, cplus = pairs(X, Y, n)
    assert c <= num <= 828, (X, Y, n, c, case, num)
    numplus = num if not case.startswith('C2a') else 2 * (252 + fx['Np']) + fy['Zge'] * fx['Ostar'] + min(2, fy['Zge']) * fx['Np']   # Lemma A+
    assert cplus <= numplus <= 824, (X, Y, n, cplus, case, numplus)
    if cplus > stats.get(case + ' P+', (-1,))[0]: stats[case + ' P+'] = (cplus, numplus, n, sorted(X), sorted(Y))
    if c > stats.get(case, (-1,))[0]: stats[case] = (c, num, n, sorted(X), sorted(Y))
    stats['n'] = stats.get('n', 0) + 1
    return c, case
def digits(rng, size, K, pairs_):
    """3-adic residues modulo 3^K for a class, by random splitting (levels 1..K)"""
    def rec(sz, l):
        if sz == 1 or l > K or rng.random() < 0.10: return [0] * sz
        ll = l
        while ll < K and rng.random() < 0.3: ll += 1
        unit = 2 if (pairs_ and sz % 2 == 0 and rng.random() < 0.8) else 1
        k = sz // unit
        if k == 1: return [0] * sz
        nparts = rng.choice([2, 3, 3]) if k >= 3 else 2
        cuts = sorted(rng.sample(range(1, k), nparts - 1)); parts = [b - a for a, b in zip([0] + cuts, cuts + [k])]
        dg = rng.sample(range(3), nparts); out = []
        for part, g in zip(parts, dg):
            out += [g * 3 ** (ll - 1) + t for t in rec(part * unit, ll + 1)]
        return out
    return rec(size, 1)
def lift(rng, res, K, m):
    if m == 1: return res
    q3 = 3 ** K; kind = rng.random()
    if kind < 0.4: rm = [0] * len(res)
    elif kind < 0.75:
        pal = rng.sample(range(m), min(m, rng.choice([2, 3, 5]))); mp = {}
        rm = [mp.setdefault(r, rng.choice(pal)) for r in res]
    else: rm = [rng.randrange(m) for _ in res]
    return [t_iii.crt(r, q3, x, m) for r, x in zip(res, rm)]
if __name__ == '__main__':
    seed, secs = int(sys.argv[1]), float(sys.argv[2]); rng = random.Random(seed); stats = {}; t0 = time.time()
    MODS = [(4, 1), (5, 1), (4, 5), (3, 35), (4, 7), (5, 5), (3, 5), (3, 7)]
    TARGET = len(sys.argv) > 3 and sys.argv[3] == 'target'
    SPLITS = [(8, 2), (7, 3), (6, 4), (5, 5), (8, 1, 1), (6, 3, 1), (5, 4, 1), (6, 2, 2), (5, 3, 2), (4, 4, 2), (4, 3, 3), (7, 2, 1), (9, 1)]
    def sub(sz, K, l0):
        if sz == 1: return [0]
        if sz == 3 and rng.random() < 0.7: return [0, 3, 6]
        if rng.random() < 0.6:                          # a split at level 2 into two or three parts
            npart = rng.choice([2, 3, 3]) if sz >= 3 else 2
            cuts = sorted(rng.sample(range(1, sz), npart - 1)); parts = [b - a for a, b in zip([0] + cuts, cuts + [sz])]
            out = []
            for part, g in zip(parts, rng.sample(range(3), npart)):
                if part == 3 and rng.random() < 0.5: out += [3 * g + 9 * h for h in range(3)]
                elif part >= 2 and rng.random() < 0.3:
                    out += [3 * g + 9 * rng.randrange(3) for _ in range(part)]
                else: out += [3 * g] * part
            return out
        return [3 * t for t in digits(rng, sz, K - 1, rng.random() < 0.6)]      # residues that are 0 modulo 3
    def target_pair(K, m):
        sp = rng.choice(SPLITS); dg = rng.sample(range(3), len(sp)); res = []
        for part, g in zip(sp, dg): res += [g + x for x in sub(part, K, 2)]
        ykind = rng.choice(['222', '222', '222', '411', '33']); lv = rng.choice([1, 2, 2, 2, 3, 3]) if K >= 4 else rng.randint(1, K - 1)       # the level at which Y splits
        base = 3 ** (lv - 1)
        if ykind == '222': yres = [g * base + 3 * base * h for g, h0 in zip(rng.sample(range(3), 3), (0, 0, 0)) for h in (0, 0)]
        elif ykind == '411': yres = [0] * 4 + [base, 2 * base]
        else:
            lv2 = rng.randint(lv + 1, K); b2 = 3 ** (lv2 - 1); yres = [0, b2, 2 * b2, base, base + b2, base + 2 * b2]
        return lift(rng, res, K, m), lift(rng, yres, K, m), sp
    while time.time() - t0 < secs:
        K, m = rng.choice(MODS); n = 3 ** K * m
        if TARGET:
            X, Y, sp0 = target_pair(K, m)
        else:
            X = lift(rng, digits(rng, 10, K, rng.random() < 0.6), K, m); Y = lift(rng, digits(rng, 6, K, rng.random() < 0.6), K, m)
        c, case = check(X, Y, n, stats)
        for step in range(30):                         # a climb on the number of pairs (any case)
            if time.time() - t0 > secs: break
            X2, Y2 = X[:], Y[:]; T = X2 if rng.random() < 0.65 else Y2; i = rng.randrange(len(T)); r = rng.random()
            if r < 0.45: T[i] = (T[i] + (n // 3 ** rng.randint(1, K)) * rng.choice([1, 2])) % n
            elif r < 0.7: T[i] = T[rng.randrange(len(T))]
            elif r < 0.85 and m > 1: T[i] = (T[i] + 3 ** K * rng.randrange(1, m)) % n
            else:
                j = rng.randrange(len(T)); T[i] = (T[j] + (n // 3 ** rng.randint(1, K)) * rng.choice([1, 2])) % n
            if TARGET and (T is X2) and lib20.classes(X2, 3) != lib20.classes(X, 3): continue
            c2, case2 = check(X2, Y2, n, stats)
            if c2 >= c: X, Y, c = X2, Y2, c2
    print('pairs (X, Y) checked (all assertions held): %d in %.0f s' % (stats.get('n', 0), time.time() - t0))
    for k in sorted(k for k in stats if k != 'n'):
        v = stats[k]; print('  case %-22s largest number of pairs met %4d  (its bound there %4d)  on Z_%d X = %s Y = %s' % (k, v[0], v[1], v[2], v[3], v[4]))
