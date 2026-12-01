# Referee's exact counts against the statements of the setting M (Theorem 1 (D), (E), Theorem 2, Corollary, Proposition 3).
# Every count is over all signings, every divisor of the modulus, in integers (rf_exact.py).
import sys, random, time
from math import comb
from rf_exact import Counter, crt

M = 23
C = Counter(M)
BRIEF = [60920860, 16166150, 61056996, 93525432, 72645573, 51765714, 95708250, 72722925, 16418535, 42687480, 19702155,
         108263265, 18639810, 67301325, 48939345, 76271580, 109783800, 21609000, 109108545, 6933990, 109793970, 81964155, 88174800]
S3 = [0, 1]
S5 = [2, 3, 4, 5]
S7 = [6, 7, 8, 9, 10, 11]
Y = 12
S11 = list(range(13, 23))
T11 = list(range(13))


def formula(a, b, h, s3in):
    return 947100 - 4 * b - 2 * comb(a + b, 3) - 2 * comb(a + b, 2) - 2 * comb(h, 2) - 2 * (1 if s3in else 0)


def kind(rnd, tsets, with23=False, extra=None):
    """a system 'of the kind': for each prime p in tsets the elements of tsets[p] have residue 0 and the others
    distinct nonzero residues (in a random order); with23: twenty-three different residues modulo 23.
    extra: dict modulus -> list of 23 residues (further pairwise coprime moduli)."""
    mods = []
    res = [[] for _ in range(M)]
    for p in sorted(tsets):
        T = set(tsets[p])
        assert len(T) == 24 - p, (p, len(T))
        nz = list(range(1, p))
        rnd.shuffle(nz)
        shift = rnd.randrange(p)
        k = 0
        for i in range(M):
            if i in T:
                r = 0
            else:
                r = nz[k]
                k += 1
            res[i].append((r + shift) % p)
        mods.append(p)
    if with23:
        perm = list(range(23))
        rnd.shuffle(perm)
        for i in range(M):
            res[i].append(perm[i])
        mods.append(23)
    if extra:
        for q, rr in extra.items():
            for i in range(M):
                res[i].append(rr[i] % q)
            mods.append(q)
    n = 1
    for q in mods:
        n *= q
    B = [crt(res[i], mods) for i in range(M)]
    perm = list(range(M))
    return B, n


def top_sets(rnd, a, b, h, s3in, zt=None):
    """sets T_13, T_17, T_19 with the given a, b, h and S_3 inside T_19 or not; the rest drawn at random."""
    c = 5 - a - b
    s7 = S7[:]
    rnd.shuffle(s7)
    s11 = S11[:]
    rnd.shuffle(s11)
    T13 = S3 + S5 + s7[:a] + ([Y] if b else []) + s11[:c]
    z = rnd.choice(S7 + [Y] + S11) if zt is None else zt
    T17 = S3 + S5 + [z]
    pool_h = S7 + [Y]
    pool_o = S5 + S11
    t19 = rnd.sample(pool_h, h)
    if s3in:
        t19 += S3
    else:
        k3 = rnd.choice([0, 1])
        k3 = min(k3, 5 - h)
        t19 += rnd.sample(S3, k3)
    t19 += rnd.sample(pool_o, 5 - len(t19))
    assert len(t19) == 5
    return {3: [i for i in range(M) if i not in S3], 5: [i for i in range(M) if i not in S5],
            7: [i for i in range(M) if i not in S7], 11: T11, 13: T13, 17: T17, 19: t19}


