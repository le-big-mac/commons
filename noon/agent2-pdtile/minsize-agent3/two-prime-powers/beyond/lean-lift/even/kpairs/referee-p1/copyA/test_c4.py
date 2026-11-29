# Referee copy A: Corollary 4 (i) signing by signing, from the definitions.
# v_d: Q_eps(X) = sum eps_b X^(b mod d) reduced modulo Phi_d over the integers; v_d exists iff the remainder is a constant -v.
import sys, random, itertools
import numpy as np
from fractions import Fraction as Fr
from math import comb, gcd

def divisors(n): return [d for d in range(1, n + 1) if n % d == 0]
def cyclo(n):
    # integer coefficients of Phi_n, low degree first, by exact division of X^n - 1
    def polydiv(a, b):
        a = a[:]; q = [0] * (len(a) - len(b) + 1)
        for i in range(len(q) - 1, -1, -1):
            q[i] = a[i + len(b) - 1] // b[-1]
            for j, bj in enumerate(b): a[i + j] -= q[i] * bj
        assert not any(a)
        return q
    p = [-1] + [0] * (n - 1) + [1]
    for d in divisors(n):
        if d < n: p = polydiv(p, cyclo_c(d))
    return p
_cc = {}
def cyclo_c(n):
    if n not in _cc: _cc[n] = cyclo(n)
    return _cc[n]
_rem = {}
def rem_table(d):
    # rows: X^b mod Phi_d for b = 0..d-1, integer vectors of length phi(d)
    if d in _rem: return _rem[d]
    phi = cyclo_c(d); m = len(phi) - 1
    rows = []
    cur = [1] + [0] * (m - 1) if m > 0 else []
    for b in range(d):
        rows.append(cur[:])
        # multiply by X and reduce (phi monic)
        top = cur[-1]; cur = [0] + cur[:-1]
        if top:
            for j in range(m): cur[j] -= top * phi[j]
    _rem[d] = np.array(rows, dtype=np.int64)
    return _rem[d]

def values(D, L):
    """for all signings (rows of S), dict d -> (exists mask, value array)"""
    r = len(D)
    S = np.array(list(itertools.product((1, -1), repeat=r)), dtype=np.int64)
    out = {}
    for d in divisors(L):
        T = rem_table(d)[[b % d for b in D]]           # r x phi(d)
        Rm = S @ T
        ex = ~np.any(Rm[:, 1:] != 0, axis=1) if Rm.shape[1] > 1 else np.ones(len(S), bool)
        out[d] = (ex, -Rm[:, 0])
    return S, out

def prime_factors(n):
    f = []; p = 2
    while p * p <= n:
        if n % p == 0:
            f.append(p)
            while n % p == 0: n //= p
        p += 1
    if n > 1: f.append(n)
    return f
def is_power_of(d, q):
    while d % q == 0: d //= q
    return d == 1

