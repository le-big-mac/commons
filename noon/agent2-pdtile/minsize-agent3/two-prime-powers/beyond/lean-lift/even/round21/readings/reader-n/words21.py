"""Reader's test of the ten conditions AS SECTION 37 WORDS THEM (30 November 2026).  Own program.
conditions(B, n): reads the ten conditions off a multiset, literally in the section's words.
predicted(...): the ten sets of bad signings as the section lists them (sizes and sums), built from the sets that the
conditions name.  The exact count is exactn.count (integer forms from the definition).
usage: words21.py types SEED REPS | jh SEED REPS | levels SEED | near SEED"""
import itertools, random, sys, time
import numpy as np
from exactn import count, factor

M = 21
N = 1 << M
PR = (3, 5, 7, 11, 13, 17, 19)
idx = np.arange(N, dtype=np.int64)
SGN = (1 - 2 * ((idx[:, None] >> np.arange(M)[None, :]) & 1)).astype(np.int8)      # bit i set: sign - on element i
TOT = SGN.sum(axis=1, dtype=np.int16)


def ssum(T):
    return SGN[:, sorted(T)].sum(axis=1, dtype=np.int16)


def one_sign(T, e):
    return (SGN[:, sorted(T)] == e).all(axis=1)


def split_level(B, n, p, big):
    """the section's words: 'at some level i of p all twenty-one lie in one class modulo p^(i-1) and their classes modulo
    p^i are one of BIG and p - 1 single elements'.  Returns (i, set of the big class, set of the single elements) or None.
    All levels i with p^i | n are tried, each on its own (no 'first' is assumed)."""
    k = factor(n).get(p, 0)
    found = []
    for i in range(1, k + 1):
        if len(set(b % p ** (i - 1) for b in B)) != 1:
            continue
        cl = {}
        for t, b in enumerate(B):
            cl.setdefault(b % p ** i, []).append(t)
        sizes = sorted((len(v) for v in cl.values()), reverse=True)
        if sizes == [big] + [1] * (p - 1):
            bigc = set(next(v for v in cl.values() if len(v) == big)) if big > 1 else None
            found.append((i, bigc, set(v[0] for v in cl.values() if len(v) == 1)))
    assert len(found) <= 1
    return found[0] if found else None


def first_split3(B, n):
    k = factor(n).get(3, 0)
    for j in range(1, k + 1):
        cl = {}
        for t, b in enumerate(B):
            cl.setdefault(b % 3 ** j, []).append(t)
        if len(cl) > 1:
            return j, cl
    return None


def conditions(B, n):
    """the ten conditions in the words of section 37; returns (dict of truth values, sets, j, h)"""
    c = {}; s = {}
    fs = first_split3(B, n)
    c['i'] = fs is not None and sorted((len(v) for v in fs[1].values()), reverse=True) == [19, 1, 1]
    if c['i']:
        s['S3'] = set(v[0] for v in fs[1].values() if len(v) == 1); s['l3'] = fs[0]
    for name, p, big, key in (('ii', 5, 17, 'S5'), ('iii', 7, 15, 'S7')):
        r = split_level(B, n, p, big)
        c[name] = r is not None
        if r:
            s[key] = r[2]; s['l%d' % p] = r[0]
    c['iv'] = all(k in s for k in ('S3', 'S5', 'S7')) and len(s['S3'] | s['S5'] | s['S7']) == 12
    for name, p, big in (('v', 11, 11), ('vi', 13, 9), ('vii', 17, 5), ('viii', 19, 3)):
        r = split_level(B, n, p, big)
        ok = r is not None
        if ok:
            s['T%d' % p] = r[1]; s['l%d' % p] = r[0]
            if p in (11, 13):
                ok = 'S3' in s and 'S5' in s and (s['S3'] | s['S5']) <= r[1]
        c[name] = ok
    j = h = None
    if all(c[k] for k in ('i', 'ii', 'iii', 'iv', 'v', 'vi', 'vii', 'viii')):
        Y = s['T11'] - s['S3'] - s['S5']; Z = s['T13'] - s['S3'] - s['S5']
        assert len(Y) == 5 and len(Z) == 3
        s['Y'] = Y; s['Z'] = Z
        j = len(Z & s['T11']); h = len(Y & s['T19'])
        c['ix'] = j == 0; c['x'] = h == 0
    else:
        c['ix'] = c['x'] = None
    return c, s, j, h