def t_brief():
    t0 = time.time()
    for n in (111546435, 4849845):
        tot, least = C.count(BRIEF, n, by_least=True)
        print('brief multiset on Z_%d: bad %d; by least divisor %s' % (n, tot, dict(sorted(least.items()))))
        assert tot == 947100
    print('seconds %.1f' % (time.time() - t0))
    # Proposition 3: thirty-two moduli
    ok = 0
    for bits in range(16):
        Pi = [q for j, q in enumerate((11, 13, 17, 19)) if (bits >> j) & 1]
        for w23 in (0, 1):
            n = 105
            for q in Pi:
                n *= q
            if w23:
                n *= 23
            want = 942240 + 3774 * (11 in Pi) + 994 * (13 in Pi) + 76 * (17 in Pi) + 20 * (19 in Pi) - 4 * (11 in Pi and 13 in Pi) + 2 * ((11 not in Pi) and w23)
            got = C.count(BRIEF, n)
            assert got == want, (n, got, want)
            ok += 1
    print('Proposition 3: brief multiset reduced modulo 105 * prod(Pi) [* 23]: %d moduli, each count equals the formula (ASSERTED)' % ok)
    print('seconds %.1f' % (time.time() - t0))


def t_formula(seed, with23):
    rnd = random.Random(seed)
    t0 = time.time()
    n_done = 0
    hist = {}
    for a in range(6):
        for b in (0, 1):
            if a + b > 5:
                continue
            for s3in in (False, True):
                for h in range(0, (3 if s3in else 5) + 1):
                    ts = top_sets(rnd, a, b, h, s3in)
                    B, n = kind(rnd, ts, with23=with23)
                    got = C.count(B, n)
                    want = formula(a, b, h, s3in)
                    assert got <= 947100, ('REFUTATION', B, n, got)
                    assert got == want, (a, b, h, s3in, got, want, B, n)
                    hist[got] = hist.get(got, 0) + 1
                    n_done += 1
    print('Theorem 2 formula, every (a, b, h, [S_3 in T_19]), %s the prime 23 (modulus %d): %d multisets, exact count equals the formula (ASSERTED); seconds %.0f'
          % ('with' if with23 else 'without', n, n_done, time.time() - t0))
    print('   counts:', sorted(hist.items(), reverse=True))


if __name__ == '__main__':
    which = sys.argv[1]
    if which == 'brief':
        t_brief()
    elif which == 'formula':
        t_formula(int(sys.argv[2]), sys.argv[3] == '23')


# ---------------------------------------------------------------- further tests
def general(resid):
    """resid: dict modulus (pairwise coprime) -> list of 23 residues."""
    mods = sorted(resid)
    n = 1
    for q in mods:
        n *= q
    B = [crt([resid[q][i] % q for q in mods], mods) for i in range(M)]
    return B, n


def level1(rnd, p, T):
    """residues modulo p: 0 on T, different nonzero residues elsewhere."""
    T = set(T)
    nz = list(range(1, p))
    rnd.shuffle(nz)
    out = []
    k = 0
    for i in range(M):
        if i in T:
            out.append(0)
        else:
            out.append(nz[k])
            k += 1
    assert k == p - 1
    return out


def classes(rnd, p, cls):
    """residues modulo p from a list of classes (lists of elements); classes get different residues."""
    rs = list(range(p))
    rnd.shuffle(rs)
    out = [None] * M
    assert len(cls) <= p
    for r, c in zip(rs, cls):
        for i in c:
            out[i] = r
    assert all(x is not None for x in out)
    return out


def top_resid(rnd, ts):
    return {p: level1(rnd, p, ts[p]) for p in (3, 5, 7, 11, 13, 17, 19)}


