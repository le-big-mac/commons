"""The SECOND statement (every d with not 2 | d, every x, no other hypothesis) against exact counts, with no pair
left out:   #{signings with Phi_d | signed mask} <= C(a, a//2) * C(m - a, (m - a)//2),  a = #{k : e_k % d == x % d}.
A case is (multiset or exponent list, d, x).  Kinds:
   "a<m, a=0", "a<m, a>=1"      the cases of the first statement (d >= 3)
   "a=m, d>=3, m>=1"            the whole multiset in the class of x
   "d=1, m>=1"                  there a = m for every x
   "m=0"                        no elements (one signing, the empty one; the mask is 0, so it is bad)
Part 1: by classes (count_bad_classes): d = 1 with m = 0..60; every odd d = 3..45 with every multiset of the
        sizes of GRID (m = 0 included); every residue x.
Part 2: literally (count_bad_literal, long division, exponents as given): odd d = 1..45, 30 lists each, m = 0..9,
        some lists inside one class, x = 0..max(3d, 6)-1.
Part 3: m - a = 1 (one element outside the class): d odd 3..45, m = 2..60, the class at residue 0 and the other
        element at each residue b = 1..d-1: the number of bad signings (expected 0).
"""
import random
from fractions import Fraction
from math import comb

from test_exhaustive import multisets
from twofac_lib import bound, count_bad_classes, count_bad_literal

KINDS = ("a<m, a=0", "a<m, a>=1", "a=m, d>=3, m>=1", "d=1, m>=1", "m=0")


def kind_of(d, m, a):
    if m == 0:
        return "m=0"
    if d == 1:
        assert a == m
        return "d=1, m>=1"
    if a == m:
        return "a=m, d>=3, m>=1"
    return "a<m, a=0" if a == 0 else "a<m, a>=1"


class T2:
    def __init__(self):
        self.cases = dict.fromkeys(KINDS, 0)
        self.positive = dict.fromkeys(KINDS, 0)
        self.equal = dict.fromkeys(KINDS, 0)
        self.fail = dict.fromkeys(KINDS, 0)
        self.best = {k: Fraction(0) for k in KINDS}
        self.odd_equal = 0          # equality with m - a odd
        self.odd_best = Fraction(0)  # largest count/bound with m - a odd
        self.fails = []
        self.items = 0

    def add(self, d, m, a, cnt, what):
        k = kind_of(d, m, a)
        b = bound(m, a)
        self.cases[k] += 1
        if cnt:
            self.positive[k] += 1
            r = Fraction(cnt, b)
            if r > self.best[k]:
                self.best[k] = r
            if (m - a) % 2 == 1 and r > self.odd_best:
                self.odd_best = r
        if cnt == b:
            self.equal[k] += 1
            if (m - a) % 2 == 1:
                self.odd_equal += 1
        if cnt > b:
            self.fail[k] += 1
            if len(self.fails) < 10:
                self.fails.append((d, what, a, cnt, b))

    def report(self, head):
        print(head)
        for k in KINDS:
            print(f"  kind {k}: cases {self.cases[k]}, with a bad signing {self.positive[k]}, "
                  f"count > bound {self.fail[k]}, count = bound {self.equal[k]}, largest count/bound {self.best[k]}")
        print(f"  all kinds: cases {sum(self.cases.values())}, count > bound {sum(self.fail.values())}; "
              f"cases with m - a odd and count = bound: {self.odd_equal}; largest count/bound with m - a odd: "
              f"{self.odd_best}; failures: {self.fails}")


GRID = {3: 30, 5: 14, 7: 10, 9: 8, 11: 6, 13: 6, 15: 6}

# Part 1
T = T2()
for m in range(0, 61):
    cnt = count_bad_classes(1, [(0, m)] if m else [])
    for x in (0,):
        T.add(1, m, m, cnt, ("d=1", m))
    T.items += 1
for d in range(3, 47, 2):
    top = GRID.get(d, 4)
    for m in range(0, top + 1):
        for mult in multisets(m, d):
            T.items += 1
            cnt = count_bad_classes(d, mult)
            ns = dict(mult)
            for x in range(d):
                T.add(d, m, ns.get(x, 0), cnt, mult)
T.report(f"PART 1, by classes: {T.items} multisets; d = 1 (m = 0..60, the one residue x = 0) and odd d = 3..45 "
         f"(m = 0..top, top = {GRID}, else 4; every residue x)")

# Part 2
rng = random.Random(2811202602)
T = T2()
max_exp = 0
for d in range(1, 47, 2):
    for trial in range(30):
        m = 0 if trial == 0 else rng.randrange(0, 10)
        if trial % 5 == 1:
            c = rng.randrange(d)
            res = [c] * m                                  # the whole list in one class
        else:
            res = [rng.randrange(d) for _ in range(m)]
            if trial % 5 == 2 and m >= 3 and d % 3 == 0:
                res[:3] = [0, d // 3, 2 * d // 3]          # a 3-gon
            if trial % 5 == 3 and m >= 2:
                res[1] = res[0]                            # a repeated residue
        exps = [r + d * rng.randrange(0, 1 + 400 // d) for r in res]
        max_exp = max([max_exp] + exps)
        cnt = count_bad_literal(d, exps)
        T.items += 1
        for x in range(max(3 * d, 6)):
            a = sum(1 for e in exps if e % d == x % d)
            T.add(d, m, a, cnt, exps)
T.report(f"PART 2, literally: {T.items} exponent lists; odd d = 1..45, 30 each, m = 0..9, largest exponent "
         f"{max_exp}; x = 0..max(3d, 6)-1")

# Part 3
n = 0
nonzero = 0
for d in range(3, 47, 2):
    for m in range(2, 61):
        for b in range(1, d):
            n += 1
            nonzero += count_bad_classes(d, [(0, m - 1), (b, 1)]) != 0
print(f"PART 3, m - a = 1: {n} multisets (odd d = 3..45, m = 2..60, class at 0, one element at b = 1..d-1); "
      f"with a bad signing: {nonzero}")
