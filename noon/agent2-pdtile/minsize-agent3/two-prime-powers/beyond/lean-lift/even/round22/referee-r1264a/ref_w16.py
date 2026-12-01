"""Referee, second look: Lemma B22+ and Remark B4 on multisets A of sixteen elements on moduli prime to 3.
N'(A) from the definition (every signing, by halves; every divisor; integer vectors of ref_lib), then for EVERY set Z of
four of the sixteen elements: W+ = sum over N'(A) of (w(tau) + 1) and the sum of w(tau), w = C(6, (6 + tau)/2),
tau = minus the sum of the signs on Z.  Held against 2216 and 2360 (and |N'(A)| <= 136).  A failure is printed."""
import sys, time, random, itertools
import numpy as np
import ref_lib as L

SUB = list(itertools.combinations(range(16), 4))
IND = np.zeros((16, len(SUB)), dtype=np.int32)
for k, s in enumerate(SUB):
    for i in s:
        IND[i, k] = 1
WPLUS = {-4: 7, -2: 16, 0: 21, 2: 16, 4: 7}
LUT1 = np.zeros(9, dtype=np.int64)
LUT0 = np.zeros(9, dtype=np.int64)
for t, v in WPLUS.items():
    LUT1[t + 4] = v
    LUT0[t + 4] = v - 1
S8 = L.signs(8)
SUM8 = S8.sum(axis=1)


def nprime(A, n):
    """the signings of A (as pairs of half-indices) outside F_0 that are bad at some divisor of n (n prime to 3)"""
    out = set()
    for d in L.divisors(n):
        if d == 1:
            continue
        V = L.vecs(d)
        U = S8 @ V[[a % d for a in A[:8]]]
        W = -(S8 @ V[[a % d for a in A[8:]]])
        tab = {}
        for a in range(256):
            tab.setdefault(U[a].tobytes(), []).append(a)
        for b in range(256):
            hit = tab.get(W[b].tobytes())
            if hit:
                for a in hit:
                    if SUM8[a] + SUM8[b] != 0:
                        out.add((a, b))
    return out


def weights(A, n):
    N = nprime(A, n)
    if not N:
        return 0, 0, 0, None
    rows = np.array([np.concatenate([S8[a], S8[b]]) for a, b in N], dtype=np.int32)
    sums = rows @ IND                       # |N'| x 1820: the sum of the signs on Z
    w1 = LUT1[sums + 4].sum(axis=0)
    w0 = LUT0[sums + 4].sum(axis=0)
    k = int(w1.argmax())
    return len(N), int(w1.max()), int(w0.max()), SUB[k]


def crtl(res):
    x, n = 0, 1
    for r, m in res:
        t = ((r - x) * pow(n, -1, m)) % m
        x += n * t
        n *= m
    return x % n


LISTS5 = [(4, 4, 4, 2, 2), (6, 4, 2, 2, 2), (8, 2, 2, 2, 2), (6, 4, 4, 2), (4, 4, 4, 4), (6, 6, 2, 2), (10, 2, 2, 2), (4, 4, 2, 2, 2, 2)]
LISTS7 = [(4, 2, 2, 2, 2, 2, 2), (3, 3, 2, 2, 2, 2, 2), (16,), (2, 2, 2, 2, 2, 2, 2, 2), (6, 2, 2, 2, 2, 2), (4, 4, 2, 2, 2, 2), (8, 8), (10, 6)]


def by_list(rng, lst, p, units):
    """residues modulo p for the 16 elements (units: blocks of elements that stay together), classes of the sizes of lst if possible"""
    cls = rng.sample(range(p), min(p, len(lst)))
    res = [None] * 16
    order = list(range(16))
    if units == 2 and all(s % 2 == 0 for s in lst):
        pairs = list(range(8))
        rng.shuffle(pairs)
        order = [2 * q + t for q in pairs for t in (0, 1)]
    else:
        rng.shuffle(order)
    pos = 0
    for c, s in zip(cls, lst):
        for i in order[pos:pos + s]:
            res[i] = c
        pos += s
    for i in order[pos:]:
        res[i] = rng.randrange(p)
    return res


