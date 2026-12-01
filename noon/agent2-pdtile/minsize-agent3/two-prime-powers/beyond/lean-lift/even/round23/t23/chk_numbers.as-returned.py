"""Role T23: the arithmetic of the text, asserted (every sum and product that the text states and that no other program
of this folder prints)."""
from math import comb
import tab23, tab22
C = comb
assert 2 * C(21, 11) == 705432 and 2 * C(19, 10) == 184756 and 2 * C(17, 9) == 48620
assert C(21, 11) == 352716 and C(19, 10) == 92378 and C(17, 9) == 24310 and C(11, 7) == 330 and C(11, 6) == 462
assert 2 * C(11, 7) + 6 * C(11, 6) == 3432 == 660 + 2772
assert 705432 + 184756 + 48620 == 938808 and 938808 + 3432 == 942240
assert 2 * C(13, 7) == 3432 and 2 * C(7, 5) + 6 * C(7, 4) == 252 and 2 * C(5, 4) + 6 * C(5, 3) == 70 and 2 * 1 + 6 * 3 == 20 and 3432 + 252 + 70 + 20 == 3774
assert 2 * C(11, 6) == 924 and 924 + 70 == 994 and 2 * C(7, 4) == 70 and 70 + 6 == 76 and 2 * C(5, 3) == 20 and 924 + 70 + 20 + 6 == 1020
assert 942240 + 3774 + 994 + 76 + 20 + 2 == 947106
assert 2 * 2 ** 10 == 2048 and 3684 + 2 == 3686 and 3684 + 996 + 2 == 4682 and 3774 + 946 == 4720 and 2 + 996 + 2 == 1000 and 10 * 3 ** 6 == 7290 and 2 ** 22 == 4194304
assert 3774 + 994 - 4 == 4764 and 942240 + 4764 + 76 + 20 == 947100
assert 938808 + 3774 + (1020 + 2) + 76 + 20 + 2 == 943702
assert 942240 + 2 + (994 + 2) + 76 + 20 + 2 == 943336 and 942240 + 3684 + (994 + 2) + 76 + 20 + 2 == 947018 and 942240 + 3774 + (944 + 2) + 76 + 20 == 947056
assert 947100 * 1 == 236775 * 4 and 8388608 == 2097152 * 4 == 2 ** 23
assert 2 * 15 * 4 ** 4 + 2 * 6 == 7692 and tab22.P5_22[(((6, 4, 4, 4, 4),), 0)] == 7692
# the crude part
assert tab23.N23 == 240278 == 184756 + 51032 + 3466 + 932 + 70 + 20 + 2 and 3466 + 932 + 70 + 20 + 2 == 4490
assert 145860 + 51032 + 4490 == 201382 and 705432 + 201382 == 906814 and 947100 - 906814 == 40286
assert 51032 + 4490 == 55522 and 3 * 512 + 330 + 92 + 8 + 2 == 1968 and 705432 + 55522 + 1968 == 762922
assert 184756 + 39018 + 4490 == 228264 and 705432 + 228264 == 933696 and tab22.C22 == 5400 == 3 * 512 + 3432 + 330 + 92 + 8 + 2 and 933696 + 5400 == 939096
assert 906814 + 35424 == 942238 and max(900650, 762922, 939096) == 939096
assert 2 * 3 ** 7 + 2 == 4376 and 6 * 3 ** 5 == 1458 and 2 * 10 * 3 ** 6 + 2 * 5 == 14590 and 6 * 6 * 3 ** 4 == 2916 and 2 ** 11 + 2 == 2050
assert 4448 // 2 == 2224 and (48620 + 2412) // 2 == 25516 and 12870 + 136 == 13006 and 330 // 2 == 165 and (3432 + 34) // 2 == 1733 and 924 + 8 == 932
assert {k: tab23.PK(k) for k in range(7, 12)} == {7: 2, 8: 0, 9: 6, 10: 2, 11: 20}
fu = {k: tab23.further7(*k) for k in tab23.T7_first}; assert max(fu.values()) == 1280 and sum(1 for v in fu.values() if v) == 9
# Proposition 3's numbers
f = lambda P, t=0: 942240 + 3774 * (11 in P) + 994 * (13 in P) + 76 * (17 in P) + 20 * (19 in P) - 4 * (11 in P and 13 in P) + 2 * (t and 11 not in P)
assert f({11, 13, 17}) == 947080 and f({11, 13, 19}) == 947024 and f({11, 17, 19}) == 946110 and f({13, 17, 19}) == 943330 and f({13, 17, 19}, 1) == 943332 and f(set()) == 942240 and f(set(), 1) == 942242 and f({11, 13, 17, 19}) == 947100 == f({11, 13, 17, 19}, 1)
# the rows: what rests on the values for eighteen, twenty, twenty-one
N = tab23.N23
assert N + 2 * 248462 == 737202 and N + 2 * 353410 == 947098 and N + 2 * 353411 > 947098
assert N + 2 * 219190 == 678658 and N + 2 * 345548 == 931374
assert N + 8 * 57604 == 701110 and N + 8 * 88352 <= 947098 < N + 8 * 88353 and N + 8 * 89204 == 953910 and N + 8 * 57898 == 703462
rows = {s: tab23.row(s) for s in tab23.SPLITS if s != (21, 1, 1)}
assert len(tab23.SPLITS) == 56 and len(rows) == 55 and max(sum(v) for v in rows.values()) == 900650 == sum(rows[(13, 5, 5)]) and sum(rows[(18, 3, 2)]) == 722046
def uses(change):
    """the rows whose number changes when one given number is changed"""
    saved = (dict(tab23.BAD), dict(tab23.NUP), dict(tab23.NU)); change(); out = sorted(s for s in rows if tab23.row(s) != rows[s])
    tab23.BAD.clear(); tab23.BAD.update(saved[0]); tab23.NUP.clear(); tab23.NUP.update(saved[1]); tab23.NU.clear(); tab23.NU.update(saved[2]); return out
def ch_nup20(): tab23.NUP[20] += 2; tab23.NU[20] += 2
print('rows that use the number for N\' of twenty elements:', uses(ch_nup20)); assert uses(ch_nup20) == sorted([(19, 3, 1), (17, 3, 3), (15, 5, 3), (13, 7, 3), (11, 9, 3)])
print('rows that use b(18):', uses(lambda: tab23.BAD.__setitem__(18, 57606))); assert uses(lambda: tab23.BAD.__setitem__(18, 57606)) == [(18, 3, 2), (18, 5)]
print('rows that use b(20):', uses(lambda: tab23.BAD.__setitem__(20, 219192))); assert uses(lambda: tab23.BAD.__setitem__(20, 219192)) == [(20, 3)]
print('rows that use b(21):', uses(lambda: tab23.BAD.__setitem__(21, 248464))); assert uses(lambda: tab23.BAD.__setitem__(21, 248464)) == [(21, 2)]
print('rows that use nu(21) = 62838:', uses(lambda: tab23.NU.__setitem__(21, 62840)))
print('rows that use a number for twenty-two elements: none (the dictionaries have no entry 22):', 22 not in tab23.NU and 22 not in tab23.NUP and 22 not in tab23.BAD)
assert 22 not in tab23.NU and 22 not in tab23.NUP and 22 not in tab23.BAD
print('all assertions hold')
