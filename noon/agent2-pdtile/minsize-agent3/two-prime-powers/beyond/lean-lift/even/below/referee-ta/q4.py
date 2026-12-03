# Referee ta, T200, run 4: which numbers differ between (I*) and (I°); the top rows at 200 in parts; the rows next to the largest; more digits.
import sys, pickle, gzip
sys.path.insert(0, '/home/agent3/lean/lift-check/even/below/referee-ta')
from rtab3 import *
from fractions import Fraction

A = pickle.load(open('my-star.pkl', 'rb'))
B = pickle.load(open('my-circ.pkl', 'rb'))
EV = list(range(26, 201, 2))
print('X° > X* at', sum(1 for m in EV if B['X'][m] > A['X'][m]), 'of', len(EV), 'even sizes 26..200; X equal at 18..24:', all(A['X'][m] == B['X'][m] for m in range(18, 25, 2)))
db = [r for r in range(19, 200, 2) if A['b'][r] != B['b'][r]]
do = [r for r in range(15, 200, 2) if A['os'][r] != B['os'][r]]
dn = [r for r in range(1, 200, 2) if A['NUo'][r] != B['NUo'][r]]
print('b(r) differs at the odd r:', db[0], 'to', db[-1], 'every one:', db == list(range(27, 200, 2)), '; os(r) differs at', do[0], 'to', do[-1], 'every one:', do == list(range(31, 200, 2)), '; NU differs at', dn)
print('largest row the same in both statements at the even sizes:', [m for m in range(18, 201, 2) if A['at'][m] == B['at'][m]][:12], '...; count', sum(1 for m in range(18, 201, 2) if A['at'][m] == B['at'][m]))
for nm, P in (('star', A), ('circ', B)):
    r = 199
    print(nm, 'at 199: b/M = %.8f os/M = %.8f; at 23: b/M = %.8f os/M = %.8f; at 25: %.8f %.8f' % (
        P['b'][r] / M(r), P['os'][r] / M(r), P['b'][23] / M(23), P['os'][23] / M(23), P['b'][25] / M(25), P['os'][25] / M(25)))
    # rows of 200 and 150: the largest few, with their parts as shares of Z(m)
    rows = {}
    with gzip.open('my-rows-%s.tsv.gz' % nm, 'rt') as f:
        for l in f:
            c = l.rstrip('\n').split('\t')
            m = int(c[0])
            if m in (150, 200):
                rows.setdefault(m, []).append(c)
    for m in (150, 200):
        top = sorted(rows[m], key=lambda c: -int(c[8]))[:4]
        zm = Z(m)
        for c in top:
            E, II, III, N, num = (int(c[i]) for i in (4, 5, 6, 7, 8))
            print('   %s m %d row (%s) by %s: NP/Z %.6f E/Z %.6f S/Z %.6f III/Z %.6f number/Z %.6f share up %s' % (nm, m, c[1], c[3], N / zm, E / zm, II / zm, III / zm, num / zm, fmt5(share_up(zm + num, m))))
    # the quotient that the next sizes take from the top row: 4 Z(m-4)/Z(m) and so on
    print('   4*Z(196)/Z(200) = %.6f; 484*Z(188)/Z(200) = %.6f; b(10)^2*Z(180)/Z(200) = %.6f' % (4 * Z(196) / Z(200), 484 * Z(188) / Z(200), 292 ** 2 * Z(180) / Z(200)))
print('largest X / Z - 1 at 200: %.6f; sqrt(pi/2) - 1 = %.6f' % (largestX(200) / Z(200) - 1, (3.141592653589793 / 2) ** 0.5 - 1))
