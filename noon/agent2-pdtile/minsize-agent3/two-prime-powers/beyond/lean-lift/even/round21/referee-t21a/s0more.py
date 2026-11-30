# Third look: the two new sentences of Remark 22 on Step 0 (11 up to thirty elements; 13 with two live levels from
# twenty-five elements on, conclusion up to thirty-six), held against exact sets by xbad.bad_at (only the NUMBER of the
# signings bad at a divisor is used; for more than 31 elements the returned indices overflow, their number does not).
# A multiset: modulo q the classes of the given sizes; the first class (at least q elements) gets q different second
# digits (a second live level); every other class lies in ONE class modulo q^2; residues modulo 3 and 5 at random.
import random
import xbad


def build(rng, q, sizes):
    assert len(sizes) == q and sizes[0] >= q
    res = []
    for j, s in enumerate(sizes):
        for t in range(s):
            dig = (t % q) if j == 0 else 3
            res.append(j + q * dig)
    n = q * q * 15
    B = []
    for r in res:
        x, mod = 0, 1
        for pe, rr in ((q * q, r), (3, rng.randrange(3)), (5, rng.randrange(5))):
            t = ((rr - x) * pow(mod, -1, pe)) % pe
            x += mod * t
            mod *= pe
        B.append(x)
    return B, n


def live_levels(B, q):
    out = []
    for i in (1, 2):
        groups = {}
        for b in B:
            groups.setdefault(b % q ** (i - 1), set()).add(b % q ** i)
        if any(len(g) == q for g in groups.values()):
            out.append(i)
    return out


rng = random.Random(7)
cases = [(11, (11, 2) + (1,) * 9, 'empty'), (11, (11,) + (2,) * 5 + (1,) * 5, 'empty'), (11, (12,) + (2,) * 8 + (1,) * 2, 'empty'),
         (11, (11,) + (2,) * 9 + (1,), 'empty'), (11, (11,) + (2,) * 10, 'not empty'),
         (13, (13,) + (1,) * 12, 'empty'), (13, (13,) + (2,) * 6 + (1,) * 6, 'empty'), (13, (13,) + (2,) * 11 + (1,), 'empty'),
         (13, (13,) + (2,) * 12, 'not empty')]
for q, sizes, want in cases:
    for rep in range(3):
        B, n = build(rng, q, sizes)
        ll = live_levels(B, q)
        assert ll == [1, 2], ll
        counts = {}
        for e, pr in ((1, []), (3, [3]), (5, [5]), (15, [3, 5])):
            counts[q * q * e] = len(xbad.bad_at(B, q * q * e, sorted(pr + [q])))
        tot = sum(counts.values())
        assert (tot == 0) == (want == 'empty'), (q, sizes, counts)
    print("q = %d, %d elements, classes modulo %d of sizes %s, two live levels (asserted): signings bad at %d, %d, %d, %d (last of three multisets): %s; expected: %s (asserted in three multisets)" % (
        q, sum(sizes), q, sizes[:3] + ('...',), q * q, 3 * q * q, 5 * q * q, 15 * q * q, list(counts.values()), want))
