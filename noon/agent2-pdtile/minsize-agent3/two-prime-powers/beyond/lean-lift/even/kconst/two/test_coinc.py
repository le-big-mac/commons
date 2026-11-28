"""The product statement on cases WITH coincidences of sums (the random cases of test_lemmas.py have none), and the
exact chain values.  usage: test_coinc.py"""
from fractions import Fraction
import test_lemmas as T
from kval import K

cases = [
    # v_15 - v_1 = 5a + 3b = 7 (a = 2: pairs at 3, 6, 9, 12; b = -1: singles at 5, 10) against v_7 - v_1 = 7 on Z_7
    (15, [3, 3, 6, 6, 9, 9, 12, 12, 5, 10], 7, [1, 2, 3, 4, 5, 6]),
    (15, [3, 3, 6, 6, 9, 9, 12, 12, 5, 10], 7, [1, 1, 2, 3, 4, 5, 6]),
    (7, [1, 2, 3, 4, 5, 6], 15, [3, 3, 6, 6, 9, 9, 12, 12, 5, 10]),
]
for c in cases:
    T.test_product(*c)
    L1, D1, L2, D2 = c; L = L1 * L2
    D = [(L2 * b) % L for b in D1] + [(L1 * b) % L for b in D2]
    ks, ko, _ = K(L, D); a_s, a_o, _ = K(L1, D1); b_s, b_o, _ = K(L2, D2)
    print(f"Z_{L1} x Z_{L2}: K = ({ks}, {ko}); product of the pairs = ({a_s * b_s + a_o * b_o}, {a_s * b_o + a_o * b_s})")
print("counts", {k: v for k, v in T.cnt.items() if k.startswith('prod')})

# chains of pairs: K_same = 1 + 2*4^-(p-1) * (1 - 2^-((p-1)a)) / (1 - 2^-(p-1)), K_other = 0
def chain(p, a):
    return [t * p ** (j - 1) for j in range(1, a + 1) for t in range(1, p) for _ in range(2)]
for p, a in ((3, 1), (3, 2), (3, 3), (3, 4), (5, 1), (5, 2), (7, 1)):
    ks, ko, new = K(p ** a, chain(p, a))
    x = Fraction(1, 2 ** (p - 1))
    f = 1 + 2 * x * x * (1 - x ** a) / (1 - x)
    assert ks == f and ko == 0, (p, a, ks, f)
    print(f"chain of pairs, p = {p}, depth {a} ({2 * (p - 1) * a} elements): K_same = {ks} = formula, K_other = 0")
# singles: K_other = 2^-(p-2)
for p in (3, 5, 7, 11):
    ks, ko, new = K(p, list(range(1, p)))
    assert ks == 1 and ko == Fraction(1, 2 ** (p - 2)); print(f"singles on Z_{p}: K = (1, {ko})")
# products of chains, by direct enumeration on the product modulus
for mods in (((3, 1), (5, 1)), ((3, 2), (5, 1)), ((3, 1), (7, 1))):
    L = 1; Ds = []
    for p, a in mods: L *= p ** a
    D = []; f = Fraction(1)
    for p, a in mods:
        D += [(L // p ** a) * b % L for b in chain(p, a)]
        x = Fraction(1, 2 ** (p - 1)); f *= 1 + 2 * x * x * (1 - x ** a) / (1 - x)
    ks, ko, new = K(L, D)
    assert ks == f and ko == 0
    print(f"product of chains {mods} on Z_{L}, {len(D)} elements: K_same = {ks} = {float(ks):.8f} = product of the factors")
print("NO FAILURE")
