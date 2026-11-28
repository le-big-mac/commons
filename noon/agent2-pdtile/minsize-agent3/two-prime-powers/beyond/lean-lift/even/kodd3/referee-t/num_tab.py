# Referee: the table of delta(P) with the primes up to PMAX (default 97), three-state check; the room to more digits;
# how the K_P column of the author's delta.out was printed.
import sys, time
from fractions import Fraction as Fr
from num_lib import *

t0 = time.time()
PMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 97
odd = odd_primes_upto(PMAX)
KP = {}
NCP = {}
for i, P in enumerate(odd):
    KP[P] = K_formula(odd[:i + 1])
    NCP[P] = NC_prod(odd[1:i + 1])
P = PMAX
X5, Y5 = XY(odd[1:])
X3, Y3 = XY(odd)
T = Fr(4, 3) / 2 ** P
NClo = (3 * X5 - Y5) / 4
NChi = (3 * X5 / (1 - T) - Y5 * (1 - T)) / 4
tailM = (X3 * T / (1 - T) + Y3 * T) / 2
clo = KP[P]
chi = KP[P] + tailM
print('primes up to %d (%d odd primes), %.1f s' % (P, len(odd), time.time() - t0))
print('NC_inf in [%s, %s]' % (dec(NClo, 34), dec(NChi, 34)))
print('c*     in [%s, %s]  (upper tail (1/2)(X T/(1-T) + Y T) = %s)' % (dec(clo, 34), dec(chi, 34), sci(tailM, 4)))
print('room NC_inf - c* in [%s, %s]' % (sci(NClo - chi, 20), sci(NChi - clo, 20)))
print('  room < 3.4155124344e-08 (the line of the author\'s tau.out): %s ; room < 3.4156e-8 (the text): %s ; room > 3.4155e-8: %s' % (
    NChi - clo < Fr('3.4155124344e-08'), NChi - clo < Fr('3.4156e-8'), NClo - chi > Fr('3.4155e-8')))
print('  K_odd bound: NC_inf < 0.6608872951355: %s ; before 0.6608872972 ; 0.6608872972 - NC_inf > %s' % (NChi < Fr('0.6608872951355'), sci(Fr('0.6608872972') - NChi, 6)))
Lam = {p: NCP[p] - KP[p] for p in odd}
nextp = {odd[i]: odd[i + 1] for i in range(len(odd) - 1)}
print('  P   K_P exact (truncated)     K_P as a float %.18f     delta(P) lower           delta(P) upper           0.0203 f_(P+)    0 <= delta < 0.0203 f_(P+)')
res = {}
for p in odd[:-1]:
    dlo = Lam[P] - Lam[p]
    dhi = dlo + (NChi - NCP[P])
    bnd = Fr('0.0203') * f(nextp[p])
    if dlo >= 0 and dhi < bnd:
        ok = 'True'
    elif dhi < 0 or dlo >= bnd:
        ok = 'FALSE'
    else:
        ok = 'undecided by this enclosure'
    res[p] = ok
    print(' %3d  %s  %.18f  %s  %s  %s  %s' % (p, dec(KP[p], 21), float(KP[p]), sci(dlo, 9), sci(dhi, 9), sci(bnd, 6), ok))
print('True for every P up to 73: %s' % all(res[p] == 'True' for p in odd if p <= 73))
print('largest delta(P)/f_(P+) in the table (upper ends): %s' % max((float((Lam[P] - Lam[p] + NChi - NCP[P]) / f(nextp[p])), p) for p in odd[:-1] if p <= 73).__repr__())
print('time %.1f s' % (time.time() - t0))
