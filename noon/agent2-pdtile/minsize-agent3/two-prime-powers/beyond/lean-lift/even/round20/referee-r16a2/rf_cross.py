# A second count, by another method (complex floating point at one primitive root for each divisor, threshold 1e-7;
# no cyclotomic polynomial, no code of rf.py), of the multiset on which |S| > min(|N'(A)|, |N'(A')|), and of B_X.
import sys, cmath, math
import numpy as np

def sums(vals):
    s = np.zeros(1, dtype=np.complex128)
    for x in vals:
        s = np.concatenate([s + x, s - x])
    return s

def bad_at(B, d):
    z = [cmath.exp(2j * math.pi * (b % d) / d) for b in B]
    h = len(B) // 2
    lo = sums(z[:h]); hi = sums(z[h:])
    return (np.abs(hi[:, None] + lo[None, :]) < 1e-7).ravel()

def pc(a):
    c = np.zeros(a.shape, dtype=np.int64)
    for i in range(20): c += (a >> i) & 1
    return c

def run(name, B, n):
    k3 = 0; m = n
    while m % 3 == 0: m //= 3; k3 += 1
    assert k3 == 1
    N = 1 << 20; K = np.arange(N)
    sC = 16 - 2 * pc(K & 0xFFFF); sP = 2 - 2 * pc((K >> 16) & 3); sQ = 2 - 2 * pc((K >> 18) & 3)
    F0 = (sC + sP + sQ) == 0
    divs = [d for d in range(2, n + 1) if n % d == 0]
    Np = np.zeros(N, bool); II = np.zeros(N, bool)
    for d in divs:
        b = bad_at(B, d)
        if d % 3: Np |= b
        else: II |= b
    Np &= ~F0
    eq = (sC == sP) & (sP == sQ)
    S = II & ~F0 & ~eq & ~Np
    def nprime(A):
        NA = 1 << len(A); KA = np.arange(NA)
        r = np.zeros(NA, bool)
        for d in divs:
            if d % 3: r |= bad_at(A, d)
        return r & ((len(A) - 2 * pc(KA)) != 0)
    nA = nprime(B[:18]); nA2 = nprime(B[:16] + B[18:])
    s = np.flatnonzero(S)
    img = len(np.unique(s & 0x3FFFF)); img2 = len(np.unique((s & 0xFFFF) | (((s >> 18) & 3) << 16)))
    print("%s: |T| = %d, |S| = %d, |N'(A)| = %d, |N'(A')| = %d, different restrictions of S to C u P: %d, to C u P': %d, |N'(B)| = %d" % (
        name, int((II & ~F0 & eq).sum()), int(S.sum()), int(nA.sum()), int(nA2.sum()), img, img2, int(Np.sum())))

run('B_X of R16a', [13860, 7140, 420, 8715, 1995, 10290, 3570, 11865, 5145, 13440, 6720, 10725, 6435, 9867, 11583, 13299, 11935, 13156, 12155, 7931], 15015)
run('B_Y (the referee\'s)', [10857, 7140, 420, 8715, 1995, 10290, 3570, 11865, 5145, 13440, 6720, 1716, 12441, 14157, 9867, 13299, 2926, 1573, 9581, 4928], 15015)
