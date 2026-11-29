"""Counts, from the definition (lib15.badvecs), of the multisets that the reports name and of the brief's multiset under other 3-splits."""
import numpy as np
from lib15 import badvecs, split3, vp, crt
def OR(vs, H):
    out = np.zeros(H, bool)
    for v in vs: out |= v
    return out
def show(name, B, n):
    m = len(B); H = 1 << (m - 1); bv = badvecs(B, n); j0, split, parts = split3(B, n)
    tot = 2 * int(OR(bv.values(), H).sum()); N = 2 * int(OR((bv[d] for d in bv if d % 3), H).sum())
    II = 2 * int(OR((bv[d] for d in bv if j0 is not None and vp(d, 3) == j0), H).sum()); III = 2 * int(OR((bv[d] for d in bv if j0 is not None and vp(d, 3) > j0), H).sum())
    by = ', '.join('%d at %d' % (2 * int(bv[d].sum()), d) for d in sorted(bv) if bv[d].any())
    print('%s: %s on Z_%d; 3-split %s; bad signings %d; N %d, II %d, III %d; by divisor: %s' % (name, B, n, str(split).replace(' ', '').replace(',)', ')'), tot, N, II, III, by))
brief = [12090, 6930, 8010, 12015, 9156, 8442, 9730, 1008, 8250, 4914, 8160, 9240, 10010, 14805, 12375]
show("the brief's multiset", brief, 15015)
show("the brief's multiset reduced modulo 5005", [b % 5005 for b in brief], 5005)
show("the third referee's multiset for (11,3,1)", [12090, 6930, 8010, 12015, 9156, 8442, 9730, 1008, 8250, 4914, 8160, 14245, 5005, 9800, 12375], 15015)
for name, r3 in (('(15)', [0] * 15), ('(14,1)', [0] * 14 + [1]), ('(12,2,1)', [0] * 12 + [1, 1, 2]), ('(7,7,1)', [0] * 7 + [1] * 7 + [2])):
    show("the brief's residues modulo 5005 with the 3-split " + name + " (classes modulo 3 in the order of the list)", [crt([r, b % 5005], [3, 5005]) for r, b in zip(r3, brief)], 15015)
show("third referee, (e), row (9,5,1)", [0, 6, 6, 12, 12, 3, 3, 9, 9, 10, 10, 10, 10, 10, 5], 15)
show("third referee, (e), row (11,3,1)", [0, 0, 0, 6, 6, 12, 12, 3, 3, 9, 9, 10, 10, 10, 5], 15)
show("third referee, (e), row (13,2)", [0, 97020, 58905, 28161, 87507, 11718, 71064, 111105, 70065, 29025, 123120, 82080, 41040, 95095, 95095], 135135)