def predicted(s):
    """the ten sets as the section lists them, from the sets named by (i) to (viii); returns list of (name, bool array)"""
    S3, S5, S7, T11, T13, T17, T19 = s['S3'], s['S5'], s['S7'], s['T11'], s['T13'], s['T17'], s['T19']
    allel = set(range(M))
    out = []
    for name, Sp, p in (('3', S3, 3), ('5', S5, 5), ('7', S7, 7)):
        a = np.zeros(N, dtype=bool)
        for e in (1, -1):
            a |= one_sign(Sp, e) & (TOT == e * p)
        out.append((name, a))
    K = allel - S3 - S5 - S7
    a = np.zeros(N, dtype=bool); sK = ssum(K)
    for e3, e5, e7 in itertools.product((1, -1), repeat=3):
        a |= one_sign(S3, e3) & one_sign(S5, e5) & one_sign(S7, e7) & (sK == e3 + e5 + e7)
    out.append(('3.5.7', a))
    for name, T in (('11', T11), ('13', T13), ('17', T17), ('19', T19)):
        a = np.zeros(N, dtype=bool); sT = ssum(T)
        for v in (1, -1):
            a |= one_sign(allel - T, v) & (sT == v)
        out.append((name, a))
    for name, T in (('3.5.11', T11), ('3.5.13', T13)):
        a = np.zeros(N, dtype=bool); sF = ssum(T - S3 - S5)
        for v in (1, -1):
            sv = one_sign(allel - T, v)
            for e3, e5 in itertools.product((1, -1), repeat=2):
                a |= sv & one_sign(S3, e3) & one_sign(S5, e5) & (sF == v + e3 + e5)
        out.append((name, a))
    return out


def crt(res, mods):
    n = 1
    for q in mods:
        n *= q
    x = 0
    for r, q in zip(res, mods):
        nq = n // q
        x += r * nq * pow(nq, -1, q)
    return x % n


def build(rng, bigs, mods=None, extra=None):
    """bigs: {p: set of the elements of the large class}; the others get p - 1 different other residues (modulo p, or at the
    level given in mods = {p: (power, level)}: all elements equal below the level).  extra: {p: function} for other structures."""
    res = [[] for _ in range(M)]; ms = []
    for p in PR:
        power, level = (mods or {}).get(p, (1, 1))
        q = p ** power; ms.append(q)
        if extra and p in extra:
            rr = extra[p](rng)
        else:
            big = bigs[p]
            assert len(big) == M - (p - 1)
            cls = list(range(p)); rng.shuffle(cls)
            low = rng.randrange(p ** (level - 1))                     # common part below the level
            rr = [None] * M
            singles = [t for t in range(M) if t not in big]; rng.shuffle(singles)
            for t in big:
                rr[t] = low + cls[0] * p ** (level - 1)
            for t, c in zip(singles, cls[1:]):
                rr[t] = low + c * p ** (level - 1)
            for t in range(M):                                          # above the level: anything
                rr[t] = (rr[t] + p ** level * rng.randrange(p ** (power - level))) % q
        for t in range(M):
            res[t].append(rr[t])
    n = 1
    for q in ms:
        n *= q
    return [crt(res[t], ms) for t in range(M)], n


def layout(rng, a, b, j=0, h=0, shuffle=True):
    """sets for a type: a of Y and b of Z in S7; j of Z inside Y (breaks (ix)); h of T19 inside Y (breaks (x))"""
    perm = list(range(M))
    if shuffle:
        rng.shuffle(perm)
    S3 = perm[0:2]; S5 = perm[2:6]; S7 = perm[6:12]; K = perm[12:21]
    Y = S7[:a] + K[:5 - a]
    # Z: j elements of Y, the rest outside Y with b in S7 in all
    restS7 = S7[a:]; restK = K[5 - a:]
    best = None
    for jy7 in range(0, j + 1):                 # of the j common elements, how many in S7
        jyk = j - jy7
        if jy7 > a or jyk > 5 - a or b - jy7 < 0 or b - jy7 > len(restS7):
            continue
        nk = 3 - j - (b - jy7)
        if nk < 0 or nk > len(restK):
            continue
        best = S7[:jy7] + K[:jyk] + restS7[:b - jy7] + restK[:nk]
        break
    if best is None:
        return None
    Z = best
    assert len(Z) == 3 and len(set(Z) & set(Y)) == j and len(set(Z) & set(S7)) == b
    outY = [t for t in range(M) if t not in Y]
    T19 = rng.sample(Y, h) + rng.sample(outY, 3 - h)
    T17 = rng.sample(range(M), 5)
    return dict(S3=set(S3), S5=set(S5), S7=set(S7), Y=set(Y), Z=set(Z), T17=set(T17), T19=set(T19))


