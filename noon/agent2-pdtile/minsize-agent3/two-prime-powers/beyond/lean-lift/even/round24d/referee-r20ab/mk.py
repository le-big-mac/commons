# builds my own test multisets from the record's residues (modulo 243, 25, 7, 11), by the Chinese remainder theorem
import sys
sys.path.insert(0, '.')
from cnt24 import crt
# name: (m243, m25, m7, m11)
R = {
 'a1': (72, 20, 1, 5), 'a2': (72, 22, 1, 5), 'a3': (153, 3, 5, 7), 'a4': (153, 3, 5, 7), 'a5': (234, 3, 3, 2), 'a6': (234, 3, 3, 2),
 'b1': (219, 0, 1, 8), 'b2': (219, 10, 0, 4), 'b3': (219, 5, 1, 8), 'b4': (219, 15, 0, 4), 'b5': (174, 2, 2, 3), 'b6': (174, 7, 2, 3), 'b7': (48, 12, 2, 9), 'b8': (48, 17, 2, 9),
 'c1': (87, 20, 6, 10), 'c2': (87, 22, 6, 10), 'c3': (195, 4, 6, 1), 'c4': (195, 4, 6, 1), 'c5': (141, 4, 5, 6), 'c6': (141, 4, 5, 6),
 'p1': (142, 1, 4, 0), 'p2': (142, 1, 4, 0), 'q1': (236, 1, 4, 0), 'q2': (236, 1, 4, 0)}
names = list(R)
def build(label, m7=None, m25=None, m11=None, m49=None, use11=True):
    els = []
    for k in names:
        r243, r25, r7, r11 = R[k]
        if m25 and k in m25: r25 = m25[k]
        if m11 and k in m11: r11 = m11[k]
        if m49 is not None:
            res = {243: r243, 25: r25, 49: m49[k]}
        else:
            if m7 and k in m7: r7 = m7[k]
            res = {243: r243, 25: r25, 7: r7}
            if use11: res[11] = r11
        x, n = crt(res)
        els.append(x)
    return f"{label} | {n} | {' '.join(str(x) for x in els)}"
out = []
out.append(build('rec-rebuilt'))
# FORM(1), list (4,4,4,2,2,2,2) of C
F1 = dict(b1=0, b3=0, b2=1, b4=1, b5=2, b6=2, b7=3, b8=3, a1=4, a2=4, a3=5, a4=5, a5=6, a6=6, c1=4, c2=4, c3=5, c4=5, c5=6, c6=6)
def withp(base, p, q):
    d = dict(base); d['p1'], d['p2'] = p; d['q1'], d['q2'] = q; return d