def t_extra(seed):
    rnd = random.Random(seed)
    t0 = time.time()
    done = {}
    for rep in range(6):
        ts = top_sets(rnd, rnd.choice([0, 1]), 0, rnd.choice([0, 1]), False)
        base = top_resid(rnd, ts)
        variants = {}
        variants['plain'] = dict(base)
        v = dict(base); v[23] = list(rnd.sample(range(23), 23)); variants['23 live'] = v
        v = dict(base); v[23] = [rnd.randrange(5) for _ in range(M)]; variants['23 in the modulus, not live'] = v
        v = dict(base); del v[3]; v[9] = [3 * r for r in base[3]]; variants['3 at level 2'] = v
        v = dict(base); del v[3]; v[9] = [r + 3 * rnd.randrange(3) for r in base[3]]; variants['9 in the modulus, random second digits'] = v
        v = dict(base); del v[5]; v[25] = [r + 5 * rnd.randrange(5) for r in base[5]]; variants['25, random second digits'] = v
        v = dict(base); del v[7]; v[49] = [r + 7 * rnd.randrange(7) for r in base[7]]; variants['49, random second digits'] = v
        # a second live level of 11 inside T_11: (3,1^10)
        v = dict(base); del v[11]
        dig = {}
        t11 = T11[:]
        rnd.shuffle(t11)
        for k, i in enumerate(t11):
            dig[i] = k % 11 if k < 11 else 0
        v[121] = [base[11][i] + 11 * (dig[i] if i in dig else rnd.randrange(11)) for i in range(M)]
        variants['121 with a second live level of 11 inside T_11'] = v
        v = dict(base); del v[13]; v[169] = [r + 13 * rnd.randrange(13) for r in base[13]]; variants['169, random second digits'] = v
        v = dict(base); v[29] = [rnd.randrange(29) for _ in range(M)]; variants['29 in the modulus'] = v
        v = dict(base); del v[11]; v[121] = [11 * r for r in base[11]]; variants['11 at level 2'] = v
        for name, res in variants.items():
            B, n = general(res)
            got = C.count(B, n)
            assert got <= 947100, ('REFUTATION', B, n, got)
            assert got == 947100, (name, got, B, n)
            done[name] = done.get(name, 0) + 1
    print('(i) to (x) with further structure in the modulus: each count is 947100 (ASSERTED):', sorted(done.items()), '; seconds %.0f' % (time.time() - t0))


def conds(sets):
    """(iv) to (x) for a system of the kind given by its sets T_p (p = 3..19)."""
    s3 = set(range(M)) - set(sets[3]); s5 = set(range(M)) - set(sets[5]); s7 = set(range(M)) - set(sets[7])
    t11 = set(sets[11]); t13 = set(sets[13]); t17 = set(sets[17]); t19 = set(sets[19])
    iv = not (s3 & s5 or s3 & s7 or s5 & s7)
    v = (s3 | s5 | s7) <= t11
    vi = (s3 | s5) <= t13
    vii = (s3 | s5) <= t17
    if not (iv and v and vi and vii):
        return False, None
    y = (t11 - s3 - s5 - s7).pop()
    a = len(t13 & s7); b = 1 if y in t13 else 0
    h = len(t19 & (s7 | {y})); s3in = s3 <= t19
    return True, (a, b, h, s3in)


