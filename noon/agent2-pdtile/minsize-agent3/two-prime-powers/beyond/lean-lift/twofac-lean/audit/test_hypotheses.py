"""Which hypotheses of the Lean statement are needed?  Exact counts.

 (i)   d even: the bound fails (so `not 2 | d` is needed).  The example of the brief first (exponents 0, 1 and
       d = 2), then every even d from 2 to 46 with all multisets of 1..4 residues (1..6 for d <= 12).
 (ii)  d = 1: every exponent is in the class of every x, so a = m always and the hypothesis a < m cannot hold:
       no case exists at d = 1, with or without the hypothesis `1 < d`.
 (iii) a = m (the whole multiset in the class of x), d odd: the right-hand side is C(m, m//2) * C(0, 0), and the
       count is C(m, m/2) for even m and 0 for odd m: the bound HOLDS there too (no counterexample exists).
 (iv)  the class must be the whole class: a part of a class does not do (illustration only; the Lean statement
       has the whole class).
"""
from math import comb

from test_exhaustive import Tally, multisets
from twofac_lib import bound, count_bad_classes, count_bad_literal

print("(i) d even")
for d, exps in ((2, [0, 1]), (2, [0, 3]), (4, [0, 2]), (6, [0, 3]), (6, [1, 4, 7]), (10, [0, 5, 20, 25])):
    m = len(exps)
    cnt = count_bad_literal(d, exps)
    for x in range(d):
        a = sum(1 for e in exps if e % d == x % d)
        if a < m:
            b = bound(m, a)
            print(f"  d={d}, exponents {exps}, x={x}: a={a}, m={m}, bad signings (literal division) {cnt}, "
                  f"right-hand side {b}: {'FAILS' if cnt > b else 'holds'}")
print("  every even d, all multisets of residues of the sizes given:")
for d in range(2, 47, 2):
    T = Tally()
    top = 6 if d <= 12 else 4
    for m in range(1, top + 1):
        for mult in multisets(m, d):
            T.add(d, m, mult, count_bad_classes(d, mult))
    within = T.cases["a=0"] + T.cases["a>=1"]
    fails = T.fail["a=0"] + T.fail["a>=1"]
    ex = T.fail_examples[0] if T.fail_examples else None
    r0 = T.best["a=0"][0]
    r1 = T.best["a>=1"][0]
    print(f"  d={d:2d}, m=1..{top}: cases with a<m {within}; count > right-hand side in {fails} "
          f"(a=0: {T.fail['a=0']}, a>=1: {T.fail['a>=1']}); largest count/bound a=0: {r0[0]}/{r0[1]}, "
          f"a>=1: {r1[0]}/{r1[1]}; first failure (d, multiplicities, x, a, count, bound): "
          f"{(ex[0], [(r, n) for r, n in enumerate(ex[1]) if n], ex[2], ex[3], ex[4], ex[5]) if ex else None}")

print("(ii) d = 1")
for exps in ([0], [0, 1], [0, 1, 5, 7], [3, 3, 4, 9, 9, 11]):
    m = len(exps)
    cnt = count_bad_literal(1, exps)
    sizes = {x: sum(1 for e in exps if e % 1 == x % 1) for x in (0, 1, 2, 7)}
    print(f"  d=1, exponents {exps}: class sizes for x = 0, 1, 2, 7: {sizes} (m = {m}); bad signings {cnt}; "
          f"C(m, m//2) = {comb(m, m // 2)}")
ok = all(count_bad_classes(1, [(0, m)]) == (comb(m, m // 2) if m % 2 == 0 else 0) for m in range(1, 41))
print(f"  d=1, m = 1..40: count = C(m, m/2) for even m and 0 for odd m: {ok}; never above C(m, m//2)")

print("(iii) a = m, d odd")
n = 0
bad = 0
eq = 0
for d in range(3, 47, 2):
    for m in range(1, 41):
        for x in (0, 1, d - 1):
            cnt = count_bad_classes(d, [(x, m)])
            b = bound(m, m)
            assert b == comb(m, m // 2)
            n += 1
            bad += cnt > b
            eq += cnt == b
            assert cnt == (comb(m, m // 2) if m % 2 == 0 else 0)
print(f"  odd d = 3..45, m = 1..40, all m elements in the class of x (x = 0, 1, d-1): {n} cases; "
      f"count > right-hand side: {bad}; count = right-hand side: {eq} (the even m)")
for d, exps, x in ((3, [0, 3, 6, 9], 0), (5, [2, 7, 12, 17, 22, 27], 2), (9, [4, 13], 13)):
    m = len(exps)
    a = sum(1 for e in exps if e % d == x % d)
    print(f"  d={d}, exponents {exps}, x={x}: a={a}=m; bad signings (literal division) "
          f"{count_bad_literal(d, exps)}; right-hand side {bound(m, a)}")

print("(iv) a part of a class in place of the class (not what the statement says)")
exps = [0, 0, 0, 0]
cnt = count_bad_literal(3, exps)
print(f"  d=3, exponents {exps}: bad signings {cnt}; with a = 2 (two of the four elements of the class of 0) "
      f"the product would be {bound(4, 2)} < {cnt}; with the whole class a = 4 = m (excluded; product "
      f"{bound(4, 4)})")
