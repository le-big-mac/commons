# Copy A: exact counts of the triples of Lemma III866 / Lemma III+ on moduli 3^a (a class of eight, two classes of six,
# as multisets on one modulus), written from the definition of "bad at d" for d a power of 3:
# the sum vanishes at the primitive 3^j-th roots iff f(c) = sum of the signs on the residue c modulo 3^j
# satisfies f(c) = f(c + 3^(j-1)) for all c (j >= 1); j = 0: the signs add up to 0.
# ASSERTS: triples <= 4544; triples with the part on a class of six outside O <= 4160 (both sixes);
# if triples > 4464: the three O not empty, one level for each six, b1 != b2, least level of O(K8) < min(b1, b2).
import sys, random, time
import numpy as np
A = 6
n = 3 ** A
def signs(s):
    idx = np.arange(2 ** s)
    return (1 - 2 * ((idx[:, None] >> np.arange(s)[None, :]) & 1)).astype(np.int64)
SG = {8: signs(8), 6: signs(6)}
def badsets(K):
    S = SG[len(K)]
    out = []
    out.append(S.sum(axis=1) == 0)
    for j in range(1, A + 1):
        q = 3 ** j
        oh = np.zeros((len(K), q), dtype=np.int64)
        for t, b in enumerate(K):
            oh[t, b % q] = 1
        f = S @ oh
        g = np.roll(f, -3 ** (j - 1), axis=1)
        out.append((f == g).all(axis=1))
    return out
def gen(size, minlevel, rng, pequal):
    if size == 1 or minlevel > A or rng.random() < pequal:
        return [0] * size
    a = rng.randint(minlevel, min(A, minlevel + 2))
    k = rng.choice([2, 3, 3]) if size >= 3 else 2
    while True:
        parts = [0] * k
        for _ in range(size):
            parts[rng.randrange(k)] += 1
        if all(parts):
            break
    digs = rng.sample([0, 1, 2], k)
    out = []
    for p, dg in zip(parts, digs):
        out += [dg * 3 ** (a - 1) + x for x in gen(p, a + 1, rng, pequal)]
    return out
def built(rng):
    # the shapes of R866's Remark L1: K8 (4,2,2) at a level, sixes (2,2,2) at levels of their own, pairs equal
    lv = [rng.randint(1, A) for _ in range(3)]
    K8 = [0] * 4 + [3 ** (lv[0] - 1)] * 2 + [2 * 3 ** (lv[0] - 1)] * 2
    K1 = [0] * 2 + [3 ** (lv[1] - 1)] * 2 + [2 * 3 ** (lv[1] - 1)] * 2
    K2 = [0] * 2 + [3 ** (lv[2] - 1)] * 2 + [2 * 3 ** (lv[2] - 1)] * 2
    return K8, K1, K2
def analyse(K8, K1, K2):
    b = [badsets(K8), badsets(K1), badsets(K2)]
    T = np.zeros((256, 64, 64), dtype=bool)
    for j in range(A + 1):
        T |= b[0][j][:, None, None] & b[1][j][None, :, None] & b[2][j][None, None, :]
    z = [SG[8].sum(axis=1) == 0, SG[6].sum(axis=1) == 0, SG[6].sum(axis=1) == 0]
    allzero = z[0][:, None, None] & z[1][None, :, None] & z[2][None, None, :]
    T &= ~allzero
    total = int(T.sum())
    # O(K) and levels
    lev = []
    for t in range(3):
        anyb = np.zeros_like(z[t])
        for j in range(A + 1):
            anyb |= b[t][j]
        O = anyb & ~z[t]
        L = {}
        for s in np.nonzero(O)[0]:
            L[int(s)] = [j for j in range(A + 1) if b[t][j][s]]
        lev.append(L)
    inO1 = np.array([s in lev[1] for s in range(64)])
    inO2 = np.array([s in lev[2] for s in range(64)])
    out1 = int((T & ~inO1[None, :, None]).sum())
    out2 = int((T & ~inO2[None, None, :]).sum())
    return total, out1, out2, lev
rng = random.Random(int(sys.argv[1]))
N = int(sys.argv[2])
t0 = time.time()
stats = {}
nbig = 0
mx1 = 0
done = 0
for it in range(N):
    if time.time() - t0 > 80:
        break
    if it % 3 == 0:
        K8, K1, K2 = built(rng)
    else:
        pe = rng.choice([0.1, 0.3, 0.5])
        K8, K1, K2 = gen(8, 1, rng, pe), gen(6, 1, rng, pe), gen(6, 1, rng, pe)
    total, out1, out2, lev = analyse(K8, K1, K2)
    done += 1
    assert total <= 4544, (K8, K1, K2, total)
    assert out1 <= 4160 and out2 <= 4160, (K8, K1, K2, out1, out2)
    mx1 = max(mx1, out1, out2)
    # Lemma L6: one level for all of O of a six; Lemma L8: each signing of O(K8) has one level
    for t in (1, 2):
        ls = set(tuple(v) for v in lev[t].values())
        assert len(ls) <= 1 and all(len(v) == 1 for v in ls), (K8, K1, K2, lev[t])
    assert all(len(v) == 1 for v in lev[0].values()), (K8, lev[0])
    stats[total] = stats.get(total, 0) + 1
    if total > 4464:
        nbig += 1
        assert lev[0] and lev[1] and lev[2]
        b1 = next(iter(lev[1].values()))[0]
        b2 = next(iter(lev[2].values()))[0]
        m = min(v[0] for v in lev[0].values())
        assert b1 != b2 and m < min(b1, b2), (K8, K1, K2, m, b1, b2)
        assert max(b1, b2) >= 3
top = sorted(stats.items(), reverse=True)[:8]
print('modulus', n, '; triples of classes counted exactly:', done, '; largest values with their numbers:', top)
print('more than 4464 triples:', nbig, '(each with the three levels); largest number of triples with the part on a six outside O:', mx1)
print('RESULT: every assertion held')
