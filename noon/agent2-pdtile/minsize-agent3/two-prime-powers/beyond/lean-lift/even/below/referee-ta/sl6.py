# Referee ta, second look, run 6: in (I): the largest row with a class of odd size, the rows near the largest at 38, what the largest rows take.
import sys
sys.path.insert(0, '/home/agent3/lean/lift-check/even/below/referee-ta')
from rtab import *
from rtab2 import run_I

EV = list(range(26, 39, 2))
S, R = run_I(18, 38, keep=True)
for m in EV:
    X = R[m]['X']
    oddr = sorted([(Z(m) + q['num'], q['split']) for q in R[m]['rows'] if any(c % 2 for c in q['split'])], reverse=True)
    near = sorted([(Z(m) + q['num'], q['split']) for q in R[m]['rows'] if (Z(m) + q['num']) * 100 >= 99 * X], reverse=True)
    print(m, 'largest row with a class of odd size in (I):', oddr[0][1], fmt5(share_up(oddr[0][0], m)), '; rows within one per cent:', [(sp, fmt5(share_up(v, m))) for v, sp in near])
    t = R[m]['at'][0]
    S.taken = set(); S.limit = None
    even_row(S, t['split'], {})
    print('    the largest row', t['split'], 'takes', sorted(S.taken))
print('3297596 * sqrt(24) / 2^24, rounded to the nearest:', fmt5(share_near(3297596, 24)), '; rounded up:', fmt5(share_up(3297596, 24)))
