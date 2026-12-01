# Referee's tests of Statements 6 to 10 against exact counts (counter: rcount.py, from the definition).
# usage: rtest.py MODE SEED SECONDS
import sys, time, random, io, contextlib
import numpy as np
import rcount as rc
with contextlib.redirect_stdout(io.StringIO()):
    import rtab

H20 = [(4, 4, 4, 4, 4), (6, 4, 4, 4, 2), (6, 6, 4, 2, 2), (8, 4, 4, 2, 2), (8, 6, 2, 2, 2)]
B20 = {(4, 4, 4, 4, 4): 4100, (6, 4, 4, 4, 2): 3840, (6, 6, 4, 2, 2): 3600, (8, 4, 4, 2, 2): 3584, (8, 6, 2, 2, 2): 3360}
V20 = {(10, 4, 2, 2, 2): (3360, 192, 0, 4066), (12, 2, 2, 2, 2): (3168, 256, 4, 3942)}
HEAVYNUM = {(6, 4, 4, 4, 4): 8206, (6, 6, 4, 4, 2): 7714, (8, 4, 4, 4, 2): 7682, (6, 6, 6, 2, 2): 7264, (8, 6, 4, 2, 2): 7234,
            (8, 8, 2, 2, 2): 6786, (10, 4, 4, 2, 2): 7522, (10, 6, 2, 2, 2): 7134, (12, 4, 2, 2, 2): 7242, (14, 2, 2, 2, 2): 7144}

stats = {}
def bump(key, val=1):
    stats[key] = stats.get(key, 0) + val
def top(key, val, what=None):
    if key not in stats or val > stats[key][0]:
        stats[key] = (val, what)

def level_structure(B, n, p, i):
    """full groups (sorted sizes, descending) at level i of p and the number of elements outside them"""
    groups = rc.classes(B, p ** (i - 1))
    full = []; R = 0
    for r, mem in groups.items():
        sub = {}
        for b in mem:
            sub[b % (p ** i)] = sub.get(b % (p ** i), 0) + 1
        if len(sub) == p:
            full.append(tuple(sorted(sub.values(), reverse=True)))
        else:
            R += len(mem)
    return sorted(full), R

def vp(d, p):
    k = 0
    while d % p == 0:
        d //= p; k += 1
    return k

def find_H(B, n):
    """(i, sizes) for a class of B modulo 5^(i-1) with exactly twenty elements and five classes modulo 5^i"""
    i = 1
    while n % (5 ** i) == 0:
        for r, mem in rc.classes(B, 5 ** (i - 1)).items():
            if len(mem) == 20:
                sub = {}
                for b in mem:
                    sub[b % (5 ** i)] = sub.get(b % (5 ** i), 0) + 1
                if len(sub) == 5:
                    return i, tuple(sorted(sub.values(), reverse=True))
        i += 1
    return None

