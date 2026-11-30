# Referee, second look: Remark R'' against exact counts.  Eighteen elements on Z_2835 with the 3-adic residues of the
# named multiset (3-tree (14,2,2), (10,2,2), ...), the residues modulo 5 and modulo 7 placed by structure.
# usage: rr2.py SEED SECONDS
import sys, time, random
from collections import Counter as Cnt
import numpy as np
from cyc16 import Counter, crt_combine

SEED = int(sys.argv[1]); SECS = float(sys.argv[2])
rng = random.Random(SEED)
t0 = time.time()
NAMED = [244, 244, 252, 252, 651, 651, 1215, 1215, 1647, 1647, 1755, 1755, 1784, 1784, 2598, 2598, 2691, 2691]
N = 14175
R81 = [b % 81 for b in NAMED]


def split3(idx, res, maxlev=4):
    # first level j at which the elements idx meet more than one class modulo 3^j; returns (j, classes as index lists)
    for j in range(1, maxlev + 1):
        cl = {}
        for i in idx:
            cl.setdefault(res[i] % 3 ** j, []).append(i)
        if len(cl) > 1:
            return j, sorted(cl.values(), key=len, reverse=True)
    return None, [list(idx)]


j0, cls = split3(range(18), R81)
assert [len(c) for c in cls] == [14, 2, 2], cls
C, P, P2 = cls
j1, ccls = split3(C, R81)
assert [len(c) for c in ccls] == [10, 2, 2], ccls
C10, Q, Q2 = ccls
TW = [[i, i + 1] for i in range(0, 18, 2)]
for a, b in TW:
    assert R81[a] == R81[b]
C18 = Counter(N, 18, seed=SEED * 101 + 1)
C12 = Counter(175, 12, seed=SEED * 101 + 2)
divs = C18.divs
k_p3 = [k for k, d in enumerate(divs) if d % 3 != 0]
v3 = lambda d: sum(1 for t in range(1, 6) if d % 3 ** t == 0)
k_II = [k for k, d in enumerate(divs) if v3(d) == j0]
k_III = [k for k, d in enumerate(divs) if v3(d) > j0]
h = C18.h


def subsum(I):
    lo = [i for i in I if i < h]
    hi = [i - h for i in I if i >= h]
    return C18.SH[:, hi].sum(1)[:, None] + C18.SL[:, lo].sum(1)[None, :]


sC, sP, sP2 = subsum(C), subsum(P), subsum(P2)
sig = C18.sig
nz = sig != 0
teq = (sC == sP) & (sP == sP2)


