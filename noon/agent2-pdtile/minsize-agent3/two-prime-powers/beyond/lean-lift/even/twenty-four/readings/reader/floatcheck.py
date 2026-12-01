# Cross-check of cyc_count.py (not exact): every row t in {-1,0,1}^K of a multiset of pairs, every divisor d,
# the sum  sum_i t_i exp(2 pi i b_i / d)  in complex128; "zero" if |z| < 1e-7.  The least such d of each row is
# compared with the exact program's array, row by row.  Also prints the smallest |z| that was NOT called zero.
import sys, json, math
import numpy as np
import cyc_count as cc
rec = json.load(open("/home/agent3/lean/lift-check/even/twenty-four/final24.json"))
key = sys.argv[1]
r = rec[key]; n = r["n"]
elems = []
for b in r["pairs"]:
    elems += [b, b]
residues, mu = cc.from_elements(elems, n)
assert all(m == 2 for m in mu)
K = len(residues)
first, ranks, least, divs, strides = cc.count(n, residues, mu, verbose=False)
N = 3 ** K
fl = np.zeros(N, dtype=np.uint8)
gap = 1e9
chunk = 1 << 18
for start in range(0, N, chunk):
    idx = np.arange(start, min(N, start + chunk), dtype=np.int64)
    T = np.empty((len(idx), K), dtype=np.float64)
    for i in range(K):
        T[:, i] = 2 * ((idx // strides[i]) % 3) - 2      # t_i in {-2,0,2}
    lf = np.zeros(len(idx), dtype=np.uint8)
    for di, d in enumerate(divs):
        ph = np.array([2 * math.pi * ((b % d) / d) for b in residues])
        z = T @ np.exp(1j * ph)
        a = np.abs(z)
        zero = a < 1e-7
        if (~zero).any():
            gap = min(gap, float(a[~zero].min()))
        lf[(lf == 0) & zero] = di + 1
    fl[start:start + len(idx)] = lf
same = int((fl == least).sum())
print(f"FLOATCHECK m={r['m']} rows {N} divisors {len(divs)} rows with the same least divisor (or none) in both: {same} differing: {N - same}; smallest |z| not called zero: {gap:.3e}")