def check(D, L, stats):
    r = len(D)
    D1 = [i for i, b in enumerate(D) if b % 3 == 1]; D2 = [i for i, b in enumerate(D) if b % 3 == 2]
    D0 = [i for i, b in enumerate(D) if b % 3 == 0]
    assert len(D1) in (2, 4) and len(D2) in (2, 4)
    S, val = values(D, L)
    Dp = [D[i] // 3 for i in D0]; Lp = L // 3
    # values of the inner decoration under the same signs: build with the columns of S for D0
    rp = len(Dp)
    valp = {}
    for d in divisors(Lp):
        if rp == 0:
            valp[d] = (np.ones(len(S), bool), np.zeros(len(S), np.int64)); continue
        T = rem_table(d)[[b % d for b in Dp]]
        Rm = S[:, D0] @ T
        ex = ~np.any(Rm[:, 1:] != 0, axis=1) if Rm.shape[1] > 1 else np.ones(len(S), bool)
        valp[d] = (ex, -Rm[:, 0])
    divs = divisors(L); divp = divisors(Lp)
    qs = [q for q in prime_factors(L) if 5 <= q <= 31]
    s1 = S[:, D1].sum(axis=1); s2 = S[:, D2].sum(axis=1)
    nS = len(S)
    lhs_tot = 0; rhs_tot = 0; nq_tot = {q: 0 for q in qs}; rest_tot = 0; t1_tot = 0; inner_tot = 0; old_tot = 0
    for k in range(nS):
        v1 = int(val[1][1][k])
        V = {}
        for d in divs:
            if val[d][0][k]: V[d] = int(val[d][1][k])
        same = set(v for v in V.values() if (v - r) % 2 == 0)
        lhs = len(same)
        term3 = 1 if (3 in V and V[3] != v1) else 0
        nq = {}
        for q in qs:
            nq[q] = len(set(V[d] for d in V if d > 1 and is_power_of(d, q) and (V[d] - r) % 2 == 0 and V[d] != v1))
        def new_at(d):
            return all((d // p) not in V or V[d // p] != V[d] for p in prime_factors(d))
        rest = 0; old = 0
        for d in V:
            if d % 9 == 0 or d in (1, 3): continue
            if (V[d] - r) % 2: continue
            if not new_at(d): continue
            old += 1
            if any(is_power_of(d, q) for q in qs): continue
            rest += 1
        inner = 0
        if s1[k] == 0 and s2[k] == 0:
            Vp = set(int(valp[d][1][k]) for d in divp if valp[d][0][k])
            inner = len(set(v for v in Vp if (v - rp) % 2 == 0)) - 1
        rhs = 1 + term3 + sum(nq.values()) + rest + inner
        if lhs > rhs:
            print("FAILURE of Corollary 4 (i):", D, L, "signing", S[k].tolist(), lhs, rhs); sys.stdout.flush(); stats['fail'] += 1
        # E1's own (a) too
        if lhs > 1 + term3 + old + inner:
            print("FAILURE of E1 Theorem A (a):", D, L, S[k].tolist()); stats['fail'] += 1
        lhs_tot += lhs; rhs_tot += rhs; rest_tot += rest; t1_tot += term3; inner_tot += inner; old_tot += old
        for q in qs: nq_tot[q] += nq[q]
    # expectations
    def P(n, w):
        return Fr(comb(n, (n + w) // 2), 2 ** n) if (n + w) % 2 == 0 and abs(w) <= n else Fr(0)
    n1, n2 = len(D1), len(D2)
    t1 = sum(P(n1, w) * P(n2, w) for w in range(-4, 5) if w)
    assert Fr(t1_tot, nS) == t1
    for q in qs:
        kap = Fr(2, 2 ** (q - 1) * (2 ** (q - 1) - 1))
        if not Fr(nq_tot[q], nS) < kap:
            print("FAILURE of E n_q < kappa_q:", D, L, q, Fr(nq_tot[q], nS)); stats['fail'] += 1
        if nq_tot[q]: stats['nq_pos'] += 1
        stats['max_nq'][q] = max(stats['max_nq'].get(q, Fr(0)), Fr(nq_tot[q], nS))
    mid = Fr(sum(nq_tot.values()) + rest_tot, nS)
    stats['max_mid'] = max(stats['max_mid'], mid)
    stats['max_old'] = max(stats['max_old'], Fr(old_tot, nS))
    if not mid < Fr(172730855, 10 ** 10):
        print("FAILURE: sum E n_q + rest above U_1**:", D, L, mid); stats['fail'] += 1
    if lhs_tot == rhs_tot: stats['eq_exp'] += 1
    if rest_tot: stats['rest_pos'] += 1
    if inner_tot: stats['inner_pos'] += 1
    stats['n'] += 1

def gen(L, rng, kind, rmax):
    while True:
        n1 = rng.choice((2, 4)); n2 = rng.choice((2, 4))
        c1 = [b for b in range(L) if b % 3 == 1]; c2 = [b for b in range(L) if b % 3 == 2]; c0 = [b for b in range(L) if b % 3 == 0]
        def layer(c, n):
            m = rng.choice(('one', 'pairs', 'spread'))
            if m == 'one': return [rng.choice(c)] * n
            if m == 'pairs': return sum(([rng.choice(c)] * 2 for _ in range(n // 2)), [])
            return [rng.choice(c) for _ in range(n)]
        W = layer(c1, n1) + layer(c2, n2)
        room = rmax - len(W)
        qs = [q for q in prime_factors(L) if q >= 5]
        D0 = []
        if kind == 'random':
            D0 = [rng.choice(c0) for _ in range(rng.randint(0, room))]
        elif kind == 'pairsq' and qs:
            q = rng.choice(qs)                      # pairs (or single elements) in the nonzero classes of q, inside class 0 of 3
            mult = 2 if 2 * (q - 1) <= room else 1
            if (q - 1) * mult > room: continue
            for t in range(1, q):
                cand = [b for b in c0 if b % q == t]
                x = rng.choice(cand)
                D0 += [x] * mult if rng.random() < 0.7 else [rng.choice(cand) for _ in range(mult)]
            extra = room - len(D0)
            D0 += [rng.choice(c0) for _ in range(rng.randint(0, min(extra, 2)))]
        elif kind == 'few':
            res = [rng.choice(c0) for _ in range(rng.randint(1, 3))]
            D0 = [rng.choice(res) for _ in range(rng.randint(0, room))]
        elif kind == 'layerq' and qs:
            # the layer of 3 itself spread over the classes of q: elements of W in distinct classes mod q
            q = rng.choice(qs)
            W = []
            for c, n in ((c1, n1), (c2, n2)):
                for _ in range(n):
                    tq = rng.randrange(1, q); W.append(rng.choice([b for b in c if b % q == tq]))
            D0 = [rng.choice(c0) for _ in range(rng.randint(0, rmax - len(W)))]
        else:
            continue
        return W + D0

if __name__ == '__main__':
    seed = int(sys.argv[1]); per = int(sys.argv[2]); rmax = int(sys.argv[3])
    rng = random.Random(seed)
    stats = dict(n=0, fail=0, nq_pos=0, eq_exp=0, rest_pos=0, inner_pos=0, max_nq={}, max_mid=Fr(0), max_old=Fr(0))
    bymod = {}
    MODS = [int(x) for x in sys.argv[4].split(",")] if len(sys.argv) > 4 else [15, 45, 75, 105, 135, 165, 225, 315]
    KINDS = sys.argv[5].split(",") if len(sys.argv) > 5 else ["random", "pairsq", "pairsq", "few", "layerq"]
    for L in MODS:
        for i in range(per):
            kind = rng.choice(KINDS)
            D = gen(L, rng, kind, rmax)
            check(D, L, stats)
            bymod[L] = bymod.get(L, 0) + 1
        print("modulus", L, "done:", bymod[L], "decorations; failures so far", stats['fail']); sys.stdout.flush()
    print("decorations:", stats['n'], "by modulus", bymod, " at most", rmax, "elements")
    print("failures:", stats['fail'])
    print("pairs (decoration, prime) with E n_q > 0:", stats['nq_pos'], " largest E n_q by prime:", {q: str(v) for q, v in stats['max_nq'].items()})
    print("decorations with a positive count at the remaining divisors:", stats['rest_pos'], "; with a positive inner term:", stats['inner_pos'],
          "; both sides equal in expectation:", stats['eq_exp'])
    print("largest sum E n_q + E(remaining divisors): %s = %.6f ; largest u_A (E1's count): %s = %.6f ; U_1** = 0.0172730856" %
          (stats['max_mid'], float(stats['max_mid']), stats['max_old'], float(stats['max_old'])))
