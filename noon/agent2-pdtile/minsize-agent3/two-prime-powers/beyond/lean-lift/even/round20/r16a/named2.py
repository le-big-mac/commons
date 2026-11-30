"""R16a, after the reports: counts on named multisets (exact, lib18.bad_at).
 (1) B_Y of the second referee (Z_15015): the pieces, |N'(A)|, |N'(A')|, |Exc(A)|, |Exc(A')|, the numbers of restrictions;
     ASSERTED: |S| = 26, |N'(A)| = 24, |N'(A')| = 26, |Exc(A)| = 2, |S| = |N'(A)| + |Exc(A)|, 24 and 26 restrictions.
 (2) the first referee's multiset of twenty on Z_1001 with the kinds 11 and 13 together; ASSERTED: 20 signings outside sum 0 whose
     least divisor is 77, 6 whose least divisor is 91, none bad at 7, 26 in all.
 (3) the first referee's multiset of twenty on Z_455; ASSERTED: (4,4,4,4,4) modulo 5; twenty equal signs are bad exactly at 5 and 91.
 (4) the three records that the brief describes are not all on disk for me; the brief's multiset: the split levels of its two
     classes of six (ASSERTED different), by rows1622.pieces."""
import numpy as np
from collections import Counter
import lib18, rows1622
from rows1622 import sg, SM
def exc_of(A, n):
    S = sg(len(A)); divs = [d for d in lib18.divisors(n) if d % 3 and d > 1]; bad = {d: lib18.bad_at(A, d, S) for d in divs}
    anyb = np.zeros(len(S), dtype=bool)
    for d in divs: anyb |= bad[d]
    idx = np.nonzero(anyb & (SM[len(A)] != 0))[0]; ex = 0; kinds = Counter()
    for s in idx:
        D = [d for d in divs if bad[d][s]]; kinds[tuple(D)] += 2
        if not any(all(x % d == 0 for x in D) for d in D): ex += 1
    return 2 * len(idx), 2 * ex, dict(kinds)
BY = [10857, 7140, 420, 8715, 1995, 10290, 3570, 11865, 5145, 13440, 6720, 1716, 12441, 14157, 9867, 13299, 2926, 1573, 9581, 4928]
o = rows1622.pieces(BY, 15015, check=False); C = BY[:16]; P = BY[16:18]; Q = BY[18:]
assert sorted(Counter(b % 3 for b in BY).values()) == [2, 2, 16] and all(b % 3 == C[0] % 3 for b in C)
nA, exA, kA = exc_of(C + P, 15015); nA2, exA2, kA2 = exc_of(C + Q, 15015)
print('(1) B_Y on Z_15015:', {k: o[k] for k in ('T', 'S1', 'S', 'W', 'NP', 'BAD', 'nA', 'nA2', 'injS')}, "|Exc(A)| =", exA, "|Exc(A')| =", exA2, "; N'(A) by the bad divisors:", kA)
assert o['T'] == 22880 and o['S'] == 26 and nA == 24 and nA2 == 26 and sorted((o['nA'], o['nA2'])) == [24, 26] and exA == 2 and o['S'] == nA + exA and sorted(o['injS']) == [24, 26] and o['NP'] == 0
B2 = [0, 0, 924, 847, 133, 420, 707, 994, 280, 567, 854, 140, 427, 714, 715, 429, 143, 858, 572, 286]; n = 1001
S = sg(20); SUM = SM[20]; divs = [d for d in lib18.divisors(n) if d > 1]; bad = {d: lib18.bad_at(B2, d, S) for d in divs}
least = np.zeros(len(S), dtype=np.int64)
for d in divs: least[(least == 0) & bad[d] & (SUM != 0)] = d
c = Counter((int(l), abs(int(s))) for l, s in zip(least[least > 0].tolist(), SUM[least > 0].tolist()))
print('(2) Z_1001', B2, 'classes', {q: lib18.classes(B2, q) for q in (7, 11, 13)}, '; signings outside sum 0 by (least divisor, absolute sum), all signs:', {k: 2 * v for k, v in sorted(c.items())})
assert sum(2 * v for k, v in c.items() if k[0] == 77) == 20 and sum(2 * v for k, v in c.items() if k[0] == 91) == 6 and sum(2 * v for v in c.values()) == 26 and not (bad[7] & (SUM != 0)).any()
B3 = [0, 196, 392, 133, 329, 70, 266, 7, 203, 399, 140, 336, 77, 273, 169, 65, 416, 312, 208, 104]; n = 455
divs = [d for d in lib18.divisors(n) if d > 1]; row = 0      # the first signing of the half: twenty signs +
assert (S[0] == 1).all()
D = [d for d in divs if lib18.bad_at(B3, d, S)[0]]
print('(3) Z_455', B3, 'classes modulo 5:', lib18.classes(B3, 5), '; twenty equal signs are bad exactly at', D)
assert lib18.classes(B3, 5) == (4, 4, 4, 4, 4) and D == [5, 91]
REC = [36, 36, 59, 59, 60, 60, 94, 94, 357, 357, 993, 993, 1836, 1836, 1965, 1965, 2232, 2232, 2598, 2598]
o = rows1622.pieces(REC, 2835)
print('(4) the brief\'s multiset: X_W', o['XW'], 's_C', o['sCfull'], '|Z(C)|', o['ZC'], '; split levels of its two classes of six:', o['levels of the sixes'])
print('all assertions passed')
