# Referee: items 2, 5, 6 (K_P, c*, the room, delta(P), the increment formula, tau, Theorem 7's numbers).
import sys, time
from fractions import Fraction as Fr
from itertools import combinations
from num_lib import *

t0 = time.time()
PMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 73
odd = odd_primes_upto(PMAX)

print('== K_P by C1 (a) against the listing of flat sets and signs (no sigma), small P and sets with coincidences')
for Q in ([3], [3, 5], [3, 5, 7], [3, 5, 7, 11], [3, 5, 7, 11, 13], [3, 5, 7, 11, 13, 17], [3, 5, 11, 13], [5, 7, 11, 13],
          [3, 7, 13, 17, 19], [3, 5, 7, 13, 23], [5, 7], [7, 11, 13]):
    a = K_formula(Q)
    b = K_listing(Q)
    print('  Q = %s: %s  %s  equal %s' % (Q, a, b, a == b))
print('  text: K_7 = 337/512: %s ; K_11 = 86549/131072: %s ; K_13 = 354788671/536870912: %s' % (
    K_formula([3, 5, 7]) == Fr(337, 512), K_formula([3, 5, 7, 11]) == Fr(86549, 131072),
    K_formula([3, 5, 7, 11, 13]) == Fr(354788671, 536870912)))

print('== K_P exactly for every odd prime P up to %d' % PMAX)
KP = {}
NCP = {}
for i, P in enumerate(odd):
    Q = odd[:i + 1]
    KP[P] = K_formula(Q)
    NCP[P] = NC_prod(Q[1:])
    sys.stdout.flush()
print('  done in %.1f s' % (time.time() - t0))

P = PMAX
Q5 = odd[1:]
X5, Y5 = XY(Q5)          # primes 5..P
X3, Y3 = XY(odd)         # primes 3..P
T = Fr(4, 3) / 2 ** P    # >= sum of f_p over the primes above P
NClo = (3 * X5 - Y5) / 4
NChi = (3 * X5 / (1 - T) - Y5 * (1 - T)) / 4
print('== c*: lower end K_%d; three upper tails for c* - K_P' % P)
tailC = Fr(14, 3) / 2 ** P
# mine: sigma(F u G) <= sigma(F) + 2^#F (2^#G - 1); for F empty and G not: sigma(G) <= (2^#G - 1) + 1.
# K_P' - K_P <= (1/2) [ E 2^#F (E 2^#G - 1) + P(F empty) P(G not empty) ] <= (1/2) [ X3 T/(1-T) + Y3 T ]
tailM = (X3 * T / (1 - T) + Y3 * T) / 2
# through the loss: Lambda(Q) = NC - K does not decrease when a prime is added (the bracket of Lemma 8 is >= 0
# because sigma(F+q) - sigma(F) <= sigma(F) <= 2^#F), so c* - K_P <= NC_inf - NC(<=P)
tailL = NChi - NClo + (NClo - NCP[P])   # = NChi - NC(<=P)
print('  K_%d = %s' % (P, dec(KP[P], 30)))
print('  Road C\'s tail (14/3) 2^-P = %s: c* < %s' % (sci(tailC, 4), dec(KP[P] + tailC, 30)))
print('  my tail (1/2)(X T/(1-T) + Y T) = %s: c* < %s' % (sci(tailM, 4), dec(KP[P] + tailM, 30)))
print('  tail through the loss, NC_inf - NC(<=P) <= %s: c* < %s' % (sci(tailL, 4), dec(KP[P] + tailL, 30)))
if P == 73:
    print('  text (quoting Road C): [0.660887260980332245939973, 0.660887260980332245940468]')
    print('  text lower end <= K_73: %s ; K_73 + Road C tail <= text upper end + 1e-24: %s' % (
        Fr('0.660887260980332245939973') <= KP[P], KP[P] + tailC <= Fr('0.660887260980332245940468') + Fr(1, 10 ** 24)))
clo = KP[P]
chi = KP[P] + min(tailC, tailM, tailL)
print('  my enclosure: %s <= c* <= %s' % (dec(clo, 30), dec(chi, 30)))
print('  NC_inf: %s .. %s' % (dec(NClo, 30), dec(NChi, 30)))
roomlo = NClo - chi
roomhi = NChi - clo
print('  room NC_inf - c* between %s and %s (text 3.415512434e-08; "< 3.4156e-8": %s; "< 3.4155124344e-08" (tau.out): %s)' % (
    sci(roomlo, 12), sci(roomhi, 12), roomhi < Fr('3.4156e-8'), roomhi < Fr('3.4155124344e-08')))
print('  c* > 0.6608872609803: %s ; 0.656564 < c*: %s' % (clo > Fr('0.6608872609803'), Fr('0.656564') < clo))

