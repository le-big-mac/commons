# Referee's test of Lemma III12 on multisets B of twenty elements with first split (12,4,4): B = C u Y u Z.
# Every signing of B, every divisor of n, exact (rf_lib): the signing is (iC, iW), iC a signing of C (4096), iW of
# Y u Z (256); it is bad at d exactly if the vector of C under iC equals minus the vector of Y u Z under iW.
# ASSERTED for every multiset (a failure is printed as VIOLATION and counted, the run goes on):
#   A0 the first split is (12,4,4);  A1 (Lemma T, first case) a signing bad at d with 0 < v_3(d) < j_0 is in F_0 u N;
#   A2 every signing of III \ (F_0 u N'(B)) has its part on C in O*(C) (O*(C) counted from C alone), sigma(Y) = 0, sigma(Z) = 0;
#   A3 |III \ (F_0 u N'(B))| <= 36 |O*(C)|;  A4 |O*(C)| <= the number of its row, <= 146;  A5 <= 5256;
#   A6 bad outside F_0 <= 34368 (the text's Theorem R (i));  A7 <= 34434 (the record 219190 not passed).
# usage: row20.py SEED SECONDS MODE   (MODE: named | t12 | mixed)
import sys, time, random
import numpy as np
import rf_lib as L
import o12

S12 = L.signs(12)
S8 = L.signs(8)
SUMC = S12.sum(axis=1).astype(int)
SUMY = S8[:, :4].sum(axis=1).astype(int)
SUMZ = S8[:, 4:].sum(axis=1).astype(int)


def ostar_array(C, n):
    j, sizes, parts = L.split3(C, n)
    f0 = (SUMC == 0)
    O = np.zeros(4096, dtype=bool)
    if j is not None:
        for d in L.divisors(n):
            if L.v3(d) >= j:
                O |= L.bad_at(C, d)
    return j, sizes, O & ~f0


def analyse(C, Y, Z, n):
    els = list(C) + list(Y) + list(Z)
    j0, sizes, parts = L.split3(els, n)
    res = dict(split=sizes, j0=j0)
    if sizes != (12, 4, 4) or sorted(parts[0]) != list(range(12)):
        res['ok'] = False
        return res
    cl = sorted([sorted(parts[1]), sorted(parts[2])])
    if cl != [[12, 13, 14, 15], [16, 17, 18, 19]]:
        res['ok'] = False
        return res
    res['ok'] = True
    f0 = (SUMC[:, None] + (SUMY + SUMZ)[None, :]) == 0
    N = np.zeros((4096, 256), dtype=bool)
    II = np.zeros((4096, 256), dtype=bool)
    III = np.zeros((4096, 256), dtype=bool)
    low = np.zeros((4096, 256), dtype=bool)
    for d in L.divisors(n):
        if d == 1:
            continue
        M = L.vecs(els, d)
        M = M[:, M.any(axis=0)]
        M = np.unique(M, axis=1).astype(np.float64)
        VC = np.ascontiguousarray((S12 @ M[:12]).astype(np.int32))
        VW = np.ascontiguousarray((-(S8 @ M[12:])).astype(np.int32))
        dic = {}
        for w in range(256):
            dic.setdefault(VW[w].tobytes(), []).append(w)
        v = L.v3(d)
        tgt = N if v == 0 else (low if v < j0 else (II if v == j0 else III))
        for i in range(4096):
            ws = dic.get(VC[i].tobytes())
            if ws is not None:
                tgt[i, ws] = True
    Np = N & ~f0
    bad = f0 | N | II | III | low
    jC, splitC, OC = ostar_array(C, n)
    IIIr = III & ~f0 & ~Np
    eqs = (SUMC[:, None] == SUMY[None, :]) & (SUMY[None, :] == SUMZ[None, :])
    E = eqs & ~f0
    Sp = II & ~f0 & ~eqs
    okpart = OC[:, None] & ((SUMY == 0) & (SUMZ == 0))[None, :]
    res.update(out=int(bad.sum()) - int(f0.sum()), F0=int(f0.sum()), N=int(Np.sum()), III=int((III & ~f0).sum()),
               IIIr=int(IIIr.sum()), E=int(E.sum()), EinII=int((E & II).sum()), S=int(Sp.sum()),
               SuN=int((Sp | Np).sum()), O=int(OC.sum()), splitC=splitC, jC=jC,
               lowbad=int((low & ~f0 & ~N).sum()), IIIr_outside=int((IIIr & ~okpart).sum()))
    return res


