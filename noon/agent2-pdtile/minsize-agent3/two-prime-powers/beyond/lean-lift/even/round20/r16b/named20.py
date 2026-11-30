"""R16b: the three records of the brief's free runs, each counted exactly by pieces20 (lib18.bad_at at every divisor):
the pieces T, S, W, N'(B), E(B), Pure, X_W, Y, the class of sixteen alone, and the case of Lemma S20.  Asserted: the
numbers of the text (22880, 544, 8832, 2178 = 2050 + 128, X_W = 2208, Y = 0, 34434; the class of sixteen has 3-split
(6,6,4), 1872 + 336 and nothing else; P u P' is one of the five classes modulo 5; 512 signings of S in the pattern Q5
and 32 outside it; eta and eta' injective on S)."""
import numpy as np
import pieces20, lib18
from collections import Counter
RECS = [("the brief's record on Z_2835", [36, 36, 59, 59, 60, 60, 94, 94, 357, 357, 993, 993, 1836, 1836, 1965, 1965, 2232, 2232, 2598, 2598], 2835),
        ("the record of the free run on Z_8505", [1025, 1025, 1265, 1265, 2672, 2672, 2828, 2828, 3914, 3914, 4493, 4493, 4846, 4846, 4881, 4881, 5072, 5072, 7319, 7319], 8505),
        ("the record of the free run on Z_14175", [1579, 1579, 1795, 1795, 4042, 4042, 6490, 6490, 8966, 8966, 10348, 10348, 10348, 10348, 10401, 10401, 10612, 10612, 11569, 11569], 14175)]
for name, B0, n in RECS:
    p, M = pieces20.pieces(B0, n, want_masks=True); B = M['B']; A = M['A']; c = p['C']; C, P, P2 = B[:16], B[16:18], B[18:]
    c5 = Counter(b % 5 for b in B); pp = set(b % 5 for b in P + P2); cC = Counter(b % 5 for b in C); c7 = Counter(b % 7 for b in B)
    cls = sorted(c5); idx = [[k for k in range(20) if B[k] % 5 == r] for r in cls]; t5 = [t for t in range(5) if all(k >= 16 for k in idx[t])][0]
    Q5 = np.zeros(len(A), dtype=bool)
    for u in (1, -1):
        m_ = np.ones(len(A), dtype=bool)
        for t in range(5): m_ &= (A[:, idx[t]].sum(axis=1, dtype=np.int64) == (2 * u if t != t5 else -4 * u))
        Q5 |= m_
    inQ = 2 * int((M['Sm'] & Q5).sum()); outQ = 2 * int((M['Sm'] & ~Q5).sum())
    print(name, B0); print('   pieces:', {k: p[k] for k in ('T', 'S', 'W', 'NP', 'E', 'P5', 'NnotPE', 'XW', 'YW', 'BAD', 'injS')}, 'by least divisor:', p['byleast'])
    print('   S inside the pattern Q5: %d; outside: %d' % (inQ, outQ))
    print('   the class of sixteen alone:', c); print('   classes:', pieces20.struct(B, n), "; P u P' modulo 5:", sorted(b % 5 for b in P + P2), '; C modulo 5:', sorted(cC.values(), reverse=True),
          "; P, P' modulo 7:", [b % 7 for b in P], [b % 7 for b in P2], 'in classes of', [c7[b % 7] for b in P + P2], 'elements modulo 7')
    assert p['T'] == 22880 and p['S'] == 544 and p['W'] == 8832 and p['NP'] == 2178 and p['E'] == 128 and p['P5'] == 2050 and p['NnotPE'] == 0 and p['XW'] == 2208 and p['YW'] == 0 and p['BAD'] == 34434 and p['injS']
    assert c['split'] == (6, 6, 4) and c['TC'] == 1872 and c['WC'] == 336 and c['SC'] == 0 and c['NC'] == 0 and c['BADC'] == 2208
    assert sorted(c5.values()) == [4] * 5 and len(pp) == 1 and len(cC) == 4 and inQ == 512 and outQ == 32
    print('   total with sum 0: %d (asserted: 22880 + 544 + 8832 + 2178 = 34434; 184756 + 34434 = 219190)' % (p['BAD'] + 184756))
