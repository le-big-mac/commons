# A second count, straight from the definition in floating point (no slices, no trees): for every divisor d the sum
# sum_b eps_b exp(2 pi i b/d) over all signings with the last sign +; "bad at d" if its absolute value is below 1e-7.
# Compared, divisor by divisor and signing by signing, with the exact sets of rf_cnt.py.
import numpy as np, math
from rf_cnt import *
from rf_lib2 import *
def float_sets(B, n):
    m = len(B); lo = (m - 1) // 2; hi = m - 1 - lo; out = {}
    sl = np.arange(1 << lo); sh = np.arange(1 << hi)
    for d, fac in divisors(n):
        z = np.exp(2j * math.pi * (np.array([b % d for b in B], dtype=np.float64) / d))
        L = np.zeros(1 << lo, dtype=np.complex128); H = np.full(1 << hi, z[m - 1], dtype=np.complex128)
        for j in range(lo): L += (1 - 2 * ((sl >> j) & 1)) * z[j]
        for j in range(hi): H += (1 - 2 * ((sh >> j) & 1)) * z[lo + j]
        a = np.abs(H[:, None] + L[None, :]).ravel()
        s = a < 1e-7
        gap = float(a[~s].min()) if (~s).any() else None
        if s.any(): out[d] = (s, gap)
        else: out[d] = (None, gap)
    return out
CASES = [("the multiset with 198848 on Z_969969 (prime to 5)", [36008, 42679, 64351, 68845, 159901, 254050, 260001, 408163, 479407, 508060, 561478, 612535, 734839, 750127, 756079, 757792, 769510, 833266, 836878, 878476, 879763], 969969, 198848),
         ("Proposition X's multiset on Z_4849845", [166335, 553770, 1708245, 2066064, 2294580, 2321550, 2325750, 2339337, 2545725, 2589795, 2605845, 2722720, 2802660, 2858856, 3061065, 3174930, 3403400, 3585945, 3682680, 4117113, 4500435], 4849845, 245720)]
for name, B, n, want in CASES:
    c, least, sets = count(B, n, want_sets=True)
    fl = float_sets(B, n); tot = np.zeros(1 << 20, dtype=bool); mingap = 1e9
    for d, (s, gap) in fl.items():
        if gap is not None: mingap = min(mingap, gap)
        if s is None: assert d not in sets, d
        else:
            assert d in sets and bool((s == sets[d]).all()), d; tot |= s
    assert 2 * int(tot.sum()) == c == want
    print(name, ":", c, "bad signings by both counts, equal sets at each of the", len(fl), "divisors; the least nonzero absolute value met: %.3g" % mingap, "; by least divisor:", least, "; case:", classify(B, n)[0])
