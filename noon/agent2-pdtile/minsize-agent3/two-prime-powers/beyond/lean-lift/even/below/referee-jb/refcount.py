# Referee's test of Lemma J1 (iii), (iv), (J2), (J3), (J4), Remark R and of Theorem V on the decorations met.
# Every signing, every divisor (reflib.bad_sets).  usage: refcount.py SEED TLIMIT size size ...
import sys, random, time
from math import comb, gcd
import numpy as np
from reflib import (bad_sets, union, divisors, deco_values, deco_counts, classes, part_prime_to_3,
                    fully_live, lcm, central, prime_factors)

SEED = int(sys.argv[1])
TLIMIT = float(sys.argv[2])
SIZES = [int(a) for a in sys.argv[3:]]
rng = random.Random(SEED)
T0 = time.time()

E385 = [8, 9, 16, 21, 34, 47, 50, 60, 61, 63, 69, 79, 90, 165, 220, 241, 257, 261, 272, 273, 287, 290, 348, 381]

stats = {}      # key -> (ratio, description)
counts = {}     # family -> [multisets, with N' nonempty]
tallies = dict(identity_checks=0, identity_nonzero=0, j1iv_checks=0, j1iv_equal_nonzero=0, j2_class_checks=0,
               j4_elt_checks=0, oddJ2fail=0, odd_with_Np=0, odd_multisets=0, Lstar_smaller=0, R_checks=0,
               Va_checks=0, Vb_checks=0, deco_r_odd=0, Va_checks_r_odd=0, live_beyond_primes=0)


def note(key, ratio, desc):
    if key not in stats or ratio > stats[key][0]:
        stats[key] = (ratio, desc)


