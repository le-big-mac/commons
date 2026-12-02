import sys
sys.path.insert(0, '.')
from cnt24 import crt
R = {
 'a1': (72, 20, 1, 5), 'a2': (72, 22, 1, 5), 'a3': (153, 3, 5, 7), 'a4': (153, 3, 5, 7), 'a5': (234, 3, 3, 2), 'a6': (234, 3, 3, 2),
 'b1': (219, 0, 1, 8), 'b2': (219, 10, 0, 4), 'b3': (219, 5, 1, 8), 'b4': (219, 15, 0, 4), 'b5': (174, 2, 2, 3), 'b6': (174, 7, 2, 3), 'b7': (48, 12, 2, 9), 'b8': (48, 17, 2, 9),
 'c1': (87, 20, 6, 10), 'c2': (87, 22, 6, 10), 'c3': (195, 4, 6, 1), 'c4': (195, 4, 6, 1), 'c5': (141, 4, 5, 6), 'c6': (141, 4, 5, 6),
 'p1': (142, 1, 4, 0), 'p2': (142, 1, 4, 0), 'q1': (236, 1, 4, 0), 'q2': (236, 1, 4, 0)}
names = list(R)
F1 = dict(b1=0, b3=0, b2=1, b4=1, b5=2, b6=2, b7=3, b8=3, a1=4, a2=4, a3=5, a4=5, a5=6, a6=6, c1=4, c2=4, c3=5, c4=5, c5=6, c6=6)
def b49(label, m7, t):
    els = []
    for k in names:
        x, n = crt({243: R[k][0], 25: R[k][1], 49: m7[k] + 7 * t.get(k, 0)})
        els.append(x)
    return f"{label} | {n} | {' '.join(str(x) for x in els)}"
out = []
m = dict(F1); m.update(p1=4, p2=4, q1=4, q2=4)
out.append(b49('two live levels of 7: B (8,4,4,2,2,2,2) at level 1, its class of eight (2,1,1,1,1,1,1) at level 2; pairs congruent modulo 7, not 49', m, dict(c1=1, c2=2, p1=3, p2=4, q1=5, q2=6)))
out.append(b49('the same with the pairs whole modulo 49 (class of eight (2,2,2,2) at level 2)', m, dict(c1=1, c2=1, p1=2, p2=2, q1=3, q2=3)))
m = dict(F1); m.update(p1=0, p2=0, q1=1, q2=1)
out.append(b49('X7c on Z_297675, level 1: pairs congruent modulo 7, not 49', m, dict(p2=1, q2=2)))
out.append("copy A's V11 (P' and a class of two of C exchange residues modulo 11) | 467775 | 45826 45826 117603 117603 123045 144075 167160 185604 185604 210579 210579 237630 254022 257895 260715 261378 261378 284727 303312 378282 388872 396867 414551 414551")
open('in-three.txt', 'w').write('\n'.join(out) + '\n')
print(len(out), 'multisets written')
