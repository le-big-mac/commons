# second look: every number of the author's rerun tau.out and delta.out against my own exact values
# (my library num_lib.py of the first look; c* and NC_inf enclosures from my num_tab.out, primes up to 97)
import re, sys
from fractions import Fraction as Fr
sys.path.insert(0, '/home/agent3/lean/lift-check/even/kodd3/referee-t')
from num_lib import odd_primes_upto, f, NC_prod, K_formula
D = lambda s: Fr(s)
NClo, NChi = D('0.6608872951354565903014920039582409'), D('0.6608872951354565903014920039673594')
clo, chi = D('0.6608872609803322459399811009419290'), D('0.6608872609803322459399811009510475')
room_lo, room_hi = NClo - chi, NChi - clo
ok = True
def chk(name, cond):
    global ok
    print(('  true   ' if cond else '  FALSE  ') + name); ok &= bool(cond)
t = open('/home/agent3/lean/lift-check/even/kodd3/t/tau.out').read()
# tau: sum over sets of >= 3 odd primes of prod 2 f_a, enclosure with my own tail (as in num_k.py): primes up to 73
P73 = odd_primes_upto(73)
prod = Fr(1); s1 = Fr(0); s2 = Fr(0)
for p in P73:
    x = 2 * f(p); s2 += s1 * x; s1 += x; prod *= 1 + x
tau73 = prod - 1 - s1 - s2
T = Fr(4, 3) / 2**73; G = 2 * T
tau_hi = tau73 + prod * G / (1 - G) * 2      # generous: sets containing a prime above 73
chk('tau.out: "the primes up to 73 give more than 0.017336972509"', tau73 > D('0.017336972509'))
chk('tau.out: "tau < 0.017336972510"', tau_hi < D('0.017336972510'))
chk('tau.out: "(7/8) * tau * (4/3) < 0.020227"', Fr(7, 8) * tau_hi * Fr(4, 3) < D('0.020227'))
chk('tau.out: "room NC_inf - c* < 3.4155124345e-08"', room_hi < D('3.4155124345e-08'))
chk('tau.out: "f_23/4 = 2^-23 > 1.192092e-07"', Fr(1, 2**23) > D('1.192092e-07') and f(23) / 4 == Fr(1, 2**23))
chk('tau.out: "f_29/4 = 2^-29 > 1.862645e-09"', Fr(1, 2**29) > D('1.862645e-09') and f(29) / 4 == Fr(1, 2**29))
s = sum(f(p) for p in (5, 7, 11, 13, 17, 19)) * f(23) / 2
chk('tau.out: "(1/2) f_23 * (f_5 + ... + f_19) = 20805/549755813888 > 3.784407e-08"', s == Fr(20805, 549755813888) and s > D('3.784407e-08'))
chk('tau.out: "(1/2) f_p f_q > room iff p + q <= 27" (sums of two odd primes are even: 26 above, 28 below)', Fr(1, 2**(26 - 3)) > room_hi and Fr(1, 2**(28 - 3)) < room_lo)
print('  (my tau: %.18f <= tau <= %.18f; room in [%.15e, %.15e])' % (float(tau73), float(tau_hi), float(room_lo), float(room_hi)))
d = open('/home/agent3/lean/lift-check/even/kodd3/t/delta.out').read().split('\n')
m = re.search(r'between (\S+) \(rounded down\) and (\S+) \(rounded up\)', d[4])
chk('delta.out: room between %s and %s' % (m.group(1), m.group(2)), D(m.group(1)) <= room_lo and room_hi <= D(m.group(2)))
rows = 0
for line in d[6:]:
    w = line.replace('[', ' ').replace(']', ' ').replace(',', ' ').split()
    if not w: continue
    P = int(w[0]); Q = odd_primes_upto(P); K = K_formula(Q)
    Kcut = D(w[1]); loss = NC_prod([p for p in Q if p >= 5]) - K
    nxt = P + 2
    while any(nxt % q == 0 for q in range(3, int(nxt**0.5) + 1, 2)): nxt += 2
    dlo_true, dhi_true = room_lo - loss, room_hi - loss
    c1 = (0 <= K - Kcut < Fr(1, 10**18))
    c2 = (D(w[2]) <= loss) and (loss - D(w[2]) <= abs(loss) * Fr(1, 10**6) + 0)
    c3 = D(w[3]) <= dlo_true and dhi_true <= D(w[4])
    c4 = D(w[5]) <= f(nxt) / 4 and f(nxt) / 4 - D(w[5]) <= f(nxt) / 4 * Fr(1, 10**6)
    c5 = (w[6] == 'True') and D(w[4]) < f(nxt) / 4
    rows += 1
    chk('delta.out row P = %2d: K_P cut off %s; loss %s; delta in [%s, %s]; f/4 %s; upper end < f/4' % (P, c1, c2, w[3], w[4], c4), c1 and c2 and c3 and c4 and c5)
print('rows of the table checked:', rows, '; all true:', ok)