def check(B, n, fam):
    m = len(B)
    size = 1 << m
    even = (m % 2 == 0)
    desc = "%s m=%d n=%d B=%s" % (fam, m, n, sorted(B))
    bad = bad_sets(B, n)
    L = part_prime_to_3(n)
    F0 = bad[1]
    assert int(F0.sum()) == (comb(m, m // 2) if even else 0), desc
    Np = union(bad, divisors(L), size) & ~F0
    nNp = int(Np.sum())
    allbad = union(bad, divisors(n), size)
    nbad = int(allbad.sum())
    c = counts.setdefault(fam, [0, 0])
    c[0] += 1
    c[1] += (nNp > 0)
    if not even:
        tallies['odd_multisets'] += 1
        tallies['odd_with_Np'] += (nNp > 0)

    # ---- (J2): every divisor M of L, every occupied class modulo M
    oddfail = False
    for M in divisors(L):
        cM = int((union(bad, divisors(M), size) & ~F0).sum())
        cl = classes(B, M)
        hmax = max(len(v) for v in cl.values())
        for x, idx in cl.items():
            h = len(idx)
            holds = cM * 2 ** h * 10 ** 6 < 9271 * central(h) * 2 ** m
            if even:
                tallies['j2_class_checks'] += 1
                assert holds, ("J2", desc, M, x, h, cM)
            elif not holds:
                oddfail = True
        if even:
            ratio = cM * 2 ** hmax * 10 ** 6 / (9271 * central(hmax) * 2 ** m)
            note(('J2 any M|L', m), ratio, desc + " M=%d h=%d count=%d" % (M, hmax, cM))
            if M == L:
                note(('J2 M=L', m), ratio, desc + " h=%d N'=%d" % (hmax, nNp))
                note(('J2 M=L', 'all'), ratio, desc + " h=%d N'=%d" % (hmax, nNp))
                # ---- (J3)
                assert nNp * 10 ** 7 < 46355 * 2 ** m, ("J3", desc)
                note(('J3', m), nNp * 10 ** 7 / (46355 * 2 ** m), desc + " N'=%d" % nNp)
                if hmax >= 3:
                    assert nNp * 10 ** 9 < 3476625 * 2 ** m, ("J3 class>=3", desc)
                    note(('J3 class>=3', m), nNp * 10 ** 9 / (3476625 * 2 ** m), desc + " h=%d N'=%d" % (hmax, nNp))
                if hmax >= 5:
                    assert nNp * 10 ** 10 < 28971875 * 2 ** m, ("J3 class>=5", desc)
                    note(('J3 class>=5', m), nNp * 10 ** 10 / (28971875 * 2 ** m), desc + " h=%d N'=%d" % (hmax, nNp))
    if oddfail:
        tallies['oddJ2fail'] += 1

    # ---- (J4): every distinct element
    if even:
        mult = classes(B, n)
        gmax = max(len(v) for v in mult.values())
        for x, idx in mult.items():
            g = len(idx)
            tallies['j4_elt_checks'] += 1
            assert nbad * 2 ** g * 10 ** 6 < 1182175 * central(g) * 2 ** m, ("J4", desc, x, g, nbad)
        note(('J4', m), nbad * 2 ** gmax * 10 ** 6 / (1182175 * central(gmax) * 2 ** m),
             desc + " g=%d nbad=%d" % (gmax, nbad))
        if gmax < m - 1:
            note(('J4 not m-1 equal', m), nbad * 2 ** gmax * 10 ** 6 / (1182175 * central(gmax) * 2 ** m),
                 desc + " g=%d nbad=%d" % (gmax, nbad))

    # ---- Remark R
    live = [d for d in divisors(L) if d > 1 and fully_live(B, n, d)]
    Ls = 1
    for d in live:
        Ls = lcm(Ls, d)
    tallies['R_checks'] += 1
    tallies['live_beyond_primes'] += any(any(p not in live for p in prime_factors(d)) for d in live)
    tallies['Lstar_smaller'] += (Ls < L)
    NpS = union(bad, divisors(Ls), size) & ~F0
    assert np.array_equal(NpS, Np), ("R: N' is not N'_(L*)", desc, Ls)
    assert np.array_equal(union(bad, live, size) & ~F0, Np), ("R: N' is not the fully live part", desc, live)
    if even:
        cl = classes(B, Ls)
        hs = max(len(v) for v in cl.values())
        for x, idx in cl.items():
            h = len(idx)
            assert nNp * 2 ** h * 10 ** 6 < 9271 * central(h) * 2 ** m, ("R bound", desc, Ls, x, h)
        note(('R', m), nNp * 2 ** hs * 10 ** 6 / (9271 * central(hs) * 2 ** m), desc + " L*=%d h*=%d N'=%d" % (Ls, hs, nNp))

    # ---- Lemma J1 (iii), (iv) and Theorem V on the decorations: pairs (M, class)
    pairs = []
    clL = classes(B, L)
    byL = sorted(clL.items(), key=lambda kv: len(kv[1]))
    pairs.append((L, byL[-1][0]))
    pairs.append((L, byL[0][0]))
    if m <= 14:
        for x, _ in byL[1:-1]:
            pairs.append((L, x))
    else:
        pairs.append((L, rng.choice(byL)[0]))
    cln = classes(B, n)
    byn = sorted(cln.items(), key=lambda kv: len(kv[1]))
    pairs.append((n, byn[-1][0]))
    pairs.append((n, byn[0][0]))
    for M in divisors(n):
        if M not in (L, n):
            clM = classes(B, M)
            byM = sorted(clM.items(), key=lambda kv: len(kv[1]))
            pairs.append((M, byM[-1][0]))
            if m <= 14:
                pairs.append((M, rng.choice(byM)[0]))
    for (M, x) in sorted(set(pairs)):
        idx = [i for i, b in enumerate(B) if b % M == x]
        h = len(idx)
        Dp = [(b - x) % M for b in B if b % M != x]
        r = len(Dp)
        assert h + r == m and h >= 1
        vals = deco_values(Dp, M)
        S_all, S_new, Ksum = deco_counts(vals, r, h)
        badM = union(bad, divisors(M), size)
        cAll = int(badM.sum())
        cNew = int((badM & ~F0).sum())
        tallies['identity_checks'] += 1
        tallies['identity_nonzero'] += (cNew > 0)
        assert S_new == cNew, ("J1 (iii) first identity", desc, M, x, S_new, cNew)
        assert S_all == cAll, ("J1 (iii) second identity", desc, M, x, S_all, cAll)
        if even:
            tallies['j1iv_checks'] += 1
            assert cNew <= central(h) * (Ksum - 2 ** r), ("J1 (iv)", desc, M, x)
            assert cAll <= central(h) * Ksum, ("J1 (iv) all", desc, M, x)
            if cNew > 0:
                rat = cNew / (central(h) * (Ksum - 2 ** r))
                note(('J1(iv) count/first bound', 'all'), rat, desc + " M=%d x=%d h=%d" % (M, x, h))
                tallies['j1iv_equal_nonzero'] += (cNew == central(h) * (Ksum - 2 ** r))
        if r >= 1:
            tallies['deco_r_odd'] += (r % 2)
            tallies['Vb_checks'] += 1
            assert (Ksum - 2 ** r) * 10 ** 12 <= 182174603146 * 2 ** r, ("Theorem V (b)", desc, M, x, Ksum, r)
            note(('K_same-1, any odd modulus', 'all'), (Ksum - 2 ** r) / 2 ** r, desc + " M=%d x=%d r=%d" % (M, x, r))
            if M % 3 != 0:
                tallies['Va_checks'] += 1
                tallies['Va_checks_r_odd'] += (r % 2)
                assert (Ksum - 2 ** r) * 10 ** 6 < 9271 * 2 ** r, ("Theorem V (a)", desc, M, x, Ksum, r)
                note(('K_same-1, modulus prime to 3', 'all'), (Ksum - 2 ** r) / 2 ** r,
                     desc + " M=%d x=%d r=%d" % (M, x, r))
        else:
            assert Ksum == 1


# ------------------------------------------------------------------ families
def partitions(total, maxparts, largest=None):
    if largest is None:
        largest = total
    if total == 0:
        yield []
        return
    if maxparts == 0:
        return
    for first in range(min(total, largest), 0, -1):
        for rest in partitions(total - first, maxparts - 1, first):
            yield [first] + rest


def from_list(parts, p, shift):
    B = []
    for t, s in enumerate(parts):
        B += [(t + shift) % p] * s
    return B


def lift(B, p, n):
    """random lift of residues modulo p to Z_n (p | n)"""
    return [(b + p * rng.randrange(n // p)) % n for b in B]


def crt(a, pa, b, pb):
    for t in range(pa * pb):
        if t % pa == a and t % pb == b:
            return t


def families(m):
    even = (m % 2 == 0)
    # 1. all lists modulo 5 and 7, clean; the largest class not at 0
    for p in (5, 7):
        for parts in partitions(m, p):
            ev = all(s % 2 == 0 for s in parts)
            yield ("list%d %s" % (p, "even" if ev else "other"), from_list(parts, p, 2), p)
            if ev and even:
                for n in ((15, 25, 35) if p == 5 else (21, 35, 49)):
                    if True:
                        yield ("list%d even lifted" % p, lift(from_list(parts, p, 3), p, n), n)
    if not even:
        for _ in range(12):
            n = rng.choice([15, 21, 25, 35, 45])
            yield ("odd random", [rng.randrange(n) for _ in range(m)], n)
            x = rng.randrange(1, 5)
            dec = [1, 2, 3, 4] if rng.random() < 0.5 else [1, 1, 2, 2, 3, 3, 4, 4]
            h = m - len(dec)
            n = rng.choice([5, 15, 45])
            yield ("odd heavy class", [crt((x) % 5, 5, rng.randrange(n // 5), n // 5) if n > 5 else x for _ in range(h)]
                   + [crt((x + dl) % 5, 5, rng.randrange(n // 5), n // 5) if n > 5 else (x + dl) % 5 for dl in dec], n)
        return
    # 2. joint even lists at 5 and at 7 on Z_35 and Z_105
    ev5 = [q for q in partitions(m, 5) if all(s % 2 == 0 for s in q) and len(q) == 5]
    ev7 = [q for q in partitions(m, 7) if all(s % 2 == 0 for s in q) and len(q) == 7]
    for _ in range(14):
        if not ev5:
            break
        a = from_list(rng.choice(ev5), 5, 0)
        b = from_list(rng.choice(ev7), 7, 0) if (ev7 and rng.random() < 0.7) else [rng.randrange(7) for _ in range(m)]
        rng.shuffle(b)
        B = [crt(x, 5, y, 7) for x, y in zip(a, b)]
        yield ("joint 5,7 on Z_35", B, 35)
        if True:
            yield ("joint 5,7 on Z_105", lift(B, 35, 105), 105)
    # 3. N24's multiset on Z_385 cut down
    for mod in (385, 35, 55, 77):
        k = (10 if m <= 14 else 6) if mod == 385 else 10
        for _ in range(k):
            yield ("N24 cut, random, mod %d" % mod, [b % mod for b in rng.sample(E385, m)], mod)
        best = []
        for _ in range(400):
            S = rng.sample(E385, m)
            c5 = [sum(1 for b in S if b % 5 == t) for t in range(5)]
            c7 = [sum(1 for b in S if b % 7 == t) for t in range(7)]
            if all(s % 2 == 0 and s > 0 for s in c5):
                best.append((sum(s % 2 for s in c7), sorted(S)))
        best.sort()
        seen = []
        for sc, S in best:
            if S not in seen:
                seen.append(S)
            if len(seen) >= (6 if mod != 385 else 4):
                break
        for S in seen:
            yield ("N24 cut, even at 5, mod %d" % mod, [b % mod for b in S], mod)
    # 4. a heavy class modulo L, not at 0, spread over several elements when 3 | n
    decoL = {
        5: [[1, 1, 2, 2, 3, 3, 4, 4], [1, 1, 1, 1, 2, 2, 3, 3, 4, 4], [1, 1, 1, 1, 2, 2, 2, 2, 3, 3, 4, 4],
            [1, 1, 1, 1, 2, 2, 2, 2, 3, 3, 3, 3, 4, 4, 4, 4], [1, 2, 3, 4], [1, 1, 2, 2, 3, 3]],
        25: [[1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 10, 10, 15, 15, 20, 20], [1, 6, 2, 7, 3, 8, 4, 9],
             [5, 5, 10, 10, 15, 15, 20, 20], [1, 1, 2, 2, 3, 3, 4, 4, 5, 10, 15, 20], [1, 1, 7, 7, 13, 13, 19, 19],
             [1, 1, 2, 2, 3, 3, 4, 4, 5, 5]],
        7: [[1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6], [1, 2, 3, 4, 5, 6]],
        35: [[7, 7, 14, 14, 21, 21, 28, 28], [7, 7, 14, 14, 21, 21, 28, 28, 5, 5], [7, 7, 14, 14, 21, 21, 28, 28, 5, 30],
             [7, 7, 14, 14, 21, 21, 28, 28, 5, 10, 15, 20, 25, 30], [5, 5, 10, 10, 15, 15, 20, 20, 25, 25, 30, 30],
             [1, 1, 2, 2, 3, 3, 4, 4], [8, 8, 16, 16, 24, 24, 32, 32]],
        55: [[11, 11, 22, 22, 33, 33, 44, 44], [11, 11, 22, 22, 33, 33, 44, 44, 5, 5]],
    }
    for L, decs in decoL.items():
        for dec in decs:
            if len(dec) > m - 1:
                continue
            for three in (1, 3, 9):
                n = L * three
                x = rng.randrange(1, L)
                h = m - len(dec)
                B = [crt(x, L, rng.randrange(three), three) for _ in range(h)]
                B += [crt((x + dl) % L, L, rng.randrange(three), three) for dl in dec]
                yield ("heavy class not at 0, L=%d" % L, B, n)
    # 5. one heavy element beside a small decoration (for (J4))
    decoN = {
        3: [[1, 1, 2, 2], [1, 1, 1, 1, 2, 2, 2, 2], [1, 1, 2, 2, 2, 2], [1, 2], [1, 1, 1, 2, 2, 2]],
        9: [[1, 1, 2, 2, 3, 3, 6, 6], [1, 4, 2, 5, 3, 3, 6, 6], [1, 4, 2, 5], [1, 4, 7, 2, 5, 8], [1, 1, 2, 2, 3, 6],
            [1, 1, 1, 1, 2, 2, 2, 2, 3, 3, 6, 6], [1, 1, 4, 4, 2, 2, 5, 5], [3, 3, 6, 6, 1, 2]],
        27: [[1, 1, 2, 2, 3, 3, 6, 6, 9, 9, 18, 18], [9, 9, 18, 18, 3, 3, 6, 6], [1, 1, 2, 2, 9, 9, 18, 18],
             [1, 10, 2, 11, 3, 12, 6, 15]],
        15: [[5, 5, 10, 10, 3, 3, 6, 6, 9, 9, 12, 12], [5, 5, 10, 10], [5, 5, 10, 10, 3, 6, 9, 12], [1, 1, 2, 2, 4, 4, 8, 8],
             [3, 3, 6, 6, 9, 9, 12, 12]],
        45: [[15, 15, 30, 30, 5, 5, 10, 10, 9, 9, 18, 18, 27, 27, 36, 36], [15, 15, 30, 30, 5, 5, 10, 10]],
        21: [[7, 7, 14, 14], [7, 7, 14, 14, 3, 3, 6, 6, 9, 9, 12, 12, 15, 15, 18, 18]],
    }
    for n, decs in decoN.items():
        for dec in decs:
            if len(dec) > m - 1:
                continue
            x = rng.randrange(1, n)
            yield ("heavy element, designed", [x] * (m - len(dec)) + [(x + dl) % n for dl in dec], n)
    for n in (9, 15, 27, 45, 63, 75, 105):
        for _ in range(4):
            r = rng.choice([1, 2, 3, 4, 6, 8])
            x = rng.randrange(n)
            dec = []
            while len(dec) < r:
                dl = rng.randrange(1, n)
                dec += [dl, dl] if (rng.random() < 0.6 and len(dec) + 2 <= r) else [dl]
            yield ("heavy element, random decoration", [x] * (m - r) + [(x + dl) % n for dl in dec], n)
    # 6. random
    for n in (15, 21, 25, 35, 45, 49, 55, 63, 75, 105, 175):
        for _ in range(3 if m <= 14 else 2):
            yield ("random", [rng.randrange(n) for _ in range(m)], n)
            if n >= m:
                yield ("random set", rng.sample(range(n), m), n)
            half = [rng.randrange(n) for _ in range(m // 2)]
            yield ("random doubled", half + half, n)
            small = rng.sample(range(n), 4)
            yield ("random on four elements", [rng.choice(small) for _ in range(m)], n)


stopped = False
done = {}
for m in SIZES:
    k = 0
    for fam, B, n in families(m):
        if time.time() - T0 > TLIMIT:
            stopped = True
            break
        assert len(B) == m and all(0 <= b < n for b in B), (fam, B, n)
        check(B, n, fam + (" (odd size)" if m % 2 else ""))
        k += 1
    done[m] = k
    print("size %d: %d multisets, %.0f s so far" % (m, k, time.time() - T0), flush=True)
    if stopped:
        break

print("seed", SEED, "sizes asked", SIZES, "STOPPED AT THE TIME LIMIT" if stopped else "all families run to their end")
print("multisets by size:", done)
print("--- families: multisets, of them with N' nonempty")
for fam in sorted(counts):
    print("  %-50s %6d %6d" % (fam, counts[fam][0], counts[fam][1]))
print("  total %d, with N' nonempty %d" % (sum(v[0] for v in counts.values()), sum(v[1] for v in counts.values())))
print("--- tallies")
for k in tallies:
    print("  %-24s %d" % (k, tallies[k]))
print("--- largest ratios count/bound met (no assertion failed if this line is reached)")
for key in sorted(stats, key=lambda t: (t[0], str(t[1]))):
    print("  %-34s %-4s %.10f   at %s" % (key[0], key[1], stats[key][0], stats[key][1]))
