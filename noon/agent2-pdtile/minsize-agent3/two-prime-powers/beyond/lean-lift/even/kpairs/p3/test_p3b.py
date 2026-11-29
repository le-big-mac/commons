"""Role P3: tests, by exact counts over all signings, of
  (A) the accounting with the part prime to 3 taken whole (Lemma 1, Theorem 2 of my text), every even layer;
  (J) the joint statement for a first layer of two pairs (Proposition 4).
usage: test_p3.py SEED SECONDS MODE    MODE: pairs | even | cross
Everything is computed from the definitions with ev3.py (written here)."""
import sys, random, time
from math import gcd, comb
from fractions import Fraction as Fr
from ev3 import *
seed = int(sys.argv[1]); budget = float(sys.argv[2]); mode = sys.argv[3]
rnd = random.Random(seed); t0 = time.time()
def P(n, w): return Fr(comb(n, (n + w) // 2), 2**n) if (n + w) % 2 == 0 and abs(w) <= n else Fr(0)
def t1f(n1, n2): return sum(P(n1, w) * P(n2, w) for w in range(-min(n1, n2), min(n1, n2) + 1) if w != 0)
def crt_pick(L, conds, cls3):
    """a random residue mod L that is = cls3 mod 3 and satisfies conds: dict modulus -> residue (moduli coprime, prime to 3)"""
    for _ in range(10000):
        x = rnd.randrange(L)
        if x % 3 == cls3 and all(x % m == v % m for m, v in conds.items()): return x
    raise RuntimeError('no residue')
def part0(L):
    M0 = L
    while M0 % 3 == 0: M0 //= 3
    return M0
def gen_inner(L, M0, budget_n, hint):
    """elements = 0 mod 3.  hint: (q, xa, xb): a prime of M0 and the classes of the layer's elements modulo q, or None"""
    kinds = ['rand', 'few', 'classes', 'chain3', 'mix']
    if hint: kinds += ['plant', 'plant', 'pairs_other', 'singles_other']
    kind = rnd.choice(kinds); out = []
    def mult3(conds): return crt_pick(L, conds, 0)
    primes = prime_factors(M0)
    if kind == 'rand':
        out = [mult3({}) for _ in range(rnd.randint(0, budget_n))]
    elif kind == 'few':
        pool = [mult3({}) for _ in range(rnd.randint(1, 3))]; out = [rnd.choice(pool) for _ in range(rnd.randint(0, budget_n))]
    elif kind == 'classes' and primes:
        q = rnd.choice(primes); others = {p: 0 for p in primes if p != q} if rnd.random() < 0.6 else {}
        for x in range(q):
            for _ in range(rnd.choice([0, 1, 1, 2, 2, 2, 3])):
                c = dict(others); c[q] = x; out.append(mult3(c))
    elif kind == 'chain3':
        cur = 3
        while L % (cur * 3) == 0 and len(out) + 4 <= budget_n:
            out += [cur, cur, 2 * cur, 2 * cur]; cur *= 3
        out += [mult3({}) for _ in range(rnd.randint(0, 2))]
    elif kind == 'mix':
        if L % 9 == 0: out += [3, 3, 6, 6] if rnd.random() < 0.5 else [3, 6]
        if primes:
            q = rnd.choice(primes)
            for x in range(1, q):
                if rnd.random() < 0.8: out += [mult3({q: x})] * rnd.choice([1, 2])
    elif kind == 'plant':
        q, xa, xb = hint          # a pair in the class xa, one element in every class other than xa, xb (and variants)
        v = rnd.choice([0, 1, 2, 3, 4, 4, 4])       # 4: equal class sums 2 for F~ when eps_a != eps_a' (one in the class of a, three or none in that of a', pairs elsewhere)
        for x in range(q):
            if x == xa: n = [2, 2, 0, 1, 1][v]
            elif x == xb: n = [0, 2, 0, 1, 3 if xb != 0 else rnd.randrange(3)][v]
            elif x == 0 and v == 4: n = rnd.randrange(3)
            else: n = [1, 2, 2, 1, 2][v]
            el = mult3({q: x}); out += [el if rnd.random() < 0.7 else mult3({q: x}) for _ in range(n)]
    elif kind == 'pairs_other':
        q, xa, xb = hint
        for x in range(q):
            if x not in (xa, xb) and (x != 0 or rnd.random() < 0.3): out += [mult3({q: x})] * 2
    elif kind == 'singles_other':
        q, xa, xb = hint
        for x in range(q):
            if x not in (xa, xb): out += [mult3({q: x})]
    rnd.shuffle(out)
    return out[:budget_n], kind
def gen_pairs(L, M0):
    primes = prime_factors(M0)
    kinds = ['one', 'one', 'par', 'par', 'rand', 'flat9']
    if len(primes) >= 2: kinds += ['cross', 'cross', 'cross', 'onepar']
    if mode == 'cross' and len(primes) >= 2: kinds = ['cross', 'cross', 'onepar', 'par']
    kind = rnd.choice(kinds); hint = None
    if kind == 'one':
        q = rnd.choice(primes); x = rnd.randrange(q); c = {q: x}
        a, a2, b, b2 = crt_pick(L, c, 1), crt_pick(L, c, 1), crt_pick(L, c, 2), crt_pick(L, c, 2); hint = (q, x, x)
    elif kind == 'par':
        q = rnd.choice(primes); x, y = rnd.sample(range(q), 2)
        a, a2, b, b2 = crt_pick(L, {q: x}, 1), crt_pick(L, {q: y}, 1), crt_pick(L, {q: x}, 2), crt_pick(L, {q: y}, 2); hint = (q, x, y)
    elif kind == 'cross':
        q, q2 = rnd.sample(primes, 2); x, y = rnd.sample(range(q), 2); x2, y2 = rnd.sample(range(q2), 2)
        a, a2 = crt_pick(L, {q: x, q2: x2}, 1), crt_pick(L, {q: y, q2: y2}, 1)
        b, b2 = crt_pick(L, {q: x, q2: y2}, 2), crt_pick(L, {q: y, q2: x2}, 2); hint = (q, x, y) if rnd.random() < 0.5 else (q2, x2, y2)
    elif kind == 'onepar':
        q, q2 = rnd.sample(primes, 2); x = rnd.randrange(q); x2, y2 = rnd.sample(range(q2), 2)
        a, a2 = crt_pick(L, {q: x, q2: x2}, 1), crt_pick(L, {q: x, q2: y2}, 1)
        b, b2 = crt_pick(L, {q: x, q2: x2}, 2), crt_pick(L, {q: x, q2: y2}, 2); hint = (q, x, x) if rnd.random() < 0.5 else (q2, x2, y2)
    elif kind == 'flat9':
        a = crt_pick(L, {}, 1); b = crt_pick(L, {}, 2)
        a2 = a if rnd.random() < 0.5 else (a + rnd.choice([d for d in divisors(L) if d % 9 == 0] or [L])) % L
        b2 = b if rnd.random() < 0.5 else (b + rnd.choice([d for d in divisors(L) if d % 9 == 0] or [L])) % L
        if primes:
            q = rnd.choice(primes); hint = (q, a % q, a2 % q)
    else:
        a, a2, b, b2 = crt_pick(L, {}, 1), crt_pick(L, {}, 1), crt_pick(L, {}, 2), crt_pick(L, {}, 2)
        if primes:
            q = rnd.choice(primes); hint = (q, a % q, a2 % q)
    return [a, a2], [b, b2], 'pairs-' + kind, hint
def gen_plant_cross(L, M0):
    """crossed two pairs for the primes 5 and 7 (parallel modulo p, crossed modulo q), a' = 0 modulo both, and an inner decoration
    of 11 elements: modulo p one element in the class of a, pairs in the other nonzero classes, the rest in the class 0; the same
    modulo q.  With all its signs equal and eps_a != eps_a', F~ has equal class sums 2 modulo p AND modulo q (15 elements in all)."""
    p, q = rnd.sample([5, 7], 2)
    x = rnd.randrange(1, p); x2 = rnd.randrange(1, q)
    a, a2 = crt_pick(L, {p: x, q: x2}, 1), crt_pick(L, {p: 0, q: 0}, 1)
    b, b2 = crt_pick(L, {p: x, q: 0}, 2), crt_pick(L, {p: 0, q: x2}, 2)
    def need(pp, xa, n):
        lst = [xa] + [c for c in range(1, pp) if c != xa for _ in range(2)]
        return lst + [0] * (n - len(lst))
    lp, lq = need(p, x, 11), need(q, x2, 11); rnd.shuffle(lq)
    D0 = [crt_pick(L, {p: cp, q: cq}, 0) for cp, cq in zip(lp, lq)]
    if rnd.random() < 0.3: D0[rnd.randrange(11)] = crt_pick(L, {}, 0)      # perturbed
    return [a, a2], [b, b2], D0
def gen_struct_layers(L, M0, n1, n2):
    """layers of n1, n2 elements laid in the classes of a prime q of M0 so that equal class sums are likely"""
    q = rnd.choice(prime_factors(M0)); k = rnd.choice(['oneclass', 'pairs', 'singles'])
    def lay(n, cls):
        if k == 'oneclass': x = rnd.randrange(q); return [crt_pick(L, {q: xx}, cls) for xx in [x] * n]
        if k == 'pairs': xs = [rnd.randrange(q) for _ in range((n + 1) // 2)]; return [crt_pick(L, {q: xx}, cls) for xx in (xs + xs)[:n]]
        xs = rnd.sample(range(q), min(n, q)); xs = (xs * 3)[:n]; return [crt_pick(L, {q: xx}, cls) for xx in xs]
    st = rnd.getstate(); D1 = lay(n1, 1)
    if rnd.random() < 0.7: rnd.setstate(st)        # the same classes for the second layer
    D2 = lay(n2, 2)
    return D1, D2, (q, D1[0] % q, D1[-1] % q)
def gen_class(L, cls, n):
    k = rnd.choice(['copies', 'rand', 'pairs9', 'triples', 'few'])
    if k == 'copies': x = crt_pick(L, {}, cls); return [x] * n
    if k == 'rand': return [crt_pick(L, {}, cls) for _ in range(n)]
    if k == 'few':
        pool = [crt_pick(L, {}, cls) for _ in range(2)]; return [rnd.choice(pool) for _ in range(n)]
    if k == 'pairs9':
        out = []
        while len(out) < n:
            x = crt_pick(L, {}, cls); y = (x + rnd.choice([d for d in divisors(L) if d % 9 == 0] or [L])) % L; out += [x, y]
        return out[:n]
    if k == 'triples' and L % 9 == 0 and n >= 3:
        out = []
        while len(out) + 3 <= n:
            x = crt_pick(L, {}, cls); out += [x, (x + L // 3) % L, (x + 2 * L // 3) % L]
        while len(out) < n: out.append(crt_pick(L, {}, cls))
        assert all(e % 3 == cls for e in out)
        return out
    return [crt_pick(L, {}, cls) for _ in range(n)]
MODS = {'pairs': [15, 21, 45, 63, 75, 105, 135, 165, 225, 315, 105, 315, 15, 45], 'cross': [105, 165, 315, 195, 105, 315], 'even': [9, 15, 27, 45, 63, 75, 81, 105, 135, 225, 315], 'deep': [45, 63, 135, 225, 315, 405, 675, 45, 135]}[mode]
RMAX = 13
stat = dict(n=0, kinds={}, sizes={}, mods={}, ident=0, eq_exp=0, T_pos=0, N3_pos=0, e3_lt=0, v3_inA=0, T_inA=0, NB_pos=0, G_pos=0, small=0, small_eq=0,
            J=0, J_cross=0, J_cross_pos1=0, J_cross_pos2=0, J_cross_both=0, J_unc=0, J_T_pos=0, J_eq_b=0, J_eq_c=0, J_sign_checks=0, twice=0)
mx = dict(Kbar=Fr(0), u3=Fr(0), K=Fr(0), ET=Fr(0), ratioJ=Fr(0), gainAcc=Fr(0), u3_over_quarter=Fr(0), ET_cross=Fr(0))
fails = []
def run_one(L, D1, D2, D0, kind):
    D = D1 + D2 + D0; r = len(D); n1, n2 = len(D1), len(D2)
    I1 = list(range(n1)); I2 = list(range(n1, n1 + n2)); I0 = list(range(n1 + n2, r)); ALL = list(range(r))
    M0 = part0(L); S = signings(r); ds = divisors(L)
    val = {d: value(S, ALL, D, d) for d in ds}
    def par(v): return (v != NONE) & ((v - r) % 2 == 0)
    P0 = [d for d in ds if d % 3 != 0]; P1 = [d for d in ds if d % 3 == 0 and d % 9 != 0]; P2 = [d for d in ds if d % 9 == 0]
    def stack(lst): return np.stack([val[d] for d in lst], axis=1) if lst else np.zeros((S.shape[0], 0), dtype=np.int64)
    VA = stack(P0); MA = par(VA); V1 = stack(P1); V2 = stack(P2); Vall = stack(ds)
    lhs = count_distinct(Vall, par(Vall)); A = count_distinct(VA, MA)
    # the decoration D mod M0, from the definition (its values must be those of D at the divisors of M0)
    Dbar = [b % M0 for b in D]
    for d in P0: assert (value(S, ALL, Dbar, d) == val[d]).all()
    M1 = par(V1) & ~np.stack([isin_rows(V1[:, j], VA, MA) for j in range(V1.shape[1])], axis=1)
    nT = count_distinct(V1, M1)
    V01 = np.concatenate([VA, V1], axis=1); M01 = par(V01)
    M2 = (par(V2) & ~np.stack([isin_rows(V2[:, j], V01, M01) for j in range(V2.shape[1])], axis=1)) if P2 else np.zeros((S.shape[0], 0), dtype=bool)
    nR = count_distinct(V2, M2)
    ok = (lhs == A + nT + nR).all(); stat['ident'] += 1
    if not ok: fails.append(('identity', L, D))
    s1 = S[:, I1].sum(axis=1) if n1 else np.zeros(S.shape[0], dtype=np.int64); s2 = S[:, I2].sum(axis=1) if n2 else np.zeros(S.shape[0], dtype=np.int64)
    v1 = val[1]; v3 = val[3]
    if not (((v3 != NONE) == (s1 == s2)).all() and (v3[v3 != NONE] - v1[v3 != NONE] == 3 * s1[v3 != NONE]).all()): fails.append(('v3', L, D))
    e3 = par(v3) & ~isin_rows(v3, VA, MA)
    if not (e3 <= ((s1 == s2) & (s1 != 0))).all(): fails.append(('e3', L, D))
    if (((s1 == s2) & (s1 != 0)) & ~e3).any(): stat['v3_inA'] += 1
    N3 = np.zeros(S.shape[0], dtype=np.int64); N3plain = np.zeros(S.shape[0], dtype=np.int64)
    for d in P1:
        if d == 3: continue
        new = par(val[d])
        for p in prime_factors(d): new &= (val[d // p] != val[d])
        N3plain += new; N3 += new & ~isin_rows(val[d], VA, MA)
    if not (nT <= e3 + N3).all(): fails.append(('T<=e3+N3', L, D))
    if (N3plain != N3).any(): stat['T_inA'] += 1
    # flat events and the inner decoration
    Fev = np.zeros(S.shape[0], dtype=bool); flat12 = {}
    for d in P2:
        flat12[d] = flat(S, I1, D1, d) & flat(S, I2, D2, d); Fev |= flat12[d]
    L3 = L // 3; Dp = [b // 3 for b in D0]; dsp = divisors(L3)
    valp = {d: value(S, I0, Dp, d) for d in dsp}
    Vp = np.stack([valp[d] for d in dsp], axis=1); Kp_cnt = count_distinct(Vp, par(Vp))
    # stripping: v_d(D) exists iff both classes flat at d and v_(d/3)(D') exists; then equal
    for d in P2:
        ex = flat12[d] & (valp[d // 3] != NONE)
        if not (((val[d] != NONE) == ex).all() and (val[d][ex] == valp[d // 3][ex]).all()): fails.append(('strip', L, D, d))
    if not (nR <= Fev * (Kp_cnt - ((s1 + s2) == 0))).all(): fails.append(('NB', L, D))
    if nR.any(): stat['NB_pos'] += 1
    Zp = Fev & ((s1 + s2) == 0); Z = Fev & (s1 == 0) & (s2 == 0)
    if (Fev & ~Z).any(): stat['G_pos'] += 1
    den = 2**r
    K = Fr(int(lhs.sum()), den); Kbar = Fr(int(A.sum()), den); ET = Fr(int(nT.sum()), den); u3 = Fr(int(N3.sum()), den); u3plain = Fr(int(N3plain.sum()), den)
    Kp = Fr(int(Kp_cnt.sum()), den); pF = Fr(int(Fev.sum()), den); pZp = Fr(int(Zp.sum()), den); pe3 = Fr(int(e3.sum()), den); t1 = t1f(n1, n2)
    rhs_sharp = Kbar + pe3 + u3 + pF * Kp - pZp; rhs = Kbar + t1 + u3plain + pF * Kp - pZp
    if not (K <= rhs_sharp <= rhs): fails.append(('expect', L, D, str(K), str(rhs_sharp), str(rhs)))
    if K == rhs_sharp: stat['eq_exp'] += 1
    if pe3 < t1: stat['e3_lt'] += 1
    if ET > 0: stat['T_pos'] += 1
    if u3plain > 0: stat['N3_pos'] += 1
    small = n1 in (2, 4) and n2 in (2, 4)
    if small:
        stat['small'] += 1; cc = P(n1, 0) * P(n2, 0)
        r_small = Kbar + t1 + u3plain + cc * (Kp - 1)
        if not (K <= r_small): fails.append(('small', L, D, str(K), str(r_small)))
        if K == r_small: stat['small_eq'] += 1
        if (Fev & ~Z).any(): fails.append(('small layers flat with nonzero sum', L, D))
    # the old accounting, for comparison: 1 + [v3 new] + (new values at all d with 9 not| d, d != 1, 3)
    NA = np.zeros(S.shape[0], dtype=np.int64)
    for d in P0 + P1:
        if d in (1, 3): continue
        new = par(val[d])
        for p in prime_factors(d): new &= (val[d // p] != val[d])
        NA += new
    uA = Fr(int(NA.sum()), den)
    if not (Kbar + u3plain <= 1 + uA): fails.append(('new accounting above the old', L, D))
    if Kbar + u3plain < 1 + uA: stat['twice'] += 1
    mx['gainAcc'] = max(mx['gainAcc'], 1 + uA - Kbar - u3plain)
    mx['Kbar'] = max(mx['Kbar'], Kbar - 1); mx['u3'] = max(mx['u3'], u3plain); mx['K'] = max(mx['K'], K); mx['ET'] = max(mx['ET'], ET)
    # ---------- Proposition 4 (two pairs) ----------
    if n1 == 2 and n2 == 2:
        a, a2 = D1; b, b2 = D2
        g1 = gcd(M0, gcd(b - a, b2 - a2)); g2 = gcd(M0, gcd(b - a2, b2 - a)); g = gcd(g1, g2)
        assert g == gcd(M0, gcd(a2 - a, gcd(b - a, b2 - a)))
        St = S.copy(); St[:, I1] *= -1
        IF = I0 + I1; DF = D0 + D1
        vF = {m: value(St, IF, DF, m) for m in P0}
        ea, ea2, eb, eb2 = S[:, 0], S[:, 1], S[:, 2], S[:, 3]
        E4 = (ea == ea2) & (eb == ea) & (eb2 == ea); E1 = (ea != ea2) & (eb == ea) & (eb2 == ea2); E2 = (ea != ea2) & (eb == ea2) & (eb2 == ea)
        cols = []; masks = []
        for m in P0:
            x = vF[m]; px = par(x)
            if g1 % m == 0 or g2 % m == 0: cols.append(x); masks.append(px & E4)
            if g1 % m == 0 and (a2 - a) % m != 0: cols.append(x); masks.append(px & E1 & (x != v1))
            if g2 % m == 0 and (a2 - a) % m != 0: cols.append(x); masks.append(px & E2 & (x != v1))
        AL = np.stack(cols, axis=1); AM = np.stack(masks, axis=1)
        for j in range(V1.shape[1]):
            bad = M1[:, j] & ~isin_rows(V1[:, j], AL, AM)
            if bad.any(): fails.append(('J signing', L, D, P1[j]))
        stat['J_sign_checks'] += int(M1.any(axis=1).sum())
        nAL = count_distinct(AL, AM); EAL = Fr(int(nAL.sum()), den)
        def KF(gg):
            lst = [m for m in P0 if gg % m == 0]; VV = np.stack([vF[m] for m in lst], axis=1)
            return Fr(int(count_distinct(VV, par(VV)).sum()), den)
        K1, K2 = KF(g1), KF(g2)
        rhs_c = Fr(1, 8) + (K1 - 1) / 4 + (K2 - 1) / 4
        if not (ET <= EAL <= rhs_c): fails.append(('J expect', L, D, str(ET), str(EAL), str(rhs_c)))
        stat['J'] += 1
        if ET == EAL: stat['J_eq_b'] += 1
        if EAL == rhs_c: stat['J_eq_c'] += 1
        if ET > Fr(1, 8): stat['J_T_pos'] += 1
        crossed = (g1 != g and g2 != g)
        if crossed:
            stat['J_cross'] += 1
            p1 = bool((AM[:, [i for i in range(len(cols))]] & E1[:, None]).any()); p2 = bool((AM & E2[:, None]).any())
            stat['J_cross_pos1'] += p1; stat['J_cross_pos2'] += p2; stat['J_cross_both'] += (p1 and p2)
            mx['ET_cross'] = max(mx['ET_cross'], ET - Fr(1, 8))
        else:
            stat['J_unc'] += 1; G = max(g1, g2); KG = KF(G)
            rhs_u = Fr(1, 8) + (KG - 1) / 4
            if not (EAL <= rhs_u): fails.append(('J uncrossed', L, D, str(EAL), str(rhs_u)))
            if g1 != g or g2 != g:
                stat['J_unc_par'] = stat.get('J_unc_par', 0) + 1
                if (AM & (E1 | E2)[:, None]).any(): stat['J_unc_par_pos'] = stat.get('J_unc_par_pos', 0) + 1
            if EAL == rhs_u: stat['J_unc_eq'] = stat.get('J_unc_eq', 0) + 1
            mx['ET_unc'] = max(mx.get('ET_unc', Fr(0)), ET - Fr(1, 8))
        if crossed:        # Proposition 4 (iii): the coincidence term
            Gl = g1 * g2 // g; KGl = KF(Gl)
            def VV(gg):
                lst = [m for m in P0 if gg % m == 0]; return np.stack([vF[m] for m in lst], axis=1)
            W1_, W2_, Wg_ = VV(g1), VV(g2), VV(g)
            both = par(W1_) & np.stack([isin_rows(W1_[:, j], W2_, par(W2_)) & ~isin_rows(W1_[:, j], Wg_, par(Wg_)) for j in range(W1_.shape[1])], axis=1)
            Cc = count_distinct(W1_, both & (ea != ea2)[:, None]); gam = Fr(int(Cc.sum()), den)
            if gam > 0: stat['gamma_pos'] = stat.get('gamma_pos', 0) + 1
            if not (ET <= Fr(1, 8) + (KGl - 1) / 4 + gam / 4): fails.append(('J crossed (iii)', L, D, str(ET), str(KGl), str(gam)))
            stat['J_iii_checked'] = stat.get('J_iii_checked', 0) + 1
            if ET == Fr(1, 8) + (KGl - 1) / 4: stat['J_iii_eq'] = stat.get('J_iii_eq', 0) + 1
            if EAL > Fr(1, 8) + (KGl - 1) / 4: stat['crossed_above_quarter'] = stat.get('crossed_above_quarter', 0) + 1
            if ET > Fr(1, 8) + (KGl - 1) / 4: stat['crossed_T_above_quarter'] = stat.get('crossed_T_above_quarter', 0) + 1
        # the recursion with the joint term
        r_J = Kbar + ET + (Kp - 1) / 4
        if not (K <= r_J): fails.append(('J recursion', L, D))
        # Proposition 5: the values met only at divisors with 9 | d, against K_3 of D'' = D' mod f/3
        f = gcd(L, gcd(a2 - a, b2 - b)); Z0 = (ea != ea2) & (eb != eb2)
        if f % 9 != 0:
            if nR.any(): fails.append(('K3: R nonempty though 9 does not divide f', L, D))
            K3pp = Fr(0)
        else:
            f0 = part0(f); lst = [d for d in dsp if (f // 3) % d == 0]; lst0 = [d for d in lst if f0 % d == 0]
            Vl = np.stack([valp[d] for d in lst], axis=1); Vl0 = np.stack([valp[d] for d in lst0], axis=1)
            cA = count_distinct(Vl, par(Vl)); cB = count_distinct(Vl0, par(Vl0))
            if not (nR <= Z0 * (cA - cB)).all(): fails.append(('K3 signing', L, D))
            K3pp = Fr(int((cA - cB).sum()), den)
            stat['K3_f9'] = stat.get('K3_f9', 0) + 1
            if K3pp > 0: stat['K3_pos'] = stat.get('K3_pos', 0) + 1
            if (cB > 1).any(): stat['K3_inner_has_values_prime_to_3'] = stat.get('K3_inner_has_values_prime_to_3', 0) + 1
            if (Z0 & (cA - cB < Kp_cnt - 1)).any(): stat['K3_sharper_than_old'] = stat.get('K3_sharper_than_old', 0) + 1
        K3D = K - Kbar
        if not (K3D == ET + Fr(int(nR.sum()), den) and K3D <= ET + K3pp / 4): fails.append(('K3 expect', L, D))
        if K3D == ET + K3pp / 4: stat['K3_eq'] = stat.get('K3_eq', 0) + 1
        if K3D < ET + (Kp - 1) / 4 and K3D == ET + K3pp / 4: stat['K3_eq_where_old_is_not'] = stat.get('K3_eq_where_old_is_not', 0) + 1
        mx['K3'] = max(mx.get('K3', Fr(0)), K3D)
    mx['elements'] = max(mx.get('elements', Fr(0)), Fr(r))
    stat['n'] += 1; stat['kinds'][kind] = stat['kinds'].get(kind, 0) + 1
    stat['sizes'][(n1, n2)] = stat['sizes'].get((n1, n2), 0) + 1; stat['mods'][L] = stat['mods'].get(L, 0) + 1
while time.time() - t0 < budget:
    L = rnd.choice(MODS); M0 = part0(L)
    if mode == 'deep':
        # two pairs, each pair congruent modulo a divisor f of L with 9 | f (often f = L), over an inner decoration that has
        # values at divisors prime to 3 AND at multiples of 3 (pairs for a prime of M0; chains of 3; both)
        fs = [d for d in divisors(L) if d % 9 == 0]; f = rnd.choice(fs + [L, L])
        a = crt_pick(L, {}, 1); b = crt_pick(L, {}, 2); a2 = (a + f * rnd.randrange(L // f)) % L; b2 = (b + f * rnd.randrange(L // f)) % L
        primes = prime_factors(M0); q = rnd.choice(primes); D0 = []
        kd = rnd.choice(['q-pairs', 'chain', 'both', 'both', 'rand'])
        if kd in ('q-pairs', 'both'):
            for x in range(1, q):
                if rnd.random() < 0.9: D0 += [crt_pick(L, {q: x}, 0)] * 2
        if kd in ('chain', 'both'):
            D0 += rnd.choice([[3, 3, 6, 6], [3, 6], [3, 3, 6, 6, 9, 9, 18, 18] if L % 27 == 0 else [3, 3, 6, 6], [9, 9, 18, 18] if L % 27 == 0 else [3, 6]])
        if kd == 'rand': D0 = [crt_pick(L, {}, 0) for _ in range(rnd.randint(2, 9))]
        if kd == 'both' and q == 5 and rnd.random() < 0.5:       # the pairs for 5 placed inside the chain's classes
            D0 = [3 * e for e in [5, 5, 10, 10]] + [crt_pick(L, {5: x}, 0) for x in (1, 2, 3, 4) for _ in range(2)][:8]
        rnd.shuffle(D0); D0 = D0[:RMAX - 4]
        run_one(L, [a, a2], [b, b2], D0, 'deep/' + kd); continue
    if mode in ('pairs', 'cross'):
        if M0 == 1: continue
        pc = None
        if mode == 'cross' and L == 105 and rnd.random() < 0.12: pc = gen_plant_cross(L, M0)
        if pc: D1, D2, D0 = pc; kind, k0 = 'pairs-cross', 'plantcross'
        else:
            D1, D2, kind, hint = gen_pairs(L, M0)
            D0, k0 = gen_inner(L, M0, RMAX - 4, hint)
    else:
        n1, n2 = rnd.choice([(2, 2), (2, 4), (4, 2), (4, 4), (2, 6), (6, 2), (4, 6), (6, 4), (6, 6), (0, 2), (0, 4), (2, 0), (0, 6), (6, 0), (2, 8), (8, 2)])
        D1 = gen_class(L, 1, n1) if n1 else []; D2 = gen_class(L, 2, n2) if n2 else []
        primes = prime_factors(M0); hint = None
        if primes and n1 and n2 and rnd.random() < 0.45:
            D1, D2, hint = gen_struct_layers(L, M0, n1, n2); kind = 'even-struct'
            D0, k0 = gen_inner(L, M0, max(0, RMAX - n1 - n2), hint); run_one(L, D1, D2, D0, kind + '/' + k0); continue
        if primes and D1:
            q = rnd.choice(primes); hint = (q, D1[0] % q, D1[-1] % q)
        D0, k0 = gen_inner(L, M0, max(0, RMAX - n1 - n2), hint); kind = 'even'
    run_one(L, D1, D2, D0, kind + '/' + k0)
print('mode', mode, 'seed', seed, 'seconds', round(time.time() - t0), 'at most', RMAX, 'elements')
print('decorations:', stat['n'], ' FAILURES:', len(fails))
for f in fails[:20]: print('   FAIL', f)
for k in ('kinds', 'sizes', 'mods'): print(k + ':', dict(sorted(stat[k].items(), key=lambda kv: str(kv[0]))))
print({k: v for k, v in stat.items() if k not in ('kinds', 'sizes', 'mods')})
print('largest:', {k: '%s = %.6f' % (v, float(v)) for k, v in mx.items()})
