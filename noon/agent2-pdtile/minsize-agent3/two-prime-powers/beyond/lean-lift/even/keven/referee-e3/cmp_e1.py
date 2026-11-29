# Comparison with the other text's Theorem A (b), for pairs (n_1 = n_2 = 2):
#   K_same(D) <= 1 + 1/8 + u_A(D) + (1/4)(K_same(D') - 1),
#   u_A(D) = sum over d | L, 9 not | d, d != 1, 3 of P(v_d new at d, v_d = r mod 2),  D' = {b/3 : 3 | b} on Z_(L/3).
# Both sides from the definition by the referee's evaluator; and Proposition R's value.
from fractions import Fraction as F
import numpy as np
from ev import *
from members import fam_F, fam_G, K_pairs
def uA_and_inner(L, res):
    groups = [(x, 2) for x in res]
    S, W = states_of(groups); ds = divisors(L)
    ex, val = values(L, groups, S, ds)
    tot = 0
    for j, d in enumerate(ds):
        if d % 9 == 0 or d in (1, 3): continue
        new = ex[:, j].copy()
        for p in primes_of(d):
            i = ds.index(d // p)
            new &= ~(ex[:, i] & (val[:, i] == val[:, j]))
        tot += int(np.dot(new.astype(np.int64), W))     # all values have the parity of r (pairs)
    uA = F(tot, 4 ** len(res))
    inner = [x // 3 for x in res if x % 3 == 0]
    Kin = K_pairs(L // 3, inner)[0]
    return uA, Kin
print("=== comparison ===")
for name, (L, res) in [("chain of 3, depth 3 (P empty)", (27, [1, 2, 3, 6, 9, 18])), ("F(1;5)", fam_F(1, {5: 1})), ("F(2;5)", fam_F(2, {5: 1})),
                       ("F(3;5)", fam_F(3, {5: 1})), ("F(2;5^2)", fam_F(2, {5: 2})), ("G depth 2 over {5}", fam_G(2, [5])), ("F(2;5,7)", fam_F(2, {5: 1, 7: 1}))]:
    Kd = K_pairs(L, res)[0]; uA, Kin = uA_and_inner(L, res)
    rhs = 1 + F(1, 8) + uA + F(1, 4) * (Kin - 1)
    print(f"{name}: K_same(D) = {Kd}; u_A = {uA}; K_same(D') = {Kin}; Theorem A (b) right side = {rhs}; right side - K_same(D) = {rhs - Kd}")
