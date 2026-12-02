# Second look, referee r1266a: unions aimed at Lemma S1266+ (c) from the side of 7 (my own counter, reflib.py).
# A = eighteen elements inside a B that is one full group (6,6,4,4,4) or (8,4,4,4,4) at level 1 of 5, A not large,
# with a level of 7 of the kind that gives T18 its large N_7: six single elements at 7 that lie in ONE class modulo 5,
# and the twelve other elements in one class modulo 7 (then the signings bad at 35 are counted by the sizes of the twelve at 5).
# Vectors a (sizes of A in the five classes of B at 5), the class of the six singles first:
#   (6,3,3,3,3): fits both lists;  (6,5,3,3,1): fits (6,6,4,4,4) only;  (8,3,3,3,1): fits (8,4,4,4,4) only (six singles and two more).
# For each A: |N'(A)| exactly (all signings outside sum 0, every divisor > 1 of n), the signings outside F_0 bad at a power of 5,
# and the check |N'(A)| <= 360 (if a fits (6,6,4,4,4)), <= 288 (if a fits (8,4,4,4,4)); failures are recorded.
# usage: top18b.py N COUNT SEED
import sys, random, collections
import numpy as np
from reflib import factor, divisors, elem_vec, signs

S18 = signs(18).astype(np.float64)
NZ = np.nonzero(S18.sum(axis=1) != 0)[0]

def bad_rows(A, d):
    fd = sorted(factor(d).items())
    cols = {}
    for i, b in enumerate(A):
        for ix, c in elem_vec(b, d, fd):
            v = cols.get(ix)
            if v is None:
                v = [0] * 18
                cols[ix] = v
            v[i] += c
    uniq = sorted(set(tuple(v) for v in cols.values()) - {tuple([0] * 18)})
    rows = NZ
    if not uniq:
        return rows
    M = np.array(uniq, dtype=np.float64).T
    for c0 in range(0, M.shape[1], 6):
        R = S18[rows] @ M[:, c0:c0 + 6]
        rows = rows[~R.any(axis=1)]
        if len(rows) == 0:
            break
    return rows

def crt_all(res, mods):
    # one residue for each modulus (pairwise coprime) -> the residue modulo the product
    x, m = 0, 1
    for r, q in zip(res, mods):
        inv = pow(m, -1, q)
        x = x + m * (((r - x) * inv) % q)
        m *= q
    return x % m

def fits(a, L):
    return all(x <= y for x, y in zip(sorted(a, reverse=True), L))

def main():
    n, count, seed = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    rng = random.Random(seed)
    f = factor(n)
    assert n % 3 != 0 and 5 in f and 7 in f
    mods = [p ** e for p, e in sorted(f.items())]
    divs = [d for d in divisors(n) if d > 1]
    pure = [5 ** k for k in range(1, f[5] + 1)]
    fails = []
    mx = collections.defaultdict(int)
    cnt = collections.Counter()
    for it in range(count):
        a = rng.choice([(6, 3, 3, 3, 3), (6, 5, 3, 3, 1), (8, 3, 3, 3, 1), (6, 3, 3, 3, 3), (6, 5, 3, 3, 1)])
        plain = rng.random() < 0.5          # the plain form, or with one or two elements moved
        cls5 = [t for t, at in enumerate(a) for _ in range(at)]
        # at 7: the first six elements of class 0 are single (residues 1..6), every other element in the class 0 modulo 7
        r7 = []
        seen0 = 0
        for t in cls5:
            if t == 0 and seen0 < 6:
                seen0 += 1
                r7.append(seen0)
            else:
                r7.append(0)
        if not plain:
            for _ in range(rng.choice([1, 2])):
                r7[rng.randrange(18)] = rng.randrange(7)
        A = []
        for j in range(18):
            res = []
            for (p, e), q in zip(sorted(f.items()), mods):
                if p == 5:
                    x = cls5[j] + (0 if (plain or e == 1) else 5 * rng.choice([0, 0, 0, rng.randrange(5)]))
                elif p == 7:
                    x = r7[j] + (0 if e == 1 else 7 * rng.choice([0, 0, rng.randrange(7)]))
                else:
                    x = 0 if plain else rng.choice([0, 0, 0, rng.randrange(p)])
                res.append(x % q)
            A.append(crt_all(res, mods))
        nprime = np.zeros(1 << 18, dtype=bool)
        n5 = 0
        for d in divs:
            rows = bad_rows(A, d)
            nprime[rows] = True
            if d in pure:
                n5 = max(n5, len(rows))
        npr = int(nprime.sum())
        key = "%s %s" % (a, "plain" if plain else "moved")
        cnt[key] += 1
        mx[key] = max(mx[key], npr)
        mx["bad at a power of 5 outside F_0, " + str(a)] = max(mx["bad at a power of 5 outside F_0, " + str(a)], n5)
        if fits(a, (6, 6, 4, 4, 4)) and npr > 360:
            fails.append(("above 360", A, a, npr))
        if fits(a, (8, 4, 4, 4, 4)) and npr > 288:
            fails.append(("above 288", A, a, npr))
        if fits(a, (8, 4, 4, 4, 4)) and n5 > 0:
            fails.append(("a signing at a power of 5 under (8,4,4,4,4)", A, a, n5))
    print("Lemma S1266+ (c) from the side of 7, referee r1266a's count: Z_%d, seed %d: %d unions (%s)" % (n, seed, sum(cnt.values()), dict(cnt)))
    print("   (6,3,3,3,3) fits both lists (bounds 360 and 288); (6,5,3,3,1) fits (6,6,4,4,4) (360); (8,3,3,3,1) fits (8,4,4,4,4) (288)")
    print("   failures: %d" % len(fails))
    for fl in fails[:8]:
        print("   FAIL", fl)
    for k_ in sorted(mx):
        print("   largest |N'| or number, %s: %d" % (k_, mx[k_]))

main()
