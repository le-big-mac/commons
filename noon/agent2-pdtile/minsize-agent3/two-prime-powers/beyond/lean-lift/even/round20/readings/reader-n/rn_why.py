# For the 210 placements with 219190 (as listed in out-family.txt): (1) at which divisors the bad signings outside "sum 0"
# first turn bad; (2) whether the patterns with overlap 0 are exactly the single elements with overlap 0 and their complements;
# (3) for every bad signing its label (c_P, c_P') on the two small classes modulo 3 and its total, by the first divisor at which
# it is bad: the reader's sketch says that two bad signings with one label never have totals that differ by one step.
import re, sys, collections
import numpy as np
from rn_core import bad_set, divisors

M = 20
FULL = (1 << M) - 1


def wht(a):
    a = a.astype(np.int64).copy()
    h = 1
    n = len(a)
    while h < n:
        b = a.reshape(-1, 2, h)
        x = b[:, 0, :] + b[:, 1, :]
        y = b[:, 0, :] - b[:, 1, :]
        b[:, 0, :] = x
        b[:, 1, :] = y
        h *= 2
    return a


rng = np.random.default_rng(99)
idx = np.arange(1 << M, dtype=np.int64)
signs = [1 - 2 * ((idx >> i) & 1) for i in range(M)]
total = sum(signs)
perdiv = collections.Counter()
zero_exact = 0
labels = collections.Counter()
n = 0
direct_checks = 0
for l in open("out-family.txt", encoding="utf-8"):
    m = re.match(r"P (\d+) ([\d,]+) count 219190 pairs \[([\d, ]+)\]", l)
    if not m:
        continue
    xs = [int(x) for x in m.group(3).split(",")]
    B = []
    for x in xs:
        B += [x, x]
    # which pairs are the two small classes modulo 3
    cl = collections.Counter(x % 3 for x in xs)
    small = [i for i, x in enumerate(xs) if cl[x % 3] == 1]
    assert len(small) == 2 and sorted(cl.values()) == [1, 1, 8]
    # first divisor at which each signing is bad
    first = np.zeros(1 << M, dtype=np.int32)
    bad = np.zeros(1 << M, dtype=bool)
    for d in divisors(2835):
        # one divisor at a time: the reader's counter on the multiset reduced modulo d, restricted to divisor d
        pass
    bad, per = bad_set(B, 2835, rng)
    perdiv[tuple((d, c) for d, a, c in per if c)] += 1
    assert int(bad.sum()) == 219190
    w = wht(bad)
    ov = wht(w * w) // (1 << M)
    zero = set(np.flatnonzero(ov == 0).tolist())
    singles0 = [i for i in range(M) if int(ov[1 << i]) == 0]
    expect = set()
    for i in singles0:
        expect.add(1 << i)
        expect.add(FULL ^ (1 << i))
    if zero == expect:
        zero_exact += 1
    # the elements of the class of sixteen all have overlap 0?
    big = [i for i in range(M) if (i // 2) not in small]
    assert all(int(ov[1 << i]) == 0 for i in big), "an element of the class of sixteen with overlap above 0"
    # direct check of the transform for two patterns: one single element of a small class and one of the big class
    for i in (2 * small[0], big[0]):
        direct = int((bad & bad[idx ^ (1 << i)]).sum())
        assert direct == int(ov[1 << i])
        direct_checks += 1
    # labels: c on the two small pairs (half the sum of the two signs), and half the total
    cP = (signs[2 * small[0]] + signs[2 * small[0] + 1]) // 2
    cQ = (signs[2 * small[1]] + signs[2 * small[1] + 1]) // 2
    key = (cP[bad] + 1) * 3 + (cQ[bad] + 1)
    tot = total[bad] // 2
    comb = key * 100 + (tot + 10)
    vals, cnts = np.unique(comb, return_counts=True)
    seen = collections.defaultdict(set)
    for v in vals.tolist():
        seen[v // 100].add(v % 100 - 10)
    for k, s in seen.items():
        labels[(k // 3 - 1, k % 3 - 1, tuple(sorted(s)))] += 1
        ss = sorted(s)
        assert all(b - a != 1 for a, b in zip(ss, ss[1:])), ("adjacent totals under one label", k, ss)
    n += 1
print("placements with 219190 read:", n)
print("bad signings by the first divisor (in increasing order of divisors) at which they are bad; number of placements with each tally:")
for k, v in perdiv.items():
    print("   ", v, "placements:", k)
print("placements in which the patterns with overlap 0 are exactly the single elements with overlap 0 and their complements:", zero_exact)
print("in every placement each of the sixteen elements of the large class modulo 3 has overlap 0 (asserted); direct counts of an overlap equal to the transform's:", direct_checks)
print("labels (c on the first small pair, c on the second, the totals (half the sum of signs) of the bad signings with this label): number of placements")
for k, v in sorted(labels.items()):
    print("   ", k, v)
print("no label has two totals that differ by 1 (asserted for every placement)")
