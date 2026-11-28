# tau.py: tau = sum over the sets A of at least three odd primes of prod_(a in A) 2 f_a  (Lemma 8), exact with a tail.
# After the referee's report: every printed bound is rounded against the claim (upper bounds up, lower bounds down);
# the version as returned is tau.as-returned.py with tau.as-returned.out.
from fractions import Fraction as F
from rnd import sci, dec
ps = [p for p in range(3, 74) if all(p % d for d in range(2, int(p ** .5) + 1))]
c = [F(2, 2 ** (p - 2)) for p in ps]
prod = F(1); e1 = F(0); e2 = F(0)
for x in c:
    e2 += e1 * x; e1 += x; prod *= 1 + x
tau73 = prod - 1 - e1 - e2
T = F(4, 3) * F(2, 2 ** 77)        # sum of 2 f_a over the primes above 73 (the first is 79)
# sets containing a prime above 73: at most T * prod * (1 + 2T)
up = tau73 + T * prod * (1 + 2 * T)
print('tau: the primes up to 73 give more than %s (rounded down); with the tail, tau < %s (rounded up); (7/8) * tau * (4/3) < %s (rounded up; must be < 1/4)' % (dec(tau73, 12, False), dec(up, 12, True), dec(F(7, 8) * up * F(4, 3), 6, True)))
room = F(660887295135456590301761, 10 ** 24) - F(660887260980332245939973, 10 ** 24)
print('room NC_inf - c* < %s (rounded up);  f_23/4 = 2^-23 > %s, f_29/4 = 2^-29 > %s (rounded down)' % (sci(room, 10, True), sci(F(1, 2 ** 23), 6, False), sci(F(1, 2 ** 29), 6, False)))
s = sum(F(1, 2 ** (p - 2)) for p in (5, 7, 11, 13, 17, 19))
print('(1/2) f_23 * (f_5 + ... + f_19) = %s > %s (rounded down) ; (1/2) f_p f_q > room iff p + q <= %d' % (s / 2 / 2 ** 21, sci(s / 2 / 2 ** 21, 6, False), max(k for k in range(10, 60) if F(1, 2 ** (k - 3)) > room)))
