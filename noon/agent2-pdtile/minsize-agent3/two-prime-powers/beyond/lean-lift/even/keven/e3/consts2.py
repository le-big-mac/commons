"""(a) the recursion of Theorem G at finite uniform depth n against the exact evaluator; (b) the hybrid: the form of
G for the first n levels, then the product of the chain of 3 and the chain of 5 (prime set {5}), in exact fractions."""
import itertools
from fractions import Fraction as Fr
from kev import analyse
from fam import build

sig = lambda S: sum((Fr(1, 4 ** (q - 2)) for q in S), Fr(0))
pi = lambda q: Fr(1, 2 ** (q - 2))


def KH(n, S, memo={}):
    """K_n(S), H_n(S): depth n for 3 and for every q in S (frozenset)."""
    key = (n, S)
    if key in memo:
        return memo[key]
    if n == 0:
        memo[key] = (Fr(1), Fr(1))
        return memo[key]
    ek = eh = Fr(0)
    Sl = sorted(S)
    for r in range(len(Sl) + 1):
        for N in itertools.combinations(Sl, r):
            pr = Fr(1)
            for q in Sl:
                pr *= pi(q) if q in N else 1 - pi(q)
            k1, h1 = KH(n - 1, frozenset(N))
            ek += pr * k1
            eh += pr * h1
    memo[key] = (Fr(3, 4) + Fr(5, 8) * sig(S) + ek / 4 + eh / 8, Fr(5, 8) + sig(S) / 2 + Fr(3, 8) * eh)
    return memo[key]


print("(a) finite depth: recursion against the evaluator (all signings)")
for n, qs in [(1, {5: 1}), (2, {5: 2}), (1, {5: 1, 7: 1}), (2, {7: 2}), (1, {11: 1})]:
    L, slots = build(n, qs, 'G')
    ks, ko, per = analyse(L, slots)
    k, h = KH(n, frozenset(qs))
    # H against the evaluator: the decoration reduced modulo the part of L prime to 3
    L0 = L // 3 ** n
    hs = analyse(L0, [(b % L0, m) for b, m in slots])[0]
    print(f"   G depth {n} primes {sorted(qs)}: Z_{L}, {len(slots)} pairs: evaluator K = {ks}, recursion K = {k}: {'EQUAL' if ks == k else 'DIFFERENT'};"
          f" evaluator H = {hs}, recursion H = {h}: {'EQUAL' if hs == h else 'DIFFERENT'}", flush=True)

print("(b) hybrid for the prime set {5}: G-form for n levels, then chain of 3 side by side with chain of 5 (limits)")
KG, HG = Fr(106823, 90768), Fr(123, 122)
K, H = Fr(7, 6) * Fr(121, 120), Fr(121, 120)
print(f"   n=0 (the plain product): K = {K} = {float(K):.15f}")
for n in range(1, 9):
    K, H = (Fr(3, 4) + Fr(5, 512) + Fr(7, 8) * (Fr(7, 24) + Fr(1, 8)) + Fr(1, 8) * (K / 4 + H / 8),
            Fr(5, 8) + Fr(1, 128) + Fr(3, 8) * (Fr(7, 8) + H / 8))
    print(f"   n={n}: K = {K} = {float(K):.15f}   K - K_G({{5}}) = {float(K - KG):+.4e}   H - H_G = {float(H - HG):+.4e}")
print("   check n=1 against Theorem F's limit for {5}:", Fr(7, 6) + Fr(5, 512) + Fr(5, 12) * Fr(1, 960))
