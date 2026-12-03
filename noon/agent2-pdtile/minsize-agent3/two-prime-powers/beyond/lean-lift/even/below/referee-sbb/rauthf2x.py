# Referee, second look: F2(m) of the author's NEW program (sbfive.py, exact integers; imported read-only) against my exact
# integers at every even m from 10 to 100.
import sys
from fractions import Fraction as Fr
sys.dont_write_bytecode = True
sys.path.insert(0, '../sb')
import sbfive
import rlib as L
sbfive.fill_two(100)
n = 0
for m in range(10, 101, 2):
    a, alist = sbfive.F2TAB[m]
    mine, mlist = L.F2(m)
    assert isinstance(a, Fr) and a == mine, ('F2 differs', m)
    assert (a * 2 ** m).denominator == 1
    assert a == L.c(m - 9) / 128
    assert tuple(sorted(map(tuple, alist))) == tuple(sorted(map(tuple, mlist))), (m, alist, mlist)
    n += 1
print('even sizes from 10 to 100 compared: %d; the author\'s F2(m) (exact fraction of its new program) equals my exact F2(m), equals c_(m-9)/128, an integer over 2^m, and stands at the same two lists, at every one (asserted)' % n)
print('2^m F2(m) at 10, 12, 14, 20, 40, 100 by my program:', [int(L.F2(m)[0] * 2 ** m) for m in (10, 12, 14, 20, 40, 100)])