out.append(build('X7c mine: C (4,4,4,2,2,2,2), P at 0, P\' at 1: B (4,4,4,4,4,2,2)', withp(F1, (0, 0), (1, 1))))
out.append(build('X7c mine: P at 2, P\' at 3', withp(F1, (2, 2), (3, 3))))
F1b = dict(b1=0, b2=0, b3=1, b4=1, b5=2, b7=2, b6=3, b8=3, a1=4, a3=4, a2=5, a5=5, a4=6, a6=6, c1=4, c3=4, c2=5, c5=5, c4=6, c6=6)
out.append(build('X7c mine, other pairing: P at 2, P\' at 3', withp(F1b, (2, 2), (3, 3))))
out.append(build('P7 other side: P split 0|1, P\' split 0|1', withp(F1, (0, 1), (0, 1))))
out.append(build('P7 other side: P split 0|1, P\' at 2', withp(F1, (0, 1), (2, 2))))
out.append(build('P7 other side: P split 0|4, P\' at 1', withp(F1, (0, 4), (1, 1))))
out.append(build('X7b (6,4,4,4,2,2,2): P, P\' at 0', withp(F1, (0, 0), (0, 0))))
out.append(build('X7b (8,4,4,2,2,2,2): P, P\' at 4', withp(F1, (4, 4), (4, 4))))
out.append(build('X7b (6,6,4,2,2,2,2): P at 4, P\' at 5', withp(F1, (4, 4), (5, 5))))
out.append(build('X7a (6,4,4,4,4,2,0)?: P at 0, P\' at 4', withp(F1, (0, 0), (4, 4))))
# FORM(1), list (4,4,3,3,2,2,2) of C
F2 = dict(b1=0, b3=0, b2=1, b4=1, b5=2, b6=2, b7=3, b8=4, a1=3, c1=3, a2=4, c2=4, a3=5, a4=5, c3=5, c4=5, a5=6, a6=6, c5=6, c6=6)
out.append(build('X7a C (4,4,3,3,2,2,2): P at 0, P\' at 1', withp(F2, (0, 0), (1, 1))))
out.append(build('X7a C (4,4,3,3,2,2,2): P at 3, P\' at 4', withp(F2, (3, 3), (4, 4))))
out.append(build('X7a C (4,4,3,3,2,2,2): P at 2, P\' at 2', withp(F2, (2, 2), (2, 2))))
# level 2 of 7 on Z_297675: shape (A) at level 2 (C in one class modulo 7), and shape (B)
A2 = {k: 7 * v for k, v in F1.items()}
out.append(build('level 2 shape (A): P at 0, P\' at 7 mod 49', m49=withp(A2, (0, 0), (7, 7))))
out.append(build('level 2 shape (A): P split 0|7 mod 49 (one class mod 7), P\' split 0|7', m49=withp(A2, (0, 7), (0, 7))))
out.append(build('level 2 shape (A): P split 0|7, P\' at 14', m49=withp(A2, (0, 7), (14, 14))))
SB = dict(b1=0, b2=7, b3=14, b4=21, b5=28, b6=35, b7=42, b8=1, a1=8, c1=8, a2=15, c2=15, a3=22, c3=22, a4=29, c4=29, a5=36, c5=36, a6=43, c6=43)
out.append(build('level 2 shape (B): P at 0, P\' at 1 mod 49', m49=withp(SB, (0, 0), (1, 1))))
out.append(build('level 2 shape (B): P split 0|7 mod 49, P\' at 1', m49=withp(SB, (0, 7), (1, 1))))
out.append(build('level 2 shape (B): P at 8, P\' at 15 mod 49', m49=withp(SB, (8, 8), (15, 15))))
# the cases at 5 (record's residues otherwise)
out.append(build('case beta: P, P\' in class 0 with a1, c1; b1..b4 to class 1', m25=dict(p1=0, p2=0, q1=5, q2=5, b1=1, b2=11, b3=6, b4=16)))
out.append(build('case beta-prime: P in class 0 (six), P\' in class 1 (four)', m25=dict(p1=0, p2=0, q1=1, q2=1, b3=6, b4=16)))
out.append(build('case gamma (two fours): P in class 4 with c3,c4; P\' in class 1 with c5,c6', m25=dict(p1=4, p2=4, q1=1, q2=1, c5=1, c6=1)))
out.append(build('case gamma (two sixes): P in class 0, P\' in class 2; b1,b2 and b5,b6 to class 1', m25=dict(p1=0, p2=0, q1=2, q2=2, b1=1, b2=11, b5=6, b6=16)))
out.append(build('case delta-unequal: p2 to class 3, a3 to class 1', m25=dict(p2=3, a3=1)))
out.append(build('case delta-equal: p2, q2 to class 3; a3, a4 to class 1', m25=dict(p2=3, q2=3, a3=1, a4=1)))
out.append(build('case delta-equal over the sixes: P, P\' each split 0|2; b1,b5 and b2,b6 to class 1', m25=dict(p1=0, p2=2, q1=0, q2=2, b1=1, b5=1, b2=11, b6=11)))
# the author's first A3 multiset (not mine), counted by my counter
out.append("author's A3 line 16 (not mine) | 467775 | 112095 318078 318078 390345 277725 167160 243072 319254 319254 76929 76929 237630 53547 127065 127728 127728 284727 303312 244632 263217 112651 112651 92576 92576")
open('in-mine.txt', 'w').write('\n'.join(out) + '\n')
print(len(out), 'multisets written')
