# tau.py: tau = sum over the sets A of at least three odd primes of prod_(a in A) 2 f_a  (Lemma 8), exact with a tail.
from fractions import Fraction as F
ps = [p for p in range(3, 74) if all(p % d for d in range(2, int(p ** .5) + 1))]
c = [F(2, 2 ** (p - 2)) for p in ps]
prod = F(1); e1 = F(0); e2 = F(0)
for x in c:
    e2 += e1 * x; e1 += x; prod *= 1 + x
tau73 = prod - 1 - e1 - e2
T = F(4, 3) * F(2, 2 ** 77)        # sum of 2 f_a over the primes above 73 (the first is 79)
# sets containing a prime above 73: at most T * prod * (1 + 2T)
up = tau73 + T * prod * (1 + 2 * T)
print('tau: primes up to 73 give %.12f; with the tail tau < %.12f; (7/8) * tau * (4/3) < %.6f (must be < 1/4)' % (float(tau73), float(up), float(F(7, 8) * up * F(4, 3))))
room = F(660887295135456590301761, 10 ** 24) - F(660887260980332245939973, 10 ** 24)
print('room NC_inf - c* < %.10e;  f_23/4 = %.6e, f_29/4 = %.6e' % (float(room), 2.0 ** -23, 2.0 ** -29))
s = sum(F(1, 2 ** (p - 2)) for p in (5, 7, 11, 13, 17, 19))
print('(1/2) f_23 * (f_5 + ... + f_19) = %.6e ; (1/2) f_p f_q > room iff p + q <= %d' % (float(s / 2 / 2 ** 21), max(k for k in range(10, 60) if F(1, 2 ** (k - 3)) > room)))
