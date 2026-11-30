"""T16.  Row (6,6,4), the set S' = signings of II outside F_0, outside N(B), whose three class sums are not all equal.
Annealing for multisets with classes (6,6,4) modulo 3 on Z_(3m), m prime to 3, that make |S'| large; prints the largest
|S'| met, with the multiset.  Test at a divisor by a prime P = 1 mod n and an element of order n (as in s16slots.py).
An odd SEED starts every run from the brief's record (its residues modulo 3, 5, 7), an even one from random residues.\nEvery multiset counted is held against Lemma E664: |S'| <= 18 and |S'| + |N'| <= 140.\nusage: sprime.py SEED SECONDS STEPS M [M ...]"""
import sys, time, random, math
import numpy as np
src = open('s16slots.py').read()
pre = src.split("CM = {}")[0].split("rng = random.Random(seed)")[1]
seed, secs, STEPS = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]); MS = [int(x) for x in sys.argv[4:]]
rng = random.Random(seed)
exec(pre)
idx = np.arange(1 << 15, dtype=np.int64)
A = np.ones((len(idx), 16), dtype=np.int64); A[:, 1:] = 1 - 2 * ((idx[:, None] >> np.arange(15)[None, :]) & 1)
sK, sK2, sD = A[:, :6].sum(axis=1), A[:, 6:12].sum(axis=1), A[:, 12:].sum(axis=1)
eq = (sK == sK2) & (sK2 == sD); F0 = (sK + sK2 + sD) == 0
RES3 = [0] * 6 + [1] * 6 + [2] * 4
def val(h, P, divs):
    z = (h % P) == 0
    c0 = [j for j, d in enumerate(divs) if d % 3]; c1 = [j for j, d in enumerate(divs) if d % 3 == 0 and d % 9]
    N = z[:, c0].any(axis=1); II = z[:, c1].any(axis=1)
    S = II & ~N & ~eq & ~F0
    global worst
    sp, npr = 2 * int((II & ~eq & ~F0).sum()), 2 * int((N & ~F0).sum())   # sp: the set S' of Lemma E664
    if sp + npr > worst[0]: worst = (sp + npr, sp, npr)
    global worstS, ncount
    ncount += 1
    if sp > worstS: worstS = sp
    if sp > 18 or sp + npr > 140: print('FAILURE of Lemma E664: |S\'| = %d, |N\'| = %d' % (sp, npr), flush=True)
    return 2 * int(S.sum()) + (sp + npr) // 8, 2 * int((z.any(axis=1) | F0).sum())   # the search climbs on |S' outside N| + (|S'| + |N'|)/8
SEEDED = seed % 2 == 1; worst = (0, 0, 0); worstS = 0; ncount = 0
t0 = time.time(); best = (0, None, None, 0); hist = {}
while time.time() - t0 < secs:
    m = rng.choice(MS); n = 3 * m; P, divs, w, f, pk, idem = modinfo(n)
    e3 = idem[3]; em = (1 - e3) % n
    xs = [(RES3[i] * e3 + rng.randrange(m) * em) % n for i in range(16)]
    if SEEDED:   # the record of the brief: its classes modulo 3 and its residues modulo 5 and 7, the other components 0; one to three elements moved
        REC = [184, 184, 406, 406, 700, 700, 332, 332, 620, 620, 908, 908, 183, 183, 237, 237]; perm = [0, 1, 2]; rng.shuffle(perm)
        xs = [(RES3[i] * e3 + (b % 35) * em) % n for i, b in enumerate(REC)]   # b % 35 as a residue modulo m (35 | m)
        for _ in range(rng.randint(0, 3)):
            i = rng.randrange(16); xs[i] = (RES3[i] * e3 + rng.randrange(m) * em) % n
    h = A @ w[np.array(xs)]; cur, tot = val(h, P, divs); runbest = cur
    qs = [q for q in pk if q != 3]
    for step in range(STEPS):
        if step % 200 == 0 and time.time() - t0 > secs: break
        T = 3.0 * (0.3 / 3.0) ** (step / STEPS)
        i = rng.randrange(16); r = rng.random(); q = rng.choice(qs)
        if r < 0.45: new = (xs[i] + idem[q] * rng.randrange(1, q)) % n
        elif r < 0.85:
            j = rng.randrange(16); new = (xs[i] + idem[q] * ((xs[j] - xs[i]) % q)) % n
        else:
            j = rng.randrange(16); new = (RES3[i] * e3 + (xs[j] % m) * em) % n
        if new == xs[i]: continue
        h2 = h + A[:, i:i + 1] * (w[new] - w[xs[i]])[None, :]
        c, tot2 = val(h2, P, divs)
        if c >= cur or rng.random() < math.exp((c - cur) / T):
            xs[i] = new; h, cur, tot = h2, c, tot2
            if cur > runbest: runbest = cur
            if cur > best[0] or (cur == best[0] and tot > best[3]):
                best = (cur, n, sorted(xs), tot); print('%.0f s: objective %d on Z_%d, bad signings %d: %s' % (time.time() - t0, cur, n, tot, sorted(xs)), flush=True)
    hist[(n, runbest)] = hist.get((n, runbest), 0) + 1
print('largest objective of each start (objective = |S\' outside N\'| + (|S\'| + |N\'|)/8, rounded down): ' + '; '.join('Z_%d %d: %d starts' % (n, c, k) for (n, c), k in sorted(hist.items())))
print('LARGEST OBJECTIVE: %d on Z_%s (bad signings there: %d)' % (best[0], best[1], best[3]))
print('largest |S\'| + |N\'| over all multisets counted: %d (= %d + %d); the lemma has 140' % worst)
print('multisets counted: %d; largest |S\'| over all of them: %d (the lemma has 18)' % (ncount, worstS))
