# Second look: t_pairs.py with the case numbers of T22's statements 21, 22, 23 (Lemma M10', Remark P1010', Remark P146'):
#  - every class of ten is also held against 20, 20, 12 at (7,3), (5,5), (5,3,2)  (check_class reads G.M10)
#  - P1010: unequal levels 40 m(C) + 2 (292 - m(C)) + 252 o_C; equal levels with the numbers of M10'; lemma 14008
#  - P146: C = (10,2,2), O_K not empty, j_K > j_C: 13528 if j_K > j_X, 12984 if j_K <= j_X; lemma 14216
# usage: as t_pairs.py
import sys, refcnt as R, refgen as G
G.M10.update({(7, 3): 20, (5, 5): 20, (5, 3, 2): 12})
_stat = G.stat
def stat2(n, A):
    S = _stat(n, A); S.n = n; return S
G.stat = stat2
def case146b(C, K):
    if K.nO == 0: return 12280, 'O_K empty'
    if K.j <= C.j: return 13412, 'j_K<=j_C'
    if C.sp == (10, 2, 2):
        X = R.classes3(C.A, C.j)[0]; assert len(X) == 10
        jX = R.split3(X, G.getmod(C.n).k3)[0]
        return (2 * 4 * 156 + 20 * 614, 'top (10,2,2), j_K>j_X') if K.j > jX else (2 * 1168 + 8 * 614 + 12 * (34 + 436 + 8), 'top (10,2,2), j_C<j_K<=j_X')
    return 2 * G.mprod(C.sp) + 20 * G.ocb(C.sp, 14), 'j_K>j_C %s' % (C.sp,)
def case1010b(C, K):
    if C.j > K.j: C, K = K, C
    if C.j == G.INF: return 1088, 'both without a split'
    if C.j < K.j:
        m = G.mprod(C.sp); return 40 * m + 2 * (292 - m) + 252 * G.T5[C.sp], 'unequal, first %s' % (C.sp,)
    s, t = C.sp, K.sp
    return G.T5[s] * G.T5[t] + G.T5[s] * G.M10[t] + 2 * (252 - G.M10[t]) + G.T5[t] * G.M10[s] + 2 * (252 - G.M10[s]), 'equal %s %s' % (s, t)
G.CASE[(14, 6)] = (case146b, 14216); G.CASE[(10, 10)] = (case1010b, 14008)
exec(compile(open('t_pairs.py').read(), 't_pairs.py', 'exec'))
