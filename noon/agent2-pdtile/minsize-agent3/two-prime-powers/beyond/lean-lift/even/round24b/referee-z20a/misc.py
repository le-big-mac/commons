# Referee z20a: small counts.  (1) Fact 8 (b) against (a) modulo 2835.  (2) 72 signings of the kind 5 for the first splits (12,6,2) and (10,8,2)
# (built on Z_75, the pattern of Proposition 4; the values were written here before the run: E + 72).  (3) The signings of Fact 8 (d) that are bad
# at no power of 3 need ONE class of six only: eighteen elements, (d) without two of its six elements 101 (sizes (6,4,4,4) modulo 5).
import numpy as np
import zdef, parts
from gen import crt
from ii_mine import E as Ek
rng = np.random.default_rng(7)
A = [1717, 5654, 5654, 5879, 5879, 7503, 7503, 9020, 9420, 9550, 10203, 10203, 10360, 10507, 11980, 12127, 12422, 12790, 12822, 13462]
Bm = [209, 209, 515, 640, 787, 915, 1045, 1082, 1450, 1482, 1698, 1698, 1717, 1833, 1833, 1855, 2002, 2122, 2819, 2819]
print("(1) Fact 8 (a) modulo 2835, sorted, equals (b):", sorted(x % 2835 for x in A) == sorted(Bm))
D = [0, 5, 10, 15]; D2 = [1, 6, 11, 16]
c1262 = [crt([0, r], [3, 25]) for r in D + D2 + [2, 2, 2, 2]] + [crt([1, r], [3, 25]) for r in [20, 21, 3, 3, 3, 3]] + [crt([2, r], [3, 25]) for r in [20, 21]]
c1082 = [crt([0, r], [3, 25]) for r in D + D2] + [crt([1, r], [3, 25]) for r in [20, 21, 2, 2, 2, 2, 3, 3, 3, 3]] + [crt([2, r], [3, 25]) for r in [20, 21]]
for name, C, k in (("(12,6,2)", c1262, (12, 6, 2)), ("(10,8,2)", c1082, (10, 8, 2))):
    P = zdef.zparts(C, 75, rng, floatcheck=True); res = parts.parts3(C, 75, P)
    exp = Ek(k) + 72
    print("(2) %s on Z_75: %s; classes modulo 5: %s; expected before the run %d, found |Z(C)| = %d; %s" % (
        name, sorted(C), sorted([sum(1 for b in C if b % 5 == c) for c in range(5)], reverse=True), exp, int(P['Z'].sum()), parts.line3(res)))
    assert int(P['Z'].sum()) == exp and len(res['Y5']) == 72
Dm = [10, 25, 27, 27, 27, 27, 55, 101, 101, 101, 101, 101, 101, 145, 153, 153, 153, 153, 175, 190]
D18 = list(Dm); D18.remove(101); D18.remove(101)
line, P = zdef.report("(3) Fact 8 (d) without two of the elements 101", D18, 225, rng, floatcheck=True)
print(line, "; classes modulo 5:", sorted([sum(1 for b in D18 if b % 5 == c) for c in range(5)], reverse=True))