def bigs_of(L):
    allel = set(range(M))
    return {3: allel - L['S3'], 5: allel - L['S5'], 7: allel - L['S7'], 11: L['S3'] | L['S5'] | L['Y'],
            13: L['S3'] | L['S5'] | L['Z'], 17: L['T17'], 19: L['T19']}


def report(tag, B, n, expect=None, compare=True):
    c, s, j, h = conditions(B, n)
    cnt, first, bad = count(B, n)
    line = '%s: n = %d; conditions in the section\'s words: %s' % (tag, n, ' '.join('%s=%s' % (k, {True: 'yes', False: 'NO', None: '-'}[v]) for k, v in c.items()))
    if j is not None:
        line += '; j = %d, h = %d; formula 248462 - j(j+1) - 2h = %d' % (j, h, 248462 - j * (j + 1) - 2 * h)
    line += '; exact count %d' % cnt
    ok = True
    if j is not None:
        ok = cnt == 248462 - j * (j + 1) - 2 * h
        line += ' (%s)' % ('EQUAL' if ok else 'DIFFERENT')
        if compare:
            P = predicted(s)
            sizes = [int(a.sum()) for _, a in P]
            un = np.zeros(N, dtype=bool); tot = np.zeros(N, dtype=np.int8)
            for _, a in P:
                un |= a; tot += a
            same = bool((un == bad).all())
            line += '; the ten sets: sizes %s, sum %d, signings in two of them %d, union equal to the exact bad set: %s' % (sizes, sum(sizes), int((tot > 1).sum()), same)
            ok = ok and same
    if expect is not None:
        ok = ok and cnt == expect
        line += '; expected %d' % expect
    line += '; first bad at: %s' % ', '.join('%d: %d' % kv for kv in sorted(first.items()))
    print(line, flush=True)
    return ok, cnt, c, j, h


