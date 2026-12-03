# tbclean.py : (a) T24's table with T24's os: 61 of 61?  (b) the Rules alone from a first size on, b AND os by the rules from there
import tbrules as R
import tbrun as V
import tbmore_tab as TT

tab = TT.t24_rows()
T, _ = V.base(os_mode='t24')
rows, _ = R.form(T, 24, {'D': False, 'R6pp': False, 'O7': False})
mine = {sp: n for sp, n, _, _ in rows}
print('(a) with T24\'s os(3..21): my Rules numbers ((R6) alone, no rule D) equal T24\'s first numbers in',
      sum(1 for sp in tab if tab[sp][0] == mine[sp]), 'of', len(tab), 'rows')
rowsD, _ = R.form(T, 24, {'R6pp': False})
print('    with rule D on: equal in', sum(1 for sp, n, _, _ in rowsD if tab[sp][0] == n), 'rows')
rows6, _ = R.form(T, 24)
print('    with (R6\'\') too: rows that are smaller:', sorted((sp, n) for sp, n, _, _ in rows6 if n != mine[sp]))

print('(b) b and os by R\'s rules from a first size on (below it: T24\'s b; os: the smaller of T24\'s and the rule\'s)')
for first in (24, 18, 12):
    T, _ = V.base()
    vals = []
    for m in range(first, 25):
        rows, took = R.form(T, m)
        big = max(n for (_, n, _, _) in rows)
        if m % 2 == 0:
            T.b[m] = R.Z(m) + big
            vals.append((m, T.b[m]))
        else:
            T.b[m] = big
            T.os[m] = max(o for (_, _, o, _) in rows)   # the rule's number only, formed with the numbers as they now are
            assert T.os[m] <= T.b[m]
            vals.append((m, T.b[m], T.os[m]))
    res = V.recursion(T)
    X = [res[m]['X'] for m in range(26, 39, 2)]
    cl = [x * x * m < 4 ** m for x, m in zip(X, range(26, 39, 2))]
    print('  from', first, ':', vals)
    print('     X:', X)
    print('     closes:', cl, 'shares:', [V.share_up(x, m) for x, m in zip(X, range(26, 39, 2))])
    print('     b odd 25..37:', [res[m]['b'] for m in range(25, 39, 2)])
    ev = all(v % 2 == 0 for d in (T.b, T.NP, T.NUo, T.os) for k, v in d.items() if k <= 38)
    print('     all numbers even:', ev)