print('== item 5: delta(P) = (NC_inf - NC(5..P)) - (c* - K_P) = Lambda(inf) - Lambda(P), Lambda(P) = NC(5..P) - K_P')
print('   enclosure: Lambda(%d) - Lambda(P) <= delta(P) <= Lambda(%d) - Lambda(P) + (NC_inf - NC(<=%d))' % (P, P, P))
Lam = {p: NCP[p] - KP[p] for p in odd}
nextp = {odd[i]: odd[i + 1] for i in range(len(odd) - 1)}
allok = True
print('   P   K_P                     Lambda(P)       delta(P) lower      delta(P) upper      0.0203 f_(P+)     f_(P+)/4      0 <= delta < 0.0203 f')
for p in odd[:-1]:
    dlo = Lam[P] - Lam[p]
    dhi = dlo + (NChi - NCP[P])
    bnd = Fr('0.0203') * f(nextp[p])
    ok = (dlo >= 0) and (dhi < bnd)
    allok = allok and ok
    print('  %3d  %s  %s  %s  %s  %s  %s  %s' % (p, dec(KP[p], 18), sci(Lam[p], 6), sci(dlo, 6), sci(dhi, 6), sci(bnd, 6), sci(f(nextp[p]) / 4, 6), ok))
print('  0 <= delta(P) < 0.0203 f_(P+) for every P in the table: %s' % allok)
d23lo = Lam[P] - Lam[23]
d23hi = d23lo + (NChi - NCP[P])
print('  delta(23) between %s and %s ; < 2.35e-15: %s ; f_29/4 = %s' % (sci(d23lo, 9), sci(d23hi, 9), d23hi < Fr('2.35e-15'), sci(f(29) / 4, 6)))
print('  Lambda nondecreasing along the table: %s' % all(Lam[odd[i + 1]] >= Lam[odd[i]] for i in range(len(odd) - 1)))

print('== the identity NC(Q - {3}) = (1/2) sum_{F nonempty} P_Q(F) 2^#F = (prod_Q (1+f) - prod_Q (1-f))/2, Q containing 3')


def PQ(Q, F):
    w = Fr(1)
    for p in Q:
        w *= f(p) if p in F else 1 - f(p)
    return w


def subsets(Q):
    for k in range(len(Q) + 1):
        for F in combinations(Q, k):
            yield F


ok = True
cnt = 0
for Q in ([3], [3, 5], [3, 5, 7], [3, 5, 7, 11], [3, 5, 11, 13], [3, 7, 13, 17, 19], [3, 5, 7, 11, 13, 17]):
    s = sum((PQ(Q, F) * 2 ** len(F) for F in subsets(Q) if F), Fr(0)) / 2
    X, Y = XY(Q)
    cnt += 1
    if not (s == (X - Y) / 2 == NC_prod([p for p in Q if p != 3])):
        ok = False
print('  holds exactly on %d sets Q with 3: %s' % (cnt, ok))
Q = [5, 7, 11]
s = sum((PQ(Q, F) * 2 ** len(F) for F in subsets(Q) if F), Fr(0)) / 2
print('  (for a Q WITHOUT 3 the sum is not NC of anything named: Q = [5,7,11]: %s against NC(Q) = %s)' % (s, NC_prod(Q)))

print('== the increment formula: Lambda(Q+q) - Lambda(Q) = (1/2) f_q sum_{F subset of Q, the empty one included} P_Q(F) (2^#F - (sigma(F+q) - sigma(F)))')
ok = True
cnt = 0
tests = []
for i in range(1, 8):
    tests.append((odd[:i], odd[i]))
tests += [([3, 5, 11], 13), ([3, 5, 13], 11), ([3, 11, 13], 5), ([3, 7, 13, 17], 19), ([3, 5, 7, 13], 23), ([3, 7, 11, 13], 5), ([3, 13, 17, 19], 7)]
for Q, q in tests:
    lhs = (NC_prod([p for p in Q + [q] if p != 3]) - K_formula(Q + [q])) - (NC_prod([p for p in Q if p != 3]) - K_formula(Q))
    rhs = f(q) / 2 * sum((PQ(Q, F) * (2 ** len(F) - (sigma(F + (q,)) - sigma(F))) for F in subsets(Q)), Fr(0))
    cnt += 1
    if lhs != rhs:
        ok = False
        print('  DIFFER', Q, q, lhs, rhs)
print('  holds exactly in %d cases (Q with 3; q above Q in %d of them, q inside the range of Q in the others): %s' % (cnt, 7 + 2, ok))
print('== the bracket 2^#F - (sigma(F+q) - sigma(F)) for every q in the odd primes up to 31 and every F in the others')
o31 = odd_primes_upto(31)
cnt = 0
bad_range = 0
bad_iff = 0
nonzero = 0
small_nonzero = None
for q in o31:
    rest = [p for p in o31 if p != q]
    for F in subsets(rest):
        cnt += 1
        br = 2 ** len(F) - (sigma(F + (q,)) - sigma(F))
        if not (0 <= br <= 2 ** len(F)):
            bad_range += 1
        coincide = sigma(F + (q,)) < 2 ** (len(F) + 1)
        if (br != 0) != coincide:
            bad_iff += 1
        if br:
            nonzero += 1
            if len(F) < 3:
                small_nonzero = (F, q)