def place(sizes, forced=None):
    # residues: class t gets sizes[t] positions; forced: dict class -> list of positions that must be in it
    pos = list(range(18))
    out = [None] * 18
    cap = list(sizes)
    if forced:
        for t, L in forced.items():
            for i in L:
                out[i] = t
                cap[t] -= 1
    free = [i for i in pos if out[i] is None]
    if all(c % 2 == 0 for c in cap) and rng.random() < 0.75 and all((out[a] is None) == (out[b] is None) for a, b in TW):
        units = [u for u in TW if out[u[0]] is None]
        rng.shuffle(units)
        k = 0
        for t, c in enumerate(cap):
            for _ in range(c // 2):
                for i in units[k]:
                    out[i] = t
                k += 1
    else:
        rng.shuffle(free)
        k = 0
        for t, c in enumerate(cap):
            for _ in range(c):
                out[free[k]] = t
                k += 1
    return out


S5 = [((6, 4, 4, 2, 2), 0.5), ((4, 4, 4, 4, 2), 0.15), ((6, 6, 2, 2, 2), 0.07), ((8, 4, 2, 2, 2), 0.07), ((10, 2, 2, 2, 2), 0.06),
      ((4, 4, 4, 3, 3), 0.03), ((5, 5, 4, 2, 2), 0.03), ((6, 4, 4, 3, 1), 0.03), ((8, 4, 4, 2), 0.03), ((6, 6, 4, 2), 0.03)]
S7 = [((4, 4, 2, 2, 2, 2, 2), 0.7), ((6, 2, 2, 2, 2, 2, 2), 0.1), ((4, 4, 4, 2, 2, 2), 0.07), ((8, 2, 2, 2, 2, 2), 0.05),
      ((4, 3, 3, 2, 2, 2, 2), 0.04), ((18,), 0.04)]


def pick(L):
    r = rng.random()
    for s, w in L:
        r -= w
        if r < 0:
            return s
    return L[0][0]


st = Cnt(); best = {}; fails = 0; nms = 0
max672 = 0; max8966 = 0; maxS6 = 0
while time.time() - t0 < SECS:
    s5 = pick(S5); s7 = pick(S7)
    f5 = None; tag = ''
    if s5 == (6, 4, 4, 2, 2) and rng.random() < 0.5:
        f5 = {0: P + P2}; tag = ' both pairs in the six'
    if s5 == (4, 4, 4, 4, 2) and rng.random() < 0.6:
        f5 = {0: P + P2}; tag = ' pairs fill a four'
    r5 = place(s5, f5)
    f7 = None
    if s7 == (4, 4, 2, 2, 2, 2, 2) and rng.random() < 0.6:
        f7 = {0: list(P), rng.choice([0, 1]): list(P2)} if rng.random() < 0.5 else {0: list(P), 1: list(P2)}
        if len(f7) == 1:
            f7 = {0: P + P2}
    r7 = place(s7, f7)
    B = [crt_combine([R81[i], 3 + 5 * r5[i], r7[i]], [81, 25, 7]) for i in range(18)]
    bad = C18.bad(B)
    nms += 1
    anyb = bad.any(0)
    NP = bad[k_p3].any(0) & nz
    II = bad[k_II].any(0) & nz
    III = bad[k_III].any(0) & nz
    T = II & teq
    S1 = II & ~teq
    S = S1 & ~NP
    W = III & ~NP
    BAD = 2 * int((anyb & nz).sum())
    nT, nS, nW, nNP = 2 * int(T.sum()), 2 * int(S.sum()), 2 * int(W.sum()), 2 * int(NP.sum())
    mq = []
    for QQ in (Q, Q2):
        A12 = [B[i] % 175 for i in C10 + QQ]
        b12 = C12.bad(A12)
        mq.append(2 * int((b12.any(0) & (C12.sig != 0)).sum()))
    mQ = min(mq)
    sizes5 = tuple(sorted(Cnt(r5).values(), reverse=True))
    key = str(s5) + tag
    st[key] += 1
    cur = best.get(key, (0, 0, 0))
    best[key] = (max(cur[0], BAD), max(cur[1], nS + 4 * mQ + nNP), max(cur[2], nS))
    ok = True
    if nT != 6006 or BAD > nT + nS + nW + nNP or nW > 2288 + 4 * mQ or (anyb & nz & ~(T | S | W | NP)).any():
        ok = False
    if sizes5 == (4, 4, 4, 4, 2):
        if BAD > 8974 or nS + 4 * mQ > 136:
            ok = False
        if BAD == 8974:
            st['8974 met'] += 1
            c5 = Cnt(r5); c7 = Cnt(r7)
            cond = (r5[P[0]] == r5[P[1]] == r5[P2[0]] == r5[P2[1]] and c5[r5[P[0]]] == 4 and
                    tuple(sorted(c7.values(), reverse=True)) == (4, 4, 2, 2, 2, 2, 2) and
                    r7[P[0]] == r7[P[1]] and c7[r7[P[0]]] == 4 and r7[P2[0]] == r7[P2[1]] and c7[r7[P2[0]]] == 4)
            if not cond:
                ok = False
                print('  8974 WITHOUT the conditions of (c):', B)
    else:
        max672 = max(max672, nS + 4 * mQ + nNP)
        max8966 = max(max8966, BAD)
        if BAD > 8966 or nS + 4 * mQ + nNP > 672:
            ok = False
        if tag == ' both pairs in the six':
            maxS6 = max(maxS6, nS)
            if nS > 80 and min(2 * 0 + 1, 1) and False:
                ok = False
    if not ok:
        fails += 1
        print('  FAIL', B, dict(T=nT, S=nS, W=nW, NP=nNP, BAD=BAD, mQ=mQ, s5=sizes5))
print('seed %d: %d multisets on Z_14175, the structure of 5 at level 2 (3-split (14,2,2), class of fourteen (10,2,2)), %d seconds; failures %d' % (SEED, nms, time.time() - t0, fails))
print('outside (4,4,4,4,2): largest |S| + 4 m_Q + |N\'| met %d (bound 672); largest count outside sum 0 met %d (bound 8966); '
      'both pairs in the six of (6,4,4,2,2): largest |S| met %d (bound 80 when both |N\'(A)|, |N\'(A\')| exceed 128)' % (max672, max8966, maxS6))
print('by structure of 5 (multisets; largest count; largest |S| + 4 m_Q + |N\'|; largest |S|):')
for k in sorted(st):
    print('   ', k, st[k], best.get(k, ''))
