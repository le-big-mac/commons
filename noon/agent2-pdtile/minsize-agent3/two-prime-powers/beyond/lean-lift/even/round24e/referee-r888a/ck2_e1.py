# Second look, referee r888a: a recount, from the definition, of referee r888b's multiset E1 on Z_75 (the text: |S'| = 2450, no union large,
# two unions with 70 signings in N') with the function analyse24 of ck_trip.py (its part before the runs); and whether each signing of S' is bad only at 75.
import sys
import numpy as np
_src = open('ck_trip.py').read().split('# ---------- A.')[0]
sys.argv = [sys.argv[0], '0', '1']
exec(compile(_src, 'ck_trip.py (head)', 'exec'))
primes = [(3, 1), (5, 2)]
rows = [(1, 0)] * 7 + [(1, 1)] + [(2, 0)] * 7 + [(2, 1)] + [(0, r) for r in (5, 10, 15, 20, 6, 11, 16, 21)]
n, el = rc.crt(np.array(rows, dtype=np.int64), primes)
print('E1 on Z_%d:' % n, sorted(el))
res = analyse24(n, el, 'E1', dict(S=2450))
# large or not, by the classes of each union modulo 5 and 25
for a, b in ((1, 2), (1, 0), (2, 0)):
    A = [x for x in el if x % 3 in (a, b)]
    c5 = sorted([sum(1 for x in A if x % 5 == c) for c in set(x % 5 for x in A)], reverse=True)
    c25 = sorted([sum(1 for x in A if x % 25 == c) for c in set(x % 25 for x in A)], reverse=True)
    print('   union of the classes', a, b, 'modulo 3: sizes modulo 5', c5, ', modulo 25', c25)
# the signings of S' by the divisors with 3 || d at which they are bad
R = rc.residues(sorted(el, key=lambda x: (x % 3, x)), primes)
s1 = rc.SUM8.astype(np.int16); a1 = np.tile(s1, 256); a2 = np.repeat(s1, 256)
F0 = (a1[:, None] + a2[:, None] + s1[None, :]) == 0
EQ3 = (a1 == a2)[:, None] & (a1[:, None] == s1[None, :])
b3 = rc.bad24(R, primes, (1, 0)); b15 = rc.bad24(R, primes, (1, 1)); b75 = rc.bad24(R, primes, (1, 2))
Sp = (b3 | b15 | b75) & ~F0 & ~EQ3
print('   S\' =', int(Sp.sum()), '; of it bad at 3:', int((Sp & b3).sum()), ', at 15:', int((Sp & b15).sum()), ', at 75:', int((Sp & b75).sum()))
assert int(Sp.sum()) == 2450 and int((Sp & b75).sum()) == 2450 and not (Sp & (b3 | b15)).any()
print('ck2_e1: every assertion passed')
