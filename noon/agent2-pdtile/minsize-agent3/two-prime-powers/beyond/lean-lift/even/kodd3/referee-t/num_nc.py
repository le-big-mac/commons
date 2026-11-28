# Referee: items 1, 3, 4, 8 of the numbers (NC, NC_inf, SQ - NC, Corollary 4's arithmetic, Proposition 10).
from fractions import Fraction as Fr
from itertools import combinations
from num_lib import *

print('== item 1: NC(Q) in both forms, on every subset of the primes 5..31 with at most 5 primes')
ps = [p for p in odd_primes_upto(31) if p >= 5]
cnt = 0
ok = True
for k in range(0, 6):
    for Q in combinations(ps, k):
        cnt += 1
        if NC_prod(Q) != NC_sets(Q):
            ok = False
            print('  DIFFER', Q)
print('  sets Q compared:', cnt, '; (3X - Y)/4 == 1/2 + odd sets + half the nonempty even sets in all:', ok)
for Q in ([5, 7, 11, 13], [5, 11, 13], [5, 7, 11], [5, 7], [5], [7], [5, 11], [5, 7, 13]):
    v = NC_prod(Q)
    print('  NC(%s) = %s = %s' % (Q, v, dec(v, 12)))

print('== NC_inf with my tail.  P = 73: X, Y the products over 5 <= p <= P; T := sum_{p > P} f_p <= sum over odd n >= P+2')
print('   of 2^-(n-2) = (4/3) 2^-P.  NC grows with every prime (increment f_q (3X+Y)/4 > 0), so NC_inf >= NC(<=P);')
print('   X_inf <= X e^T <= X/(1-T), Y_inf >= Y (1-T): NC_inf <= (3 X/(1-T) - Y (1-T))/4.')
for P in (61, 73, 97):
    Q = [p for p in odd_primes_upto(P) if p >= 5]
    X, Y = XY(Q)
    T = Fr(4, 3) / 2 ** P
    lo = (3 * X - Y) / 4
    hi = (3 * X / (1 - T) - Y * (1 - T)) / 4
    print('  P = %d (%d primes): %s <= NC_inf <= %s ; T <= %s' % (P, len(Q), dec(lo, 30), dec(hi, 30), sci(T, 6)))
    if P == 73:
        NClo, NChi = lo, hi
        print('  text:               0.660887295135456590301484 <= NC_inf <= 0.660887295135456590301761')
        print('  text lower end <= my lower end:', Fr('0.660887295135456590301484') <= lo,
              '; my upper end <= text upper end:', hi <= Fr('0.660887295135456590301761'))
        print('  NC_inf < 0.6608872951355:', hi < Fr('0.6608872951355'))
        Xs, Ys = X, Y
        Ts = T
        Qs = Q

print('== item 3: SQ - NC = (1/2) * (weight of the even sets of four or more primes from 5 on)')
Q = Qs
# elementary symmetric sums of the f_p by the product polynomial
e = [Fr(1)]
for p in Q:
    e = [(e[i] if i < len(e) else 0) + (e[i - 1] * f(p) if i >= 1 else 0) for i in range(len(e) + 1)]
even4 = sum(e[k] for k in range(4, len(e), 2))
X, Y = Xs, Ys
SQ_P = Fr(1, 2) + X - 1 - e[2] / 2
NC_P = (3 * X - Y) / 4
print('  on the primes 5..73: SQ_P - NC_P = %s ; (1/2) e_even>=4 = %s ; equal: %s' % (sci(SQ_P - NC_P, 12), sci(even4 / 2, 12), SQ_P - NC_P == even4 / 2))
# tail: sets with a prime above 73: at most (1/2) X (e^T - 1) <= (1/2) X T/(1-T)
tail = X * Ts / (1 - Ts) / 2
print('  SQ_inf - NC_inf between %s and %s' % (sci(even4 / 2, 9), sci(even4 / 2 + tail, 9)))
SQlo = SQ_P
SQhi = Fr(1, 2) + X / (1 - Ts) - 1 - e[2] / 2
print('  SQ_inf between %s and %s (text: 0.660887297185736425620554 and 0.660887297185736425620906)' % (dec(SQlo, 24), dec(SQhi, 24)))

