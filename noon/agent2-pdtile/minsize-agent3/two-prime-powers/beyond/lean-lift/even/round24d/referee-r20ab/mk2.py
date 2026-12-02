# more test multisets of mine: pairs that are congruent modulo 7 but are not pairs of equal elements
import sys
sys.path.insert(0, '.')
from cnt24 import crt
R = {
 'a1': (72, 20, 1, 5), 'a2': (72, 22, 1, 5), 'a3': (153, 3, 5, 7), 'a4': (153, 3, 5, 7), 'a5': (234, 3, 3, 2), 'a6': (234, 3, 3, 2),
 'b1': (219, 0, 1, 8), 'b2': (219, 10, 0, 4), 'b3': (219, 5, 1, 8), 'b4': (219, 15, 0, 4), 'b5': (174, 2, 2, 3), 'b6': (174, 7, 2, 3), 'b7': (48, 12, 2, 9), 'b8': (48, 17, 2, 9),
 'c1': (87, 20, 6, 10), 'c2': (87, 22, 6, 10), 'c3': (195, 4, 6, 1), 'c4': (195, 4, 6, 1), 'c5': (141, 4, 5, 6), 'c6': (141, 4, 5, 6),
 'p1': (142, 1, 4, 0), 'p2': (142, 1, 4, 0), 'q1': (236, 1, 4, 0), 'q2': (236, 1, 4, 0)}
names = list(R)
def build(label, m7=None, m25=None, m11=None, m243=None):
    els = []
    for k in names:
        r243, r25, r7, r11 = R[k]
        if m243 and k in m243: r243 = m243[k]
        if m25 and k in m25: r25 = m25[k]
        if m11 and k in m11: r11 = m11[k]
        if m7 and k in m7: r7 = m7[k]
        x, n = crt({243: r243, 25: r25, 7: r7, 11: r11})
        els.append(x)
    return f"{label} | {n} | {' '.join(str(x) for x in els)}"
F1 = dict(b1=0, b3=0, b2=1, b4=1, b5=2, b6=2, b7=3, b8=3, a1=4, a2=4, a3=5, a4=5, a5=6, a6=6, c1=4, c2=4, c3=5, c4=5, c5=6, c6=6)
def withp(base, p, q):
    d = dict(base); d['p1'], d['p2'] = p; d['q1'], d['q2'] = q; return d
out = []
out.append(build('X7c, P unequal at 11 only (0, 5): P at 0, P\' at 1 mod 7', withp(F1, (0, 0), (1, 1)), m11=dict(p2=5)))
out.append(build('X7c, P and P\' unequal at 11 only: P at 0, P\' at 1 mod 7', withp(F1, (0, 0), (1, 1)), m11=dict(p2=5, q2=7)))
out.append(build('X7c, P unequal at 25 only (1, 6): P at 0, P\' at 1 mod 7', withp(F1, (0, 0), (1, 1)), m25=dict(p2=6)))
out.append(build('X7c, P unequal at 243 only (142, 223): P at 0, P\' at 1 mod 7', withp(F1, (0, 0), (1, 1)), m243=dict(p2=223)))
out.append(build('X7c, P unequal at 81 (142, 169): P at 0, P\' at 1 mod 7', withp(F1, (0, 0), (1, 1)), m243=dict(p2=169)))
out.append(build('X7b (6,4,4,4,2,2,2), P unequal at 11 only: P, P\' at 0', withp(F1, (0, 0), (0, 0)), m11=dict(p2=5)))
out.append(build('record, P unequal at 11 only (0, 5)', m11=dict(p2=5)))
out.append(build('record, P unequal at 25 only (1, 6)', m25=dict(p2=6)))
out.append(build('record, P unequal at 243 only (142, 223)', m243=dict(p2=223)))
out.append(build('record, P and P\' with the 11-residues crossed (p2, q2 at 5)', m11=dict(p2=5, q2=5)))
open('in-extra.txt', 'w').write('\n'.join(out) + '\n')
print(len(out), 'multisets written')
