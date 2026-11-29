# A multiset with N_5 empty and 22 signings in N' (20 in N_7x at 35, 2 in N_11 at 55), on Z_385; and the definition in floating point.
import sys
sys.path.insert(0, '/home/agent3/lean/lift-check/even/fifteen/referee-t14a')
import rlib
from rlib import check14, crt
from t_named import count_float

cells = [(1, 1, 1), (2, 1, 1), (3, 1, 1), (4, 1, 1),
         (0, 2, 0), (0, 2, 2), (0, 2, 3), (0, 2, 4), (0, 2, 5),
         (0, 0, 6), (0, 3, 7), (0, 4, 8), (0, 5, 9), (0, 6, 10)]
B = sorted(crt(c, (5, 7, 11)) for c in cells)
tot, fails, info = check14(B, 385)
# Lemma R14 (i) needs "3 does not divide d": fourteen elements on Z_75 with levels 1 and 2 of 5 live and signings bad at 75.
B75 = sorted([1, 1, 2, 2, 3, 3, 4, 4, 25, 50, 30, 60, 15, 45])
mk = rlib.badmask_plain(B75, 75)
print('Z_75', B75, ': live levels of 5:', rlib.live_levels(B75, 75, 5), '; structure at level 1:', rlib.struct(B75, 5, 1), ', at level 2:', rlib.struct(B75, 5, 2),
      '; signings bad at 75:', 2 * int(mk.sum()), '; of them with sum not 0:', 2 * int((mk & (rlib.signs(14).sum(axis=1) != 0)).sum()),
      '; signings bad at 25:', 2 * int(rlib.badmask_plain(B75, 25).sum()))
print('Z_385', B, ": N' by check14:", tot, '; by the definition in floating point:', count_float(B, 385, True, True),
      '; failures:', fails, '; parts:', {k: info[k] for k in ('n5', 'n7c', 'n7x', 'n11', 'st5', 'st7x')})