def t_kind(seed, count):
    """systems of the kind near the top and far from it: Theorem 2 / Corollary."""
    rnd = random.Random(seed)
    t0 = time.time()
    stats = {'top formula': 0, 'not (iv)-(viii)': 0, 'not pairwise disjoint': 0}
    worst_other = 0
    worst_loose = 0
    worst_17 = 0
    for rep in range(count):
        ts = top_sets(rnd, rnd.choice([0, 0, 1]), 0, rnd.choice([0, 0, 1]), False)
        sets = {p: list(ts[p]) for p in ts}
        mode = rnd.choice(['swap', 'swap', 'swap2', 'random', 'overlap'])
        def swap_one():
            p = rnd.choice([3, 5, 7, 11, 13, 17, 19])
            inn = rnd.choice(sets[p]); out = rnd.choice([i for i in range(M) if i not in sets[p]])
            sets[p] = [i for i in sets[p] if i != inn] + [out]
        if mode == 'swap':
            swap_one()
        elif mode == 'swap2':
            swap_one(); swap_one()
        elif mode == 'random':
            for p in (11, 13, 17, 19):
                if rnd.random() < 0.5:
                    sets[p] = rnd.sample(range(M), 24 - p)
        else:
            # overlapping single sets: S_3 inside S_5, or S_5 meeting S_7, or S_3 meeting S_7; the large classes contain what they can
            kind_ = rnd.choice(['3in5', '3meets5', '5meets7', '3in7'])
            if kind_ == '3in5':
                s3 = [2, 3]
            elif kind_ == '3meets5':
                s3 = [0, 2]
            elif kind_ == '3in7':
                s3 = [6, 7]
            else:
                s3 = [0, 1]
            s5 = S5[:]
            s7 = S7[:] if kind_ != '5meets7' else [5, 6, 7, 8, 9, 10]
            sets[3] = [i for i in range(M) if i not in s3]
            sets[5] = [i for i in range(M) if i not in s5]
            sets[7] = [i for i in range(M) if i not in s7]
            u = sorted(set(s3) | set(s5) | set(s7))
            rest = [i for i in range(M) if i not in u]
            rnd.shuffle(rest)
            sets[11] = (u + rest)[:13]
            w = sorted(set(s3) | set(s5)) if rnd.random() < 0.5 else sorted(set(s5) | set(s7))
            rest = [i for i in range(M) if i not in w]; rnd.shuffle(rest)
            sets[13] = (w + rest)[:11]
            w = sorted(set(s3) | set(s5))
            rest = [i for i in range(M) if i not in w]; rnd.shuffle(rest)
            sets[17] = (w + rest)[:7]
        with23 = rnd.random() < 0.3
        res = {p: level1(rnd, p, sets[p]) for p in sets}
        if with23:
            res[23] = rnd.sample(range(23), 23)
        B, n = general(res)
        got = C.count(B, n)
        assert got <= 947100, ('REFUTATION', B, n, got)
        ok, par = conds(sets)
        s3 = set(range(M)) - set(sets[3]); s5 = set(range(M)) - set(sets[5]); s7 = set(range(M)) - set(sets[7])
        disjoint = not (s3 & s5 or s3 & s7 or s5 & s7)
        if ok:
            assert got == formula(*par), (par, got, B, n)
            stats['top formula'] += 1
        elif disjoint:
            t11 = set(sets[11]); t13 = set(sets[13])
            v_ok = (s3 | s5 | s7) <= t11
            vi_ok = (s3 | s5) <= t13
            if v_ok and vi_ok:
                # only (vii) fails: 947100 - 6
                assert got <= 947094, ('above 947094 with (v), (vi), without (vii)', got, sets, B, n)
                worst_17 = max(worst_17, got)
                stats['only (vii) fails'] = stats.get('only (vii) fails', 0) + 1
            else:
                assert got <= 947056, ('above 947056 without (v) or (vi)', got, sets, B, n)
                worst_other = max(worst_other, got)
                stats['not (iv)-(viii)'] += 1
        else:
            assert got <= 943702, ('above 943702, not pairwise disjoint', got, sets, B, n)
            worst_loose = max(worst_loose, got)
            stats['not pairwise disjoint'] += 1
    print('systems of the kind (seed %d): %d counted; %s; largest count with (iv) and without (v) or (vi): %d (ASSERTED at most 947056); largest with (iv), (v), (vi) and without (vii): %d (ASSERTED at most 947094); largest count not pairwise disjoint: %d (ASSERTED at most 943702); with (iv) to (viii): the formula (ASSERTED); seconds %.0f'
          % (seed, count, stats, worst_other, worst_17, worst_loose, time.time() - t0))


