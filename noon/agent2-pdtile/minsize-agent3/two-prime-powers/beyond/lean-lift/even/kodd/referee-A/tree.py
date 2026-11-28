# Referee A: exact counts on Z_(p^a) WITHOUT listing signings: the criterion (F1) and Lemma 1 of the third text, made exact.
#  law(T, j): T a multiset inside one class modulo p^j; returns {(sigma, J): number of signings}, J = bitmask of the
#             levels i in j+1..a at which T is flat (bit i).   Level j+1: the p subclass sums are equal; level i > j+1:
#             every subclass is flat at level i.   A leaf (j = a) has no level: only its sum.
#  profile(D): {(rho_1, ..., rho_a): number of signings}, rho_i = (v_(p^i) - v_1)/p or None (Lemma 1 (i), (ii)).
from math import comb
from fractions import Fraction as Fr
from collections import defaultdict
def law(T, j, p, a):
    if not T: return {(0, sum(1 << i for i in range(j + 1, a + 1))): 1}
    if j == a:
        n = len(T); return {(2 * k - n, 0): comb(n, k) for k in range(n + 1)}
    kids = [[b for b in T if (b // p**j) % p == u] for u in range(p)]
    laws = [law(K, j + 1, p, a) for K in kids]
    deeper = sum(1 << i for i in range(j + 2, a + 1))
    # state: (sum, J_and over levels > j+1, eq) with eq = common value so far, or 'x' when the sums already differ
    cur = {(0, deeper, None): 1}
    for lw in laws:
        nxt = defaultdict(int)
        for (s, J, eq), w in cur.items():
            for (s2, J2), w2 in lw.items():
                e = s2 if eq is None else (eq if eq == s2 else 'x')
                nxt[(s + s2, J & J2, e)] += w * w2
        cur = nxt
    out = defaultdict(int)
    for (s, J, eq), w in cur.items():
        out[(s, J | ((1 << (j + 1)) if eq != 'x' else 0))] += w
    return dict(out)
def profile(D, p, a):
    """D: residues modulo p^a.  {(rho_1..rho_a): weight}; total weight 2^len(D)"""
    if a == 0: return {(): 2**len(D)}
    q = p**a
    D = [b % q for b in D]
    tops = [[b for b in D if b % p == t] for t in range(1, p)]
    inner = [b // p for b in D if b % p == 0]
    laws = [law(T, 1, p, a) for T in tops]
    allJ = sum(1 << i for i in range(2, a + 1))
    cur = {(0, allJ, None): 1}
    for lw in laws:
        nxt = defaultdict(int)
        for (s, J, eq), w in cur.items():
            for (s2, J2), w2 in lw.items():
                e = s2 if eq is None else (eq if eq == s2 else 'x')
                nxt[(s + s2, J & J2, e)] += w * w2
        cur = nxt
    pin = profile(inner, p, a - 1)
    out = defaultdict(int)
    for (s, J, eq), w in cur.items():
        rho1 = None if eq == 'x' else eq
        if J:
            assert s % p == 0
            g = s // p
        for prof, w2 in pin.items():
            rest = tuple((prof[i - 2] + g) if (J >> i) & 1 and prof[i - 2] is not None else None for i in range(2, a + 1))
            out[(rho1,) + rest] += w * w2
    return dict(out)
def K_tree(D, p, a):
    pr = profile(D, p, a); tot = 2**len(D); same = 0; other = 0
    for prof, w in pr.items():
        vals = set(x for x in prof if x is not None) | {0}
        same += w * sum(1 for x in vals if x % 2 == 0); other += w * sum(1 for x in vals if x % 2)
    return Fr(same, tot), Fr(other, tot)
def lemmaU_prob(T, p, a):
    """P(T flat at some level 1..a and sigma != 0)"""
    lw = law([b % p**a for b in T], 0, p, a); tot = 2**len(T)
    return Fr(sum(w for (s, J), w in lw.items() if J and s != 0), tot)
def first_layer(D, p, a):
    """P(A_o), P(J != empty), sizes n_t  (events of the third text's section 2)"""
    q = p**a; D = [b % q for b in D]
    tops = [[b for b in D if b % p == t] for t in range(1, p)]
    laws = [law(T, 1, p, a) for T in tops]
    allJ = sum(1 << i for i in range(2, a + 1)); cur = {(0, allJ, None): 1}
    for lw in laws:
        nxt = defaultdict(int)
        for (s, J, eq), w in cur.items():
            for (s2, J2), w2 in lw.items():
                e = s2 if eq is None else (eq if eq == s2 else 'x')
                nxt[(s + s2, J & J2, e)] += w * w2
        cur = nxt
    tot = sum(cur.values())
    pAo = Fr(sum(w for (s, J, eq), w in cur.items() if eq != 'x' and eq is not None and eq % 2), tot)
    pJ = Fr(sum(w for (s, J, eq), w in cur.items() if J), tot)
    return pAo, pJ, [len(T) for T in tops]
if __name__ == '__main__':
    import random, sys
    from rlib import K
    rng = random.Random(5); n = 0
    for trial in range(1500):
        p, a = rng.choice([(3, 1), (3, 2), (3, 3), (5, 1), (5, 2), (5, 3), (7, 1), (7, 2)])
        q = p**a; k = rng.randrange(0, 12)
        how = rng.randrange(3)
        if how == 0: D = [rng.randrange(q) for _ in range(k)]
        elif how == 1:
            pool = [rng.randrange(q) for _ in range(rng.randrange(1, 6))]; D = [rng.choice(pool) for _ in range(k)]
        else:
            D = []
            for j in range(a):
                if rng.random() < 0.7:
                    for t in range(1, p):
                        D += [t * p**j] * rng.choice([1, 1, 2])
            D = D[:13]
        if K_tree(D, p, a) != K(q, D): print("MISMATCH", q, D, K_tree(D, p, a), K(q, D)); sys.exit(1)
        n += 1
    print("tree recursion against the definitions (all signings):", n, "decorations of 0..13 elements on Z_3, 9, 27, 5, 25, 125, 7, 49: equal")
    D20 = [x for x in range(25) if x % 5]
    print("the twenty residues prime to 5 on Z_25:", K_tree(D20, 5, 2), first_layer(D20, 5, 2))
