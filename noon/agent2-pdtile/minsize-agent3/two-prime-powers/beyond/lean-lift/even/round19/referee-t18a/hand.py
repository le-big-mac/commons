# Hand-built multisets of eighteen elements: is each number of Lemma C18 and Lemma N18 attained?  Exact counts (rc.py).
import numpy as np
from rc import bad_at, signs, divisors, factor, all_live, crt, structure
S, zero = signs(18); nz = ~zero
def lp(d): return max(factor(d)) if d > 1 else 1
def OR(arrs):
    out = np.zeros(S.shape[0], dtype=bool)
    for a in arrs: out |= a
    return out
def c(a): return 2*int(a.sum())
def report(name, rows, mods):
    n = 1
    for m in mods: n *= m
    B = sorted(crt(list(r), mods) for r in rows)
    assert len(B) == 18
    divs = divisors(n); bs = {d: bad_at(B, d) for d in divs}
    NP = OR(bs.values()) & nz
    P5 = OR(bs[d] for d in divs if d > 1 and set(factor(d)) == {5}) & nz
    A = OR(bs[d] for d in divs if d > 1 and d % 5) & nz
    A7 = OR(bs[d] for d in divs if d > 1 and set(factor(d)) == {7}) & nz
    Nq = {q: OR(bs[d] for d in divs if d > 1 and lp(d) == q and all_live(B, d)) for q in (7, 11, 13)}
    K = {q: OR(bs[d] for d in divs if d > 1 and d % 5 and lp(d) == q and all_live(B, d)) & nz for q in (11, 13)}
    print(name, ': Z_%d' % n, B)
    print('    N-prime', c(NP), ' at powers of 5 outside sum 0:', c(P5), ' (a) all:', c(A), ' (a) at powers of 7:', c(A7), ' (a) kind 11:', c(K[11]), ' (a) kind 13:', c(K[13]),
          ' N_7 outside sum 0:', c(Nq[7] & nz), ' N_11:', c(Nq[11]), ' N_13:', c(Nq[13]), ' N-prime outside the powers of 5 and (a):', c(NP & ~P5 & ~A))
    return B, n