def gen(rng, primes):
    res = []
    for p in primes:
        r = rng.random()
        if p == 5:
            lst = rng.choice(LISTS5[:3]) if r < 0.75 else rng.choice(LISTS5)
            res.append(by_list(rng, lst, 5, 2 if rng.random() < 0.8 else 1))
        elif p == 7:
            lst = rng.choice(LISTS7[:3]) if r < 0.7 else rng.choice(LISTS7)
            res.append(by_list(rng, lst, 7, 2 if rng.random() < 0.7 else 1))
        elif p == 25:
            base = by_list(rng, rng.choice(LISTS5[:3]), 5, 2)
            hi = [rng.randrange(5) if rng.random() < 0.5 else 0 for _ in range(8)]
            res.append([base[i] + 5 * hi[i // 2] for i in range(16)])
        else:
            if r < 0.4:
                res.append([0] * 16)
            elif r < 0.8:
                q = [rng.randrange(p) for _ in range(8)]
                res.append([q[i // 2] for i in range(16)])
            else:
                res.append([rng.randrange(p) for _ in range(16)])
    return [crtl([(res[k][i], p) for k, p in enumerate(primes)]) for i in range(16)]


STATE = [0, 0]
BEST = {}


def ev(A, n):
    val = weights(A, n)
    nn, w1, w0, z = val
    STATE[0] += 1
    if nn > 136 or w1 > 2216 or w0 > 2360:
        STATE[1] += 1
        print('FAILURE: Z_%d A = %s: |N\'| = %d, W+ = %d at %s, sum of w = %d' % (n, A, nn, w1, z, w0), flush=True)
    b = BEST.setdefault(n, [0, 0, 0, None])
    if w1 > b[1]:
        BEST[n] = [nn, w1, w0, (sorted(A), z)]
    if w0 > BEST[n][2]:
        BEST[n][2] = w0
    return val


def main():
    best = BEST
    fails = 0
    # the attaining multiset of the text
    A = [0, 0, 0, 0, 15, 15, 16, 16, 31, 31, 32, 32, 33, 33, 34, 34]
    nn, w1, w0, z = weights(A, 35)
    N = nprime(A, 35)
    rows = np.array([np.concatenate([S8[a], S8[b]]) for a, b in N], dtype=np.int32)
    s = rows[:, :4].sum(axis=1)
    print('the text\'s multiset on Z_35: |N\'(A)| = %d; W+ with Z the four elements 0: %d; largest W+ over all Z: %d at the places %s; largest sum of w: %d'
          % (nn, int(LUT1[s + 4].sum()), w1, z, w0), flush=True)
    if len(sys.argv) < 3:
        return
    seed, secs = int(sys.argv[1]), float(sys.argv[2])
    rng = random.Random(seed)
    t0 = time.time()
    count = 0
    mods = [(5, 7), (5, 7), (5, 7), (5,), (7,), (5, 11), (5, 7, 11), (25, 7), (25,), (5, 13), (7, 11), (5, 7, 13)]
    while time.time() - t0 < secs:
        primes = rng.choice(mods)
        n = 1
        for p in primes:
            n *= p
        A = gen(rng, primes)
        cur = ev(A, n)
        for _ in range(12):
            # a move: one pair (or one element) gets a new residue modulo one of the primes
            B2 = list(A)
            p = rng.choice(primes)
            q = n // p
            i = rng.randrange(16)
            newr = rng.randrange(p)
            idxs = [i, i ^ 1] if rng.random() < 0.7 else [i]
            for j in idxs:
                B2[j] = crtl([(B2[j] % q, q), (newr, p)]) if q > 1 else newr
            new = ev(B2, n)
            if new[1] >= cur[1]:
                A, cur = B2, new
            if time.time() - t0 > secs:
                break
    count, fails = STATE
    print('multisets of sixteen elements counted: %d; failures: %d; %.0f seconds' % (count, fails, time.time() - t0))
    for n in sorted(best):
        b = best[n]
        print('  Z_%d: largest W+ met %d (|N\'| = %d, largest sum of w %d) at %s' % (n, b[1], b[0], b[2], b[3]))


if __name__ == '__main__':
    main()
