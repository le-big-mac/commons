"""Check for Lemma G1 of result.md (added after the referee's report): for every first split r of nine elements
into two or three classes, the bound of the lemma, g(r) + prod_t (c(r_t) + E3(r_t)) with g = 0 for two classes,
equals T3(r), the term of the third text's definition of E3 as lib.py computes it (and as List I uses it).
Also: among sizes up to eight, where the exception of Remark 3.2 of the third text (two classes with sizes from
{3, 5}) can apply.  Exact rationals."""
from fractions import Fraction as Fr
from lib import *
two, three = splits(9); n = 0
for r in two + three:
    g = Fr(0) if len(r) == 2 else sum(PS(r[0], v) * PS(r[1], v) * PS(r[2], v) for v in range(-9, 10) if v != 0)
    prod = Fr(1)
    for rt in r: prod *= c(rt) + E3[rt]
    cprod = Fr(1)
    for rt in r: cprod *= c(rt)
    assert cprod == 0 and g + prod == T3(r), r
    assert max(r) <= 8
    print(r, 'g =', g * 256, '/256; product =', prod * 256, '/256; sum =', (g + prod) * 256, '/256 = T3 of lib.py; product of the c is', cprod); n += 1
print('first splits into two or three classes checked:', n)
exc = [(m, s) for m in range(3, 9) for s in splits(m)[0] if s[0] in (3, 5) and s[1] in (3, 5)]
print('two-class splits of m <= 8 with both sizes in {3, 5} (the exception of Remark 3.2):', exc)
print('E3(1..8) of lib.py:', [str(E3[m]) for m in range(1, 9)])
