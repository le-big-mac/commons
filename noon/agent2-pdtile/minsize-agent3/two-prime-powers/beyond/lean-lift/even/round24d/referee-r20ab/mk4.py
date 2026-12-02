# Second look: multisets of my own for Lemma SP (iii): under the list (6,6,4,4,4), outside case delta=, with signings of S of tau = 0
# and a signing of Exc(A) that has opposite signs on P (U22's kind 17: one sign on sixteen elements, the other on six).
# Z_1785 = Z_(3*5*7*17): the six (S6) are 0 modulo 17 and 1..6 modulo 7; the sixteen (S16) are 0 modulo 7 and 1..16 modulo 17.
# P = {p1 in S6, p2 in S16}; P' has P's residues modulo 7 and 17, crossed or not.
import sys
sys.path.insert(0, '/home/agent3/lean/lift-check/even/round24d/referee-r20ab')
from cnt24 import crt
out = []
def build(label, cls, pcls, qcls, pat):
    # cls: list of (class modulo 5, number of S6 elements of C, number of S16 elements of C)
    els = []
    r7 = iter(range(2, 7)); r17 = iter(range(1, 16))
    for c, n6, n16 in cls:
        for _ in range(n6): els.append(crt({3: 0, 5: c, 7: next(r7), 17: 0})[0])
        for _ in range(n16): els.append(crt({3: 0, 5: c, 7: 0, 17: next(r17)})[0])
    assert len(els) == 20
    p = [(1, 0), (0, 16)]   # (residue modulo 7, modulo 17) of p1 (in S6) and p2 (in S16)
    els.append(crt({3: 1, 5: pcls[0], 7: p[0][0], 17: p[0][1]})[0]); els.append(crt({3: 1, 5: pcls[1], 7: p[1][0], 17: p[1][1]})[0])
    a, b = pat
    q1 = (p[a][0], p[b][1]); q2 = (p[1 - a][0], p[1 - b][1])
    els.append(crt({3: 2, 5: qcls[0], 7: q1[0], 17: q1[1]})[0]); els.append(crt({3: 2, 5: qcls[1], 7: q2[0], 17: q2[1]})[0])
    out.append(f"{label}, P' pattern {pat} | 1785 | {' '.join(str(x) for x in els)}")
for pat in ((0, 0), (0, 1), (1, 0), (1, 1)):
    build('mine beta: P, P\' in the six c1', [(0, 0, 2), (1, 2, 4), (2, 1, 3), (3, 1, 3), (4, 1, 3)], (0, 0), (0, 0), pat)
    build('mine beta-prime: P in a six, P\' in a four', [(0, 1, 3), (1, 2, 4), (2, 0, 2), (3, 1, 3), (4, 1, 3)], (0, 0), (2, 2), pat)
    build('mine gamma: two fours', [(0, 2, 4), (1, 2, 4), (2, 0, 2), (3, 0, 2), (4, 1, 3)], (2, 2), (3, 3), pat)
    build('mine gamma: two sixes', [(0, 1, 3), (1, 1, 3), (2, 1, 3), (3, 1, 3), (4, 1, 3)], (0, 0), (1, 1), pat)
    build('mine delta-unequal: P over a six and a four, P\' in a four', [(0, 1, 4), (1, 2, 4), (2, 1, 2), (3, 0, 2), (4, 1, 3)], (0, 2), (3, 3), pat)
    build('mine delta-equal: P and P\' each over a six and a four', [(0, 1, 3), (1, 2, 4), (2, 1, 1), (3, 1, 3), (4, 0, 4)], (0, 2), (0, 2), pat)
# case alpha on Z_105: tau = 0 through seven equal sums; A = (4,4,4,4,2,2,2) at 7 with p1, p2 in two classes of four
def alpha7(label, swap):
    els = []
    # C: classes modulo 7: 0: 3, 1: 3, 2: 4, 3: 4, 4: 2, 5: 2, 6: 2; classes modulo 5: 0: 6, 2: 6, 3: 4, 4: 4
    m7 = [0] * 3 + [1] * 3 + [2] * 4 + [3] * 4 + [4] * 2 + [5] * 2 + [6] * 2
    m5 = [0, 2, 3, 0, 2, 4, 0, 2, 3, 4, 0, 2, 3, 4, 0, 2, 0, 2, 3, 4]
    for a, b in zip(m7, m5): els.append(crt({3: 0, 5: b, 7: a})[0])
    els.append(crt({3: 1, 5: 1, 7: 0})[0]); els.append(crt({3: 1, 5: 1, 7: 1})[0])
    q = (1, 0) if swap else (0, 1)
    els.append(crt({3: 2, 5: 1, 7: q[0]})[0]); els.append(crt({3: 2, 5: 1, 7: q[1]})[0])
    out.append(f"{label} | 105 | {' '.join(str(x) for x in els)}")
alpha7('mine alpha on Z_105: P and P\' each over two classes of four modulo 7', False)
alpha7('mine alpha on Z_105: the same, P\' written the other way round', True)
open('in2-iii.txt', 'w').write('\n'.join(out) + '\n')
print(len(out), 'multisets written')
