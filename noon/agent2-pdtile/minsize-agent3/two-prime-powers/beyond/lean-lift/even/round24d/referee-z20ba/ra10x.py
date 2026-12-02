# ra10x.py -- referee z20ba: what the PROOF of Statement 4 gives beyond its clause (ii), asserted on top of the checks of ra10.py:
#   (a) in each of the two groups (1^5) the five elements are congruent modulo m           ((*2): b = b_0 modulo e'')
#   (b) the five pairs of (2,2,2,2,2) have the same two residues modulo m (as multisets)   (equal slices, one sign, Fact Q)
#   (c) the four single elements are congruent modulo m                                    ((*2))
# usage: ra10x.py main|dense|s seed count tmax
import sys
import ra10
from ra10 import classes_mod, structure
orig = ra10.check_ii
cnt = {'a': 0, 'b': 0, 'c': 0}
def check_x(n, U, Didx, sg, k, m, ilev=1):
    ok, what = orig(n, U, Didx, sg, k, m, ilev)
    if not ok: return ok, what
    st = structure(U, Didx, k)
    if st[0] == 'a':
        for g in classes_mod(U, Didx, 5**(k-1)).values():
            if len(set(U[t] % m for t in g)) != 1: return False, 'EXTRA (a): the five not congruent modulo m'
    elif st[0] == 'b':
        prs = [tuple(sorted(U[t] % m for t in g)) for g in classes_mod(U, Didx, 5**k).values()]
        if len(set(prs)) != 1: return False, 'EXTRA (b): the pairs have different residues modulo m'
    else:
        six, singles = st[1]
        if len(set(U[t] % m for t in singles)) != 1: return False, 'EXTRA (c): the single elements not congruent modulo m'
    cnt[st[0]] += 1
    return ok, what
ra10.check_ii = check_x
which = sys.argv[1]
if which == 'dense':
    import ra10d; ra10.gen = ra10d.gen_dense
elif which == 's':
    import ra10s; ra10.gen = ra10s.gen_s
ra10.run(int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]), False)
print('extra congruences held at pairs (signing, divisor) with (ii), by structure:', cnt)
