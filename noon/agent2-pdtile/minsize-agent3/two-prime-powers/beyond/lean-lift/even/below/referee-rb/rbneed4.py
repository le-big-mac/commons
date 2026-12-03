# second look, point 3 (e): which numbers beyond T24's "Given" the rows of an even total take (Statement 4 as rb24.py
# writes it), m = 26, ..., 38, by kind of row; a missing number is recorded and replaced by 2 (no bound is formed)
import rb24 as R
from rblib import splits

need = set()


class D(dict):
    def __init__(self, name, base):
        dict.__init__(self, base)
        self.name = name

    def __missing__(self, k):
        need.add((self.name, k))
        return 2


R.Bv = D('b', R.Bv)
R.NPv = D('NP', R.NPv)
R.NUo = D('NU(odd)', R.NUo)
R.OSv = D('os', R.OSv)
for m in range(26, 40, 2):
    kinds = {}
    for s in splits(m):
        need.clear()
        e = R.row(s, 0, useD=True, use6pp=True)
        kind = e[5]
        kinds.setdefault(kind, [0, set()])
        kinds[kind][0] += 1
        kinds[kind][1] |= set(need)
    print("m = %d (NP(%d) in every row):" % (m, m))
    for kind in sorted(kinds):
        nd = kinds[kind][1]

        def fmt(name):
            ks = sorted(k for (n_, k) in nd if n_ == name)
            return '%s of %s' % (name, ks) if ks else ''
        print("   %-52s %3d rows; beyond the Given: %s" % (kind, kinds[kind][0], '; '.join(x for x in (fmt('b'), fmt('os'), fmt('NP'), fmt('NU(odd)')) if x) or 'nothing'))
