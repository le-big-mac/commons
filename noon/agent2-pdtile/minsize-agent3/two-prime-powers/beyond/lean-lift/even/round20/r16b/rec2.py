"""R16b, after the report: Remark R20' (2+) on the three records: for A = C u P and A' = C u P' (eighteen elements each),
the signings outside F0 bad at some divisor > 1 prime to 15 (E) and those of them bad at no power of 7 (EX), and |N'|.
Asserted: |E(A)| = |E(A')| = 32, EX empty, |N'(A)| = |N'(A')| = 544."""
import numpy as np, math
import lib18, pieces20
RECS = [([36, 36, 59, 59, 60, 60, 94, 94, 357, 357, 993, 993, 1836, 1836, 1965, 1965, 2232, 2232, 2598, 2598], 2835),
        ([1025, 1025, 1265, 1265, 2672, 2672, 2828, 2828, 3914, 3914, 4493, 4493, 4846, 4846, 4881, 4881, 5072, 5072, 7319, 7319], 8505),
        ([1579, 1579, 1795, 1795, 4042, 4042, 6490, 6490, 8966, 8966, 10348, 10348, 10348, 10348, 10401, 10401, 10612, 10612, 11569, 11569], 14175)]
S = lib18.signs(18); s = S.sum(axis=1, dtype=np.int64)
for B, n in RECS:
    j0, C, P, P2 = pieces20.reorder(B, n); out = []
    for A in (C + P, C + P2):
        N = np.zeros(len(S), dtype=bool); E = N.copy(); E7 = N.copy()
        for e in lib18.divisors(n):
            if e == 1 or e % 3 == 0: continue
            b = lib18.bad_at(A, e, S) & (s != 0); N |= b
            if e % 5 != 0:
                E |= b
                if 7 ** round(math.log(e) / math.log(7)) == e: E7 |= b
        out.append((2 * int(N.sum()), 2 * int(E.sum()), 2 * int((E & ~E7).sum())))
    print('record on Z_%d: (|N\'|, |E|, |E bad at no power of 7|) for A and for A\': %s' % (n, out))
    assert out == [(544, 32, 0), (544, 32, 0)]
print('asserted for the three records: 544, 32 and 0 for A and for A\'')
