"""The multiset with 131044 bad signings on Z_510510 found by rc_hunt.py, counted again from scratch:
 (1) exact (rc_lib) on Z_510510 and on its reduction modulo 255255; the criterion of section 33 as an equality of sets;
 (2) the floating test with the gap it leaves: at every divisor the largest |sum| taken as zero and the smallest not;
 (3) the same multiset carried to Z_9699690 = Z_(2*4849845) with all elements divisible by 19 (so that the author's
     count19_4.py, which wants L = 4849845, can count the same object): exact count there; and a json for that program.
usage: rc_best.py"""
import json, sys, time
import numpy as np
import rc_lib as L
import rc_kinds as K

M = 19
B2 = [194810, 17710, 117117, 111111, 191268, 380919, 188430, 132600, 259740, 261690, 495300, 35640, 59850, 221340, 400050,
      144690, 266490, 288960, 61110]
n2 = 510510
n = n2 // 2
t0 = time.time()
mask2, per2 = L.bad_mask(B2, n2)
B = [b % n for b in B2]
mask1, per1 = L.bad_mask(B, n)
print('on Z_%d (%d divisors): %d bad signings of %d, exact; reduced modulo %d: %d; %.0f s'
      % (n2, len(L.divisors(n2)), int(mask2.sum()), 1 << M, n, int(mask1.sum()), time.time() - t0))
print('   bad at (divisor: signings) on Z_510510: %s' % {d: int(per2[d].size) for d in sorted(per2)})
print('   bad at (divisor: signings) modulo 255255: %s' % {d: int(per1[d].size) for d in sorted(per1)})
par = [b % 2 for b in B2]
t = sum(1 << j for j in range(M) if par[j])
idx = np.arange(1 << M)
tw = mask1[idx ^ t]
print('   parities: %s; {bad on Z_510510} = {bad modulo 255255} union its twist: %s; bad together with the twist: %d'
      % (par, bool(np.array_equal(mask2, mask1 | tw)), int((mask1 & tw).sum())))
for p in (3, 5, 7, 11, 13, 17):
    cl = {}
    for j, b in enumerate(B):
        cl.setdefault(b % p, []).append(j)
    big = max(cl.values(), key=len)
    print('   classes modulo %d: sizes %s; the large class: positions %s' % (p, sorted((len(c) for c in cl.values()), reverse=True), big))
# (2) floating test with its gap
gap_zero, gap_non = 0.0, 1e9
cntf = np.zeros(1 << M, dtype=bool)
for d in L.divisors(n2):
    v = np.zeros(1, dtype=np.complex128)
    for j in range(M):
        z = np.exp(2j * np.pi * ((B2[j] % d) / d))
        v = np.concatenate([v + z, v - z])
    a = np.abs(v)
    isz = a < 1e-7
    cntf |= isz
    if isz.any():
        gap_zero = max(gap_zero, float(a[isz].max()))
    gap_non = min(gap_non, float(a[~isz].min()))
print('floating test on Z_510510: %d; the same set as the exact one: %s; the largest |sum| taken as zero: %.2e, the smallest '
      'not taken as zero: %.2e' % (int(cntf.sum()), bool(np.array_equal(cntf, mask2)), gap_zero, gap_non))
# (3) carried to L = 4849845 with every element divisible by 19
Lbig = 4849845
B0 = [K.crt([b % n, 0], [n, 19])[0] for b in B]
assert all(x % n == b % n and x % 19 == 0 for x, b in zip(B0, B))
Bbig = [x if x % 2 == p else x + Lbig for x, p in zip(B0, par)]
m3, p3 = L.bad_mask(Bbig, 2 * Lbig)
m4, p4 = L.bad_mask(B0, Lbig)
print('carried to Z_%d (elements %s): %d bad signings, exact; modulo %d: %d' % (2 * Lbig, Bbig, int(m3.sum()), Lbig, int(m4.sum())))
json.dump({'B': B0, 'L': Lbig, 'chi': ''.join('-' if p else '+' for p in par), 'tau': '+' * M}, open('best-for-count19_4.json', 'w'))
print('written: best-for-count19_4.json (B modulo 4849845, chi = the parities, tau all +); %.0f s' % (time.time() - t0))