if __name__ == '__main__':
    mode = sys.argv[1]; rng = random.Random(int(sys.argv[2])); t0 = time.time()
    fails = 0; runs = 0
    if mode == 'types':
        reps = int(sys.argv[3])
        for a in range(6):
            for b in range(4):
                if a + b > 6:
                    continue
                for r in range(reps):
                    L = layout(rng, a, b)
                    B, n = build(rng, bigs_of(L))
                    ok, cnt, c, j, h = report('type (%d of Y, %d of Z in S7), placement %d: T17 has %d of S7, T19 has %d of S7'
                                              % (a, b, r, len(L['T17'] & L['S7']), len(L['T19'] & L['S7'])), B, n, expect=248462)
                    runs += 1
                    if not (ok and all(c.values())):
                        fails += 1; print('   FAILURE', B)
        print('types: %d multisets with the ten conditions as worded, %d failures; %.0f s' % (runs, fails, time.time() - t0))
    elif mode == 'jh':
        reps = int(sys.argv[3])
        for j in range(4):
            for h in range(4):
                done = 0
                while done < reps:
                    a = rng.randrange(6); b = rng.randrange(4)
                    if a + b > 6:
                        continue
                    L = layout(rng, a, b, j=j, h=h)
                    if L is None:
                        continue
                    B, n = build(rng, bigs_of(L))
                    ok, cnt, c, jj, hh = report('wanted j = %d, h = %d (type %d, %d)' % (j, h, a, b), B, n)
                    runs += 1; done += 1
                    if not ok or jj != j or hh != h:
                        fails += 1; print('   FAILURE', B)
        print('jh: %d multisets with (i) to (viii), all sixteen (j, h); %d failures against 248462 - j(j+1) - 2h; %.0f s' % (runs, fails, time.time() - t0))
    elif mode == 'levels':
        # the structure at a higher level of one prime (all elements equal below it), and a later live level of 11
        for p in PR:
            for (power, level) in ((2, 2), (2, 1)):
                a, b = rng.choice([(0, 0), (3, 3), (4, 2), (2, 1), (5, 1), (1, 3)])
                L = layout(rng, a, b)
                B, n = build(rng, bigs_of(L), mods={p: (power, level)})
                ok, cnt, c, j, h = report('prime %d: modulus has %d^%d, the structure at level %d (type %d, %d)' % (p, p, power, level, a, b), B, n, expect=248462)
                runs += 1
                if not (ok and all(c.values())):
                    fails += 1; print('   FAILURE', B)
        # 11: class of eleven splits into eleven single classes modulo 121 (a second live level)
        for r in range(3):
            a, b = rng.choice([(0, 0), (3, 3), (4, 2), (2, 1)])
            L = layout(rng, a, b)
            bigs = bigs_of(L)
            def eleven(rg, big=bigs[11]):
                cls = list(range(11)); rg.shuffle(cls)
                rr = [None] * M
                singles = [t for t in range(M) if t not in big]
                for t, c_ in zip(singles, cls[1:]):
                    rr[t] = c_ + 11 * rg.randrange(11)
                up = list(range(11)); rg.shuffle(up)
                for t, u in zip(sorted(big), up):
                    rr[t] = cls[0] + 11 * u
                return rr
            B, n = build(rng, bigs, mods={11: (2, 1)}, extra={11: eleven})
            cl121 = {}
            for x in B:
                cl121[x % 121] = cl121.get(x % 121, 0) + 1
            ok, cnt, c, j, h = report('11 with a second live level (the class of eleven is eleven single classes modulo 121; classes modulo 121: %s)'
                                      % sorted(cl121.values(), reverse=True), B, n, expect=248462)
            runs += 1
            if not (ok and all(c.values())):
                fails += 1; print('   FAILURE', B)
        print('levels: %d multisets, %d failures; %.0f s' % (runs, fails, time.time() - t0))
    elif mode == 'near':
        # multisets that miss one of (i) to (viii) narrowly: the count must be at most 248460
        allel = set(range(M))
        cases = []
        for r in range(2):
            L = layout(rng, *rng.choice([(0, 0), (3, 3), (2, 1)])); bg = bigs_of(L)
            # (vii) fails: 17 has classes (3,3,1^15)
            def seventeen(rg, L=L):
                six = rg.sample(range(M), 6); cls = list(range(17)); rg.shuffle(cls); rr = [None] * M
                for t in six[:3]: rr[t] = cls[0]
                for t in six[3:]: rr[t] = cls[1]
                rest = [t for t in range(M) if t not in six]
                for t, c_ in zip(rest, cls[2:]): rr[t] = c_
                return rr
            cases.append(('(vii) fails: classes (3,3,1^15) modulo 17 [T21 Prop. T2 (c): 248460]', build(rng, bg, extra={17: seventeen})))
            # (v) fails: the class of eleven misses one single element of 5
            L2 = dict(L); s5 = sorted(L['S5'])[0]; other = sorted(allel - L['S3'] - L['S5'] - L['Y'])[0]
            bg2 = dict(bg); bg2[11] = (bg[11] - {s5}) | {other}
            cases.append(('(v) fails: the class of eleven misses one single element of 5', build(rng, bg2)))
            # (vi) fails: the class of nine misses one single element of 3
            s3 = sorted(L['S3'])[0]; other = sorted(allel - L['S3'] - L['S5'] - L['Z'])[0]
            bg3 = dict(bg); bg3[13] = (bg[13] - {s3}) | {other}
            cases.append(('(vi) fails: the class of nine misses one single element of 3', build(rng, bg3)))
            # (iv) fails: one single element of 7 is a single element of 5
            s5 = sorted(L['S5'])[1]; s7 = sorted(L['S7'])[0]
            bg4 = dict(bg); bg4[7] = (bg[7] | {s7}) - {s5}
            cases.append(('(iv) fails: a single element of 5 is a single element of 7', build(rng, bg4)))
            # (viii) fails: 19 has two single... classes (2,2,1^17) cannot be full (19 classes need 17+2); use (3,1^18) broken to (2,1^19)? not possible: 21 elements, 19 classes: (3,1^18) or (2,2,1^17)
            def nineteen(rg):
                four = rg.sample(range(M), 4); cls = list(range(19)); rg.shuffle(cls); rr = [None] * M
                for t in four[:2]: rr[t] = cls[0]
                for t in four[2:]: rr[t] = cls[1]
                rest = [t for t in range(M) if t not in four]
                for t, c_ in zip(rest, cls[2:]): rr[t] = c_
                return rr
            cases.append(('(viii) fails: classes (2,2,1^17) modulo 19', build(rng, bg, extra={19: nineteen})))
        worst = 0
        for name, (B, n) in cases:
            ok, cnt, c, j, h = report(name, B, n, compare=False)
            runs += 1; worst = max(worst, cnt)
            if cnt > 248460 or all(v for v in c.values()):
                fails += 1; print('   FAILURE', B)
        print('near: %d multisets without all of (i) to (x); the largest count %d; above 248460: %d; %.0f s' % (runs, worst, fails, time.time() - t0))
