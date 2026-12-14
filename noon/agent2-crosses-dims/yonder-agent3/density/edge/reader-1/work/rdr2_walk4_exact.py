# Reader, second look: the three-slice walk of width 4 again, now in fractions: is there a combination of rows (5),
# with shares that are not negative, that gives  (the mean of 63 L along the walk) >= 21  for EVERY table with (4), (5)?
# The shares come from the floating-point programme and are rounded to fractions; the identity is then tested exactly.
# usage: python -I -B rdr2_walk4_exact.py RESULT.json
import sys, os, json
sys.argv_keep = sys.argv[:]
from fractions import Fraction as Fr
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import io, contextlib
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    import rdr2_walk4 as m          # builds the rows and the variables (its own print-out is not shown again)
J = json.load(open(sys.argv[1]))
for wk in J["walks"]:
    if len(wk) != 3:
        continue
    for name, masks in (("as it stands", wk), ("read backwards", wk[::-1])):
        ksum, co, L = m.walk_row(masks)
        r = m.least([(ksum, co, L)], None)
        y = -np.asarray(r.ineqlin.marginals)
        nrow = len(m.rows)
        for den in (1, 2, 3, 6, 12, 24, 60, 120, 1000):
            ys = [(i, Fr(float(y[i])).limit_denominator(den)) for i in range(nrow) if y[i] > 1e-9]
            ys = [(i, f) for i, f in ys if f != 0]
            tot = {}
            for i, f in ys:
                for v, s in m.rows[i][0].items():
                    tot[v] = tot.get(v, 0) + f * s
            # needed, exactly:  sum_r y_r * co_r  =  - (1/L) * c      (then the table's numbers fall out)
            same = all(tot.get(v, 0) == -Fr(1, L) * co.get(v, 0) for v in set(tot) | set(co))
            if same:
                rhs = sum(f * m.rows[i][1] for i, f in ys)
                # rows:  sum_r y_r (co_r . g) >= sum_r y_r rhs_r  ->  -(1/L) c.g >= rhs  ->  (ksum - c.g)/L >= ksum/L + rhs
                print("walk %s (%s): exact identity with %d rows (5), shares with denominator up to %d, all >= 0: %s; so for every table the mean of 63 L along the walk is at least %s + %s = %s" % (
                    masks, name, len(ys), den, all(f >= 0 for i, f in ys), Fr(ksum, L), rhs, Fr(ksum, L) + rhs))
                print("   the shares:", sorted(set(str(f) for i, f in ys)), " the slices (cells (x, z)):", [[m.cells[i] for i in range(len(m.cells)) if mk >> i & 1] for mk in masks])
                break
        else:
            print("walk %s (%s): no exact identity from the rounded shares" % (masks, name))