def t_struct(seed):
    """other structures at 11, 13, 17, 19 (level 1, not of the kind) beside the top at the other primes."""
    rnd = random.Random(seed)
    t0 = time.time()
    out = []
    for rep in range(8):
        ts = top_sets(rnd, rnd.choice([0, 1]), 0, rnd.choice([0, 1]), False)
        base = top_resid(rnd, ts)
        y = Y
        Yset = set(S7) | {Y}
        # 19 at ((3,3,1^17); 0)
        pool = list(range(M)); rnd.shuffle(pool)
        Ta, Tb = pool[:3], pool[3:6]
        v = dict(base); v[19] = classes(rnd, 19, [Ta, Tb] + [[i] for i in pool[6:]])
        B, n = general(v); got = C.count(B, n)
        a = len(set(ts[13]) & set(S7)); b = 1 if Y in ts[13] else 0; j = a + b
        split = 1 if (len(set(S3) & set(Ta)) == 1 and len(set(S3) & set(Tb)) == 1) else 0
        k23 = 947098 - 2 * (comb(j, 2) + comb(j, 3) + 2 * b + split + len(set(Ta) & Yset) * len(set(Tb) & Yset))
        assert got <= 947098, ('19 at (3,3,1^17) above 947098', got, B, n)
        out.append(('19 at (3,3,1^17)', got, 'K23 T3(1) formula %d' % k23, got == k23))
        # 17 at ((5,3,1^15); 0): S_5 in the class of five, S_3 in the class of three
        o = [i for i in range(M) if i not in S3 + S5]; rnd.shuffle(o)
        v = dict(base); v[17] = classes(rnd, 17, [S5 + [o[0]], S3 + [o[1]]] + [[i] for i in o[2:]])
        B, n = general(v); got = C.count(B, n)
        assert got <= 947094, ('17 at (5,3,1^15) above 947094', got)
        out.append(('17 at (5,3,1^15)', got))
        # 13 at ((9,3,1^11); 0): S_5 and more in the class of nine, S_3 in the class of three
        o = [i for i in range(M) if i not in S3 + S5]; rnd.shuffle(o)
        v = dict(base); v[13] = classes(rnd, 13, [S5 + o[:5], S3 + [o[5]]] + [[i] for i in o[6:]])
        B, n = general(v); got = C.count(B, n)
        assert got <= 947056, ('13 at (9,3,1^11) above 947056', got)
        out.append(('13 at (9,3,1^11)', got))
        # 13 at ((11,1^12); 0) with S_3 and S_7 in the class
        o = [i for i in range(M) if i not in S3 + S7]; rnd.shuffle(o)
        v = dict(base); v[13] = level1(rnd, 13, S3 + S7 + o[:3])
        B, n = general(v); got = C.count(B, n)
        assert got <= 947056, ('13 with S_3, S_7 above 947056', got)
        out.append(('13 at (11,1^12) with S_3, S_7', got))
        # 11 at ((11,3,1^9); 0): S_5 and S_7 in the class of eleven, S_3 in the class of three
        o = [i for i in range(M) if i not in S3 + S5 + S7]; rnd.shuffle(o)
        v = dict(base); v[11] = classes(rnd, 11, [S5 + S7 + [o[0]], S3 + [o[1]]] + [[i] for i in o[2:]])
        B, n = general(v); got = C.count(B, n)
        assert got <= 947018, ('11 at (11,3,1^9) above 947018', got)
        out.append(('11 at (11,3,1^9)', got))
        # 11 at ((13,1^10); 0) with one element of S_7 a single element of 11
        t = S3 + S5 + S7[:5] + [Y, S11[0]]
        v = dict(base); v[11] = level1(rnd, 11, t)
        B, n = general(v); got = C.count(B, n)
        assert got <= 947018, ('11 with S_7 not inside above 947018', got)
        out.append(('11 at (13,1^10), S_7 not inside', got))
    best = {}
    for o in out:
        best.setdefault(o[0], []).append(o[1:])
    for k in best:
        print('  ', k, ':', best[k])
    print('other structures at one of 11, 13, 17, 19: %d multisets, every bound ASSERTED; seconds %.0f' % (len(out), time.time() - t0))


if __name__ == '__main__':
    which = sys.argv[1]
    if which == 'extra':
        t_extra(int(sys.argv[2]))
    elif which == 'kind':
        t_kind(int(sys.argv[2]), int(sys.argv[3]))
    elif which == 'struct':
        t_struct(int(sys.argv[2]))
