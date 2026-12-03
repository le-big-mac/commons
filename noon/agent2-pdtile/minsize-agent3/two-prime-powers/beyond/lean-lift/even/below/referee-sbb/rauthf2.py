# Referee: the author's F2 (its program sbfive.py, floating point times 1 + 1e-9; imported read-only, no file written there)
# against my exact F2(m) = the largest A1 A2 - B1 B2, for every even m from 10 to M.
import sys
from fractions import Fraction as Fr
sys.dont_write_bytecode = True
sys.path.insert(0, '../sb')
import sbfive
import rlib as L

M = int(sys.argv[1])
sbfive.fill_tables(M)
for m in range(10, M + 1, 2):
    assert sbfive.F5TAB[m][0] == L.F5(m)[0], ('F5 differs', m)
    assert sbfive.GHAT[m][0] == L.Ghat(m)[0], ('GHAT differs', m)
    for k in range(2, 9):
        assert sbfive.new_k(m, k)[0] == L.L4b(m, k), ('Lemma 4 (b) differs', m, k)
print('F5(m), GHAT(m) and the bound of Lemma 4 (b) for k = 2..8: the author\'s program and mine give the same exact numbers for every even m from 10 to %d (asserted)' % M)
sys.stdout.flush()
sbfive.fill_two(M)
lo, hi = None, None
for m in range(10, M + 1, 2):
    a = sbfive.F2TAB[m][0]
    mine, lists = L.F2(m)
    assert mine == L.c(m - 9) / 128, m
    assert a >= mine, ('the author\'s F2 is BELOW the exact one', m)
    q = float(a / mine - 1)
    lo = q if lo is None else min(lo, q)
    hi = q if hi is None else max(hi, q)
    al = sbfive.F2TAB[m][1]
    same = tuple(sorted([tuple(al[0]), tuple(al[1])])) == tuple(sorted([tuple(lists[0]), tuple(lists[1])]))
    if m in (10, 26, 40, 56, 100) or not same:
        print('m = %3d: author %.12e, exact %.12e, author/exact - 1 = %.3e, the same lists: %s (author %s)' % (m, float(a), float(mine), q, same, al))
print('for every even m from 10 to %d: the author\'s number is at least my exact F2(m) = c_(m-9)/128 (asserted); author/exact - 1 between %.3e and %.3e' % (M, lo, hi))
