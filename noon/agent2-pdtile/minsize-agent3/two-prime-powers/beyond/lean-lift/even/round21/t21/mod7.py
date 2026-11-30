"""Role T21, after the referees' reports.  Remark G (b) on moduli prime to 7 (no modulus of test_c21r.py is prime to
7): multisets of the setting M built by setm21.build (mostly the single structures at 11, 13, 17, 19) and reduced to
the modulus without its power of 7; exact count (lib21) <= 246038 asserted.  usage: mod7.py SEED NUMBER"""
import sys, random
import lib21, setm21
rng = random.Random(int(sys.argv[1])); M = 21; mx = 0; k = 0
for _ in range(int(sys.argv[2])):
    exps = {3: 1, 5: 1, 7: 1, 11: 1, 13: 1, 17: rng.choice([1, 1, 0]), 19: rng.choice([1, 1, 0])}
    plans = {q: (1, q - 1, (M + 1 - q,), ()) for q in (11, 13, 17, 19) if rng.random() < 0.9}
    B, n = setm21.build(rng, exps, disjoint=True, bias=0.95, plans=plans, m=M)
    m = n // 7; cnt = lib21.count([b % m for b in B], m); assert m % 7 != 0 and cnt <= 246038, (B, m, cnt); mx = max(mx, cnt); k += 1
print('seed %s: multisets of twenty-one elements on moduli prime to 7 (the setting M reduced): %d; count <= 246038 asserted in every one; the largest count met: %d' % (sys.argv[1], k, mx))
