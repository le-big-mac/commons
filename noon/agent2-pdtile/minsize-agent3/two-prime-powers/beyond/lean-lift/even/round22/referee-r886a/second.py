# Referee's second look (R886): own checks of Lemma S886+, Statement U16 (iii'), Remark V+, Remark E, Theorem R886+.
# Part 'tab': the table of Statement U16 (ii) (a, b and the two minima), from the definition in the statement.
# Part 'arith': every number of the added statements formed from its parts.
# Part 'build': multisets of twenty-two elements with first split (8,8,6) and chosen kinds of the unions,
#               counted from the definition over all 4194304 signings at every divisor.
import sys, time, random, itertools
from math import comb
from collections import Counter
import numpy as np
import exactdef
from exactdef import divisors, v3, signs, bad_masks

LARGE = {(4, 4, 4, 2, 2): 128, (6, 4, 2, 2, 2): 120, (8, 2, 2, 2, 2): 112}


def p(k, s):
    if abs(s) > k or (k + s) % 2:
        return 0
    return comb(k, (k + s) // 2)


def a_of(kXp, kX):
    """largest number of signings with five equal class sums 2u (u = +-1) of the union that have one part on X:
    max over the sums sigma_c of a part on X of sum_u prod_c p(kX'(c), 2u - sigma_c)."""
    best = 0
    for sig in itertools.product(*[range(-k, k + 1, 2) for k in kX]):
        tot = 0
        for u in (1, -1):
            pr = 1
            for c in range(5):
                pr *= p(kXp[c], 2 * u - sig[c])
            tot += pr
        best = max(best, tot)
    return best


def tab():
    print("== the table of Statement U16 (ii)")
    nvec = 0
    over = []
    mx_other = 0
    for L, n5 in LARGE.items():
        for perm in sorted(set(itertools.permutations(L))):
            if perm != tuple(L):
                continue
        # ordered classes: the list L in a fixed order, every vector kX <= L with sum 8
        for kX in itertools.product(*[range(l + 1) for l in L]):
            if sum(kX) != 8:
                continue
            nvec += 1
            kXp = tuple(l - k for l, k in zip(L, kX))
            a = a_of(kXp, kX)
            b = a_of(kX, kXp)
            cap = 16 * (n5 + 8)
            s = min(cap, 34 * a + 128) + min(cap, 34 * b + 128)
            if s > 1480:
                over.append((L, kX, a, b, s))
            else:
                mx_other = max(mx_other, s)
            if a > 30 or b > 30:
                print("   a or b above 30:", L, "kX", kX, "a", a, "b", b, "sum of the two minima", s)
    print("   vectors kX in all:", nvec)
    print("   vectors with a sum above 1480:", over)
    print("   largest sum at the other vectors:", mx_other)
    assert nvec == 365
    assert sorted(o[4] for o in over) == [2082, 2082] and all(o[0] == (8, 2, 2, 2, 2) for o in over)
    assert set(o[1] for o in over) == {(0, 2, 2, 2, 2), (8, 0, 0, 0, 0)}
    assert mx_other == 1480
    print("   asserted: 365 vectors; 2082 at (8,2,2,2,2) with X or X' the class of eight only; 1480 elsewhere")


def arith():
    print("== the arithmetic of the added statements")
    E, III, N = 103616, 16192, 8206
    rec = 131498
    kinds = {'a': (22, 11), 'b': (34, 10), 'g': (32, 11)}
    pairs = {}
    for x, y in itertools.combinations_with_replacement('abg', 2):
        pairs[x + y] = (kinds[x][1] + kinds[y][1]) * 96 + kinds[x][0] * kinds[y][0] // 2
    print("   (d+), neither special, by pair of kinds:", pairs)
    assert pairs == {'aa': 2354, 'ab': 2390, 'ag': 2464, 'bb': 2498, 'bg': 2560, 'gg': 2624}
    one = 16 * 96 + max(kinds[k][1] * 96 + kinds[k][0] for k in kinds)
    one_alpha = 16 * 96 + 11 * 96 + 22
    print("   (d+), one special:", one, "; with the other union of kind (alpha) only:", one_alpha)
    assert one == 2624 and one_alpha == 2614
    assert 1480 + 578 == 2058 and 2082 + 34 * 22 // 2 == 2456
    assert max(2624, 2624, 2594, 2058, 2456) == 2624
    assert E + III + 2624 + N == 130638 and 705432 + 130638 == 836070 and rec - 130638 == 860
    # U16 (iii')
    assert 32 * 8 + 34 == 290 and 22 * 8 + 22 * 22 // 2 == 418
    assert E + III + 418 + N == 128432 and 128524 - 128432 == 92 and E + III + 290 + N == 128304
    # V1+
    v1 = [22 * 118 + 512, 16 * 118 + 11 * 118 + 32, 32 * 102 + 34, 2456]
    assert v1 == [3108, 3218, 3298, 2456] and E + III + max(v1) + N == 131312
    assert E + III + 3218 + N == 131232 and rec - 131232 == 266
    v1pairs = max((kinds[x][1] + kinds[y][1]) * 118 + kinds[x][0] * kinds[y][0] // 2
                  for x, y in itertools.combinations_with_replacement('abg', 2))
    assert v1pairs == 3108
    # V2+
    k2 = {'0': (30, 15), 'a': (22, 11), 'b': (34, 10), 'g': (32, 11)}
    v2n = max((k2[x][1] + k2[y][1]) * 96 + k2[x][0] * k2[y][0] // 2
              for x, y in itertools.combinations_with_replacement('0abg', 2))
    v2o = 16 * 96 + max(k2[k][1] * 96 + k2[k][0] for k in k2)
    print("   (V2+): neither special", v2n, "; one special", v2o, "; large, X' the class of eight", 2082 + 34 * 30 // 2)
    assert v2n == 3330 and v2o == 3006 and 2082 + 34 * 30 // 2 == 2592
    assert E + III + 3330 + N == 131344 and rec - 131344 == 154
    # V3+
    v3n = max((k2[x][1] + k2[y][1]) * 118 + k2[x][0] * k2[y][0] // 2
              for x, y in itertools.combinations_with_replacement('0abg', 2))
    assert v3n == 3990 and E + III + 3990 + N == 132004 and 132004 - rec == 506
    assert 30 * 78 + 450 == 2790 and rec - E - III - N == 3484
    v3one = 16 * 118 + max(k2[k][1] * 118 + k2[k][0] for k in k2)
    print("   (V3+): neither special", v3n, "; one special", v3one, "; both special", 32 * 102 + 34,
          "; N_5(A_1) not empty, not large: neither", 30 * 78 + 450, "one", 31 * 78 + 30)
    # Remark E, Theorem R886+
    assert min(16 * 120, 34 * 56 + 128) == 1920 and 34 * 1 + 128 == 162 and 1920 + 162 + 34 == 2116
    assert E + III + 2116 + 7144 == 129068 and 129068 - 128524 == 544
    assert E + III + 2624 + 7998 == 130430
    assert rec - E - N - 3990 == 15686 and rec - E - N - 4118 == 15558
    assert E + 15040 + 3990 + N == 130852 and rec - 130852 == 646
    assert E + 15040 + 2624 + N == 129486 and E + 11200 + 2624 + N == 125646
    print("   every number of statements 8, 9, 10, 13, 14 and of (M2), (M3) asserted")


# ------------------------------------------------------------------ exact counts

def count22(B, n):
    """all 2^22 signings, every divisor: numbers bad in all, of sum 0, |II minus F_0|, |III minus F_0|"""
    h = 11
    S = signs(h)
    N = 1 << 22
    j0, split, classes = exactdef.three_split(B, n)
    anybad = np.zeros(N, dtype=bool)
    f0 = None
    ii = np.zeros(N, dtype=bool)
    iii = np.zeros(N, dtype=bool)
    for d in divisors(n):
        R = exactdef.powers_mod_phi(d)
        M = R[[b % d for b in B]]
        M = np.unique(M, axis=1)
        H1 = S @ M[:h]
        H2 = -(S @ M[h:])
        _, inv = np.unique(np.vstack([H1, H2]), axis=0, return_inverse=True)
        inv = np.asarray(inv).ravel()
        i1, i2 = inv[:1 << h], inv[1 << h:]
        order2 = np.argsort(i2, kind='stable')
        s2 = i2[order2]
        lo = np.searchsorted(s2, i1, side='left')
        hi = np.searchsorted(s2, i1, side='right')
        badd = np.zeros(N, dtype=bool)
        for x in np.nonzero(hi > lo)[0]:
            badd[x + (order2[lo[x]:hi[x]] << h)] = True
        anybad |= badd
        if d == 1:
            f0 = badd.copy()
        elif v3(d) == j0:
            ii |= badd
        elif v3(d) > j0:
            iii |= badd
    return dict(j0=j0, split=split, total=int(anybad.sum()), f0=int(f0.sum()),
                ii_out=int((ii & ~f0).sum()), iii_out=int((iii & ~f0).sum()))


def nprime(A, n, first):
    """N'(A): signings outside sum 0 bad at some divisor prime to 3; and the largest number of them with one
    part on the first `first` elements"""
    m = len(A)
    divs = [d for d in divisors(n) if d % 3 and d > 1]
    masks = bad_masks(A, n, divs)
    bad = np.zeros(1 << m, dtype=bool)
    for d in divs:
        bad |= masks[d]
    bad &= (signs(m).sum(axis=1) != 0)
    idx = np.nonzero(bad)[0]
    rho = int(np.bincount(idx & ((1 << first) - 1)).max()) if len(idx) else 0
    return len(idx), rho


def full_group(A, n):
    """(i, sizes) if A is one full group at level i of 5 (one class modulo 5^(i-1), five classes modulo 5^i)"""
    i = 1
    while n % 5 ** i == 0:
        cl = Counter(a % 5 ** i for a in A)
        if len(cl) > 1:
            if len(cl) == 5:
                return i, tuple(sorted(cl.values(), reverse=True)), cl
            return None
        i += 1
    return None


def kind(A, Y, n):
    fg = full_group(A, n)
    if fg is None:
        return 'alpha'
    i, sizes, cl = fg
    if sizes == (4, 4, 2, 2, 2):
        return 'beta'
    if sizes == (6, 2, 2, 2, 2):
        six = [r for r, c in cl.items() if c == 6][0]
        if sorted(a for a in A if a % 5 ** i == six) == sorted(Y):
            return 'special'
        return 'gamma'
    return 'alpha'


def crt(res, mods):
    n = 1
    for q in mods:
        n *= q
    x = 0
    for r, q in zip(res, mods):
        nq = n // q
        x += r * nq * pow(nq, -1, q)
    return x % n


def perms_of(L):
    return set(itertools.permutations(L))


def vectors(total, caps):
    return [v for v in itertools.product(*[range(c + 1) for c in caps]) if sum(v) == total]


def families():
    fam = {}
    P6 = perms_of((6, 2, 2, 2, 2))
    largev = perms_of((4, 4, 4, 2, 2)) | perms_of((6, 4, 2, 2, 2)) | perms_of((8, 2, 2, 2, 2))
    gg = []
    for kY in vectors(6, (6,) * 5):
        for s2 in P6:
            kX = tuple(a - b for a, b in zip(s2, kY))
            if min(kX) < 0 or kY[s2.index(6)] == 6:
                continue
            for s3 in P6:
                kXp = tuple(a - b for a, b in zip(s3, kY))
                if min(kXp) < 0 or kY[s3.index(6)] == 6:
                    continue
                if tuple(a + b for a, b in zip(kX, kXp)) in largev:
                    continue
                gg.append((kX, kXp, kY))
    fam['gg'] = gg                                   # both unions of kind (gamma), A_1 not large
    sp = []
    for kXp in vectors(8, (8,) * 5):
        kX = (0, 2, 2, 2, 2)
        if tuple(a + b for a, b in zip(kX, kXp)) in largev:
            continue
        sp.append((kX, kXp, (6, 0, 0, 0, 0)))
    fam['special'] = sp                               # A_2 special, A_1 not large
    h6 = []
    for kX in vectors(8, (0, 4, 4, 4, 4)):
        h6.append((kX, tuple(a - b for a, b in zip((0, 4, 4, 4, 4), kX)), (6, 0, 0, 0, 0)))
    fam['h6'] = h6                                    # B one full group (6,4,4,4,4), Y its class of six
    ex = []
    for kY in vectors(6, (6,) * 5):
        ex.append(((0, 2, 2, 2, 2), (8, 0, 0, 0, 0), kY))
    fam['eight'] = ex                                 # A_1 large (8,2,2,2,2), X' its class of eight
    return fam


def residues7(sizes, rng):
    """residues modulo 7 for the 22 elements (X, X', Y in this order)"""
    mode = rng.random()
    out = []
    if mode < 0.2:
        return [0] * 22
    if mode < 0.45:
        return [rng.randrange(7) for _ in range(22)]
    if mode < 0.75:
        # pairs: consecutive elements two by two on the members of Z_7 in turn, a random start for each class
        for m in sizes:
            st = rng.randrange(7)
            out += [(st + i // 2) % 7 for i in range(m)]
        return out
    # blocks
    for m in sizes:
        pool = [rng.randrange(7) for _ in range(rng.choice([1, 2, 3, 4, 7]))]
        out += [rng.choice(pool) for _ in range(m)]
    return out


def build(seed, secs):
    rng = random.Random(seed)
    fam = families()
    print("== built multisets; vectors in the families:", {k: len(v) for k, v in fam.items()}, flush=True)
    t0 = time.time()
    st = Counter()
    mx = Counter()
    arg = {}
    names = list(fam)
    while time.time() - t0 < secs:
        f = rng.choice(names + ['gg', 'h6'])
        kX, kXp, kY = rng.choice(fam[f])
        if f == 'h6' and rng.random() < 0.3:
            kX, kXp, kY = (0, 2, 2, 2, 2), (0, 2, 2, 2, 2), (6, 0, 0, 0, 0)       # both unions special
        e = rng.choice([1, 1, 2])
        n = 3 * 5 ** e * 7
        r5 = []
        for kv in (kX, kXp, kY):
            cls = []
            for c in range(5):
                cls += [c] * kv[c]
            rng.shuffle(cls)
            r5.append(cls)
        r7 = residues7((8, 8, 6), rng)
        B = []
        pos = 0
        deep = {}
        deepmode = rng.random()
        for t, cls in enumerate(r5):
            for c in cls:
                if e == 2:
                    if deepmode < 0.4:
                        c5 = c                         # nothing at the second level
                    elif deepmode < 0.7:
                        c5 = c + 5 * rng.randrange(5)
                    else:
                        deep.setdefault((t, c), rng.randrange(5))
                        deep[(t, c)] = (deep[(t, c)] + 1) % 5
                        c5 = c + 5 * deep[(t, c)]
                else:
                    c5 = c
                B.append(crt([t, c5, r7[pos]], [3, 5 ** e, 7]))
                pos += 1
        X, Xp, Y = B[:8], B[8:16], B[16:]
        r = count22(B, n)
        assert r['split'] == (8, 8, 6) and r['j0'] == 1 and r['f0'] == 705432
        Sp = r['ii_out'] - 103616
        assert Sp >= 0
        n1, _ = nprime(X + Xp, n, 8)
        n2, rho2 = nprime(X + Y, n, 8)
        n3, rho3 = nprime(Xp + Y, n, 8)
        k2, k3 = kind(X + Y, Y, n), kind(Xp + Y, Y, n)
        fg1 = full_group(X + Xp, n)
        large = fg1 is not None and fg1[1] in LARGE
        fgB = full_group(B, n)
        st['multisets'] += 1
        st['family ' + f] += 1
        st['kinds (%s, %s), A_1 %s' % (k2, k3, 'large' if large else 'not large')] += 1
        # the kinds (the proof of Statement U14)
        for (k, nn, rho) in ((k2, n2, rho2), (k3, n3, rho3)):
            assert nn <= 34
            if k == 'alpha':
                assert nn <= 22 and rho <= 11, ('kind alpha', B, n, nn, rho)
            if k == 'beta':
                assert nn <= 34 and rho <= 10, ('kind beta', B, n, nn, rho)
            if k == 'gamma':
                assert nn <= 32 and rho <= 11, ('kind gamma', B, n, nn, rho)
            if k == 'special':
                assert nn <= 32 and rho <= 16, ('special', B, n, nn, rho)
        # Lemma S886+ (f+), Theorem R886+ (iii)
        assert Sp <= 2624, ('LEMMA S886+ FAILS', B, n, Sp)
        assert r['total'] - 705432 <= 130638, ('THEOREM FAILS', B, n, r['total'])
        if r['total'] > 836930:
            print("MORE THAN 836930:", r['total'], n, B, flush=True)
        nsp = (k2 == 'special') + (k3 == 'special')
        if not large:
            assert n1 <= 96
            if nsp == 0:
                assert Sp <= (rho2 + rho3) * n1 + n2 * n3 // 2, ('(a) fails', B, n, Sp)
            if nsp == 1:
                # the referee's remark: then the other union is of kind (alpha)
                assert 'alpha' in (k2, k3), ('one special, the other not alpha, A_1 not large', B, n, k2, k3)
                assert Sp <= 2614
            if nsp == 2:
                assert Sp <= 2594
        else:
            L = fg1[1]
            i = fg1[0]
            cX = Counter(a % 5 ** i for a in Xp)
            cXX = Counter(a % 5 ** i for a in X)
            if L == (8, 2, 2, 2, 2) and (8 in cX.values() or 8 in cXX.values()):
                assert Sp <= 2456
                if 8 in cX.values() and n3 > 22:
                    assert k2 == 'special', ("(e+): n_3 > 22 but A_2 not special", B, n)
                if 8 in cXX.values() and n2 > 22:
                    assert k3 == 'special', ("(e+): n_2 > 22 but A_3 not special", B, n)
            else:
                assert Sp <= 2058
        # Statement U16 (iii'): no live level of 5 in A_1 is hard to tell in general; under (6,4,4,4,4) with Y
        # the class of six A_1 is the four classes of four
        if f == 'h6':
            assert fgB is not None and fgB[1] == (6, 4, 4, 4, 4)
            assert n1 <= 8, ("Fact E16 / (iii')", B, n, n1)
            if nsp == 2:
                assert Sp <= 290
                key = 'h6, both special'
            else:
                assert nsp == 0, ("under (6,4,4,4,4) one special union only", B, n)
                assert k2 == 'alpha' and k3 == 'alpha'
                assert Sp <= 418, ("(iii') 418 fails", B, n, Sp)
                key = 'h6, neither special'
                if Sp > 290:
                    print("   ABOVE 290 with unions not special:", Sp, n, B, flush=True)
                    st['h6 not special above 290'] += 1
        else:
            key = 'kinds (%s, %s), A_1 %s' % (k2, k3, 'large' if large else 'not large')
        for nm, val in (('S', Sp), ('n1', n1), ('total', r['total'])):
            if val > mx[(key, nm)]:
                mx[(key, nm)] = val
                if nm == 'S':
                    arg[key] = (n, B)
    print("seed", seed, "seconds %.0f" % (time.time() - t0))
    for k in sorted(st):
        print("   ", k, st[k])
    print("largest |S'|, n_1 and number of bad signings by case:")
    for key in sorted(set(k for (k, _) in mx)):
        print("    %-52s |S'| %5d   n_1 %4d   bad %7d" % (key, mx[(key, 'S')], mx[(key, 'n1')], mx[(key, 'total')]))
    for key in ('kinds (gamma, gamma), A_1 not large', 'h6, neither special'):
        if key in arg:
            print("    largest |S'| of", key, "at", arg[key])
    print("ALL ASSERTIONS HELD")


if __name__ == '__main__':
    what = sys.argv[1]
    if what == 'tab':
        tab()
    elif what == 'arith':
        arith()
    else:
        build(int(sys.argv[2]), float(sys.argv[3]))
