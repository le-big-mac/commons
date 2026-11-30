# Referee of R16b, second look: Lemma I6 as the author wrote it, on multisets of EIGHTEEN elements, from the definition.
# For every eta in N'(A): D = the divisors > 1 (the moduli are prime to 3) at which it is bad, M = its minimal members.
# Asserted: every member of M has its top levels live (the author's step); if |M| >= 2 (eta in Exc(A)) some member of M
# is a multiple of 5; the members of M prime to 15 number at most one (Fact K's chain); if no level of 5 is live for A,
# Exc(A) is empty and N'(A) = E(A), at most 32.   usage: i6.py SEED SECONDS
import sys, time, random
import numpy as np
from math import gcd
import pc

seed, secs = int(sys.argv[1]), float(sys.argv[2])
rnd = random.Random(seed)
t0 = time.time()
AX = [1925, 3850, 2135, 420, 3710, 1995, 280, 3570, 1855, 140, 3430, 1715, 715, 1430, 3146, 4862, 1573, 3289]
A18 = [924, 847, 133, 420, 707, 994, 280, 567, 854, 140, 427, 714, 715, 429, 143, 858, 572, 286]

def gen():
    z = rnd.random()
    if z < 0.35:
        A = AX[:]
        for _ in range(rnd.choice([0, 0, 1, 1, 2])):
            A[rnd.randrange(18)] = rnd.randrange(5005)
        return A, 5005, 'A_X~'
    if z < 0.5:                                   # copy B's eighteen (kinds 11, 13) with residues modulo 5 laid on
        cl = rnd.choice([[0] * 4 + [1] * 4 + [2] * 4 + [3] * 4 + [4] * 2, [0] * 6 + [1] * 4 + [2] * 4 + [3] * 2 + [4] * 2,
                         [0] * 18, [0] * 9 + [1] * 9, [0] * 10 + [1, 1, 2, 2, 3, 3, 4, 4], [0] * 14 + [1, 2, 3, 4]])
        cl = cl[:]; rnd.shuffle(cl)
        A = [(x * 5 * pow(5, -1, 1001) + c * 1001 * pow(1001, -1, 5)) % 5005 for x, c in zip(A18, cl)]
        return A, 5005, 'A18 with 5'
    n = rnd.choice([385, 455, 715, 5005, 1925, 2695])
    base = [rnd.randrange(n) for _ in range(rnd.randrange(6, 12))]
    A = [rnd.choice(base) for _ in range(18)]
    if rnd.random() < 0.5 and (n // 5) % 5:      # spread over the classes modulo 5 in even sizes
        cl = rnd.choice([[0] * 4 + [1] * 4 + [2] * 4 + [3] * 4 + [4] * 2, [0] * 10 + [1, 1, 2, 2, 3, 3, 4, 4], [0] * 8 + [1] * 4 + [2, 2, 3, 3, 4, 4]])
        m = n // 5
        A = [(a % m) * 5 * pow(5, -1, m) % n for a in A]
        A = [(a + c * m * pow(m, -1, 5)) % n for a, c in zip(A, cl)]
    return A, n, 'rand'

cnt = {}; fails = 0
while time.time() - t0 < secs:
    A, n, kind = gen()
    tab = pc.bad_table(A, n)
    divs = [d for d in pc.divisors(n) if d > 1]
    H = 1 << 17
    NP = pc.orr(tab, divs, H) & ~tab[1]
    cnt[kind] = cnt.get(kind, 0) + 1
    live5 = any(pc.live(A, 5, i) for i in range(1, pc.vp(n, 5) + 1))
    cols = np.nonzero(NP)[0]
    if len(cols) == 0: continue
    Mt = np.array([tab[d][cols] for d in divs])
    exc = 0
    for col in np.unique(Mt, axis=1).T:
        D = [divs[t] for t in range(len(divs)) if col[t]]
        M = [d for d in D if not any(e != d and d % e == 0 for e in D)]
        ok = all(pc.top_live(A, d) for d in M)
        if sum(1 for d in M if d % 5) > 1: ok = False
        if len(M) >= 2:
            exc += 1
            if not any(d % 5 == 0 for d in M): ok = False
            if not live5: ok = False
        if not ok:
            fails += 1
            print('FAIL', kind, n, A, 'D', D, 'M', M, flush=True)
    if exc: cnt[(kind, 'with Exc not empty')] = cnt.get((kind, 'with Exc not empty'), 0) + 1
    if not live5:
        cnt[(kind, 'no live level of 5')] = cnt.get((kind, 'no live level of 5'), 0) + 1
        E = pc.orr(tab, [d for d in divs if gcd(d, 15) == 1], H) & ~tab[1]
        if (E != NP).any() or 2 * int(NP.sum()) > 32:
            fails += 1; print('FAIL nolive5', kind, n, A, flush=True)
        if NP.any(): cnt[(kind, "no live level of 5, N' not empty")] = cnt.get((kind, "no live level of 5, N' not empty"), 0) + 1
print('seed', seed, 'seconds', round(time.time() - t0), 'failures', fails)
for k in sorted(cnt, key=str): print('COUNT', k, cnt[k])
