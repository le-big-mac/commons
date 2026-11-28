# Second look: what is new on the page and can be checked from the page alone.
import sys, numpy as np
from math import sqrt, pi, comb
sys.argv = [sys.argv[0], "none"]
exec(open(__file__.replace("second.py", "brute.py")).read())
s2p = sqrt(2/pi)
print("A. arithmetic")
print("  12*2^m/sqrt(m) >= 2^m (trivially true) exactly for m <= %d ; 6*2^m/sqrt(m) >= 2^m for m <= %d" % (max(m for m in range(1, 1000) if 12/sqrt(m) >= 1), max(m for m in range(1, 1000) if 6/sqrt(m) >= 1)))
print("  12/sqrt(m) < 3/4 (better than statement 3's quarter) from m = %d ; 6/sqrt(m) < 3/8 from m = %d" % (min(m for m in range(1, 2000) if 12/sqrt(m) < 0.75), min(m for m in range(1, 2000) if 6/sqrt(m) < 0.375)))
print("  1.1767*sqrt(2/pi) = %.6f ; 1.2375342*sqrt(2/pi) = %.7f ; 1.2375342 < sqrt(pi/2) = %.7f" % (1.1767*s2p, 1.2375342*s2p, sqrt(pi/2)))
print("  searches listed: 1+2+1+1+1 = %d, so the next is number %d; counted from the first for section 14: 2+1+1+1 = %d, so the next is number %d" % (6, 7, 5, 6))
print("  9876481/8388608 = N/2^24 with N = %d ; 86549/131072 = N/2^22 with N = %d (whole numbers, both even)" % (9876481*2, 86549*32))
print("  statements behind statement 1 for every n: 2 + 12 =", 2+12)

print("B. statement 2 with the subtracted term: bad on Z_n <= 2*bad(B') on Z_n' - T")
tot = 0; fail = 0; eq = 0; Tpos = 0
for n in range(2, 37, 2):
    k2 = n & -n; n1 = n // k2
    for m in range(1, 8):
        if comb(n+m-2, m-1) > 30000: continue
        A = multisets0(n, m)
        for C in chunks(A, m):
            bn = bad(C, n).sum(axis=1); b1 = bad(C % n1, n1).sum(axis=1)
            T = np.zeros((len(C), 2**m), dtype=bool)
            for e in divisors(n1):
                allc = np.ones((len(C), 2**m), dtype=bool)
                for c in range(k2):
                    rows = R(e)[C % e] * ((C % k2) == c)[:, :, None]
                    sums = np.matmul(rows.transpose(0, 2, 1), signs(m).T)
                    allc &= ~sums.any(axis=1)
                T |= allc
            T = T.sum(axis=1)
            tot += len(C); fail += int((bn > 2*b1 - T).sum()); eq += int((bn == 2*b1 - T).sum()); Tpos += int((T > 0).sum())
print("  multisets tested (even n <= 36, m <= 7, at most 30000 per (n,m)): %d; failures: %d; equality: %d; with T > 0: %d" % (tot, fail, eq, Tpos))

print("C. the expected number that K_even and K_odd are suprema of, as the page now defines it")
def expected(Ds, L):
    N, r = Ds.shape; S = 2**r
    vals = []
    for d in divisors(L):
        rows = R(d)[Ds % d]
        sums = np.matmul(rows.transpose(0, 2, 1), signs(r).T)       # (N, f, S)
        isint = ~sums[:, 1:, :].any(axis=1)
        v = np.where(isint, -sums[:, 0, :], np.nan)
        vals.append(v)
    V = np.sort(np.stack(vals), axis=0)                              # nan last
    out = []
    for par in (0, 1):                                               # 0: v = r mod 2 (even m); 1: v != r mod 2 (odd m)
        ok = ~np.isnan(V) & (np.mod(V - r, 2) == par)
        distinct = ok.copy()
        distinct[1:] &= ~(ok[:-1] & (V[1:] == V[:-1]))
        # equal values are adjacent after sorting, but a value of the other parity cannot sit between two equal ones
        out.append(distinct.sum(axis=0).sum(axis=1) / S)
    return out
import itertools
def allmultisets(L, r):
    return np.array(list(itertools.combinations_with_replacement(range(L), r)), dtype=np.int64).reshape(-1, r)
e, o = expected(np.array([[1, 1, 2, 2]]), 3); print("  control {1,1,2,2} on Z_3: even-type %.6f (by hand 1 + 1/8), odd-type %.6f" % (e[0], o[0]))
e, o = expected(np.array([[1, 2]]), 3); print("  control {1,2} on Z_3: even-type %.6f, odd-type %.6f (by hand 1 and 1/2)" % (e[0], o[0]))
best = {}
for L, rmax in ((3, 12), (9, 8), (27, 5), (5, 8), (7, 7), (15, 6), (21, 5), (45, 4), (105, 3)):
    be = (0, None); bo = (0, None)
    for r in range(1, rmax+1):
        A = allmultisets(L, r)
        for C in chunks(A, r, f=8*len(divisors(L))):
            e, o = expected(C, L)
            i = int(e.argmax()); j = int(o.argmax())
            if e[i] > be[0]: be = (float(e[i]), C[i].tolist())
            if o[j] > bo[0]: bo = (float(o[j]), C[j].tolist())
    print("  Z_%d, all decorations of at most %d elements: largest even-type %.6f at %s ; largest odd-type %.6f at %s" % (L, rmax, be[0], be[1], bo[0], bo[1]), flush=True)
    best[L] = (be[0], bo[0])
print("  largest even-type on powers of 3 found: %.6f (page: supremum 7/6 = %.6f, not attained) ; largest even-type anywhere: %.6f (page: K_even <= 1.248953) ; largest odd-type: %.6f (page: K_odd < 1.0131)" % (
    max(best[L][0] for L in (3, 9, 27)), 7/6, max(b[0] for b in best.values()), max(b[1] for b in best.values())))

print("D. the heavy shape against the definition: m-4 copies of 0 with {1,1,2,2} on Z_3, share of bad signings over c_m (page: tends to K = 1.125)")
for m in (8, 12, 16, 18):
    B = np.array([[0]*(m-4) + [1, 1, 2, 2]])
    b = int(bad(B, 3).sum())
    print("  m=%d bad %d of 2^%d, share/c_m = %.5f" % (m, b, m, b/comb(m, m//2)))
print("  odd m: m-2 copies of 0 with {1,2} on Z_3 (page's definition gives K = 1/2)")
for m in (7, 11, 15, 17):
    B = np.array([[0]*(m-2) + [1, 2]])
    b = int(bad(B, 3).sum())
    print("  m=%d bad %d of 2^%d, share/c_m = %.5f" % (m, b, m, b/comb(m, m//2)))
print("  %.0f s" % (time.time()-T0))
