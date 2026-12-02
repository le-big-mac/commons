# Referee r20aa, second look: Lemma V22 (e) on multisets of twenty-two elements built to have Exc(A) not empty.
# My construction: the list (5,5,4,4,4) at 5, both classes of five (1^5) at the second level of 5, each class of four
# in one class modulo 25; modulo 17 six elements (two of each class of four) in one class and sixteen single elements;
# modulo 7 the sixteen in one class and the six single.  Then the signing v on the sixteen, -v on the six is bad at 25
# and at 119.  All 2^22 signings, every divisor (cnt24.py).
import random
import numpy as np
from cnt24 import *

def crt(res, mods):
    x, M = 0, 1
    for r, m in zip(res, mods):
        inv = pow(M, -1, m); x = x + M * (((r - x) * inv) % m); M *= m
    return x % M

def build(rng, perturb):
    r25 = [0, 5, 10, 15, 20, 1, 6, 11, 16, 21] + [2] * 4 + [3] * 4 + [4] * 4
    six = [10, 11, 14, 15, 18, 19]
    r17 = [0] * 22; r7 = [0] * 22
    k17 = 1; k7 = 1
    for k in range(22):
        if k in six:
            r17[k] = 0; r7[k] = k7; k7 += 1
        else:
            r17[k] = k17; k17 += 1; r7[k] = 0
    for _ in range(perturb):
        k = rng.randrange(22)
        if rng.random() < 0.5: r7[k] = rng.randrange(7)
        else: r17[k] = rng.randrange(17)
    return 2975, [crt([r25[k], r7[k], r17[k]], [25, 7, 17]) for k in range(22)]

LIM = {(5, 5, 4, 4, 4): 610, (6, 5, 4, 4, 3): 60, (6, 6, 4, 3, 3): 72}
rng = random.Random(3)
fails = 0; withexc = 0; maxexc = 0; cnt = 0
for t in range(40):
    n, A = build(rng, 0 if t < 2 else rng.choice([0, 1, 1, 2]))
    cl = classes_mod(A, 5)
    lst = tuple(sorted([len(c) for c in cl.values()], reverse=True))
    d = nprime_data(A, n)
    Np = d['Np']; exc = Np[d['exc']]
    pos = {}
    for k, b in enumerate(A):
        pos.setdefault(b % 5, []).append(k)
    def sums(idx, kk):
        s = np.zeros(len(idx), dtype=np.int64)
        for k in kk:
            s += 1 - 2 * ((idx >> (21 - k)) & 1)
        return s
    odd = [r for r in pos if len(pos[r]) % 2]; even = [r for r in pos if len(pos[r]) % 2 == 0]
    bad = 0
    for j in range(len(exc)):
        u = [int(sums(exc[j:j+1], pos[r])[0]) for r in odd]; v = [int(sums(exc[j:j+1], pos[r])[0]) for r in even]
        ok = False
        if u[0] == u[1] and len(set(v)) == 1:
            tt = 1 if u[0] > 0 else -1
            ok = (u[0], v[0]) in ((3 * tt, -4 * tt), (5 * tt, -2 * tt), (5 * tt, 0))
        bad += (not ok)
    cnt += 1
    outA = int((~d['inA']).sum())
    excinA = int((d['exc'] & d['inA']).sum())
    if bad or len(exc) > LIM[lst] or len(Np) + len(exc) > 514 + 2 * LIM[lst] or outA > LIM[lst]:
        fails += 1; print('FAIL', n, A, lst, len(Np), len(exc), bad)
    withexc += (len(exc) > 0); maxexc = max(maxexc, len(exc))
    if t < 2 or len(exc) > 0:
        print('multiset %d: list %s, |N\'| = %d, |A(A)| = %d, outside A(A): %d, |Exc| = %d (inside A(A): %d), minimal divisors of the first: %s' % (
            t, lst, len(Np), int(d['inA'].sum()), outA, len(exc), excinA,
            [d['E1'][k] for k in np.nonzero(d['Mn'][np.nonzero(d['exc'])[0][0]])[0]] if len(exc) else None), flush=True)
print('RESULT: %d multisets of twenty-two elements on Z_2975; Exc(A) not empty on %d; largest |Exc(A)| %d; %d failures' % (cnt, withexc, maxexc, fails))
