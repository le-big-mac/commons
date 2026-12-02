"""Referee r20bb: the three multisets of the author's t_hi11.py on Z_467775, built from that program's description and data
(the class of Z20's Fact 8 (a)), counted with my own counter; the four pieces of each."""
import time
from collections import Counter
import rfframe as F
t0 = time.time(); n = 467775
CZ = [1717, 5654, 5654, 5879, 5879, 7503, 7503, 9020, 9420, 9550, 10203, 10203, 10360, 10507, 11980, 12127, 12422, 12790, 12822, 13462]
miss = [w for w in range(5) if all(x % 5 != w for x in CZ)]; assert len(miss) == 1; miss = miss[0]
c7 = Counter(x % 7 for x in CZ); twos = sorted(w for w in c7 if c7[w] == 2); fours = sorted(w for w in c7 if c7[w] == 4)
assert len(twos) == 4 and len(fours) == 3
order = sorted(range(20), key=lambda i: CZ[i]); r11 = [None] * 20
for k, i in enumerate(order): r11[i] = 1 + k // 2
mods = [243, 25, 7, 11]
for name, a7, b7, author in (('both pairs on one class of two of C modulo 7', twos[0], twos[0], (501578, 7458, 127400, 30800)),
                             ('the pairs on two classes of two of C modulo 7', twos[0], twos[1], (501450, 7202, 127400, 30928)),
                             ('both pairs on one class of four of C modulo 7', fours[0], fours[0], (501418, 7426, 127400, 30672))):
    C = [F.crt([3 * (x % 81), x % 25, x % 7, r11[i]], mods) for i, x in enumerate(CZ)]
    P = [F.crt([1, miss, a7, 0], mods)] * 2; Pp = [F.crt([2, miss + 5, b7, 0], mods)] * 2
    r = F.analyse(C, P, Pp, n)
    print(name + ': ' + F.line(r))
    mine = (r['out'], r['S'], r['W'], r['Np'])
    print('   mine (outside sum 0, S, W, N\') = %s; the author\'s output: %s; T = %d; %s; %.0f s' % (mine, author, r['T'], 'EQUAL' if mine == author and r['T'] == 335920 else 'DIFFERENT', time.time() - t0), flush=True)