def check(B, n, label=''):
    B = list(B)
    r = rc.analyse(B, n, want_sets=True)
    sets = r['sets']; Np = r['Np']
    heavy = rc.is_heavy(B, n)
    f = rc.factor(n)
    e5 = f.get(5, 0); e7 = f.get(7, 0)
    info = (n, sorted(B), {k: r[k] for k in ('Nprime', 'N5', 'N7', 'A', 'pure5')})
    bump('multisets')
    assert r['Nprime'] == r['Nprime_live'], ('F2', info)
    assert r['Nprime'] <= 8206, info
    assert r['A'] <= 514, info
    assert r['N5'] == r['P5all'], info
    # by-product of Statement 8 (ii): N7 <= 3432 for EVERY multiset
    assert r['N7'] <= 3432, ('by-product', info)
    top('largest N7 (all multisets)', r['N7'], info)
    # Statement 6
    if e7 and r['live'][7]:
        l = r['live'][7][0]
        full, R = level_structure(B, n, 7, l)
        withsingle = [g for g in full if g[-1] == 1]
        if not withsingle:
            assert r['N7'] <= 1458, ('S6 no single', info)
            top('S6: largest N7, no full group with a single element', r['N7'], info)
        for g in withsingle:
            num = rtab.tab7[(g, 22 - sum(g))]
            assert r['N7'] <= num, ('S6', g, num, info)
            if r['N7'] == num and num > 0:
                bump('S6: Tool B number met with equality at ' + str((g, 22 - sum(g))))
            # every signing of N7 is bad at some 7^l 5^k with this l
            if len(r['N7set']):
                arrs = [sets[d] for d in sets if vp(d, 7) == l and d // 7 ** l in [5 ** k for k in range(e5 + 1)] and len(sets[d])]
                u = np.unique(np.concatenate(arrs)) if arrs else np.zeros(0, dtype=np.int64)
                assert np.isin(r['N7set'], u).all(), ('S6 first level', info)
            if g not in ((16, 1, 1, 1, 1, 1, 1), (13, 4, 1, 1, 1, 1, 1)) or sum(g) < 22:
                top('S6: largest N7 outside the two top structures (text: at most 2796)', r['N7'], info)
    # Tool 1 for every level of 5 (Statement 7's instrument)
    for i in range(1, e5 + 1):
        full, R = level_structure(B, n, 5, i)
        if not full or any(len(set(x % 2 for x in g)) > 1 for g in full) or R % 2:
            num = 0
        else:
            num = rtab.tool1(full, R)
        assert r['pure5'][i] <= num, ('Tool 1', i, full, R, num, info)
        if num > 0 and r['pure5'][i] == num:
            bump('Tool 1 number met with equality')
    # heavy lists (Statement 9)
    if heavy:
        bump('heavy')
        lst = rc.is_one_full_group(B, n, 5)[1]
        assert r['Nprime'] <= HEAVYNUM[lst], ('heavy number', info)
        top('heavy %s: largest N\'' % (lst,), r['Nprime'])
        return r, heavy
    bump('not heavy')
    top("largest N' not heavy", r['Nprime'], info)
    top('largest N5 + N7 not heavy', r['N5'] + r['N7'], info)
    top('largest min(N5, N7) not heavy', min(r['N5'], r['N7']), info)
    assert r['N5'] <= 4100, ('C22 (5)', info)
    assert r['Nprime'] <= 6780, ('S8', info)
    assert r['Nprime'] <= 6000, ('S10', info)
    Aset = r['Aset']
    # Statement 8 (i), (i')
    fh = find_H(B, n)
    if r['N5'] > 3552:
        bump('(i): N5 > 3552')
        assert fh is not None and fh[1] in H20[:4], ('S8 (i)', info)
    if fh is not None and fh[1] in H20:
        i, lst = fh
        bump("(i') H + two, list %s" % (lst,))
        pure = sets[5 ** i]
        u = np.union1d(pure, Aset)
        assert len(u) == len(Np) and (u == Np).all(), ("S8 (i') equality of sets", info)
        assert r['Nprime'] <= B20[lst] + 514, ("S8 (i') number", info)
        top("(i') %s: largest N' (text: %d)" % (lst, B20[lst] + 514), r['Nprime'])
        top("(i') %s: largest Pure_i (text: %d)" % (lst, B20[lst]), len(pure))
    # Statement 8 (ii)
    if r['N7'] > 2796:
        bump('(ii): N7 > 2796')
        g = rc.is_one_full_group(B, n, 5)
        assert g is not None and g[1] in ((18, 1, 1, 1, 1), (13, 6, 1, 1, 1)), ('S8 (ii) structure', info)
        assert r['N5'] == 0 and r['Nprime'] <= 3898, ('S8 (ii)', info)
        top("(ii): largest N'", r['Nprime'], info)
    # the referee's item E1: N7 > 2540 forces N5 = 0 (and N' <= 3864)
    if r['N7'] > 2540:
        bump('E1: N7 > 2540')
        assert r['N5'] == 0 and r['Nprime'] <= 3864, ('E1', info)
    if r['N5'] > 0:
        top('largest N7 when some signing outside sum 0 is bad at a power of 5 (not heavy)', r['N7'], info)
        top('largest N7 less A7-part when N5 > 0 (not heavy)', r['N7'] - len(sets[7 ** r['live'][7][0]]) if (e7 and r['live'][7]) else 0, info)
    # Remark D as used: one full group at a level of 5 with a class of exactly one element
    if e5:
        j = 1
        while n % (5 ** j) == 0:
            cl = rc.classes(B, 5 ** j)
            if len(cl) > 1:
                if any(len(v) == 1 for v in cl.values()):
                    bump('Remark D applies')
                    assert r['N5'] == 0 and r['Nprime'] <= 3898, ('Remark D', info)
                    top("Remark D: largest N' (N22: 3898; by-product: 3864)", r['Nprime'], info)
                break
            j += 1
    # Statement 10 (iv)
    covered = False
    for i in range(1, e5 + 1):
        full, R = level_structure(B, n, 5, i)
        if len(full) == 1 and all(x % 2 == 0 and x <= 8 for x in full[0]) and R <= 8 and r['pure5'][i] > 0:
            covered = True
            bump('(iv) applies, structure %s' % ((full[0], R),))
            pure = sets[5 ** i]
            u = np.union1d(pure, Aset)
            assert len(u) == len(Np) and (u == Np).all(), ('S10 (iv) equality', info)
            assert r['Nprime'] <= 4614, ('S10 (iv)', info)
    # Statement 10 (v)
    if fh is not None and fh[1] in V20:
        covered = True
        i, lst = fh
        pb, tb, xb, tot = V20[lst]
        pure = sets[5 ** i]
        arrs = [sets[d] for d in sets if vp(d, 5) > i and len(sets[d])]
        T = np.unique(np.concatenate(arrs)) if arrs else np.zeros(0, dtype=np.int64)
        rest = Np[~np.isin(Np, pure) & ~np.isin(Np, Aset) & ~np.isin(Np, T)]
        bump('(v) %s' % (lst,))
        assert len(pure) <= pb and len(T) <= tb and len(rest) <= xb and r['Nprime'] <= tot, ('S10 (v)', len(pure), len(T), len(rest), info)
        top("(v) %s: largest N' (text: %d)" % (lst, tot), r['Nprime'], info)
        top('(v) %s: largest T (text: %d)' % (lst, tb), len(T))
        top('(v) %s: largest X (text: %d)' % (lst, xb), len(rest))
    # Statement 10 (vi)
    for i in range(1, e5 + 1):
        full, R = level_structure(B, n, 5, i)
        if full == sorted([(13, 1, 1, 1, 1), (1, 1, 1, 1, 1)]) and R == 0:
            covered = True
            pure = sets[5 ** i]
            rest = Np[~np.isin(Np, pure) & ~np.isin(Np, Aset)]
            bump('(vi) two odd groups')
            assert len(rest) <= 4 and r['Nprime'] <= 3950 and len(pure) <= 3432, ('S10 (vi)', len(rest), info)
            top("(vi): largest N' (text: 3950)", r['Nprime'], info)
            top('(vi): largest X (text: 4)', len(rest))
            top('(vi): largest Pure_i (text: 3432)', len(pure))
    # Statement 10 (vii)
    if r['N5'] > 2772:
        bump('(vii): N5 > 2772')
        assert covered, ('S10 (vii)', info)
    # the referee's items E2, E3, E4 (asserted from the second batch of runs on)
    ecov = False
    lowest = None
    for i in range(1, e5 + 1):
        if r['pure5'][i] > 0:
            lowest = i
            break
    for i in range(1, e5 + 1):
        full, R = level_structure(B, n, 5, i)
        pure = sets[5 ** i]
        arrs = [sets[d] for d in sets if vp(d, 5) > i and len(sets[d])]
        T = np.unique(np.concatenate(arrs)) if arrs else np.zeros(0, dtype=np.int64)
        if len(full) == 2 and R == 0 and all(x % 2 == 1 for g in full for x in g) and full != sorted([(13, 1, 1, 1, 1), (1, 1, 1, 1, 1)]):
            ecov = True
            bump('E2: two odd full groups that are all of B (not (vi))')
            u = np.union1d(pure, Aset)
            assert len(u) == len(Np) and (u == Np).all(), ('E2 equality', info)
            assert r['Nprime'] <= 3286, ('E2 number', info)
            top("E2: largest N' (referee: 3286)", r['Nprime'], info)
        if lowest == i and len(full) == 1 and all(x % 2 == 0 for x in full[0]) and full[0][0] + full[0][-1] <= 12 and R <= 12:
            # E3 (general): one even full group with largest + least size <= 12 at the LOWEST level with a signing outside sum 0
            ecov = True
            bump('E3: structure %s' % ((full[0], R),))
            assert not [k for k in r['live'][5] if k < i], ('E3 (a): a live level below i', info)
            rest = Np[~np.isin(Np, pure) & ~np.isin(Np, Aset) & ~np.isin(Np, T)]
            assert len(rest) == 0, ('E3 (b)', len(rest), info)
            tb = 0
            sizes_all = sorted((len(v) for v in rc.classes(B, 5 ** i).values()), reverse=True)
            if sizes_all[0] >= 10:
                tb = {10: 2, 12: 8}[sizes_all[0]]
                for x in sizes_all[1:]:
                    tb *= rtab.Z(x)
            assert len(T) <= tb, ('E3 T', len(T), tb, info)
            num = rtab.tool1(full, R)
            assert r['Nprime'] <= num + tb + 514, ('E3 number', info)
            top("E3 %s: largest N' (referee: Tool 1 + T + 514 = %d + T + 514)" % ((full[0], R), num), r['Nprime'])
            top('E3: largest T met', len(T), info)
    # the referee's items E6, E7 and the last case
    for i in range(1, e5 + 1):
        full, R = level_structure(B, n, 5, i)
        pure = sets[5 ** i]
        if lowest == i and full == sorted([(1, 1, 1, 1, 1), (11, 1, 1, 1, 1)]) and R == 2:
            ecov = True
            bump('E6: ((1^5),(11,1^4); 2) with a signing at 5^i')
            u = np.union1d(pure, Aset)
            assert len(u) == len(Np) and (u == Np).all() and r['Nprime'] <= 2362, ('E6', info)
            top("E6: largest N' (referee: 2362)", r['Nprime'], info)
        if lowest == i and full == [(1, 1, 1, 1, 1), (1, 1, 1, 1, 1)] and R == 12:
            ecov = True
            cls = sorted((len(v) for v in rc.classes(B, 5 ** i).values()), reverse=True)
            if cls[0] == 12:
                bump('E7: ((1^5),(1^5); 12), the twelve in one class')
                u = np.union1d(pure, Aset)
                assert len(u) == len(Np) and (u == Np).all() and r['Nprime'] <= 2362, ('E7', info)
                top("E7: largest N' (referee: 2362)", r['Nprime'], info)
            else:
                bump('E7: ((1^5),(1^5); 12), the twelve in several classes')
                assert len(pure) <= 1008, ('E7 1008', info)
                top('E7: largest Pure_i when the twelve are in several classes (referee: 1008)', len(pure), info)
                top("E7: largest N' when the twelve are in several classes (referee: 3980)", r['Nprime'], info)
    mixed = Np[~np.isin(Np, r['N5set']) & ~np.isin(Np, Aset)]
    r['mixed_only'] = len(mixed)
    r['lastcase'] = (not covered and not ecov and r['N7'] <= 2540)
    if r['N5'] > 0:
        top("largest N5 + (signings of N' outside P5 and A(B)) when N5 > 0 (not heavy)", r['N5'] + len(mixed), info)
        top('largest number of signings of N\' outside P5 and A(B) when N5 > 0 (not heavy)', len(mixed), info)
        top("largest N' when N5 > 0 and B is not under (iv), (v), (vi) (not heavy)", r['Nprime'] if not covered else -1, info)
    if not covered and not ecov and r['N7'] <= 2540:
        top("largest N5 in the referee's last case (referee: 1512)", r['N5'], info)
        top("largest N' in the referee's last case (referee: 4484)", r['Nprime'], info)
        if r['N5'] > 1512:
            bump("VIOLATION of the referee's last case: N5 > 1512")
            top("VIOLATION example (last case N5)", r['N5'], info)
    if r['Nprime'] > 4614:
        bump("VIOLATION of the referee's 4614")
        top("VIOLATION example (4614)", r['Nprime'], info)
    r['other'] = (not covered and r['N7'] <= 2796)
    if not covered and r['N7'] <= 2796:
        top("largest N' in the case 'every other' of Statement 10 with N5 > 0", r['Nprime'] if r['N5'] > 0 else -1, info)
        top("largest N' in the case 'every other' of Statement 10 (text: 6000)", r['Nprime'], info)
        top("largest N5 in the case 'every other' of Statement 10 (text: 2772)", r['N5'], info)
    if not (r['N5'] > 3552) and not (r['N7'] > 2796) and not (fh is not None and fh[1] in H20):
        top("largest N' in case (iii) of Statement 8 outside (i') (text: 6780)", r['Nprime'], info)
    return r, heavy

# ---------------- builders ----------------
def crt(res):
    """res: dict modulus -> residue (pairwise coprime moduli); returns the element modulo the product"""
    n = 1
    for m in res:
        n *= m
    x = 0
    for m, a in res.items():
        M = n // m
        x += a * M * pow(M, -1, m)
    return x % n

def assign(sizes, rnd, labels=None):
    """a random list of 22 (or sum) labels with the given class sizes"""
    lab = []
    labels = labels if labels is not None else list(range(len(sizes)))
    for s, t in zip(sizes, labels):
        lab += [t] * s
    rnd.shuffle(lab)
    return lab

SEVEN_FULL = [(4, 4, 4, 4, 2, 2, 2), (6, 4, 4, 2, 2, 2, 2), (6, 6, 2, 2, 2, 2, 2), (8, 4, 2, 2, 2, 2, 2), (10, 2, 2, 2, 2, 2, 2),
              (4, 3, 3, 3, 3, 3, 3), (4, 4, 4, 4, 4, 1, 1), (5, 5, 4, 2, 2, 2, 2)]
SEVEN_SINGLE = [(16, 1, 1, 1, 1, 1, 1), (13, 4, 1, 1, 1, 1, 1), (11, 6, 1, 1, 1, 1, 1), (11, 4, 3, 1, 1, 1, 1), (14, 3, 1, 1, 1, 1, 1),
                (9, 8, 1, 1, 1, 1, 1), (9, 5, 4, 1, 1, 1, 1), (12, 5, 1, 1, 1, 1, 1), (10, 7, 1, 1, 1, 1, 1), (7, 7, 4, 1, 1, 1, 1),
                (9, 6, 3, 1, 1, 1, 1), (12, 3, 3, 1, 1, 1, 1), (8, 8, 2, 1, 1, 1, 1), (15, 2, 1, 1, 1, 1, 1)]

def res7_pairs(rnd, sizes, npairs=11):
    """residues modulo 7 for eleven pairs: class sizes (in elements) all even"""
    lab = []
    perm = list(range(7)); rnd.shuffle(perm)
    for s, t in zip(sizes, perm):
        lab += [t] * (s // 2)
    rnd.shuffle(lab)
    return lab

def build_H2(rnd):
    """H + {u, u'}: H in one class modulo 5 with a list modulo 25; pairs or not; primes 7, 11, 13 structured or random"""
    lst = rnd.choice(H20 + list(V20) + H20[:2])
    top5 = rnd.choice([25, 25, 125])
    others = rnd.choice([(7, 11), (7, 11), (7,), (7, 13), (49,), (11,), (7, 11)]) if top5 == 25 else rnd.choice([(7,), (7,), (11,)])
    n = top5
    for q in others:
        n *= q
    pairs = rnd.random() < 0.7
    c0 = rnd.randrange(5)
    perm = list(range(5)); rnd.shuffle(perm)
    res5 = []
    for s, t in zip(lst, perm):
        res5 += [c0 + 5 * t] * s
    c1 = rnd.choice([c for c in range(5) if c != c0])
    if rnd.random() < 0.8:
        a = c1 + 5 * rnd.randrange(5); res5 += [a, a]
    else:
        res5 += [c1 + 5 * rnd.randrange(5), rnd.choice([c for c in range(5) if c != c0]) + 5 * rnd.randrange(5)]
    if top5 == 125:
        # lifts modulo 125: structured inside the big class so that higher levels carry signings
        big = max(lst)
        lifts = []
        mode = rnd.random()
        k = 0
        for s in lst:
            if s >= 10 and mode < 0.7:
                sub = [2, 2, 2, 2, 2] if s == 10 else rnd.choice([[4, 2, 2, 2, 2], [2, 2, 2, 2, 2, 2]])
                if len(sub) == 6:
                    lab = [0, 0, 1, 1, 2, 2, 3, 3, 4, 4] + [rnd.randrange(5)] * 2
                else:
                    lab = []
                    for t, ss in enumerate(sub):
                        lab += [t] * ss
                lifts += lab
            elif s in (6, 8) and mode < 0.85:
                lifts += ([0, 1, 2, 3, 4] + [rnd.randrange(5) for _ in range(s - 5)])
            else:
                v = rnd.randrange(5)
                lifts += [v if (pairs or rnd.random() < 0.8) else rnd.randrange(5) for _ in range(s)]
        v = rnd.randrange(5)
        lifts += [v, v if rnd.random() < 0.8 else rnd.randrange(5)]
        res5 = [a + 25 * t for a, t in zip(res5, lifts)]
    # pair index: elements 2j, 2j+1 are consecutive inside classes (sizes even) -> a pair
    B = []
    resq = {}
    for q in others:
        if pairs:
            style = rnd.random()
            if q in (7, 49) and style < 0.6:
                lab = res7_pairs(rnd, rnd.choice(SEVEN_FULL[:5]))
                lab = [x + 7 * rnd.randrange(q // 7) if q == 49 else x for x in lab]
            elif q == 11 and style < 0.6:
                lab = list(range(11)); rnd.shuffle(lab)
            elif q == 13 and style < 0.6:
                lab = [rnd.randrange(13) for _ in range(11)]
            else:
                lab = [rnd.randrange(q) for _ in range(11)]
            # pairs must respect the classes modulo 5^.: res5 is listed class by class with even sizes
            full = []
            for x in lab:
                full += [x, x]
            # shuffle the pairs among positions (pairs are positions (0,1), (2,3), ...)
            idx = list(range(11)); rnd.shuffle(idx)
            resq[q] = [full[2 * idx[j // 2]] for j in range(22)]
        else:
            style = rnd.random()
            if q == 7 and style < 0.5:
                resq[q] = assign(rnd.choice(SEVEN_FULL + SEVEN_SINGLE), rnd, rnd.sample(range(7), 7))
            elif q == 11 and style < 0.5:
                resq[q] = assign(rnd.choice([(12,) + (1,) * 10, (2,) * 11, (8, 5) + (1,) * 9, (10, 3) + (1,) * 9]), rnd, rnd.sample(range(11), 11))
            elif q == 13 and style < 0.5:
                resq[q] = assign(rnd.choice([(10,) + (1,) * 12, (8, 3) + (1,) * 11]), rnd, rnd.sample(range(13), 13))
            else:
                resq[q] = [rnd.randrange(q) for _ in range(22)]
    for j in range(22):
        d = {top5: res5[j]}
        for q in others:
            d[q] = resq[q][j]
        B.append(crt(d))
    return B, n

def build_seven(rnd):
    """a full group with single elements at 7 (top of Tool B's list), modulo 5 (or 25) placed to make many signings"""
    g = rnd.choice(SEVEN_SINGLE[:5] + SEVEN_SINGLE)
    five = rnd.choice([5, 5, 25])
    n = 7 * five * rnd.choice([1, 1, 1, 11, 13, 7])
    if n % 49 == 0 and five == 25:
        n //= 7
    seven = 49 if n % 49 == 0 else 7
    perm = list(range(7)); rnd.shuffle(perm)
    res7 = []; res5 = []
    base = rnd.randrange(five)
    k5 = five
    for s, t in zip(g, perm):
        res7 += [t] * s
        if s == 1:
            res5.append(base if rnd.random() < 0.95 else rnd.randrange(five))
        else:
            style = rnd.random()
            if style < 0.45:
                res5 += [base] * s
            elif style < 0.8:
                # T + b_0 a full group at the top level of 5 with one large class: (s - 3, 1, 1, 1, 1) and the like
                step = five // 5
                others = [(base + step * j) % five for j in range(1, 5)]
                kk = rnd.choice([4, 4, 3, 2]) if s >= 4 else min(s, rnd.choice([2, 3]))
                lab = others[:kk] + [base] * (s - kk) if s >= kk else [base] * s
                if rnd.random() < 0.3 and s >= 6:
                    lab = others + [others[0]] * 2 + [base] * (s - 6)
                res5 += lab
            else:
                res5 += [base if rnd.random() < 0.7 else rnd.randrange(five) for _ in range(s)]
    if seven == 49:
        res7 = [x + 7 * rnd.randrange(7) for x in res7]
    B = []
    rest = n // (five * seven)
    for j in range(22):
        d = {five: res5[j], seven: res7[j]}
        if rest > 1:
            d[rest] = rnd.randrange(rest) if rnd.random() < 0.5 else 0
        B.append(crt(d))
    return B, n

ODD2 = [((13, 1, 1, 1, 1), (1, 1, 1, 1, 1)), ((13, 1, 1, 1, 1), (1, 1, 1, 1, 1)), ((11, 1, 1, 1, 1), (3, 1, 1, 1, 1)), ((11, 3, 1, 1, 1), (1, 1, 1, 1, 1)),
        ((9, 1, 1, 1, 1), (5, 1, 1, 1, 1)), ((7, 1, 1, 1, 1), (7, 1, 1, 1, 1)), ((9, 5, 1, 1, 1), (1, 1, 1, 1, 1)), ((9, 3, 3, 1, 1), (1, 1, 1, 1, 1))]
ODD2R = [((11, 1, 1, 1, 1), (1, 1, 1, 1, 1), [2]), ((11, 1, 1, 1, 1), (1, 1, 1, 1, 1), [2]), ((1, 1, 1, 1, 1), (1, 1, 1, 1, 1), [12]),
         ((1, 1, 1, 1, 1), (1, 1, 1, 1, 1), [12]), ((1, 1, 1, 1, 1), (1, 1, 1, 1, 1), [10, 2]), ((1, 1, 1, 1, 1), (1, 1, 1, 1, 1), [6, 6]),
         ((1, 1, 1, 1, 1), (1, 1, 1, 1, 1), [4, 4, 2, 2]), ((1, 1, 1, 1, 1), (1, 1, 1, 1, 1), [2, 2, 2, 2, 2, 2]),
         ((9, 1, 1, 1, 1), (1, 1, 1, 1, 1), [4]), ((9, 1, 1, 1, 1), (3, 1, 1, 1, 1), [2]), ((3, 1, 1, 1, 1), (1, 1, 1, 1, 1), [10]),
         ((9, 3, 1, 1, 1), (1, 1, 1, 1, 1), [2]), ((7, 1, 1, 1, 1), (1, 1, 1, 1, 1), [6]), ((5, 1, 1, 1, 1), (1, 1, 1, 1, 1), [8])]
EVEN5 = [((4, 4, 4, 4, 2), 4), ((6, 4, 4, 2, 2), 4), ((4, 4, 4, 2, 2), 6), ((10, 2, 2, 2, 2), 4), ((2, 2, 2, 2, 2), 12), ((4, 2, 2, 2, 2), 10),
         ((4, 4, 2, 2, 2), 8), ((6, 6, 2, 2, 2), 4), ((8, 4, 2, 2, 2), 4), ((6, 2, 2, 2, 2), 8), ((8, 2, 2, 2, 2), 6), ((6, 4, 2, 2, 2), 6)]

def build_five2(rnd):
    """structures of 5 at level 2 with two groups (two odd full groups; one full group and other elements), 7 structured"""
    n5 = rnd.choice([25, 25, 125])
    q = rnd.choice([7, 7, 7, 49, 77, 91]) if n5 == 25 else 7
    n = n5 * q
    res5 = []
    if rnd.random() < 0.5:
        if rnd.random() < 0.5:
            g1, g2 = rnd.choice(ODD2); outs = []
        else:
            g1, g2, outs = rnd.choice(ODD2R)
        for c, g in ((0, g1), (1, g2)):
            perm = list(range(5)); rnd.shuffle(perm)
            for s, t in zip(g, perm):
                res5 += [c + 5 * t] * s
        blocks = list(g1) + list(g2)
        for s in outs:
            a = rnd.randrange(2, 5) + 5 * rnd.randrange(5)
            res5 += [a] * s; blocks.append(s)
    else:
        g, R = rnd.choice(EVEN5)
        perm = list(range(5)); rnd.shuffle(perm)
        for s, t in zip(g, perm):
            res5 += [5 * t] * s
        blocks = list(g)
        # the R other elements: classes of even size outside the class 0 modulo 5
        left = R
        while left > 0:
            s = rnd.choice([x for x in (2, 4, 6, 8, 10, 12) if x <= left])
            a = rnd.randrange(1, 5) + 5 * rnd.randrange(5)
            res5 += [a] * s; blocks.append(s); left -= s
    if n5 == 125:
        lifts = []
        for s in blocks:
            if s >= 10 and rnd.random() < 0.8:
                lab = [0, 0, 1, 1, 2, 2, 3, 3, 4, 4] + [rnd.randrange(5)] * (s - 10)
            else:
                v = rnd.randrange(5); lab = [v] * s
            lifts += lab
        res5 = [a + 25 * t for a, t in zip(res5, lifts)]
    # residues at q: inside each block, pairs where possible (even blocks), else structured for 7
    resq = []
    qs = [7] if q in (7, 49) else ([7, 11] if q == 77 else [7, 13])
    cols = {}
    for p in qs:
        style = rnd.random()
        col = []
        if style < 0.4:
            for s in blocks:
                if s == 1:
                    col.append(0 if rnd.random() < 0.8 else rnd.randrange(p))
                else:
                    lab = []
                    for j in range(s // 2):
                        x = rnd.randrange(p); lab += [x, x]
                    if s % 2:
                        lab.append(rnd.randrange(p))
                    col += lab
        elif style < 0.7 and p == 7:
            col = assign(rnd.choice(SEVEN_SINGLE + SEVEN_FULL), rnd, rnd.sample(range(7), 7))
        else:
            col = [rnd.randrange(p) for _ in range(22)]
        cols[p] = col
    B = []
    for j in range(22):
        d = {n5: res5[j]}
        for p in qs:
            d[p] = cols[p][j]
        if q == 49:
            d = {n5: res5[j], 49: cols[7][j] + 7 * rnd.randrange(7)}
        B.append(crt(d))
    return B, n

def build_mix(rnd):
    """many signings at 5 and at 7 at once: a structure of 5 (level 1 or 2) against a structure of 7, placed at random"""
    n5 = rnd.choice([5, 25])
    n7 = rnd.choice([7, 7, 49])
    n = n5 * n7
    # modulo 5 (level 1): a list of sizes, or two groups at level 2
    kind = rnd.random()
    if n5 == 5 or kind < 0.3:
        lst = rnd.choice([(5, 5, 4, 4, 4), (6, 4, 4, 4, 3, 1), (7, 4, 4, 4, 3), (6, 5, 4, 4, 3), (18, 1, 1, 1, 1), (13, 6, 1, 1, 1), (16, 3, 1, 1, 1),
                          (14, 2, 2, 2, 2), (10, 4, 4, 2, 2), (8, 5, 4, 3, 2), (9, 4, 4, 4, 1), (6, 6, 4, 4, 2), (11, 8, 1, 1, 1), (9, 9, 2, 1, 1),
                          (15, 4, 1, 1, 1), (14, 5, 1, 1, 1), (11, 5, 4, 1, 1), (10, 9, 1, 1, 1)])
        lst = lst[:5] if len(lst) > 5 else lst
        while sum(lst) < 22:
            lst = lst[:-1] + (lst[-1] + 1,)
        res5 = assign(lst, rnd, rnd.sample(range(5), 5))
        if n5 == 25:
            res5 = [a + 5 * (0 if rnd.random() < 0.7 else rnd.randrange(5)) for a in res5]
    else:
        if rnd.random() < 0.5:
            g1, g2 = rnd.choice(ODD2)
            res5 = []
            for c, g in ((0, g1), (1, g2)):
                perm = list(range(5)); rnd.shuffle(perm)
                for s, t in zip(g, perm):
                    res5 += [c + 5 * t] * s
        else:
            g, R = rnd.choice(EVEN5)
            res5 = []
            perm = list(range(5)); rnd.shuffle(perm)
            for s, t in zip(g, perm):
                res5 += [5 * t] * s
            left = R
            while left > 0:
                s = rnd.choice([x for x in (2, 4, 6, 8, 10, 12) if x <= left])
                res5 += [rnd.randrange(1, 5) + 5 * rnd.randrange(5)] * s; left -= s
        rnd.shuffle(res5)
    g7 = rnd.choice(SEVEN_SINGLE + SEVEN_FULL)
    res7 = assign(g7, rnd, rnd.sample(range(7), 7))
    if n7 == 49:
        res7 = [x + 7 * (0 if rnd.random() < 0.7 else rnd.randrange(7)) for x in res7]
    B = [crt({n5: a, n7: b}) for a, b in zip(res5, res7)]
    return B, n

def climb(rnd, B, n, steps, objective):
    r, heavy = check(B, n)
    if heavy:
        return
    best = objective(r)
    f = rc.factor(n)
    for _ in range(steps):
        C = list(B)
        nmoves = rnd.choice([1, 1, 1, 2])
        for _m in range(nmoves):
            j = rnd.randrange(22)
            p = rnd.choice(list(f))
            pe = p ** f[p]
            other = n // pe
            a = C[j] % pe
            if rnd.random() < 0.5:
                # copy the residue of another element at this prime
                a2 = C[rnd.randrange(22)] % pe
            else:
                a2 = rnd.randrange(pe)
            C[j] = crt({pe: a2, other: C[j] % other}) if other > 1 else a2
        r2, heavy2 = check(C, n)
        if heavy2:
            continue
        v = objective(r2)
        if v >= best:
            B, best, r = C, v, r2
    top('climb end: largest objective', best, (n, sorted(B), {k: r[k] for k in ('Nprime', 'N5', 'N7', 'A')}))

OBJ = {
    'np': lambda r: r['Nprime'],
    'both': lambda r: r['Nprime'] + min(r['N5'], r['N7']),
    'min': lambda r: min(r['N5'], r['N7']) * 4 + r['Nprime'],
    'outside': lambda r: r['Nprime'] if r['N5'] <= 2772 else r['Nprime'] - 3000,
    'other': lambda r: (r['Nprime'] + min(r['N5'], r['N7']) if r.get('other') else -1),
    'other5': lambda r: (r['Nprime'] + (2000 if r['N5'] > 0 else 0) if r.get('other') else -1),
    'trade': lambda r: ((r['N5'] + 4 * r.get('mixed_only', 0)) if r['N5'] > 0 else -1),
    'last': lambda r: ((r['Nprime'] + r['N5']) if r.get('lastcase') else -1),
}

if __name__ == '__main__':
    mode, seed, secs = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
    rnd = random.Random(seed)
    t0 = time.time()
    try:
        if mode == 'named':
            named = [
                ('N22 C12 form', 1925, [0, 0, 461, 461, 845, 845, 1690, 1690, 1710, 1710, 1730, 1730, 1750, 1750, 1845, 1845, 1865, 1865, 1885, 1885, 1905, 1905]),
                ('N22 C13 form', 385, [0, 0, 35, 55, 70, 77, 105, 110, 140, 154, 165, 175, 210, 220, 231, 245, 275, 280, 308, 315, 330, 350]),
                ('(16,1^6) at 7, (13,6,1,1,1) at 5', 35, [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 4, 7, 9, 19, 21, 24, 28, 29, 34]),
                ('(13,4,1^5) at 7, (18,1,1,1,1) at 5', 35, [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 5, 8, 10, 20, 22, 25, 29, 30]),
                ('(11,6,1^5) at 7, (16,3,1,1,1) at 5', 35, [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 5, 8, 10, 20, 22, 25, 29, 30]),
                ('(11,6,1^5) at 7, (18,1,1,1,1) at 5', 35, [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 5, 8, 10, 15, 15, 20, 22, 25, 29, 30]),
                ('(14,3,1^5) at 7', 35, [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 5, 7, 10, 14, 15, 15, 15, 20, 21, 25, 28, 30]),
                ('(v) (12,2,2,2,2), pairs mod 7', 175, [0, 0, 20, 20, 25, 25, 50, 50, 55, 55, 75, 75, 76, 76, 90, 90, 100, 100, 150, 150, 160, 160]),
                ('(vi)', 175, [0, 0, 6, 20, 25, 25, 41, 50, 50, 55, 75, 75, 76, 90, 100, 100, 111, 125, 146, 150, 150, 160]),
                ('(v) (10,4,2,2,2), 125', 875, [0, 0, 10, 10, 50, 50, 100, 100, 145, 145, 251, 251, 255, 255, 380, 380, 515, 515, 525, 525, 575, 575]),
                ('(v) (12,2,2,2,2), 125', 875, [0, 0, 0, 0, 10, 10, 50, 50, 100, 100, 145, 145, 251, 251, 255, 255, 400, 400, 450, 450, 515, 515]),
            ]
            for name, n, B in named:
                r, heavy = check(B, n)
                print(name, n, B, {k: r[k] for k in ('Nprime', 'N5', 'N7', 'A', 'pure5', 'Nq')}, 'heavy' if heavy else 'not heavy', flush=True)
        else:
            while time.time() - t0 < secs:
                if mode == 'h2':
                    B, n = build_H2(rnd); check(B, n)
                elif mode == 'seven':
                    B, n = build_seven(rnd); check(B, n)
                elif mode == 'five2':
                    B, n = build_five2(rnd); check(B, n)
                elif mode == 'mix':
                    B, n = build_mix(rnd); check(B, n)
                elif mode.startswith('climb'):
                    obj = OBJ[mode.split('-')[1]]
                    src = rnd.choice([build_mix, build_mix, build_seven, build_five2, build_H2])
                    B, n = src(rnd)
                    if n > 2000:
                        continue
                    bump('climbs')
                    climb(rnd, B, n, 150, obj)
        print('mode', mode, 'seed', seed, ': all assertions passed;', round(time.time() - t0), 'seconds')
    except AssertionError as e:
        print('ASSERTION FAILED:', e.args, flush=True)
    for k in sorted(stats):
        v = stats[k]
        print('  ', k, ':', (v if not isinstance(v, tuple) else (str(v[0]) + ('  at ' + str(v[1]) if v[1] is not None else ''))))
