# refsingle.py -- referee: single rows far out, exact, in the form of the estimate and the least number by the rules
import sys
import refrows as rr
from reflib import M
rows_odd = lambda m: [(m - 202, 190, 12), (m - 2, 1, 1), (m - 4, 3, 1), (m - 7, 6, 1), (m - 201, 201), (m,),
                      (2 * ((m - 5) // 6) + (m - 5) - 6 * ((m - 5) // 6), 0, 0)]
for m in [int(t) for t in sys.argv[1:]]:
    Mm = M(m)
    if m % 2:
        z = 2 * ((m - 5) // 6)            # even, 3z <= m
        y = m - 5 - z
        rows = [(m - 202, 190, 12), (m - 202, 200, 2), (m - 201, 192, 9), (y, z, 5), (m - 2, 1, 1), (m - 4, 3, 1),
                (m - 7, 6, 1), (m - 201, 201), (m,)]
    else:
        rows = [(m - 206, 201, 5), (m - 203, 201, 2), (m - 201, 199, 2), (m - 202, 191, 11), (m - 202, 101, 101),
                (m - 226, 201, 25), (m - 208, 201, 7), (m - 2, 1, 1), (m - 202, 202), (m - 201, 201), (m,)]
    for sp in rows:
        sp = tuple(sorted(sp, reverse=True))
        assert sum(sp) == m
        r = rr.even_row(sp) if m % 2 == 0 else rr.odd_row(sp)
        name, form, least = r[0], r[1], r[2]
        assert form * 10 ** 6 <= rr.C6[name] * Mm
        line = 'm = %d  %-22s %-5s constant %.6f  form %.6f  least %.6f' % (
            m, sp, name, rr.C6[name] / 1e6, (form * 10 ** 9 // Mm) / 1e9, (least * 10 ** 9 // Mm) / 1e9)
        if m % 2:
            assert r[4] * 10 ** 6 <= rr.C6[r[3]] * Mm and 20 * r[4] <= 11 * Mm
            line += '  (O6) %-5s %.6f' % (r[3], (r[4] * 10 ** 9 // Mm) / 1e9)
        print(line); sys.stdout.flush()
