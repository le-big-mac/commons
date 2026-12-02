# Referee's test of Lemma L996 (a), (b) (both forms), (c), (R6'') and of Remark L996' against exact counts.
import sys, time, random
import numpy as np
from math import comb
from rcount import Full, subset_codes, norm_codes, bad_at, divisors, v3

NU = {1: 0, 3: 0, 5: 2, 7: 8, 9: 26, 11: 92, 13: 330, 15: 1202, 17: 4448, 19: 16668, 21: 62838, 23: 240278}
NP = {2: 0, 4: 0, 6: 0, 8: 0, 10: 2, 12: 8, 14: 34, 16: 136, 18: 544, 20: 2178, 22: 8206, 24: 30928}
M = lambda r: comb(r, r // 2)

def crt(rs, ms):
    n = 1
    for m in ms:
        n *= m
    x = 0
    for r, m in zip(rs, ms):
        q = n // m
        x += r * q * pow(q, -1, m)
    return x % n

def decode(codes, k):
    return (1 - 2 * ((codes[:, None] >> np.arange(k)[None, :]) & 1)).astype(np.int64)

def exact_b(Ncodes, x, k2, z):
    """sum over ALL tau of N(X u Y) (both signs) of the number of signings of Z with the sum that tau gives to Y"""
    if len(Ncodes) == 0:
        return 0
    S = decode(Ncodes, x + k2)
    s = -S[:, x:].sum(axis=1)
    tot = 0
    for v in s.tolist():
        if abs(v) <= z and (z + v) % 2 == 0:
            tot += comb(z, (z + v) // 2)
    return 2 * tot

def check(B, n, label, out, fails):
    F = Full(B, n)
    sizes = [len(c) for c in F.classes]
    if len(sizes) != 3:
        return None
    ev = [i for i in range(3) if sizes[i] % 2 == 0]
    od = [i for i in range(3) if sizes[i] % 2 == 1]
    if len(ev) != 1 or len(od) != 2:
        return None
    X, Y, Z = F.classes[ev[0]], F.classes[od[0]], F.classes[od[1]]
    x, y, z = len(X), len(Y), len(Z)
    sX, sY, sZ = F.csum[ev[0]], F.csum[od[0]], F.csum[od[1]]
    def bad(cond, what):
        if not cond:
            fails.append((label, n, B, what))
            print('FAILURE', label, n, B, what, flush=True)
    # (T<) and the cover
    bad(int((F.LOW & ~F.N).sum()) == 0, '(T<)')
    bad(int((F.BAD & ~F.F0 & ~F.Np & ~F.II & ~F.III).sum()) == 0, '(R0)')
    # (a)
    bad(len(F.sets[3 ** F.j0][0]) == 0, '(a)')
    IIeq = F.II & (sY == sZ)
    IIne = F.II & (sY != sZ)
    nII, nEq, nNe = 2 * int(F.II.sum()), 2 * int(IIeq.sum()), 2 * int(IIne.sum())
    BX = [B[i] for i in X]
    BY = [B[i] for i in Y]
    BZ = [B[i] for i in Z]
    prime3 = lambda d: d % 3 != 0
    NXY = subset_codes(BX + BY, n, prime3)
    NXZ = subset_codes(BX + BZ, n, prime3)
    NYZ = subset_codes(BY + BZ, n, prime3)
    F0YZ = subset_codes(BY + BZ, n, lambda d: d == 1)
    NpYZ = np.setdiff1d(NYZ, F0YZ)
    bad(2 * len(NXY) <= NU[x + y], 'NU(x+y)')
    bad(2 * len(NXZ) <= NU[x + z], 'NU(x+z)')
    bad(2 * len(NpYZ) <= NP[y + z], 'NP(y+z)')
    R = F.rows(F.II)
    if len(R):
        eqrow = (sY[F.II] == sZ[F.II])
        tau = norm_codes(np.concatenate([R[:, X], -R[:, Y]], axis=1))
        bad(bool(np.isin(tau, NXY).all()), 'tau in N(X u Y)')
        tau2 = norm_codes(np.concatenate([R[:, X], -R[:, Z]], axis=1))
        bad(bool(np.isin(tau2, NXZ).all()), 'tau in N(X u Z)')
        rho = norm_codes(np.concatenate([R[:, Y], -R[:, Z]], axis=1))
        bad(bool(np.isin(rho, NYZ).all()), 'rho in N(Y u Z)')
        bad(bool(np.isin(rho[~eqrow], NpYZ).all()), "(c): rho in N'(Y u Z) for unequal sums")
    eb1 = exact_b(NXY, x, y, z)
    eb2 = exact_b(NXZ, x, z, y)
    bad(nEq <= eb1 <= 2 * len(NXY) * M(z) <= NU[x + y] * M(z), '(b) with X u Y')
    bad(nEq <= eb2 <= 2 * len(NXZ) * M(y) <= NU[x + z] * M(y), '(b) with X u Z')
    bad(nNe <= 2 * len(NpYZ) * 2 ** x <= NP[y + z] * 2 ** x, '(c) number')
    bad(nNe <= 2 * len(NpYZ) * M(x), 'aside of the referee (not a clause of the text): unequal sums <= |N\'(Y u Z)| M(x)')
    r6 = min(NU[x + y] * M(z), NU[x + z] * M(y)) + NP[y + z] * 2 ** x
    bad(nII <= r6, "(R6'')")
    res = dict(label=label, n=n, split=(x, y, z), II=nII, eq=nEq, ne=nNe, exactb=min(eb1, eb2), NXY=2 * len(NXY), NXZ=2 * len(NXZ),
               NpYZ=2 * len(NpYZ), r6=r6, III=2 * int((F.III & ~F.F0).sum()), Np=2 * int(F.Np.sum()), bad=2 * int(F.BAD.sum()),
               bydiv={d: 2 * len(F.sets[d][0]) for d in F.sets if len(F.sets[d][0])})
    out.append(res)
    return res

def named(out, fails):
    r = check([3, 9, 21, 27, 57, 75] + [32] * 9 + [67] * 9, 105, 'the family of Remark L996\' on Z_105', out, fails)
    print(r, flush=True)
    B = [140, 385, 1715, 1855, 3006, 3009, 3430, 4005, 5005, 5005, 5005, 5390, 6860, 8010, 8013, 8435, 8470, 10010, 10010, 10010,
         10150, 11725, 13017, 13475]
    t = time.time()
    r = check(B, 15015, 'the family with 11 and 13 on Z_15015', out, fails)
    print(r, '%.0f s' % (time.time() - t), flush=True)
    # my family for unequal sums: on Z_15, X six equal elements, Y and Z each (5,1,1,1,1) modulo 5, the classes of five together
    X = [crt([0, 0], [3, 5])] * 6
    Y = [crt([1, 0], [3, 5])] * 5 + [crt([1, k], [3, 5]) for k in (1, 2, 3, 4)]
    Z = [crt([2, 0], [3, 5])] * 5 + [crt([2, k], [3, 5]) for k in (1, 2, 3, 4)]
    r = check(X + Y + Z, 15, 'referee: X six equal, Y and Z (5,1,1,1,1) modulo 5 on Z_15 (by hand: 8064 equal, 7120 unequal)', out, fails)
    print(r, flush=True)
    # the same with 7: Y and Z (3,1^6) modulo 7 as well is not possible beside (5,1,1,1,1); put the class of five of 5 on one residue of 7
    X = [crt([0, 0, 0], [3, 5, 7])] * 6
    Y = [crt([1, 0, 0], [3, 5, 7])] * 3 + [crt([1, 0, k], [3, 5, 7]) for k in (1, 2)] + [crt([1, k, k + 2], [3, 5, 7]) for k in (1, 2, 3, 4)]
    Z = [crt([2, 0, 0], [3, 5, 7])] * 3 + [crt([2, 0, k], [3, 5, 7]) for k in (1, 2)] + [crt([2, k, k + 2], [3, 5, 7]) for k in (1, 2, 3, 4)]
    r = check(X + Y + Z, 105, 'referee: the same with (3,1^6) modulo 7 on Z_105', out, fails)
    print(r, flush=True)
    # (10,2,2,2,2) for Y u Z with Y in one class (by hand: 924 unequal at 15)
    X = [crt([0, 0], [3, 5])] * 2 + [crt([0, k], [3, 5]) for k in (1, 2, 3, 4)]
    Y = [crt([1, 0], [3, 5])] * 9
    Z = [crt([2, 0], [3, 5])] + [crt([2, k], [3, 5]) for k in (1, 1, 2, 2, 3, 3, 4, 4)]
    r = check(X + Y + Z, 15, 'referee: Y u Z (10,2,2,2,2), Y in one class, X (2,1,1,1,1) on Z_15 (by hand: 924 unequal)', out, fails)
    print(r, flush=True)

def template(rnd, size, p, kind):
    """residues modulo p for a class of `size` elements"""
    if kind == 'one':
        return [0] * size
    if kind == 'odd':      # all classes of odd size, as many single ones as possible
        if size % 2 == p % 2 or size < p:
            pass
        big = size - (p - 1)
        if big >= 1 and big % 2 == 1:
            return [0] * big + list(range(1, p))
        return [rnd.randrange(p) for _ in range(size)]
    if kind == 'two' and size >= 2:
        a = rnd.randrange(1, size)
        return [0] * a + [1] * (size - a)
    if kind == 'spread':
        return [i % p for i in range(size)]
    if kind == 'pal':
        pal = [rnd.randrange(p) for _ in range(3)]
        return [rnd.choice(pal) for _ in range(size)]
    return [rnd.randrange(p) for _ in range(size)]

def odd_parts(rnd, size, p):
    """size as a sum of p odd parts (size odd, p odd, size >= p), in random order"""
    parts = [1] * p
    rest = (size - p) // 2
    for _ in range(rest):
        k = rnd.randrange(p) if rnd.random() < 0.5 else 0
        parts[k] += 2
    if rnd.random() < 0.5:
        rnd.shuffle(parts)
    return parts

def even_parts(rnd, size, p):
    parts = [0] * p
    for _ in range(size // 2):
        k = rnd.randrange(p) if rnd.random() < 0.4 else 0
        parts[k] += 2
    if rnd.random() < 0.3:
        rnd.shuffle(parts)
    return parts

def expand(parts):
    r = []
    for k, c in enumerate(parts):
        r += [k] * c
    return r

def family(seed, seconds, out, fails):
    rnd = random.Random(seed)
    t0 = time.time()
    splits = [(6, 9, 9)] * 8 + [(4, 13, 7), (4, 11, 9), (6, 11, 7), (10, 7, 7), (8, 9, 7), (2, 11, 11), (2, 13, 9), (6, 13, 5), (8, 11, 5),
                              (4, 15, 5), (4, 9, 7), (6, 7, 5), (4, 5, 5), (2, 9, 9), (8, 7, 5), (6, 7, 7), (4, 7, 7), (6, 5, 5)]
    mods = [[5], [7], [5, 7], [5, 7], [5, 7], [25], [5, 11], [5, 13], [7, 11], [49], [5, 7, 11], [25, 7], [5, 7, 13]]
    cnt = 0
    while time.time() - t0 < seconds:
        x, y, z = rnd.choice(splits)
        ms = rnd.choice(mods)
        a = rnd.choice([1, 1, 1, 2])
        cls = [0, 1, 2]
        rnd.shuffle(cls)
        cols = []          # for each modulus: residues of X, of Y, of Z
        for q in ms:
            p = q
            for pp in (5, 7, 11, 13):
                if q % pp == 0:
                    p = pp
            mode = rnd.choice('AAABBC') if p in (5, 7) else rnd.choice('BCC')
            if mode == 'A' and y >= p and z >= p:
                rx = expand(even_parts(rnd, x, p))
                ry = expand(odd_parts(rnd, y, p))
                rz = expand(odd_parts(rnd, z, p))
            elif mode == 'B' and x >= p - 1:
                if x == p - 1:
                    rx = list(range(1, p))
                else:
                    rx = [0] * (x - p + 1) + list(range(1, p))
                ry = [0] * y
                rz = [0] * z
            elif mode == 'B':
                rx = [i % p for i in range(x)]
                ry = [x % p] * y
                rz = [x % p] * z
            else:
                c = rnd.randrange(p)
                rx, ry, rz = [c] * x, [c] * y, [c] * z
            r = rx + ry + rz
            if q != p:
                dig = [rnd.choice([0, 0, 0, 1]) for _ in r]
                r = [v + p * e for v, e in zip(r, dig)]
            cols.append(r)
        rows = []
        idx = 0
        for size, c in zip((x, y, z), cls):
            res3 = c if a == 1 else 1 + 3 * c
            for i in range(size):
                rows.append(crt([res3] + [col[idx] for col in cols], [3 ** a] + ms))
                idx += 1
        n = 3 ** a
        for q in ms:
            n *= q
        for _ in range(rnd.choice([0, 0, 0, 1, 1, 2])):     # move single elements at one prime
            i = rnd.randrange(len(rows))
            q = rnd.choice(ms)
            rows[i] = (rows[i] + (n // q) * rnd.randrange(1, q)) % n
        r = check(rows, n, 'family seed %d' % seed, out, fails)
        if r is not None:
            cnt += 1
    return cnt

if __name__ == '__main__':
    mode = sys.argv[1]
    out, fails = [], []
    t0 = time.time()
    if mode == 'named':
        named(out, fails)
    else:
        seed = int(sys.argv[2])
        secs = float(sys.argv[3])
        c = family(seed, secs, out, fails)
        print('family, seed %d: %d multisets with one even and two odd classes in %.0f seconds' % (seed, c, time.time() - t0))
        bysplit = {}
        for r in out:
            bysplit.setdefault(r['split'], []).append(r)
        for s in sorted(bysplit):
            L = bysplit[s]
            print('  split', s, 'multisets', len(L), 'with II > 0:', sum(1 for r in L if r['II'] > 0), 'with unequal sums > 0:', sum(1 for r in L if r['ne'] > 0),
                  'largest II', max(r['II'] for r in L), 'largest equal', max(r['eq'] for r in L), 'largest unequal', max(r['ne'] for r in L),
                  "(R6'')", L[0]['r6'])
        best = max(out, key=lambda r: r['ne'])
        print('  the largest number with unequal sums:', best)
        best = max(out, key=lambda r: r['eq'] / max(1, r['exactb']) if r['eq'] else 0)
        print('  nearest to the exact form of (b):', best)
    print('failures:', len(fails), '; multisets checked:', len(out), '; %.0f s' % (time.time() - t0))