ROWSUM = {k: sum(v) for k, v in o12.ROW.items()}


def check(res, tag, n, els, viol):
    bad = []
    if res['lowbad']:
        bad.append('A1')
    if res['IIIr_outside']:
        bad.append('A2')
    if res['IIIr'] > 36 * res['O']:
        bad.append('A3')
    if res['O'] > ROWSUM[res['splitC']] or res['O'] > 146:
        bad.append('A4')
    if res['IIIr'] > 5256:
        bad.append('A5')
    if res['out'] > 34368:
        bad.append('A6')
    if res['out'] > 34434:
        bad.append('A7 RECORD PASSED')
    if res['F0'] != 184756 or res['E'] != 26334 or res['EinII'] != 26334:
        bad.append('E or F0')
    if bad:
        viol.append((bad, tag, n, els, res))
        print("VIOLATION", bad, tag, "Z_%d" % n, els, res, flush=True)


T12X = [5, 5, 22, 22, 26, 26, 27, 27, 29, 29, 38, 38]          # T12's multiset on Z_45: 146
T12B = [5, 5, 9, 9, 11, 11, 13, 13, 17, 17, 20, 20]             # on Z_45: 144, 3-split (8,2,2)


def lift(rng, x, m, n):
    """a random element of Z_n congruent to x modulo m (m | n)."""
    return (x + m * rng.randrange(n // m)) % n


def gen_t12(rng, other):
    """C = a lift of 3 * (T12's extremal twelve) to Z_(135 * other); Y, Z four elements each, 1 and 2 modulo 3."""
    n = 135 * other
    base = rng.choice([T12X, T12X, T12X, T12B])
    C = []
    for t in range(6):
        x = lift(rng, 3 * base[2 * t], 135, n)
        if rng.random() < 0.85:
            C += [x, x]
        else:
            C += [x, lift(rng, 3 * base[2 * t], 135, n)]
    pool = sorted(set(C))

    def four(r3):
        style = rng.choice(['const', 'const', 'pairs', 'pairs9', 'loose'])
        def one():
            # an element r3 modulo 3; modulo the other primes like an element of C or random
            if rng.random() < 0.7:
                c = rng.choice(pool)
                x = L.crt([r3 + 3 * rng.randrange(9), c % (n // 27)], [27, n // 27])
            else:
                x = r3 + 3 * rng.randrange(n // 3)
            return x % n
        a = one()
        if style == 'const':
            return [a] * 4
        if style == 'pairs':
            b = one()
            return [a, a, b, b]
        if style == 'pairs9':
            b = L.crt([a % 27, rng.choice(pool) % (n // 27)], [27, n // 27])
            return [a, a, b, b]
        return [a, one(), one(), one()] if rng.random() < 0.5 else [a, a, one(), one()]
    Y = four(1)
    Z = four(2)
    return n, C, Y, Z


def load_seeds():
    """the multisets of twelve elements with the largest |O*| of each row that my runs of o12.py printed (their last lines)."""
    import glob, re
    seeds = []
    for f in sorted(glob.glob('o12-*.out')):
        for line in open(f):
            m = re.match(r"\s*largest O\* for \((.*?)\) : (\d+) on Z_(\d+) \[(.*?)\]", line)
            if m and int(m.group(2)) > 0:
                seeds.append((int(m.group(3)), [int(x) for x in m.group(4).split(',')], int(m.group(2))))
    return seeds


SEEDS = None


def gen_mixed(rng):
    """C = c0 + 3 X', X' a multiset of twelve elements from my own generator with one of the rows with the largest numbers,
    or (half of the time, if there are any) one of the best twelve of a row that my runs of o12.py met."""
    global SEEDS
    if SEEDS is None:
        SEEDS = load_seeds()
        print("seeds from my o12 runs:", len(SEEDS), flush=True)
    while SEEDS and rng.random() < 0.5:
        n1, X, o = rng.choice(SEEDS)
        extra = rng.choice([1, 1, 1, 5, 7]) if n1 < 1000 else 1
        n = 3 * n1 * extra
        if n > 9000:
            continue
        a = rng.randrange(3)
        bz = [r for r in range(3) if r != a]
        rng.shuffle(bz)
        C = [(a + 3 * (x + n1 * rng.randrange(extra))) % n for x in X]
        pool = sorted(set(C))

        def four2(r3):
            style = rng.choice(['const', 'const', 'const', 'pairs', 'loose'])
            def one():
                c = rng.choice(pool)
                t3 = 3 ** L.v3(n)
                other = n // t3
                # residue r3 modulo 3; the higher 3-adic digits like those of an element of C, or random; modulo the rest like C or random
                x3 = r3 + 3 * (((c // 3) % (t3 // 3)) if rng.random() < 0.5 else rng.randrange(t3 // 3))
                if other == 1:
                    return x3
                xo = c % other if rng.random() < 0.8 else rng.randrange(other)
                return L.crt([x3, xo], [t3, other])
            a1 = one()
            if style == 'const':
                return [a1] * 4
            if style == 'pairs':
                b1 = one()
                return [a1, a1, b1, b1]
            return [a1, one(), one(), one()]
        return n, C, four2(bz[0]), four2(bz[1])
    while True:
        sp = rng.choice(o12.TOP)
        k = rng.choice([1, 2, 2, 3])
        j = rng.randrange(1, k + 1)
        other = rng.choice([1, 5, 7, 35, 35, 25, 49, 11, 13, 55, 77, 65, 91])
        n1 = 3 ** k * other
        n = 3 * n1
        if n > 9000:
            continue
        units, qs = o12.gen(rng, sp, k, j, other)
        X = o12.build(units, qs, k)
        # a short climb of X on |O*|, so that the class of twelve is not empty of O*
        best = o12.two_cols(X, n1)[4]
        for _ in range(rng.choice([0, 10, 25])):
            cand = o12.mutate(rng, units, qs, k, j)
            ce = o12.build(cand, qs, k)
            o = o12.two_cols(ce, n1)[4]
            if o >= best:
                units, best, X = cand, o, ce
        a = rng.randrange(3)
        bz = [r for r in range(3) if r != a]
        rng.shuffle(bz)
        C = [(a + 3 * x) % n for x in X]
        pool = sorted(set(C))

        def four(r3):
            style = rng.choice(['const', 'const', 'pairs', 'loose'])
            def one():
                if rng.random() < 0.7 and other > 1:
                    c = rng.choice(pool)
                    x = L.crt([r3 + 3 * rng.randrange(3 ** k), c % other], [3 ** (k + 1), other])
                else:
                    x = r3 + 3 * rng.randrange(n // 3)
                return x % n
            a1 = one()
            if style == 'const':
                return [a1] * 4
            if style == 'pairs':
                b1 = one()
                return [a1, a1, b1, b1]
            return [a1, one(), one(), one()]
        return n, C, four(bz[0]), four(bz[1])


def main():
    seed, secs, mode = int(sys.argv[1]), float(sys.argv[2]), sys.argv[3]
    rng = random.Random(seed)
    t0 = time.time()
    viol = []
    count = {}
    best = {}
    bysplit = {}

    def run(tag, n, C, Y, Z, show=False):
        res = analyse(C, Y, Z, n)
        if not res['ok']:
            count['skipped (another split)'] = count.get('skipped (another split)', 0) + 1
            return None
        els = sorted(C + Y + Z)
        check(res, tag, n, els, viol)
        count[tag] = count.get(tag, 0) + 1
        for key in ['out', 'IIIr', 'N', 'S', 'SuN', 'O']:
            if key not in best or res[key] > best[key][0]:
                best[key] = (res[key], n, els, {k: res[k] for k in ['out', 'E', 'N', 'S', 'SuN', 'III', 'IIIr', 'O', 'splitC']})
        b = bysplit.setdefault(res['splitC'], [0, 0, 0, 0])
        b[0] += 1
        b[1] = max(b[1], res['O'])
        b[2] = max(b[2], res['IIIr'])
        if res['IIIr'] == 36 * res['O'] and res['O'] > 0:
            b[3] += 1
        if show:
            print(tag, "Z_%d" % n, els, {k: res[k] for k in ['j0', 'out', 'E', 'N', 'S', 'SuN', 'III', 'IIIr', 'O', 'splitC', 'jC']}, flush=True)
        return res

    named = [
        ("the brief's best of the row", 2835, [591, 591, 643, 643, 684, 684, 1176, 1176, 1227, 1227, 1275, 1275, 1467, 1467, 1973, 1973, 1973, 1973, 2533, 2533]),
        ("T20 search B", 2835, [215, 276, 972, 972, 1071, 1071, 1160, 1160, 1269, 1269, 2034, 2034, 2105, 2166, 2388, 2388, 2455, 2455, 2455, 2455]),
        ("the text's 5256 on Z_135", 135, [15, 15, 55, 55, 55, 55, 66, 66, 78, 78, 81, 81, 87, 87, 110, 110, 110, 110, 114, 114]),
        ("the text's 33678 on Z_945", 945, [55, 55, 55, 55, 420, 420, 486, 486, 618, 618, 627, 627, 650, 650, 650, 650, 789, 789, 876, 876]),
        ("the text's |S'| = 584", 2835, [591, 591, 643, 643, 684, 684, 1068, 1068, 1176, 1176, 1227, 1227, 1275, 1275, 1973, 1973, 1973, 1973, 2533, 2533]),
        ("the text's |N'| = 2178", 945, [93, 93, 135, 135, 199, 199, 222, 222, 315, 315, 329, 329, 543, 543, 631, 631, 846, 846, 932, 932]),
    ]
    if mode in ('named', 'mixed', 't12'):
        for tag, n, els in named:
            j0, sizes, parts = L.split3(els, n)
            C = [els[i] for i in parts[0]]
            Y = [els[i] for i in parts[1]]
            Z = [els[i] for i in parts[2]]
            run('named', n, C, Y, Z, show=(mode == 'named'))
    if mode == 'named':
        # the built family: C = 3 * T12's twelve on Z_135, Y = y four times, Z = z four times: all 25 choices modulo 5
        C = [3 * x for x in T12X]
        tab = {}
        for y5 in range(5):
            for z5 in range(5):
                y = L.crt([1, y5], [27, 5])
                z = L.crt([2, z5], [27, 5])
                r = run('built: all 25 choices modulo 5 on Z_135', 135, C, [y] * 4, [z] * 4)
                tab[(y5, z5)] = (r['out'], r['IIIr'], r['O'], r['N'], r['S'], r['SuN'])
        print("C = 3 * T12's twelve on Z_135, Y = y x 4 (1 mod 27), Z = z x 4 (2 mod 27), by (y mod 5, z mod 5): (out, III outside F0 and N', |O*(C)|, |N'|, |S'|, |S' u N'|)")
        for kk, vv in tab.items():
            print("  ", kk, vv)
    while mode != 'named' and time.time() - t0 < secs:
        if mode == 't12':
            other = rng.choice([1, 7, 7, 7, 49, 11, 13, 5, 77, 91])
            n, C, Y, Z = gen_t12(rng, other)
            run('t12 family', n, C, Y, Z)
        else:
            n, C, Y, Z = gen_mixed(rng)
            run('mixed', n, C, Y, Z)
    print("seed", seed, "mode", mode, "seconds", round(time.time() - t0), "multisets by family:", count, "violations:", len(viol))
    for key, v in best.items():
        print("  largest", key, ":", v[0], "on Z_%d" % v[1], v[2], v[3])
    print("by the 3-split of the class of twelve: [multisets, largest |O*(C)|, largest |III outside F0 and N'|, multisets with III outside = 36 |O*(C)| > 0]")
    for sp, b in sorted(bysplit.items(), key=lambda t: -t[1][1]):
        print("  ", sp, b, "row number", ROWSUM[sp])


if __name__ == '__main__':
    main()
