"""The Lean statement against exact counts on multisets built to HAVE bad signings, for every odd d from 3 to 45
(and a few larger), with larger m, repeated exponents and heavy classes.

A multiset is assembled from pieces until it has m elements:
  p-gon      the p residues c + t d/p, t < p, for a prime p | d (their sum of roots of unity vanishes)
  repeated   2, 3 or 4 copies of one residue
  heavy      many copies of one residue (so that a is near m for that residue)
  single     one random residue
Three families:
  mixed   m = 8..24, pieces at random
  heavy   m = 10..40, one class with a = m - t, t = 1..8, the other t elements from p-gons through that class,
          repeated residues and singles
  few     m = 12..60 on at most 5 residues taken from one or two p-gons (large multiplicities)
Every residue x modulo d is then a case (kinds as in test_exhaustive.py).  Counting: count_bad_classes.
usage: test_structured.py seed trials_per_d_per_family
"""
import random
import sys
import time
from collections import Counter

from test_exhaustive import Tally
from twofac_lib import count_bad_classes


def prime_factors(d):
    out, p, n = [], 2, d
    while p * p <= n:
        if n % p == 0:
            out.append(p)
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        out.append(n)
    return out


def gon(d, p, c):
    return [(c + t * (d // p)) % d for t in range(p)]


def mixed(rng, d, pf):
    m = rng.randrange(8, 25)
    res = []
    while len(res) < m:
        u = rng.random()
        if u < 0.45:
            res += gon(d, rng.choice(pf), rng.randrange(d))
        elif u < 0.75:
            res += [rng.randrange(d)] * rng.choice((2, 2, 3, 4))
        else:
            res.append(rng.randrange(d))
    rng.shuffle(res)
    return res[:m]


def heavy(rng, d, pf):
    m = rng.randrange(10, 41)
    t = rng.randrange(1, 9)
    x = rng.randrange(d)
    rest = []
    while len(rest) < t:
        u = rng.random()
        if u < 0.5:
            g = [r for r in gon(d, rng.choice(pf), x) if r != x]
            rest += g
        elif u < 0.8:
            r = rng.randrange(d)
            if r != x:
                rest += [r] * 2
        else:
            r = rng.randrange(d)
            if r != x:
                rest.append(r)
    rng.shuffle(rest)
    rest = rest[:t]
    return [x] * (m - t) + rest


def few(rng, d, pf):
    m = rng.randrange(12, 61)
    pool = gon(d, rng.choice(pf), rng.randrange(d))
    if rng.random() < 0.5:
        pool += gon(d, rng.choice(pf), rng.randrange(d))
    pool = list(dict.fromkeys(pool))
    rng.shuffle(pool)
    pool = pool[:rng.randrange(2, 6)]
    return [rng.choice(pool) for _ in range(m)]


def main():
    seed = int(sys.argv[1])
    trials = int(sys.argv[2])
    rng = random.Random(seed)
    ds = list(range(3, 47, 2)) + [49, 51, 55, 63, 75, 105]
    t0 = time.time()
    for name, fam in (("mixed", mixed), ("heavy", heavy), ("few", few)):
        T = Tally()
        largest_m = 0
        for d in ds:
            pf = prime_factors(d)
            for _ in range(trials):
                res = fam(rng, d, pf)
                m = len(res)
                largest_m = max(largest_m, m)
                mult = sorted(Counter(res).items())
                T.add(d, m, mult, count_bad_classes(d, mult))
        T.report(f"\n=== family {name}; seed {seed}; d in {ds}; {trials} multisets for each d; "
                 f"largest m {largest_m} ===")
        print(f"time so far {time.time() - t0:.0f} s", flush=True)


if __name__ == "__main__":
    main()
