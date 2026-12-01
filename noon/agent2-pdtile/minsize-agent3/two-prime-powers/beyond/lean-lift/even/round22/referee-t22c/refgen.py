# Referee's numbers, case bounds, generator and class checks (own code; numbers typed from the SOURCES' statements).
import random, numpy as np, refcnt as R
from math import comb
INF = R.INF
b = {1:0,2:2,3:2,4:6,5:8,6:22,7:28,8:78,9:96,10:292,11:344,12:1078,13:1260,14:4046}
Z = lambda r: comb(r, r//2) if r % 2 == 0 else 0
O = lambda r: b[r] - Z(r)
NP = {2:0,4:0,6:0,8:0,10:2,12:8,14:34}
T5 = {(10,):2,(9,1):2,(8,2):18,(7,3):38,(6,4):14,(5,5):34,(8,1,1):28,(7,2,1):2,(6,3,1):26,(5,4,1):22,(6,2,2):40,(5,3,2):30,(4,4,2):34,(4,3,3):38}   # N1 Theorem 5, x2
M10 = {(10,):0,(9,1):0,(8,2):140,(7,3):28,(6,4):120,(5,5):34,(8,1,1):26,(7,2,1):0,(6,3,1):24,(5,4,1):0,(6,2,2):80,(5,3,2):24,(4,4,2):72,(4,3,3):36}  # T22 Lemma M10 (b)
# T18 Lemma K6: 3-split -> (max |O|, max |Z>=|)
K6 = {(6,):(0,0),(5,1):(0,0),(3,2,1):(0,0),(4,2):(0,12),(3,3):(2,2),(4,1,1):(2,0),(2,2,2):(2,8)}
# T16 Lemma S8: 3-split -> (max |O|, max M); (6,1,1): |O|+M <= 8
S8 = {(8,):(0,70),(7,1):(0,70),(4,4):(0,70),(5,2,1):(0,70),(6,2):(4,40),(5,3):(8,6),(6,1,1):(8,8),(4,3,1):(6,0),(4,2,2):(8,24),(3,3,2):(6,4)}
def mprod(s):
    if len(s) == 1: return 0
    p = 1
    for r in s: p *= b[r]
    return p
def ocb(s, m):
    if len(s) == 2 and s[0] % 2 == 0 and s[1] % 2 == 0:
        a, c = s; return NP[m] + (Z(a)+O(a))*(Z(c)+O(c)) - Z(a)*Z(c)
    return O(m)
def case146(C, K):
    if K.nO == 0: return 12280, 'O_K empty'
    if K.j <= C.j: return 13412, 'j_K<=j_C'
    return 2*mprod(C.sp) + 20*ocb(C.sp, 14), 'j_K>j_C %s' % (C.sp,)
def case128(C, K):
    if K.nO == 0: return 10780, 'O_K empty'
    if K.j <= C.j:
        if K.sp == (6,1,1): return 9184, 'j_K<=j_C (6,1,1)'
        o, M = S8[K.sp]; return o*1078 + 154*M + 8*(70-M), 'j_K<=j_C %s' % (K.sp,)
    return 8*mprod(C.sp) + 70*ocb(C.sp, 12), 'j_K>j_C %s' % (C.sp,)
def case1010(C, K):
    if C.j > K.j: C, K = K, C
    if C.j == INF: return 1088, 'both without a split'
    if C.j < K.j: return 40*mprod(C.sp) + 584 + 252*T5[C.sp], 'unequal, first %s' % (C.sp,)
    s, t = C.sp, K.sp
    return T5[s]*T5[t] + T5[s]*M10[t] + 2*(252-M10[t]) + T5[t]*M10[s] + 2*(252-M10[s]), 'equal %s %s' % (s, t)
CASE = {(14,6): (case146, 14616), (12,8): (case128, 13276), (10,10): (case1010, 14184)}
def check_class(S, M):
    """assert what the proofs take for a class, from the definition; returns nothing"""
    m, sp = S.m, S.sp
    assert S.T_ok, ('Lemma T first case', S.A, M.n)
    assert S.Olevel_ok, ('(P1)', S.A, M.n)
    assert S.nIII <= mprod(sp), ('(P3)', S.A, M.n, S.nIII)
    if S.j == INF: assert S.nIII == 0 and S.nII == 0 and S.nZge == 0
    if m % 2 == 0: assert S.nbad - Z(m) == S.nO
    assert S.nbad <= b[m], ('b', S.A, M.n)
    if m in NP: assert S.nNp <= NP[m], ('NP', S.A, M.n, S.nNp)
    if m == 6:
        o, z = K6[sp]; assert S.nO <= o and S.nZge <= z, ('K6', S.A, M.n, S.nO, S.nZge)
        assert S.Olevel_all, ('K6 level', S.A, M.n)
        if sp == (3,3): assert S.O_only_gt, ('K6 (3,3)', S.A, M.n)
        if sp in ((4,1,1),(2,2,2)): assert S.O_only_eq, ('K6 eq', S.A, M.n)
    if m == 8:
        o, z = S8[sp]; assert S.nO <= o and S.nZge <= z, ('S8', S.A, M.n, S.nO, S.nZge)
        if sp == (6,1,1): assert S.nO + S.nZge <= 8, ('S8 (6,1,1)', S.A, M.n)
        assert S.Olevel_all, ('S8 level', S.A, M.n)
    if m == 10:
        assert S.nO <= T5[sp], ('T5', S.A, M.n, S.nO); assert S.nZge <= M10[sp], ('M10', S.A, M.n, S.nZge)
    if m in (12, 14): assert S.nO <= ocb(sp, m), ('O_C', S.A, M.n, S.nO)
class Light:
    """a Stat without its arrays"""
    def __init__(self, M, A):
        S = R.Stat(M, A)
        for k in ('A','m','j','sp','nO','nbad','nNp','nZge','nIII','nII','T_ok','Olevel_ok','grp'): setattr(self, k, getattr(S, k))
        bge = M.bits(lambda v: v >= S.j); bgt = M.bits(lambda v: v > S.j); beq = M.bits(lambda v: v == S.j)
        self.Olevel_all = not bool(np.any(S.O & ((S.mk & ~bge) != 0)))      # every signing of O bad only at v >= j
        self.O_only_gt = not bool(np.any(S.O & ((S.mk & ~bgt) != 0)))
        self.O_only_eq = not bool(np.any(S.O & ((S.mk & ~beq) != 0)))
        self.nIIz = int((S.II & (S.sg == 0)).sum()); self.nIIIz = int((S.III & (S.sg == 0)).sum())
_MOD = {}
def getmod(n):
    if n not in _MOD:
        M = R.Mod(n); idem = {}
        for p, k in M.f.items():
            q = p ** k; c = n // q; idem[p] = (c * pow(c, -1, q)) % n if q < n else 1
        M.idem = idem; M.stat = {}
        _MOD[n] = M
    return _MOD[n]
def stat(n, A):
    M = getmod(n); key = tuple(sorted(a % n for a in A)); S = M.stat.get(key)
    if S is None:
        S = Light(M, list(key)); check_class(S, M)
        if len(M.stat) > 200000: M.stat.clear()
        M.stat[key] = S
    return S
def elem(M, xs):
    return sum(M.idem[p] * x for p, x in xs.items()) % M.n
def gen3(rnd, r, k, level=1):
    if r <= 0: return []
    if level > k or r == 1: return [0] * r
    u = rnd.random()
    if u < 0.12: return [0] * r
    if u < 0.24: return gen3(rnd, r, k, level + 1)
    for _ in range(30):
        if r == 2 or rnd.random() < 0.4: a = rnd.randrange(1, r); parts = [a, r - a]
        else: a = rnd.randrange(1, r - 1); c = rnd.randrange(1, r - a); parts = [a, c, r - a - c]
        if r % 2 == 0 and rnd.random() < 0.6 and any(p % 2 for p in parts): continue
        break
    out = []
    for part, dg in zip(parts, rnd.sample([0, 1, 2], len(parts))):
        out += [dg * 3 ** (level - 1) + s for s in gen3(rnd, part, k, level + 1)]
    return out
def gen_class(rnd, r, n, pairs=None):
    M = getmod(n)
    if pairs is None: pairs = (r % 2 == 0 and rnd.random() < 0.6)
    rr = r // 2 if pairs else r
    cols = {}
    for p, k in M.f.items():
        if p == 3: cols[3] = gen3(rnd, rr, k)
        else:
            q = p ** k
            if rnd.random() < 0.45: c = rnd.randrange(q); cols[p] = [c] * rr
            else:
                pal = [rnd.randrange(q) for _ in range(rnd.choice([2, 2, 3, 4, 5]))]; cols[p] = [rnd.choice(pal) for _ in range(rr)]
    A = [elem(M, {p: cols[p][i] for p in cols}) for i in range(rr)]
    return sorted(A * 2 if pairs else A)
def move(rnd, A, n):
    M = getmod(n); A = list(A); i = rnd.randrange(len(A)); old = A[i]
    p = rnd.choice(list(M.f)); lvl = rnd.randrange(1, M.f[p] + 1); new = (old + (n // p ** lvl) * rnd.randrange(1, p)) % n
    u = rnd.random(); cnt = A.count(old)
    k = cnt if u < 0.45 else (2 if (u < 0.8 and cnt >= 2) else 1)
    for _ in range(k): A[A.index(old)] = new
    return sorted(A)
