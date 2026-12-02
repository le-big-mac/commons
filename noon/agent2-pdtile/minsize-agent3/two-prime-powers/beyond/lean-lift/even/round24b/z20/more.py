"""Z20: two more built multisets under (H) (i = 1) on Z_6075 = Z_(243*25): the tree of test_c.py for the first splits
(10,6,4) and (12,4,4) with the pattern of Proposition 4 laid on it (the eight single elements of the two classes of six
in the largest class; m(F) m(F') = 4*6).  Expected before the run: the tree's value + 48, that is 31584 + 48 = 31632 and
31518 + 48 = 31566.  Exact (zcnt)."""
import zcnt
S = zcnt.Signings(20)
X = list(zip([0, 0, 9, 9, 18, 18, 3, 3, 6, 6], [5, 10, 15, 20, 6, 11, 16, 21, 2, 2]))
Y = list(zip([1, 1, 28, 28, 55, 55], [0, 1, 3, 3, 3, 3])); Zc = list(zip([2, 2, 2, 2], [0, 1, 2, 2]))
C12 = list(zip([0, 0, 27, 27, 54, 54, 9, 9, 9, 9, 18, 18], [5, 10, 15, 20, 6, 11, 16, 21, 2, 2, 2, 2]))
D4 = list(zip([1, 1, 1, 1], [0, 1, 3, 3])); D4b = list(zip([2, 2, 2, 2], [0, 1, 3, 3]))
for name, res, expect in (('row1064', X + Y + Zc, 31632), ('row1244', C12 + D4 + D4b, 31566)):
    C = [zcnt.crt(list(r), [243, 25]) for r in res]
    r = zcnt.analyse(C, 6075, S)
    print('%s on Z_6075: %s; classes modulo 5: %s; modulo 3: %s; expected before the run %d, found |Z(C)| = %d; Z3 = %d, Z0 = %d; by the least witness divisor: %s'
          % (name, sorted(C), sorted([sum(1 for x in C if x % 5 == q) for q in range(5)], reverse=True), sorted([sum(1 for x in C if x % 3 == q) for q in range(3)], reverse=True), expect, r['Z'], r['Z3'], r['Z0'], r['firstwit']))
    assert r['Z'] == expect
