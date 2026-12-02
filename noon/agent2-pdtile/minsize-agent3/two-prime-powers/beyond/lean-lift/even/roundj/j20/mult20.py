# Role J20, last replacements: Remark J4.  For B in Z_n and k >= 1 the multiset k*B in Z_(k*n) has the same bad
# signings as B: z -> z^k maps the (k*n)-th roots of unity ONTO the n-th roots of unity, and
# sum eps_b z^(k*b) = sum eps_b (z^k)^b.  Counted here from the definition for the box's multiset, on two multiples
# of 2835 (k = 13 and k = 3), signing by signing against the count on Z_2835 itself.
import json, numpy as np
import cnt20
c = json.load(open("count20.json"))
box = c[0]
assert box["n"] == 2835 and box["bad"] == 219190
B, n = box["list"], box["n"]
ds, bm = cnt20.bad_masks(B, n)
base = np.zeros(1 << len(B), dtype=bool)
for d in ds:
    base |= bm[d]
print("the box's multiset on Z_%d: %d bad signings (%d divisors)" % (n, int(base.sum()), len(ds)))
for k in (13, 3):
    Bk = [(k * b) % (k * n) for b in B]
    dk, bk = cnt20.bad_masks(Bk, k * n)
    tot = np.zeros(1 << len(B), dtype=bool)
    for d in dk:
        tot |= bk[d]
    sp, j0, _ = cnt20.first_split(Bk, k * n)
    same = bool((tot == base).all())
    print("k = %d: k*B on Z_%d = Z_(%d*2835): %d bad signings (%d divisors); the same set of signings as on Z_2835: %s; "
          "first split %s at level %s of 3" % (k, k * n, k, int(tot.sum()), len(dk), same, sp, j0))
    assert same and int(tot.sum()) == 219190
print("ASSERTED: for k = 13 and k = 3 the bad signings of k*B on Z_(2835k) are, signing by signing, those of B on Z_2835")
# a multiple that is not k*B: the box's multiset with one element moved by 2835 on Z_(13*2835) (a look, no rule)