print('  cases (q, F): %d ; outside [0, 2^#F]: %d ; "bracket != 0 iff two different subsets of F+q have equal sums" fails: %d ; nonzero: %d ; nonzero with #F < 3: %s' % (cnt, bad_range, bad_iff, nonzero, small_nonzero))

print('== tau = sum over the sets A of three or more odd primes of prod 2 f_a')
g = [2 * f(p) for p in odd]
e = [Fr(1)]
for x in g:
    e = [(e[i] if i < len(e) else 0) + (e[i - 1] * x if i >= 1 else 0) for i in range(len(e) + 1)]
tauP = sum(e[3:], Fr(0))
G = 2 * T                      # >= sum of 2 f_a over the primes above P
PiP = sum(e, Fr(0))            # prod (1 + 2 f_a) over the primes up to P
tauhi = tauP + PiP * G / (1 - G)   # sets with a prime above P: at most PiP (e^G - 1)
print('  primes up to %d: tau_P = %s ; tau <= %s ; < 0.01734: %s' % (P, dec(tauP, 15), dec(tauhi, 15), tauhi < Fr('0.01734')))
c = Fr(7, 8) * tauhi * Fr(4, 3)
print('  (7/8) tau (4/3) <= %s ; < 0.0203: %s ; < 1/4: %s' % (dec(c, 9), c < Fr('0.0203'), c < Fr(1, 4)))
Xall = X3 / (1 - T)
print('  prod over all odd primes of (1 + f_p) <= %s ; < 1.7495: %s ; <= 7/4: %s' % (dec(Xall, 9), Xall < Fr('1.7495'), Xall <= Fr(7, 4)))
okk = True
big = odd_primes_upto(400)
for i, p in enumerate(big[:-1]):
    # sum over the primes above p, up to 400, plus the rest bounded by (4/3) 2^-400
    s = sum((f(q) for q in big[i + 1:]), Fr(0)) + Fr(4, 3) / 2 ** 400
    if p < 300 and not (s <= Fr(4, 3) * f(big[i + 1])):
        okk = False
print('  sum_{q > P} f_q <= (4/3) f_(P+) for every odd prime P < 300 (and P = 2 gives f_3 + ... ): %s' % okk)

print('== item 6: Theorem 7\'s numbers (room: my upper end %s, lower end %s)' % (sci(roomhi, 9), sci(roomlo, 9)))
for p in [5, 7, 11, 13, 17, 19, 23, 29, 31]:
    print('  f_%d/4 = %s ; room < f_p/4: %s ; room > f_p/4: %s' % (p, sci(f(p) / 4, 6), roomhi < f(p) / 4, roomlo > f(p) / 4))
v = f(23) * sum((f(q) for q in [5, 7, 11, 13, 17, 19]), Fr(0)) / 2
print('  (1/2) f_23 (f_5 + ... + f_19) = %s = %s ; > room: %s' % (v, sci(v, 6), v > roomhi))
ps5 = [p for p in odd_primes_upto(23) if p >= 5]
for p in ps5:
    v = f(p) * sum((f(q) for q in ps5 if q != p), Fr(0)) / 2
    print('    p = %d: (1/2) f_p sum_{q in 5..23, q != p} f_q = %s ; > room: %s' % (p, sci(v, 6), v > roomhi))
ps = [p for p in odd_primes_upto(47) if p >= 5]
above = []
below = []
viol = 0
for p, q in combinations(ps, 2):
    v = f(p) * f(q) / 2
    if v > roomhi:
        above.append((p, q))
        if p + q > 27:
            viol += 1
    elif v < roomlo:
        below.append((p, q))
        if p + q <= 27:
            viol += 1
    else:
        viol += 1
print('  (1/2) f_p f_q > room for the pairs %s' % above)
print('  the pairs with p + q = 28, 30 (below the room): %s' % [pq for pq in below if sum(pq) in (28, 30)])
print('  "(1/2) f_p f_q > room iff p + q <= 27" violated in %d pairs of primes from 5 to 47 ; (1/2) f_p f_q at p+q = 26: %s, at p+q = 28: %s' % (viol, sci(Fr(1, 2 ** 23), 6), sci(Fr(1, 2 ** 25), 6)))
print('  delta(P) < f_(P+)/4 for P >= 23: from 0.0203 < 1/4 (Lemma 8), and in the table above')
print('total time %.1f s' % (time.time() - t0))
