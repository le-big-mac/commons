# cover_check.py -- the cover of the heavy rows: at each size given, the families of l2lib.py stand for
# pairwise different first splits, and these are exactly the heavy first splits other than (m), (m-1,1);
# the kind of rule that even_row/odd_row finds for the split is the one that the family function is for;
# and the first splits that are not heavy are counted by the kind of rule and by the case of part (P3).
import sys
from l2lib import *

T = load('circ', maxsize=max(602, max(int(a) for a in sys.argv[1:])))
KIND = {'Eb': '2e', 'Ec': '2o', 'Ed': '3e', 'Ee': 'ac1', 'Ef': 'e2o', 'Eg': 'e2o',
        'Ob': 'O2', 'Oc': 'O3', 'Od1': 'O4', 'Od2': 'O4', 'Oe': 'O5'}
for a in sys.argv[1:]:
    m = int(a)
    fams = list(families_even() if m % 2 == 0 else families_odd())
    sps = {}
    for kind, par in fams:
        sp = fam_split(m, kind, par)
        assert sp not in sps, ('two families for one split', sp)
        sps[sp] = kind
        k = even_row(T, sp)[0] if m % 2 == 0 else odd_row(T, sp)[0]
        assert k == KIND[kind], (sp, kind, k)
        if kind in ('Ef', 'Od1'):
            assert sp[0] % 2 == (0 if kind == 'Ef' else 1)
        if kind in ('Eg', 'Od2'):
            assert sp[0] % 2 == (1 if kind == 'Eg' else 0)
    hv = set(); cases = {}
    n_all = 0
    for sp in splits(m):
        n_all += 1
        if heavy(sp):
            if len(sp) == 1 or (len(sp) == 2 and sp[1] == 1):
                continue
            hv.add(sp)
            continue
        # not heavy: the case of (P3)
        k = even_row(T, sp)[0] if m % 2 == 0 else odd_row(T, sp)[0]
        if k == 'e2o':
            x = [s for s in sp if s % 2 == 0][0]
            z = min(s for s in sp if s % 2 == 1)
            k = "(f')1" if 20 * z > m else ("(f')2a" if z <= x else "(f')2b")
            if k == "(f')2b":
                assert m >= 2020
        elif k == 'O4':
            z = min(s for s in sp if s % 2 == 0)
            k = "(O4') z <= m/4" if 4 * z <= m else "(O4') z > m/4"
        else:
            k = {'2e': "(b')", '2o': "(c')", '3e': "(d')", 'ac1': "(e')", 'O2': "(O2')", 'O3': "(O3')", 'O5': "(O5')"}[k]
        assert sp[0] > 200 and sp[0] * 3 >= m
        assert sum(sp[1:]) >= 201 and (len(sp) < 3 or sp[2] > 1 or sp[1] >= 200)
        cases[k] = cases.get(k, 0) + 1
    assert hv == set(sps), (len(hv), len(sps))
    print('m = %d: first splits %d; heavy other than (m), (m-1,1): %d = families %d, one family each, the kinds agree; not heavy: %d: %s'
          % (m, n_all, len(hv), len(fams), sum(cases.values()), ', '.join('%s %d' % (k, cases[k]) for k in sorted(cases))))
    assert n_all == 2 + len(hv) + sum(cases.values())
print('RESULT: cover of the heavy rows holds at the sizes', ' '.join(sys.argv[1:]))
