"""D6: the row (13,2) on a modulus divisible by 27: C_13 = T13's multiset with 1260, in one class modulo 9 and with its
split (11,1,1) at level 3; the two other elements equal.  Then every bad signing of C_13 with opposite signs on the pair
is bad at some d divisible by 9: III = 2*1260.   D7: the same with the pair in the class of another element modulo 13."""
from collections import Counter
from refcount import Eng, analyse
from rows26 import ROWS
eng = Eng(15, 9)
def crt(rs, ms):
    n = 1
    for m in ms: n *= m
    x = 0
    for r, m in zip(rs, ms): Mq = n // m; x += r * Mq * pow(Mq, -1, m)
    return x % n
T13 = [0, 11935, 8855, 13146, 12432, 11718, 11004, 6000, 10005, 14010, 3000, 7005, 11010]
big = {p: Counter(x % p for x in T13).most_common(1)[0][0] for p in (5, 7, 11)}
ms = (27, 5, 7, 11, 13)
C = [crt((9 * (x % 3), x % 5, x % 7, x % 11, x % 13), ms) for x in T13]
e13 = Eng(13, 3); bad13 = None
for d, v in e13.allbad(C, 135135).items(): bad13 = v if bad13 is None else (bad13 | v)
print('the class of thirteen alone: bad signings', 2 * int(bad13.sum()))
for name, r13, pairres in (('pair equal, in the class of the first element modulo 13', T13[0] % 13, (1, 1)), ('pair equal, in the class of the last element modulo 13', T13[-1] % 13, (1, 1)), ('pair apart modulo 9', T13[0] % 13, (1, 4)), ('pair apart modulo 27 only', T13[0] % 13, (1, 10))):
    u = [crt((r3, big[5], big[7], big[11], r13), ms) for r3 in pairres]; B = C + u
    sp, N, II, III, tot, ok, bv = analyse(eng, B, 135135); row = ROWS[sp]
    print('D6', name, '| split', sp, '| N', N, 'II', II, 'III', III, 'total', tot, '| row', row[:4], '| within:', N <= row[0] and II <= row[1] and III <= row[2] and tot <= row[3], '| Lemma T first case', ok)
    print('    multiset:', B, 'on Z_135135')
