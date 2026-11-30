# The known multiset on Z_4849845: exact count (two methods), structures, and the sixteen reductions of Proposition 3.
import sys, time
import numpy as np
import rb_cnt as C

N = 4849845
B = [2722720, 2858856, 2339337, 4117113, 2066064, 218505, 3403400, 3680250, 2802660, 166335, 4500435, 2545725,
     3174930, 1708245, 3061065, 2605845, 553770, 2321550, 2325750, 2589795, 3585945]

t0 = time.time()
cnt, least, _ = C.count(B, N, check_float=True)
print("known multiset on Z_%d: %d bad signings; by the least divisor %s; exact rows and floating point agree at every divisor; seconds %.1f"
      % (N, cnt, least, time.time() - t0))
assert cnt == 248462
for p in (3, 5, 7):
    a, S = C.single_structure(B, p, N)
    print("  single structure at %d: level %d, S_%d = %s" % (p, a, p, sorted(S)))
for q in (11, 13, 17, 19):
    a, s, T, U = C.q_structure(B, q, N)
    print("  %d: level %d, single elements %d, T-pieces %s, U-pieces %s" % (q, a, len(s), [sorted(t) for t in T], [sorted(u) for u in U]))
sys.stdout.flush()

# Proposition 3: the sixteen reductions
val = {11: 994, 13: 272, 17: 20, 19: 6}
allok = True
for mask in range(16):
    Pi = [q for i, q in enumerate((11, 13, 17, 19)) if mask >> i & 1]
    n = 105
    for q in Pi:
        n *= q
    Br = [b % n for b in B]
    c, least, _ = C.count(Br, n)
    f = 247170 + sum(val[q] for q in Pi)
    cf = C.count_float(Br, n) if n < 200000 else None
    print("  Pi = %s, modulus %d: exact count %d, formula %d, %s%s" % (Pi, n, c, f, "EQUAL" if c == f else "DIFFERENT",
                                                                     "" if cf is None else "; floating point count %d" % cf))
    allok &= (c == f) and (cf is None or cf == c)
    sys.stdout.flush()
assert allok
print("sixteen reductions: exact count == 247170 + 994[11] + 272[13] + 20[17] + 6[19] in every one (asserted)")
