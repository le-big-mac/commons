"""The statement read literally, as Lean has it, on exponent lists (not residues): for exponents e_1..e_m (repeated
exponents, exponents far above d), an odd d > 1 and a natural number x (x >= d included):
    a = #{k : e_k % d == x % d};  if a < m:  #{signings with Phi_d | sum of +-X^(e_k) in Z[X]} <= C(a, a//2) * C(m-a, (m-a)//2)
The count is by long division of the polynomial with the exponents as given (count_bad_literal).
"""
import random
from math import comb

from twofac_lib import count_bad_literal

rng = random.Random(28112026)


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


lists = 0
cases = {"a=0": 0, "a>=1": 0}
positive = {"a=0": 0, "a>=1": 0}
equal = {"a=0": 0, "a>=1": 0}
fails = []
excluded = 0
excluded_fail = 0     # second look: the pairs with a = m against the same right-hand side
excluded_equal = 0
odd_equal = 0         # second look: cases (a < m) with m - a odd and count = bound
odd_best = (0, 1)     # second look: largest count/bound among the cases with m - a odd
odd_above = 0         # second look: cases with m - a odd and count > C(a, a//2) * C(m-a-1, (m-a-1)//2)
odd_positive = 0
max_exp = 0
for d in range(3, 47, 2):
    pf = prime_factors(d)
    for trial in range(40):
        m = rng.randrange(1, 10)
        res = []
        while len(res) < m:
            u = rng.random()
            if u < 0.45:
                p = rng.choice(pf)
                c = rng.randrange(d)
                res += [(c + t * (d // p)) % d for t in range(p)]
            elif u < 0.75:
                res += [rng.randrange(d)] * rng.choice((2, 2, 3, 4))
            else:
                res.append(rng.randrange(d))
        rng.shuffle(res)
        res = res[:m]
        exps = [r + d * rng.randrange(0, 1 + 400 // d) for r in res]
        if trial % 4 == 0 and m >= 2:
            exps[1] = exps[0]            # an exponent repeated exactly
        max_exp = max([max_exp] + exps)
        cnt = count_bad_literal(d, exps)
        lists += 1
        for x in range(0, 3 * d):
            a = sum(1 for e in exps if e % d == x % d)
            if not a < m:
                excluded += 1
                excluded_fail += cnt > comb(a, a // 2) * comb(m - a, (m - a) // 2)
                excluded_equal += cnt == comb(a, a // 2) * comb(m - a, (m - a) // 2)
                continue
            b = comb(a, a // 2) * comb(m - a, (m - a) // 2)
            kind = "a=0" if a == 0 else "a>=1"
            cases[kind] += 1
            positive[kind] += cnt > 0
            equal[kind] += cnt == b
            if cnt > b:
                fails.append((d, exps, x, a, cnt, b))
            if (m - a) % 2 == 1:
                odd_equal += cnt == b
                odd_positive += cnt > 0
                odd_above += cnt > comb(a, a // 2) * comb(m - a - 1, (m - a - 1) // 2)
                if cnt * odd_best[1] > odd_best[0] * b:
                    odd_best = (cnt, b)
print(f"exponent lists: {lists} (odd d = 3..45, 40 lists each, m = 1..9, largest exponent {max_exp}); "
      f"x = 0..3d-1")
for k in cases:
    print(f"kind {k}: cases {cases[k]}, with a bad signing {positive[k]}, count = bound {equal[k]}")
print(f"pairs left out because a = m: {excluded}")
print(f"failures: {len(fails)} {fails[:5]}")
print("added at the second look (same lists, same seed):")
print(f"  the pairs with a = m against the same right-hand side: count > bound {excluded_fail}, "
      f"count = bound {excluded_equal}")
print(f"  cases with m - a odd: with a bad signing {odd_positive}, count = bound {odd_equal}, largest count/bound "
      f"{odd_best[0]}/{odd_best[1]}, count > C(a, a//2) * C(m-a-1, (m-a-1)//2): {odd_above}")
