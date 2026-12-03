# Referee's grid: tau(m) in exact fractions for every even m from 10 to M; tau non-increasing (asserted);
# where tau(m) <= 0.035 c_m fails; the least m0 with tau(m0) <= 0.0034766.
import sys
from fractions import Fraction as Fr
import rlib as L
M = int(sys.argv[1])
prev, fails, first_ok = None, [], None
vals = {}
for m in range(10, M + 1, 2):
    t, terms = L.tau(m)
    if prev is not None:
        assert t <= prev, ('tau increases at', m)
    prev = t
    ok = t <= Fr(7, 200) * L.c(m)
    if not ok:
        fails.append(m)
    if first_ok is None and t <= Fr(34766, 10 ** 7):
        first_ok = m
    vals[m] = t
    if m % 200 == 0 or m in (34, 56, 100, 2000, 2416, 2418, 2420, 2422):
        print('m = %5d  tau = %.7f  tau/c_m = %.6f  tau <= 0.035 c_m: %s' % (m, float(t), float(t / L.c(m)), ok))
        sys.stdout.flush()
print('tau non-increasing for every even m from 10 to %d: asserted' % M)
print('least even m with tau(m) <= 0.0034766:', first_ok)
print('even m with tau(m) > 0.035 c_m:', [m for m in fails if m <= 40], '... and from 34 on:', [m for m in fails if m >= 34][:12],
      'number of them from 34 on:', len([m for m in fails if m >= 34]))
ok_run_end = None
for m in range(34, M + 1, 2):
    if m in fails:
        break
    ok_run_end = m
print('tau(m) <= 0.035 c_m for every even m from 34 to', ok_run_end)
big = max(range(34, (ok_run_end or 34) + 1, 2), key=lambda m: vals[m] / L.c(m))
print('largest tau/c_m on 34..%s: %.6f at m = %d' % (ok_run_end, float(vals[big] / L.c(big)), big))
