r"""R1464, after the second looks: referee r1464b's count that the row's best multisets lie outside the condition of
Lemma P+ (O5), recounted: |N'(X_6 u D)| and |N'(X_6 u D')| for the class X of fourteen of three multisets of the row.
usage: recount_o5.py"""
import rl24
def crtn(res):
    x, m = 0, 1
    for r, q in res:
        t = ((r - x) * pow(m, -1, q)) % q
        x, m = x + m * t, m * q
    return x % m
BEST = [492, 756, 783, 1950, 2189, 3888, 4394, 5106, 6319, 6319, 7050, 7544]
V3 = [17502, 49575, 58574, 70229, 124176, 125389, 162351, 200009, 218944, 242028, 332478, 427200]
L4 = [0, 0, 1, 1, 84, 84, 87, 87, 136, 136, 249, 249, 261, 261, 271, 271, 326, 326, 326, 326, 327, 327, 333, 333]
for name, B, n in (('the coordinator\'s best multiset on Z_8505', [x for x in BEST for _ in (0, 1)], 8505),
                   ('the multiset with 3197268 bad signings on Z_467775', [x for x in V3 for _ in (0, 1)], 467775),
                   ('the multiset of Remark L (4) on Z_405', L4, 405)):
    j0, cls = rl24.split(B, n); assert tuple(len(c) for c in cls) == (14, 6, 4)
    X = [B[i] for i in cls[0]]
    jX, xc = rl24.split(X, n); sp = tuple(len(c) for c in xc); assert sp == (6, 4, 4), sp
    X6 = [X[i] for i in xc[0]]; D = [X[i] for i in xc[1]]; D2 = [X[i] for i in xc[2]]
    a = rl24.facts(X6 + D, n)['Np']; b = rl24.facts(X6 + D2, n)['Np']
    print('%s: X of 3-split (6,4,4); |N\'(X_6 u D)| = %d, |N\'(X_6 u D\')| = %d' % (name, a, b))
