# Second look: case delta= with Exc(A) not empty inside the row (Lemma V22 (e) with Lemma SP (ii) (delta)), on Z_8925 = Z_(3*25*7*17).
# A = C + P has the list (5,5,4,4,4) at 5, the classes of five (1^5) modulo 25, the classes of four (2,2) modulo 25, and U22's kind 17:
# S6 (one element of each subclass of two) at 0 modulo 17 and 1..6 modulo 7, the sixteen others at 0 modulo 7 and 1..16 modulo 17.
# P = one element of each class of five; P' has P's residues modulo 25, 7, 17 (crossed at 17 or not).
import sys
sys.path.insert(0, '/home/agent3/lean/lift-check/even/round24d/referee-r20ab')
from cnt24 import crt
out = []
def build(label, cross, qshift):
    s16 = []; s6 = []
    for c in (0, 1):
        for t in range(5): s16.append(c + 5 * t)
    for c in (2, 3, 4):
        for t in (0, 1):
            s6.append(c + 5 * t); s16.append(c + 5 * t)
    r17 = list(range(1, 17)); r7 = list(range(1, 7))
    A16 = [(r25, 0, r17[j]) for j, r25 in enumerate(s16)]
    A6 = [(r25, r7[j], 0) for j, r25 in enumerate(s6)]
    p1 = A16[0]; p2 = A16[5]          # 0 modulo 25 (class 0) and 1 modulo 25 (class 1)
    C = [x for x in A16 if x not in (p1, p2)] + A6
    assert len(C) == 20
    els = [crt({3: 0, 25: a, 7: b, 17: c})[0] for a, b, c in C]
    els += [crt({3: 1, 25: p1[0], 7: 0, 17: p1[2]})[0], crt({3: 1, 25: p2[0], 7: 0, 17: p2[2]})[0]]
    q1 = (p1[0] + 5 * qshift, 0, p2[2] if cross else p1[2]); q2 = (p2[0] + 5 * qshift, 0, p1[2] if cross else p2[2])
    els += [crt({3: 2, 25: q1[0] % 25, 7: 0, 17: q1[2]})[0], crt({3: 2, 25: q2[0] % 25, 7: 0, 17: q2[2]})[0]]
    out.append(f"{label} | 8925 | {' '.join(str(x) for x in els)}")
build("mine delta= with kind 17 in A: P' with P's residues at 25 and 17", False, 0)
build("mine delta= with kind 17 in A: P' crossed at 17", True, 0)
build("mine delta= with kind 17 in A: P' moved modulo 25 (same classes modulo 5)", False, 1)
build("mine delta= with kind 17 in A: P' moved modulo 25 and crossed at 17", True, 1)
open('in2-iii.txt', 'a').write('\n'.join(out) + '\n')
print(len(out), 'more multisets written')
