# Second look: Fact Q3 (equal sums of at most three roots of unity of an order prime to 6 have congruent exponents,
# and equally many terms), tested by the referee's own program.
# For a root y of order e, sum_i y^(x_i) = sum_i y^(z_i) exactly if the integer vectors sum_i w_(x_i) and sum_i w_(z_i)
# are equal, w_x = prod_(p | e) (1 - T^(e/p)) e_x (criterion A of rf_lib).  The program projects the vectors by one random
# integer vector (exact integers): equal sums give equal projections, so if the projections of ALL multisets of at most
# three residues modulo e are different, no two different multisets have equal sums (rigorous in that direction).
# Planted cases (orders divisible by 3 or by 2) must show a collision.
import sys
import numpy as np
import rf_lib as L

rng = np.random.default_rng(7)

def projections(e):
    ps = L.primes_of(e)
    rv = rng.integers(-2 ** 56, 2 ** 56, size=e, dtype=np.int64)   # 24 terms at most in a sum of three: below 2^61
    h = np.zeros(e, dtype=np.int64)
    for x in range(e):
        vec = {x: 1}
        for p in ps:
            s = e // p
            new = {}
            for r, c in vec.items():
                new[r] = new.get(r, 0) + c
                r2 = (r + s) % e
                new[r2] = new.get(r2, 0) - c
            vec = new
        h[x] = sum(c * int(rv[r]) for r, c in vec.items())
    return h

def all_sums(e):
    h = projections(e)
    parts = [np.zeros(1, dtype=np.int64), h.copy()]
    S2 = h[:, None] + h[None, :]
    iu = np.triu_indices(e)
    parts.append(S2[iu])
    for i in range(e):
        sub = S2[i:, i:]
        parts.append(h[i] + sub[np.triu_indices(e - i)])
    return np.concatenate(parts)

good = [1, 5, 7, 11, 13, 17, 19, 23, 25, 35, 49, 55, 65, 77, 85, 91, 95, 115, 119, 121, 125, 143, 169, 175, 245, 275, 325, 385, 455]
for e in good:
    s = all_sums(e)
    nm = len(s)
    assert nm == 1 + e + e * (e + 1) // 2 + e * (e + 1) * (e + 2) // 6
    u = np.unique(s)
    ok = len(u) == nm
    if not ok:
        # a coincidence of one projection: decide by a second, independent projection of the same multisets
        s2 = all_sums(e)
        both = np.unique(np.stack([s, s2], axis=1), axis=0)
        ok = len(both) == nm
        print(f'   e = {e}: {nm - len(u)} coincidences of the first projection; with a second projection: {nm - len(both)}', flush=True)
    print(f'e = {e}: {nm} multisets of at most three residues; all sums different: {ok}', flush=True)
    assert ok, ('two multisets with equal projections', e)
for e in [9, 15, 21, 45, 10, 14]:
    s = all_sums(e)
    u = np.unique(s)
    print(f'planted, e = {e} (not prime to 6): {len(s)} multisets, {len(s) - len(u)} coincidences (must be more than 0)', flush=True)
    assert len(u) < len(s)
print('Fact Q3 holds for', len(good), 'values of e prime to 6 (every multiset of at most three residues); the planted orders show coincidences')