# 1. level of 7 with structure ((9,4,1^5); 0): rows are (residue mod 5, residue mod 7)
rows = [(0, 1)]*9 + [(1, 2), (2, 2), (3, 2), (4, 2)] + [(0, 0), (0, 3), (0, 4), (0, 5), (0, 6)]
report('7: ((9,4,1^5); 0), the nine congruent to the single elements modulo 5', rows, [5, 7])
rows = [(0, 1)]*8 + [(1, 1), (2, 2), (3, 2), (4, 2), (1, 2)] + [(0, 0), (0, 3), (0, 4), (0, 5), (0, 6)]
report('7: ((9,4,1^5); 0), variation', rows, [5, 7])
# the nine with the single element as (2,2,2,2,2) modulo 5 is impossible beside the four (they use the residues 1..4): try the nine as pairs
rows = [(0, 1)] + [(1, 1)]*2 + [(2, 1)]*2 + [(3, 1)]*2 + [(4, 1)]*2 + [(1, 2), (2, 2), (3, 2), (4, 2)] + [(0, 0), (0, 3), (0, 4), (0, 5), (0, 6)]
report('7: ((9,4,1^5); 0), the nine with a single element as (2,2,2,2,2) modulo 5', rows, [5, 7])
# 2. ((12,1^6); 0) with thirteen as (9,1,1,1,1) modulo 5
rows = [(0, 1)]*8 + [(1, 1), (2, 1), (3, 1), (4, 1)] + [(0, 0), (0, 2), (0, 3), (0, 4), (0, 5), (0, 6)]
report('7: ((12,1^6); 0)', rows, [5, 7])
# 3. (10,2,2,2,2) at 5, the ten as (2^5) modulo 25, and (4,4,2^5) at 7
ten = [(0, 0), (0, 0), (5, 0), (5, 0), (10, 1), (10, 1), (15, 1), (15, 1), (20, 2), (20, 2)]
rows = ten + [(1, 3), (1, 3), (2, 4), (2, 4), (3, 5), (3, 5), (4, 6), (4, 6)]
report('5: (10,2,2,2,2) with (2^5) below; 7: (4,4,2^5)', rows, [25, 7])
# 4. (10,2,2,2,2) at 5, the ten as (6,1,1,1,1) modulo 25, the six with six residues modulo 7
ten = [(0, 1), (0, 2), (0, 3), (0, 4), (0, 5), (0, 6), (5, 0), (10, 0), (15, 0), (20, 0)]
rows = ten + [(1, 0), (1, 0), (2, 0), (2, 0), (3, 0), (3, 0), (4, 0), (4, 0)]
report("5: (10,2,2,2,2) with (6,1^4) below, residues modulo 7 made for T'", rows, [25, 7])
rows = ten + [(1, 1), (1, 1), (2, 2), (2, 2), (3, 3), (3, 3), (4, 4), (4, 4)]
report("the same, the pairs at other residues modulo 7", rows, [25, 7])
# 5. (4,4,4,4,2) at 5 and (4,4,2^5) at 7
rows = [(0, 0)]*4 + [(1, 1)]*4 + [(2, 2), (2, 2), (2, 3), (2, 3)] + [(3, 4), (3, 4), (3, 5), (3, 5)] + [(4, 6), (4, 6)]
report('5: (4,4,4,4,2); 7: (4,4,2^5)', rows, [5, 7])
# 6. the middle structure ((4,4,4,2,2); 2) at level 2 of 5 with (4,4,2^5) at 7
rows = [(0, 0)]*4 + [(5, 1)]*4 + [(10, 2), (10, 2), (10, 3), (10, 3)] + [(15, 4), (15, 4)] + [(20, 5), (20, 5)] + [(1, 6), (1, 6)]
report('5: ((4,4,4,2,2); 2) at level 2; 7: (4,4,2^5)', rows, [25, 7])
# 7. level of 13 with ((6,1^12); 0): rows are (mod 5, mod 7, mod 13)
rows = [(0, 0, k) for k in range(12)] + [(0, 1, 12), (0, 2, 12), (1, 3, 12), (2, 4, 12), (3, 5, 12), (4, 6, 12)]
report('13: ((6,1^12); 0), the seven as (3,1^4) modulo 5 and (1^7) modulo 7', rows, [5, 7, 13])
rows = [(0, k) for k in range(12)] + [(j, 12) for j in range(1, 7)]
report('13: ((6,1^12); 0) on Z_91 (rows: mod 7, mod 13)', rows, [7, 13])
# 8. level of 11 with ((8,1^10); 0): rows (mod 5, mod 7, mod 11)
rows = [(0, 0, k) for k in range(10)] + [(0, 0, 10), (0, 0, 10), (0, 1, 10), (0, 2, 10), (1, 3, 10), (2, 4, 10), (3, 5, 10), (4, 6, 10)]
report('11: ((8,1^10); 0), the nine as (5,1^4) modulo 5 and (3,1^6) modulo 7', rows, [5, 7, 11])
rows = [(0, k) for k in range(10)] + [(0, 10), (0, 10), (1, 10), (2, 10), (3, 10), (4, 10), (5, 10), (6, 10)]
report('11: ((8,1^10); 0) on Z_77 (rows: mod 7, mod 11)', rows, [7, 11])
rows = [(0, k) for k in range(9)] + [(0, 9)]*3 + [(j, 10) for j in range(1, 7)]
report('11: ((6,3,1^9); 0) on Z_77', rows, [7, 11])
# 9. both kinds 11 and 13 at once?  (rows: mod 7, mod 11, mod 13): thirteen: ((6,1^12);0); eleven: needs nine single elements
