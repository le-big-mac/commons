"""R10104, after the referees' reports: referee r10104b's bound for the weight.  Fourteen elements A that are one full
group (4,4,2,2,2) or (6,2,2,2,2) at a level of 5 (here: on Z_5), and EVERY marking of four of them as the class Z
(1001 markings each): N' = N_5 is counted from the definition (r10lib.bad_at_sparse at 5, sum not 0), and the weight
Wt = sum over N_5 of C(10, (10 + tau)/2), tau = minus the sum of the signs on Z.  ASSERTED for every marking:
|N_5| = 32 (30); the weight is the model's formula one size up, 2 (1920 + 360 (p + q) - 48 p q) with p, q the numbers
of elements of Z in the two classes of four (2 (252 C(p,2) + 210 p (6 - p) + 120 C(6 - p, 2)) with p the number in the
class of six); at most 12 signings have weight 252; the largest weight is 6720 (6624).
usage: t_w14.py"""
import itertools
from math import comb
import numpy as np
import r10lib as L

sg = L.signs(14).astype(np.int64); s = sg.sum(axis=1)
for name, A, n5 in (('(4,4,2,2,2)', [0] * 4 + [1] * 4 + [2, 2, 3, 3, 4, 4], 32), ('(6,2,2,2,2)', [0] * 6 + [1, 1, 2, 2, 3, 3, 4, 4], 30)):
    bad = L.bad_at_sparse(A, 5); Np = bad & (s != 0)
    assert int(Np.sum()) == n5
    th = sg[Np]; top = 0; most252 = 0; cnt = 0; arg = None
    for Z in itertools.combinations(range(14), 4):
        tau = -th[:, list(Z)].sum(axis=1)
        w = sum(comb(10, (10 + int(t)) // 2) for t in tau); cnt += 1
        n252 = int((tau == 0).sum()); most252 = max(most252, n252)
        if name == '(4,4,2,2,2)':
            p = sum(1 for z in Z if z < 4); q = sum(1 for z in Z if 4 <= z < 8)
            f = 2 * (1920 + 360 * (p + q) - 48 * p * q)
        else:
            p = sum(1 for z in Z if z < 6)
            f = 2 * (252 * comb(p, 2) + 210 * p * (6 - p) + 120 * comb(6 - p, 2))
        assert w == f, (name, Z, w, f)
        assert n252 <= 12
        if w > top: top, arg = w, Z
    assert top == (6720 if name == '(4,4,2,2,2)' else 6624)
    print('one full group %s: |N_5| = %d; %d markings of Z, each weight equal to the formula (ASSERTED); the largest weight is %d (ASSERTED), at Z = the elements %s of [%s]; the most signings of weight 252 for one marking: %d' % (
        name, n5, cnt, top, list(arg), ', '.join(str(a) for a in A), most252))
print('so: Wt <= max(6720, 6624, 20 * 252 = %d) + 2 * 120 = %d if N_5 is not empty; with 22 * 252 = %d for N_5 empty (Remark N14\'): |S\'| <= 578 + 2 * %d = %d' % (20 * 252, max(6720, 6624, 20 * 252) + 240, 22 * 252, max(6720, 6624, 5040) + 240, 578 + 2 * (max(6720, 6624, 5040) + 240)))
