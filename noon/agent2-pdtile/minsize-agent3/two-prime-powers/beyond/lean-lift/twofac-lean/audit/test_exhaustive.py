"""The Lean statement against exact counts, for EVERY multiset of residues modulo d of the given sizes.

usage: test_exhaustive.py full|zero  d:mmin-mmax [d:mmin-mmax ...]
  full  every multiset of m residues modulo d (no symmetry used)
  zero  every multiset of m residues modulo d that contains the residue 0 (every multiset is a translate
        of one of these; a translation multiplies the mask by a power of X)

A case is (multiset, d, residue x) with a < m, a = number of elements = x modulo d; its kind is "a = 0" or
"a >= 1".  The statement says: count <= C(a, a//2) * C(m - a, (m - a)//2), count = number of the 2^m signings
with Phi_d | signed mask.  The pairs with a = m (excluded by the hypothesis) are tallied apart, against the
same right-hand side, which there is C(m, m//2).
"""
import sys
import time
from fractions import Fraction
from itertools import combinations_with_replacement, groupby
from math import comb

from twofac_lib import bound, count_bad_classes

KINDS = ("a=0", "a>=1", "a=m (excluded)")


class Tally:
    def __init__(self):
        self.cases = dict.fromkeys(KINDS, 0)
        self.positive = dict.fromkeys(KINDS, 0)   # cases whose count is not 0
        self.equal = dict.fromkeys(KINDS, 0)      # cases with count = bound
        self.fail = dict.fromkeys(KINDS, 0)
        self.best = {k: ((0, 1), None) for k in KINDS}   # (count, bound) of the largest ratio so far
        self.eq_example = {}
        self.eq_by_parity = {}
        self.best_pair = {}                       # (a, m - a) -> (count, bound) of the largest ratio
        self.fail_examples = []
        self.multisets = 0
        # an observation, not part of the statement: for m - a odd, is count <= C(a, a//2) * C(m-a-1, (m-a-1)//2) ?
        self.odd_cases = 0
        self.odd_above = 0
        self.odd_best = ((0, 1), None)

    def add(self, d, m, mult, cnt):
        """mult: list of (residue, n >= 1), distinct residues; cnt: the number of bad signings"""
        self.multisets += 1
        cases = self.cases
        if cnt == 0:
            # no bad signing: the bound (at least 1) holds; tally the cases by kind
            if m == 0:
                cases["a=m (excluded)"] += d
            else:
                full = 1 if len(mult) == 1 else 0
                cases["a=0"] += d - len(mult)
                cases["a=m (excluded)"] += full
                cases["a>=1"] += len(mult) - full
            return
        ns = [0] * d
        for r, n in mult:
            ns[r] = n
        ns = tuple(ns)
        for x, a in enumerate(ns):
            kind = "a=m (excluded)" if a == m else ("a=0" if a == 0 else "a>=1")
            b = bound(m, a)
            cases[kind] += 1
            self.positive[kind] += 1
            if cnt > b:
                self.fail[kind] += 1
                if len(self.fail_examples) < 20:
                    self.fail_examples.append((d, ns, x, a, cnt, b))
            if cnt == b:
                self.equal[kind] += 1
                key = (kind, "a even" if a % 2 == 0 else "a odd",
                       "m-a even" if (m - a) % 2 == 0 else "m-a odd")
                self.eq_by_parity[key] = self.eq_by_parity.get(key, 0) + 1
                if key not in self.eq_example:
                    self.eq_example[key] = (d, ns, x, a, cnt, b)
            bc, bb = self.best[kind][0]
            if cnt * bb > bc * b:
                self.best[kind] = ((cnt, b), (d, ns, x, a, cnt, b))
            if (m - a) % 2 == 1:
                self.odd_cases += 1
                alt = comb(a, a // 2) * comb(m - a - 1, (m - a - 1) // 2)
                if cnt > alt:
                    self.odd_above += 1
                oc, ob = self.odd_best[0]
                if cnt * ob > oc * alt:
                    self.odd_best = ((cnt, alt), (d, ns, x, a, cnt, alt))
            pc, pb = self.best_pair.get((a, m - a), (0, 1))
            if cnt * pb > pc * b:
                self.best_pair[(a, m - a)] = (cnt, b)

    def report(self, head):
        print(head)
        print(f"multisets: {self.multisets}")
        for k in KINDS:
            r, ex = Fraction(*self.best[k][0]), self.best[k][1]
            print(f"kind {k}: cases {self.cases[k]}, with a bad signing {self.positive[k]}, "
                  f"count > bound {self.fail[k]}, count = bound {self.equal[k]}, "
                  f"largest count/bound {r} = {float(r):.6f}")
            if ex:
                d, ns, x, a, cnt, b = ex
                print(f"    first case with that ratio: d={d}, multiplicities of residues 0..{d - 1} = {ns}, "
                      f"x={x}, a={a}, count={cnt}, bound={b}")
        print("equality by parities (number of cases; first example):")
        for key in sorted(self.eq_by_parity):
            d, ns, x, a, cnt, b = self.eq_example[key]
            print(f"    {key}: {self.eq_by_parity[key]}; d={d}, multiplicities={ns}, x={x}, a={a}, "
                  f"count=bound={cnt}")
        print("largest count/bound by (a, m-a), over the cases with a bad signing "
              "(rows a = 0..12, columns m-a = 0..12; '.' = no case with a bad signing; m-a = 0 is excluded "
              "by the hypothesis):")
        print("      " + "".join(f"{r:>7d}" for r in range(13)))
        for a in range(13):
            row = []
            for r in range(13):
                if (a, r) in self.best_pair:
                    c, b = self.best_pair[(a, r)]
                    row.append(f"{c / b:7.3f}" if c != b else "      1")
                else:
                    row.append("      .")
            print(f"a={a:>3d} " + "".join(row))
        print("observation (not part of the statement), cases with m - a odd and a bad signing: "
              f"{self.odd_cases}; of these with count > C(a, a//2) * C(m-a-1, (m-a-1)//2): {self.odd_above}; "
              f"largest count against that smaller number: {self.odd_best}")
        print(f"failures listed (at most 20): {self.fail_examples}")
        print(f"total cases within the hypothesis (a < m): {self.cases['a=0'] + self.cases['a>=1']}; "
              f"failures within the hypothesis: {self.fail['a=0'] + self.fail['a>=1']}")


def compositions(m, d):
    """all tuples (n_0, .., n_(d-1)) of non-negative integers with sum m"""
    if d == 1:
        yield (m,)
        return
    for first in range(m + 1):
        for rest in compositions(m - first, d - 1):
            yield (first,) + rest


def multisets(m, d):
    """every multiset of m residues modulo d, once, as a list of (residue, n >= 1)"""
    if m <= d:
        for comb_ in combinations_with_replacement(range(d), m):
            yield [(r, len(list(g))) for r, g in groupby(comb_)]
    else:
        for ns in compositions(m, d):
            yield [(r, n) for r, n in enumerate(ns) if n]


def run(mode, grid):
    T = Tally()
    t0 = time.time()
    for d, mmin, mmax in grid:
        for m in range(mmin, mmax + 1):
            if mode == "zero":
                # multisets of m - 1 residues, with one more element at the residue 0
                def gen():
                    for mult in multisets(m - 1, d):
                        if mult and mult[0][0] == 0:
                            yield [(0, mult[0][1] + 1)] + mult[1:]
                        else:
                            yield [(0, 1)] + mult
                it = gen() if m >= 1 else iter(())
            else:
                it = multisets(m, d)
            for mult in it:
                T.add(d, m, mult, count_bad_classes(d, mult))
            print(f"  d={d} m={m} done, multisets so far {T.multisets}, {time.time() - t0:.0f} s", flush=True)
    T.report(f"mode {mode}; grid (d, least m, largest m): {grid}")
    print(f"time {time.time() - t0:.0f} s")


if __name__ == "__main__":
    mode = sys.argv[1]
    assert mode in ("full", "zero")
    grid = []
    for arg in sys.argv[2:]:
        d, rng_ = arg.split(":")
        lo, hi = rng_.split("-")
        grid.append((int(d), int(lo), int(hi)))
    run(mode, grid)
