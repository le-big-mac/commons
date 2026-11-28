"""Test of the referee's argument (its required change 3; Statement C5 of the text after the report):
on a squarefree odd modulus L, for EVERY decoration D (any shape), with N_d = P(v_d new at d, v_d != r mod 2), d | L, d > 1:
  (i)   K_other(D) <= sum_d N_d                                   (the accounting)
  (ii)  N_d <= prod_{p | d} f_p, f_3 = 1/2                        (Lemma C of the first text, one cell)
  (iii) N_3 = t_3 := c_(n_1+n_2) if n_1, n_2 are both odd, 0 otherwise   (n_1, n_2 the numbers of elements = 1, 2 mod 3)
  (iv)  K_other(D) <= t_3 + (3/2)(X - 1) if 3 | L,  <= X - 1 if 3 does not divide L;  X = prod_{p | L, p >= 5} (1 + f_p)
  (v)   K_other(D) <= U(L') for every decoration on Z_(3L')
All signings (bf.py).  usage: test_ref3.py kind seed seconds     kinds: exh, rand"""
import sys, time, random, itertools
from math import comb
from fractions import Fraction as Fr
from bf import values, counts, prime_factors, divisors, shape, BIG
def f(p): return Fr(1, 2**(p - 2))
def X_of(L):
    x = Fr(1)
    for p in prime_factors(L):
        if p >= 5: x *= 1 + f(p)
    return x
def U_of(Lp):
    ps = prime_factors(Lp); x = Fr(1)
    for p in ps: x *= 1 + f(p)
    return Fr(1, 2) + x - 1 - sum((f(p) * f(q) for p, q in itertools.combinations(ps, 2)), Fr(0)) / 2
st = dict(n=0, acc_eq=0, bound_eq=0, U_eq=0, pairs=0, pos=0, eq_C=0); fails = []; by_shape = {}
def test(L, D):
    r = len(D); v = values(L, D); N = len(v[1]); Ko = counts(v, r)[1]; tot = Fr(0)
    n1 = sum(1 for b in D if b % 3 == 1) if L % 3 == 0 else 0; n2 = sum(1 for b in D if b % 3 == 2) if L % 3 == 0 else 0
    t3 = Fr(comb(n1 + n2, (n1 + n2) // 2), 2**(n1 + n2)) if (n1 % 2 and n2 % 2) else Fr(0)
    for d in divisors(L):
        if d == 1: continue
        ps = prime_factors(d); ok = (v[d] != BIG) & ((v[d] - r) % 2 != 0)
        for p in ps: ok &= v[d // p] != v[d]
        Nd = Fr(int(ok.sum()), N); tot += Nd; st["pairs"] += 1; st["pos"] += Nd > 0
        bd = Fr(1)
        for p in ps: bd *= f(p)
        if Nd > bd: fails.append(("Lemma C", L, D, d, Nd))
        if Nd == bd: st["eq_C"] += 1
        if d == 3 and Nd != t3: fails.append(("t3", L, D, Nd, t3))
    if Ko > tot: fails.append(("accounting", L, D))
    if Ko == tot: st["acc_eq"] += 1
    X = X_of(L)
    bound = t3 + Fr(3, 2) * (X - 1) if L % 3 == 0 else X - 1
    if Ko > bound: fails.append(("bound (iv)", L, D, Ko, bound))
    if Ko == bound: st["bound_eq"] += 1
    if L % 3 == 0:
        U = U_of(L // 3)
        if Ko > U: fails.append(("U (v)", L, D, Ko, U))
        if Ko == U: st["U_eq"] += 1
    sh = shape(L, D) if L % 3 == 0 else "3 not in L"
    a = by_shape.setdefault(sh, [0, Fr(0), None, Fr(0)])
    a[0] += 1
    if Ko > a[1]: a[1] = Ko; a[2] = (L, list(D))
    if bound > 0 and Ko / bound > a[3]: a[3] = Ko / bound
    st["n"] += 1
def main(kind, seed, secs):
    rng = random.Random(seed); t0 = time.time(); per = {}
    if kind == "exh":
        for L, kmax in ((15, 6), (21, 4), (33, 3), (35, 3), (105, 2)):
            for k in range(1, kmax + 1):
                for D in itertools.combinations_with_replacement(range(L), k):
                    test(L, D); per[L] = per.get(L, 0) + 1
            print(f"  exh Z_{L}: every multiset of 1 to {kmax} elements: {per[L]} decorations, {time.time()-t0:.0f} s", flush=True)
    else:
        mods = [15, 21, 33, 39, 105, 165, 195, 231, 1155, 35, 55, 385]
        types = [(3, 3), (1, 3), (3, 1), (3, 5), (5, 3), (1, 5), (3, 0), (0, 3), (5, 0), (2, 1), (2, 3), (2, 2), (4, 0), (1, 1), (0, 0)]
        while time.time() - t0 < secs:
            L = rng.choice(mods); rmax = 13 if L < 300 else 11
            if L % 3:
                D = [rng.randrange(L) for _ in range(rng.randint(2, rmax))]
                if rng.random() < 0.4:
                    p = rng.choice(prime_factors(L)); D = ([(L // p) * t for t in range(1, p)] + D)[:rmax]
            else:
                n1, n2 = rng.choice(types); Lp = L // 3
                def cls(a): return 3 * rng.randrange(Lp) + a if rng.random() < 0.5 else next(x for x in range(L) if x % 3 == a and x % Lp == 0)
                D = [cls(1) for _ in range(n1)] + [cls(2) for _ in range(n2)]
                mode = rng.randrange(3)
                if mode == 0: D += [3 * rng.randrange(Lp) for _ in range(rng.randint(0, max(0, rmax - len(D))))]
                elif mode == 1:
                    p = rng.choice(prime_factors(Lp)); D += [(L // p) * t for t in range(1, p)]
                else:
                    for p in prime_factors(Lp):
                        if rng.random() < 0.7: D += [(L // p) * t for t in range(1, p)]
                D = D[:rmax + 1]
                if not D: continue
            test(L, D); per[L] = per.get(L, 0) + 1
    print(f"kind {kind}, seed {seed}: {st['n']} decorations on squarefree moduli; by modulus: {dict(sorted(per.items()))}")
    print(f"  pairs (decoration, divisor d > 1): {st['pairs']}; N_d > 0 in {st['pos']}; N_d equal to the bound of Lemma C in {st['eq_C']}; accounting with equality in {st['acc_eq']}; bound (iv) with equality in {st['bound_eq']}; K_other = U(L') in {st['U_eq']}")
    for sh in sorted(by_shape):
        n, k, dec, ratio = by_shape[sh]
        print(f"  shape {sh}: {n} decorations; largest K_other {k} = {float(k):.6f} at {dec}; largest K_other / bound (iv) = {float(ratio):.4f}")
    print(f"  FAILURES: {len(fails)}"); [print("   ", x) for x in fails[:10]]
    print(f"  time {time.time()-t0:.0f} s")
if __name__ == "__main__":
    main(sys.argv[1], int(sys.argv[2]), float(sys.argv[3]))
