"""Referee, second look: (1) Remark F4 by an exhaustive count of my own (every multiset of four elements with
the element 0 on the eleven moduli of the text; every signing up to negation; every divisor);
(2) the multiset of seventeen elements on Z_105 as the text builds it: D, delta, S'."""
import numpy as np
from math import comb
src = open("brute_ra.py", encoding="utf-8").read()
assert src.rstrip().endswith("main()")
exec(src.rstrip()[:-len("main()")])

tot = 0; badsig = 0; exc = 0; nopair = 0
for n in (9, 15, 21, 25, 27, 35, 45, 49, 63, 75, 105):
    idx = np.array([(a, b2, c) for a in range(n) for b2 in range(a, n) for c in range(b2, n)], dtype=np.int64)
    assert len(idx) == comb(n + 2, 3)
    tot += len(idx)
    for d in divisors(n):
        P = powers(d)
        V0 = P[0]; Va = P[idx[:, 0] % d]; Vb = P[idx[:, 1] % d]; Vc = P[idx[:, 2] % d]
        for s1 in (1, -1):
            for s2 in (1, -1):
                for s3 in (1, -1):
                    bad = ~np.any(V0 + s1 * Va + s2 * Vb + s3 * Vc, axis=1)       # the sign of 0 is +1 (negation)
                    k = int(bad.sum()); badsig += k
                    if k and 1 + s1 + s2 + s3 != 0: exc += k
                    if k and 1 + s1 + s2 + s3 == 0:
                        # the two pairs: the element with the sign -1 next to 0 ... check that the terms cancel in two pairs
                        sg = (s1, s2, s3); vs = (Va, Vb, Vc)
                        ok = np.zeros(len(idx), bool)
                        for j in range(3):                       # 0 pairs with j (opposite sign), the two others pair
                            if sg[j] == -1:
                                o1, o2 = [t for t in range(3) if t != j]
                                if sg[o1] == -sg[o2]:
                                    ok |= (~np.any(V0 - vs[j], axis=1)) & (~np.any(vs[o1] - vs[o2], axis=1))
                        nopair += int((bad & ~ok).sum())
print("Remark F4: multisets of four elements with the element 0 on eleven moduli: %d; pairs (signing with sign + at 0, divisor) bad: %d; of them with a sum other than 0: %d; not cancelling in two pairs of opposite signs: %d" % (tot, badsig, exc, nopair))
assert exc == 0 and nopair == 0 and tot == 369320

B = [15 * k for k in range(7)] + [1 + 21 * k for k in range(5)] + [2 + 21 * k for k in range(5)]
n = 105; m = len(B)
run(n, B, "rb17")
S = signs(m); bm = badmasks(n, B); N, Np, Bad, totS = sets_of(n, B)
j0, cls = split(n, B); cls.sort(key=lambda c: -len(c))
II = np.zeros(2 ** m, bool)
for d, mk in bm.items():
    if v3(d) == j0: II |= mk
sg = [S[:, c].sum(axis=1) for c in cls]
D = II & (sg[0] != sg[1]) & (sg[0] != sg[2]) & (sg[1] != sg[2])
alleq = (sg[0] == sg[1]) & (sg[1] == sg[2])
NPt = {10: 2, 12: 8}
sizes = [len(c) for c in cls]
delta_t = min(NPt[sizes[0] + sizes[1]] * 2 ** sizes[2], NPt[sizes[0] + sizes[2]] * 2 ** sizes[1], NPt[sizes[1] + sizes[2]] * 2 ** sizes[0])
print("seventeen elements on Z_105: first split %s, |D| = %d, delta with T24's numbers = %d, |S'| = %d, |II| = %d, |N| = %d, |Bad| = %d" % (
    tuple(sizes), int(D.sum()), delta_t, int((II & ~alleq).sum()), int(II.sum()), int(N.sum()), int(Bad.sum())))
for k in sorted(stat):
    s = stat[k]
    if s[3] is not None: print("   %-92s %s / %s" % (k, s[3][0], s[3][1]))
print("VIOLATIONS: %d" % len(viol))
assert not viol and int(D.sum()) == 4 and delta_t == 256