print('== item 4: Corollary 4\'s arithmetic')
c = Fr(137, 240) + Fr('0.0214862')
print('  137/240 + 0.0214862 = %s <= 3/4: %s' % (dec(c, 10), c <= Fr(3, 4)))
ok = True
minratio = None
ps = [p for p in odd_primes_upto(43) if p >= 5]
cnt = 0
for k in range(0, 5):
    for Qq in combinations(ps, k):
        for q in ps:
            if q in Qq:
                continue
            cnt += 1
            X, Y = XY(Qq)
            d = NC_prod(list(Qq) + [q]) - NC_prod(Qq)
            if d != f(q) * (3 * X + Y) / 4 or d < f(q):
                ok = False
            if not (3 * X + Y >= 4 + 2 * sum((f(p) for p in Qq), Fr(0))):
                ok = False
print('  NC(Q+q) - NC(Q) == f_q (3X+Y)/4 >= f_q and 3X + Y >= 4 + 2 sum f in all %d cases (Q of at most 4 primes from 5..43): %s' % (cnt, ok))
print('  (so NC(P) <= NC(P+p) - f_p < NC_inf - f_p: strict, because NC(P+p) < NC_inf for a finite set)')

print('== item 8: Proposition 10')
K = K_formula([3, 5, 11, 13])
K2 = K_listing([3, 5, 11, 13])
NC3 = NC_prod([5, 11, 13])
print('  family on 3, 5, 11, 13: K by C1 (a) = %s ; by listing flat sets and signs = %s ; text 21058579/33554432: %s' % (K, K2, K == K2 == Fr(21058579, 33554432)))
print('  K = %s' % dec(K, 12))
print('  NC({5,11,13}) = %s (text 5264645/8388608: %s); NC - K = %s = 2^-25: %s' % (NC3, NC3 == Fr(5264645, 8388608), NC3 - K, NC3 - K == Fr(1, 2 ** 25)))
print('  f_13/4 = %s = 2^-13: %s ; f_11 f_13/2 = %s = 2^-21: %s' % (f(13) / 4, f(13) / 4 == Fr(1, 2 ** 13), f(11) * f(13) / 2, f(11) * f(13) / 2 == Fr(1, 2 ** 21)))
print('  2^-21 - 2^-25 > 0: %s ; 2^-13 - 2^-25 > 0: %s' % (Fr(1, 2 ** 21) > Fr(1, 2 ** 25), Fr(1, 2 ** 13) > Fr(1, 2 ** 25)))
for Qq in ([5, 11], [5, 13], [11, 13], [5], [11], [13], []):
    v = NC_prod(Qq)
    print('  NC(%s) = %s, below K by %s (below: %s)' % (Qq, v, K - v, v < K))
for pq in ([5, 11], [5, 13], [11, 13]):
    print('  f_%d f_%d / 2 = %s >= 2^-21: %s' % (pq[0], pq[1], f(pq[0]) * f(pq[1]) / 2, f(pq[0]) * f(pq[1]) / 2 >= Fr(1, 2 ** 21)))
# Road C's C5 (a),(b): shape (S1n) on a squarefree modulus: t_3 + (3/2)(X_L - 1), t_3 <= c_4 = 3/8; X_L < 1.163035
Q = [p for p in odd_primes_upto(73) if p >= 5]
X, Y = XY(Q)
Xhi = X / (1 - Fr(4, 3) / 2 ** 73)
print('  prod over p >= 5 of (1 + f_p) < %s (Road C: 1.163035); 3/8 + (3/2)(X - 1) < %s (text: 0.619553)' % (dec(Xhi, 9), dec(Fr(3, 8) + Fr(3, 2) * (Xhi - 1), 9)))
X3, _ = XY([5, 11, 13])
print('  on Z_2145 itself: 3/8 + (3/2)(X_{5,11,13} - 1) = %s' % dec(Fr(3, 8) + Fr(3, 2) * (X3 - 1), 9))
print('  0.656564 > K = 0.62759...: %s (so the text\'s Theorem 2 does not exclude the other shapes there)' % (Fr('0.656564') > K))
