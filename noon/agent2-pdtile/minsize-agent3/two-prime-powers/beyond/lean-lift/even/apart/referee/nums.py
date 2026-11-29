# Referee: U(m), the ceiling of point 5, the number of families that fit, and the gains against picture-data-before.json.
import json, sys
from math import comb, sqrt
from fractions import Fraction
from itertools import combinations, product


def odd_primes_upto(m):
    return [p for p in range(3, m + 1, 2) if all(p % q for q in range(3, int(p ** 0.5) + 1, 2))]


def ways(k, t):
    # number of sign vectors of length k with sum t
    if k < 0 or abs(t) > k or (k + t) % 2:
        return 0
    return comb(k, (k + t) // 2)


def U_count(m):
    return sum(2 * ways(m - (p - 1), 1) for p in odd_primes_upto(m))


def ceiling(m):
    ps = odd_primes_upto(m)
    tot = U_count(m)
    fit3 = fit_odd = fit_contrib = 0
    for k in range(3, len(ps) + 1):
        for T in combinations(ps, k):
            s = sum(p - 1 for p in T)
            if s > m - 1:
                continue
            fit3 += 1
            add = sum(ways(m - s, sum(e)) for e in product((1, -1), repeat=k))
            if k % 2:
                fit_odd += 1
            if add:
                fit_contrib += 1
            tot += add
    return tot, fit3, fit_odd, fit_contrib


if __name__ == "__main__":
    best = {r["m"]: r for r in json.load(open(sys.argv[1]))}
    pic = {r["m"]: r for r in json.load(open(sys.argv[2]))["rows"]}
    print("U(m) as fractions, m = 3..13:", [str(Fraction(U_count(m), 2 ** m)) for m in (3, 5, 7, 9, 11, 13)])
    print("m | U*2^m (mine) file | ceiling (mine) file | found | share | found*sqrt(m) | before*sqrt(m) | gain % | fit>=3, fit odd, fit with a nonempty event")
    gains = {}
    for m in sorted(best):
        r = best[m]
        found = int(r["bad"])
        sh = Fraction(found, 2 ** m)
        before = pic[m]["example_value"] if m in pic else None
        bfrac = Fraction(pic[m]["example"]) if m in pic and "/" in str(pic[m]["example"]) else None
        g = None
        if bfrac is not None:
            g = float(sh / bfrac - 1) * 100
        elif before:
            g = (float(sh) / before - 1) * 100
        gains[m] = g
        line = [m]
        if m <= 33:
            u = U_count(m)
            c, f3, fo, fc = ceiling(m)
            line += [u, r.get("single_primes_alone"), "U ok" if str(u) == str(r.get("single_primes_alone")) else "U DIFF",
                     c, r.get("ceiling_systems"), "ceil ok" if str(c) == str(r.get("ceiling_systems")) else "ceil DIFF", (f3, fo, fc)]
        line += [found, str(sh), "share ok" if str(sh) == r["share"] else "share DIFF", "%.6f" % (float(sh) * sqrt(m)),
                 "%.6f" % (pic[m]["example_scaled"]) if m in pic else None, "exact-fraction-before" if bfrac is not None else "float-before",
                 None if g is None else "%.5f" % g]
        print(*line)
    lo = [gains[m] for m in gains if 13 <= m <= 21]
    mid = [gains[m] for m in gains if 23 <= m <= 33]
    hi = [gains[m] for m in gains if m >= 35]
    print("gain %: m 13..21 min max", min(lo), max(lo), "| 23..33", min(mid), max(mid), "| >=35 (", len(hi), "values )", min(hi), max(hi))
    print("number of rows", len(best), "odd m values", sorted(best))
