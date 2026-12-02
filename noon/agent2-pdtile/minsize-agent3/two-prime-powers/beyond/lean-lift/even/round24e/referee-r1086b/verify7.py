# Referee: a multiset given on the command line (n, then the 24 residues separated by commas): its pieces by the exact
# counter, and a second look, in complex floating point at one primitive root, at every signing that is first bad at
# a divisor named in the third argument (a list of divisors separated by commas).
import sys, cmath
import numpy as np
import refcore as rc
import placeref as pr

n = int(sys.argv[1]); B = [int(x) for x in sys.argv[2].split(',')]; chk = [int(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else []
assert len(B) == 24
j0 = rc.splitlevel(B, n, 3); q = 3 ** j0
cl = {}
for b in B: cl.setdefault(b % q, []).append(b)
X, Y, Z = sorted(cl.values(), key=len, reverse=True)
r = rc.analyse(X, Y, Z, n, want_first=True)
print('Z_%d' % n, sorted(B))
print('  bad', r['bad'], '= F0', r['F0'], '+ union', r['union'], '; E', r['E'], "S'", r['Sp'], (r['SX'], r['SY'], r['SZ'], r['D']), 'IIIo', r['IIIo'], "N'", r['Np'], 'overlaps', r['disjoint'])
print('  checks: low_in_N', r['low_in_N'], 'E_in_II', r['E_in_II'], 'cover_equal', r['cover_equal'], 'C86', r['C86_XZ'], r['C86_YZ'], '(a)', r['a_ok'])
print('  first bad at', r['first'])
if r['heavy']:
    kX, kY, kZ = r['k']; SX, SY, SZ, a, b = pr.bounds(kX, kY, kZ)
    print('  heavy', r['list'], r['k'], a, b, 'bounds', SX, SY, SZ, 'unions', r['nXZ'], r['nYZ'], 'sums', r['wX'], r['wY'], r['pairs'])
    assert r['SX'] <= SX and r['SY'] <= SY and r['SZ'] + r['D'] <= SZ and r['union'] <= 500952
# the second look
BB = list(X) + list(Y) + list(Z)
seen = np.zeros((4096, 4096), dtype=bool)
S = rc.signs(12).astype(np.float64)
for d in rc.divisors(n):
    bd = rc.badat(BB, d, 12)
    new = bd & ~seen
    if d in chk and new.any():
        z = [cmath.exp(2j * cmath.pi * (b % d) / d) for b in BB]
        L = S @ np.array(z[:12]); R = S @ np.array(z[12:])
        ii, jj = np.nonzero(new)
        m = np.abs(L[ii] + R[jj]).max()
        # and no signing outside the set vanishes there (among those not bad before): count the near zeros
        tot = np.abs(L[:, None] + R[None, :]) < 1e-8
        print('  divisor %d: %d signings first bad there; largest |sum| at a primitive root among them %.2e; signings with |sum| < 1e-8 at that root: %d, bad at %d by the exact counter: %d' % (d, len(ii), m, int(tot.sum()), d, int(bd.sum())))
    seen |= bd
