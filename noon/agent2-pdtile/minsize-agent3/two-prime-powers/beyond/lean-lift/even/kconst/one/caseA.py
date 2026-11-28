"""Shape (1b) with n_1 = n_2 = 2 ("pairs at the first level of 3"): the sum, the constant h3, and a test.
 sum: as shape (1b) in sums3.py, with the pattern 3 at 1/8 and the pattern {3: rank 1, 5: rank 1} at 3/256.
 h3 : max over even n of sum_(b != 0) P_n(b)^3  (n <= 40 exactly; for n >= 16 also (c*_16)^2).
 test: planted decorations (test_Pm.planted) with exactly two elements = 1 and two = 2 (mod 3), d = 3 * 5^j with k cells:
       P(v_d new at d, = r mod 2) <= 65/16384 (k = 1), 2^-(k-1) (4 + 2(k-1)) / 256 (k >= 2);  and v_3: P(new, = r) <= 1/8.
usage: caseA.py SEED N"""
import sys, random
from fractions import Fraction as Fr
from math import comb
_argv = sys.argv; sys.argv = [_argv[0], "33"]
import sums3 as S            # its sums are printed again here, for N <= 33
sys.argv = _argv
from dec import values, cells, NOV
import test_Pm as TP
def wA(pat, G):
    if pat == ((3, 1),): return Fr(1, 8)
    if pat == ((3, 1), (5, 1)): return Fr(3, 256)
    return S.w1b(pat, G)
tot = sum(wA(p, G) for p, G in S.pats) + S.rest
print(f"sum of the weights, shape (1b) with n_1 = n_2 = 2: {float(tot):.7f} (rounded up: < {float(tot) + 5e-7:.6f}); sqrt(pi/2) - 1 = 0.2533141")
def P(n, w):
    if (n + w) % 2 or abs(w) > n: return Fr(0)
    return Fr(comb(n, (n + w) // 2), 2**n)
h3 = {n: sum(P(n, w)**3 for w in range(-n, n + 1) if w) for n in range(2, 42, 2)}
cs16 = max(P(16, w) for w in range(1, 17))
print("h3(n), n = 2..8:", [str(h3[n]) for n in (2, 4, 6, 8)], "largest:", max(h3.values()), "at n =", max(h3, key=h3.get), "; (c*_16)^2 =", float(cs16**2), "< 65/2048 =", 65 / 2048)
seed = int(sys.argv[1]); N = int(sys.argv[2]); rng = random.Random(seed)
def bound(k): return Fr(65, 16384) if k == 1 else Fr(1, 2**(k - 1)) * Fr(4 + 2 * (k - 1), 256)
tot_n = 0; pos = 0; fails = 0
for L, d in [(15, 15), (75, 75), (75, 15), (375, 75), (225, 75), (375, 375), (45, 15), (525, 75)]:
    seen = set(); cnt = {}; ps = {}; best = {}
    for _ in range(N):
        D = TP.planted(L, d, 5, rng, 14)
        if D is None or tuple(D) in seen: continue
        if sum(1 for b in D if b % 3 == 1) != 2 or sum(1 for b in D if b % 3 == 2) != 2: continue
        seen.add(tuple(D)); r = len(D); val = values(L, D); v = val[d]
        ev = (v != NOV) & ((v - r) % 2 == 0) & (val[d // 5] != v) & (val[d // 3] != v)
        sh = Fr(int(ev.sum()), 2**r); k = cells(L, D, d); tot_n += 1; cnt[k] = cnt.get(k, 0) + 1
        v3 = val[3]; sh3 = Fr(int(((v3 != NOV) & ((v3 - r) % 2 == 0) & (val[1] != v3)).sum()), 2**r)
        if sh3 > Fr(1, 8): fails += 1; print("FAIL at 3", L, D, sh3)
        if sh > 0: pos += 1; ps[k] = ps.get(k, 0) + 1
        if sh > best.get(k, Fr(0)): best[k] = sh
        if sh > bound(k): fails += 1; print("FAIL", L, d, D, k, sh, bound(k))
    print(f"L = {L}, d = {d}: " + "; ".join(f"k={k}: {cnt[k]} decorations (positive {ps.get(k, 0)}, largest {best.get(k, 0)}, bound {bound(k)})" for k in sorted(cnt)), flush=True)
print(f"total {tot_n} decorations with n_1 = n_2 = 2, positive share in {pos}, failures {fails}")
