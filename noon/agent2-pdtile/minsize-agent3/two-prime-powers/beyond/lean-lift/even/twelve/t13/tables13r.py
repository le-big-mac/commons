"""Numbers for the revision after the two referees' reports: Proposition 5 as printed for the structures of 5 without a single
element; the numbers of Remark F' (the second referee's); the sums of Proposition 3 (the first referee's); the numbers for
eleven and twelve elements of the second referee's report (arithmetic only)."""
from lib13 import *
from itertools import combinations
def printed(sizes, R):
    """Proposition 5 as printed, a full group of 5 without a single element: the least product of BB over two disjoint pairs, times omega(R)"""
    best = None
    for a, b in combinations(range(5), 2):
        rest = [t for t in range(5) if t not in (a, b)]
        for c_, d_ in combinations(rest, 2):
            v = BB[sizes[a] + sizes[b]] * BB[sizes[c_] + sizes[d_]]
            best = v if best is None else min(best, v)
    return best * (Fr(1, 2) if R >= 2 else 1) * 8192
print('Proposition 5 as printed (pairing rule), signings of 8192:', [(s, R, str(printed(s, R))) for s, R in (((5, 2, 2, 2, 2), 0), ((4, 3, 2, 2, 2), 0), ((3, 3, 3, 2, 2), 0), ((3, 2, 2, 2, 2), 2))])
print('  ((2,2,2,2,2); 3) by its printed exception: (34/1024)(1/2) of 8192 =', Fr(34, 1024) * Fr(1, 2) * 8192)
# Remark F': x of order 3^j.  (f2') sigma(T) - sigma(P) = +-3: share 1/4 of T when sigma(P) = 0, P(S_3 = -t) = 3/8 when sigma(P) = 2t
q0, q2 = Fr(1, 4), Fr(3, 8)
r = {}
r['(5,2,2,2,2);0'] = E3[7] * Fr(1, 8) * 8192
r['(4,3,2,2,2);0'] = (Fr(1, 8) * q0 + Fr(2, 64) * q2) * 8192
r['(3,3,3,2,2);0'] = (Fr(1, 4) * q0 ** 3 + Fr(1, 8) * q2 ** 3) * 8192
r['(3,2,2,2,2);2'] = (Fr(1, 16) * q0 + Fr(2, 256) * q2) * Fr(1, 2) * 8192
r['(2,2,2,2,2);3'] = Fr(34, 1024) * Fr(1, 2) * 8192
print("Remark F', structures of 5 without a single element, signings of 8192:", {k: str(v) for k, v in r.items()})
for name, t10 in (('with c(10) + E3(10) = 73/256', c(10) + E3[10]), ("with Remark 3.3's 145/512", Fr(145, 512))):
    T3 = {k: c(k) + E3[k] for k in range(1, 13)}; T3[10] = t10
    assert all(T3[k] <= BB[k] for k in range(3, 13))
    out = []
    for R in range(0, 9):
        for s in partitions(13 - R, 5):
            k = sum(1 for x in s if x == 1)
            if k == 0 or R == 1: continue
            f = Fr(1, 2 ** (k - 1))
            for x in s:
                if x >= 2: f *= T3[x + 1]
            out.append((f * (Fr(1, 2) if R >= 2 else 1) * 8192, s, R))
    out.sort(reverse=True)
    print("Remark F', structures of 5 with a single element,", name, ': largest', [(str(v), s, R) for v, s, R in out[:5]])
print('c(r) + E3(r) for r = 3..12:', [str(c(k) + E3[k]) for k in range(3, 13)], ' BB:', [str(BB[k]) for k in range(3, 13)])
print("Remark F', sum for a 3-split other than (11,1,1): 756 + 352 + 78 + 6 + 2 =", 756 + 352 + 78 + 6 + 2, '; with two levels of 5: 160 + 32 =', 160 + 32)
print('Proposition 3: (a) 924 + 210 + 8 + 76 + 6 + 2 =', 924 + 210 + 8 + 76 + 6 + 2, '; (b) 924 + 252 + 70 + 6 + 2 =', 924 + 252 + 70 + 6 + 2, '; (c) 924 + 252 + 70 =', 924 + 252 + 70,
      '; 2 * C(11,6) =', 2 * comb(11, 6))
print('the counts 1246 + a + b + 6c with a in {0,4,6}, b in {0,2}, c in {0,1}:', sorted({1246 + a + b + 6 * cc for a in (0, 4, 6) for b in (0, 2) for cc in (0, 1)}))
# eleven and twelve elements (the second referee's arithmetic): fact (beta): share 1/2 of T when sigma(P) = 2t; +-3 only: 3/8
print('eleven elements, ((3,2,2,2,2); 0), of 1024ths: with fact (beta)', (Fr(1, 16) * Fr(1, 4) + Fr(2, 256) * Fr(1, 2)) * 1024, '; with +-3 only', (Fr(1, 16) * Fr(1, 4) + Fr(2, 256) * Fr(3, 8)) * 1024)
print('twelve elements, ((3,3,2,2,2); 0), of 2048ths: with fact (beta)', (Fr(1, 8) * Fr(1, 16) + Fr(2, 64) * Fr(1, 4)) * 2048, '; with +-3 only', (Fr(1, 8) * Fr(1, 16) + Fr(2, 64) * Fr(9, 64)) * 2048)
