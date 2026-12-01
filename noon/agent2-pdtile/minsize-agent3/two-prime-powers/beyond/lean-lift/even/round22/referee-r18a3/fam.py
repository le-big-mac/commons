# Referee's families of twenty-two elements with first split (18,2,2): every piece from the definitions (cnt22.py),
# held against Lemma H22 by case and Theorem R22 (ii), (iii), (iv).
# usage: fam.py SECONDS SEED K QS...      (modulus 3^K * prod QS; a member 25 of QS gives two levels of 5)
import sys, time, random
import cnt22 as L

secs = float(sys.argv[1])
seed = int(sys.argv[2])
K = int(sys.argv[3])
QS = [int(x) for x in sys.argv[4:]]
n = 3 ** K
for q in QS:
    n *= q
rng = random.Random(seed)
mods = [3 ** K] + QS
coef = []
for mm in mods:
    o = n // mm
    coef.append(o * pow(o, -1, mm) % n)


def elem(dig, rs):
    x = sum(dg * 3 ** k for k, dg in enumerate(dig)) * coef[0]
    for c, r in zip(coef[1:], rs):
        x += c * r
    return x % n


def tree(idx, level, out, pairpref):
    """random 3-tree: digits from `level` on for the elements idx (a list of lists: units that stay together)."""
    if level >= K or len(idx) <= 1:
        return
    if rng.random() < 0.3:
        dg = rng.randrange(3)
        for u in idx:
            for t in u:
                out[t][level] = dg
        tree(idx, level + 1, out, pairpref)
        return
    parts = [[], [], []]
    if rng.random() < 0.5 and len(idx) % 3 == 0:
        sh = idx[:]
        rng.shuffle(sh)
        k = len(idx) // 3
        parts = [sh[:k], sh[k:2 * k], sh[2 * k:]]
    else:
        for u in idx:
            parts[rng.randrange(3) if rng.random() < 0.8 else 0].append(u)
    for dg, p in enumerate(parts):
        for u in p:
            for t in u:
                out[t][level] = dg
        tree(p, level + 1, out, pairpref)


def gen_tree(kind):
    """digits (length K) of the 22 elements; elements 0..17 = C, 18,19 = P, 20,21 = P'."""
    dig = [[0] * K for _ in range(22)]
    for t in (18, 19):
        dig[t][0] = 1
    for t in (20, 21):
        dig[t][0] = 2
    pairs = [[2 * u, 2 * u + 1] for u in range(9)]
    if kind == 'rec':
        # three classes of six that part into pairs at three different levels
        lv = [2, 3, 4]
        rng.shuffle(lv)
        for c in range(3):
            for u in range(3):
                for t in pairs[3 * c + u]:
                    dig[t][1] = c
                    if lv[c] < K:
                        dig[t][lv[c]] = u
    elif kind == 'x':
        tree(pairs, 1, dig, True)
    else:
        sizes = kind  # a 3-split of C in pairs, e.g. (7,1,1) pairs = (14,2,2)
        sh = pairs[:]
        rng.shuffle(sh)
        pos = 0
        for c, s in enumerate(sizes):
            part = sh[pos:pos + s]
            pos += s
            for u in part:
                for t in u:
                    dig[t][1] = c
            tree(part, 2, dig, True)
    # sometimes the pairs P, P' are not equal elements 3-adically
    if rng.random() < 0.1:
        dig[19][rng.randrange(1, K)] = rng.randrange(3)
    # sometimes single elements of C leave their pair
    r = rng.random()
    if r < 0.25:
        for _ in range(rng.randrange(1, 3)):
            dig[rng.randrange(18)][rng.randrange(1, K)] = rng.randrange(3)
    return dig


def deal(q, sizes, forced, aligned):
    """residues modulo q for the 22 elements with the class sizes `sizes` (list, zeros allowed);
    forced: dict element -> class index; the rest dealt pair by pair (aligned) or element by element."""
    res = [None] * 22
    room = list(sizes)
    for t, c in forced.items():
        res[t] = c
        room[c] -= 1
    assert min(room) >= 0
    free = [t for t in range(22) if res[t] is None]
    if aligned:
        units = []
        seen = set()
        for t in free:
            if t in seen:
                continue
            mate = t ^ 1
            if mate in free and mate not in seen:
                units.append([t, mate])
                seen.update((t, mate))
            else:
                units.append([t])
                seen.add(t)
        rng.shuffle(units)
        units.sort(key=len, reverse=True)
        for u in units:
            cands = [c for c in range(len(room)) if room[c] >= len(u)]
            if not cands:
                # break the unit
                for t in u:
                    c = rng.choice([c for c in range(len(room)) if room[c] >= 1])
                    res[t] = c
                    room[c] -= 1
                continue
            c = rng.choice(cands)
            for t in u:
                res[t] = c
            room[c] -= len(u)
    else:
        slots = [c for c in range(len(room)) for _ in range(room[c])]
        rng.shuffle(slots)
        for t, c in zip(free, slots):
            res[t] = c
    perm = list(range(q))
    rng.shuffle(perm)
    return [perm[c] for c in res]


HEAVY9 = [(6, 6, 4, 4, 2), (8, 4, 4, 4, 2), (6, 6, 6, 2, 2), (8, 6, 4, 2, 2), (10, 4, 4, 2, 2), (12, 4, 2, 2, 2), (10, 6, 2, 2, 2), (8, 8, 2, 2, 2), (14, 2, 2, 2, 2)]
NOTHEAVY = [(5, 5, 4, 4, 4), (7, 4, 4, 4, 3), (6, 5, 4, 4, 3), (6, 6, 4, 4, 2, ), (8, 6, 4, 4, 0), (6, 6, 5, 3, 2), (10, 4, 4, 4, 0), (6, 4, 4, 4, 4)]


def five(want):
    """classes modulo 5 (indices 0..4) for the wanted case; returns list of 22 residues modulo 5"""
    al = rng.random() < 0.8
    if want == 'alpha':
        return deal(5, [6, 4, 4, 4, 4], {18: 1, 19: 1, 20: 1, 21: 1}, al)
    if want == 'beta':
        return deal(5, [6, 4, 4, 4, 4], {18: 0, 19: 0, 20: 0, 21: 0}, al)
    if want == 'beta1':
        return deal(5, [6, 4, 4, 4, 4], {18: 0, 19: 0, 20: 1, 21: 1}, al)
    if want == 'gamma':
        return deal(5, [6, 4, 4, 4, 4], {18: 1, 19: 1, 20: 2, 21: 2}, al)
    if want == 'delta':
        a, b = rng.sample(range(5), 2)
        f = {20: a, 21: b}
        if rng.random() < 0.7:
            c = rng.randrange(5)
            f[18] = c
            f[19] = c
        return deal(5, [6, 4, 4, 4, 4], f, al)
    if want == 'heavy':
        sizes = list(rng.choice(HEAVY9))
        f = {}
        if rng.random() < 0.85:
            for pr in ((18, 19), (20, 21)):
                c = rng.randrange(5)
                while sizes[c] - sum(1 for v in f.values() if v == c) < 2:
                    c = rng.randrange(5)
                f[pr[0]] = c
                f[pr[1]] = c
        return deal(5, sizes, f, al)
    sizes = list(rng.choice(NOTHEAVY))
    return deal(5, sizes, {}, rng.random() < 0.5)


def seven(same):
    al = rng.random() < 0.85
    r = rng.random()
    if r < 0.6:
        sizes = [4, 4, 4, 4, 2, 2, 2]
        f = {18: 0, 19: 0, 20: 0, 21: 0} if same else ({18: 0, 19: 0, 20: 1, 21: 1} if rng.random() < 0.7 else {})
    elif r < 0.8:
        sizes = list(rng.choice([(6, 4, 4, 2, 2, 2, 2), (6, 4, 4, 4, 2, 2, 0), (4, 4, 4, 4, 4, 2, 0), (8, 4, 2, 2, 2, 2, 2), (6, 6, 2, 2, 2, 2, 2), (4, 4, 4, 4, 3, 2, 1)]))
        f = {}
    else:
        sizes = [22, 22, 22, 22, 22, 22, 22]
        f = {}
        res = [None] * 22
        for u in range(11):
            c = rng.randrange(7)
            res[2 * u] = c
            res[2 * u + 1] = c if al else rng.randrange(7)
        return res
    return deal(7, sizes, f, al)


def other(q):
    if q == 11 and rng.random() < 0.6:
        perm = list(range(11))
        rng.shuffle(perm)
        return [perm[t // 2] for t in range(22)]
    res = []
    for u in range(11):
        c = rng.randrange(q)
        res += [c, c if rng.random() < 0.9 else rng.randrange(q)]
    return res


WANT = ['alpha'] * 8 + ['beta', 'beta', 'beta1', 'gamma', 'delta', 'heavy', 'heavy', 'heavy', 'notheavy']
TREES = ['rec'] * 5 + ['x'] * 2 + [(3, 3, 3), (3, 3, 3), (7, 1, 1), (5, 2, 2), (4, 3, 2), (5, 3, 1), (6, 2, 1), (4, 4, 1), (9,), (6, 3), (5, 4)]

t0 = time.time()
cnt = {}
mx = {}
nfail = 0
num = 0
while time.time() - t0 < secs:
    want = rng.choice(WANT)
    kind = rng.choice(TREES)
    dig = gen_tree(kind)
    rs = [[] for _ in range(22)]
    for q in QS:
        if q == 5:
            col = five(want)
        elif q == 25:
            # level 1 of 5 as wanted; the second digit of 5 dealt at random, with the class of six often parted
            col1 = five(want)
            col = []
            mode = rng.random()
            for t in range(22):
                if mode < 0.5:
                    d2 = rng.randrange(5)
                elif mode < 0.8:
                    d2 = (t // 2) % 5
                else:
                    d2 = t % 5
                col.append(col1[t] + 5 * d2)
        elif q == 7:
            col = seven(want == 'alpha' and rng.random() < 0.6)
        else:
            col = other(q)
        for t in range(22):
            rs[t].append(col[t])
    B = [elem(dig[t], rs[t]) for t in range(22)]
    case, res, fails = L.check(B, n)
    num += 1
    cnt[case] = cnt.get(case, 0) + 1
    m = mx.setdefault(case, dict(out0=0, S=0, XW=0, Z=0, Np=0, trade=-10 ** 9, NA=0))
    for k in ('out0', 'S', 'XW', 'Z', 'Np'):
        m[k] = max(m[k], res[k])
    m['NA'] = max(m['NA'], res['NA'], res['NA2'])
    m['trade'] = max(m['trade'], 4 * (res['XW'] - 8432) + res['S'])
    key = (case, res['split18'])
    mz = mx.setdefault(key, dict(Z=0, n=0))
    mz['Z'] = max(mz['Z'], res['Z'])
    mz['n'] += 1
    if fails:
        nfail += 1
        print('FAILURE', fails, case, B, res, flush=True)
    if res['out0'] >= 131498:
        # Remark R22'': what a multiset with 131498 must have
        P, Pp = B[18:20], B[20:]
        ok7 = len(set(x % 7 for x in P + Pp)) == 1 if 7 in QS else None
        print('AT 131498:', case, 'split18', res['split18'], 'S', res['S'], 'NA', res['NA'], 'NA2', res['NA2'], 'XW', res['XW'], 'Z', res['Z'], 'Np', res['Np'],
              'P u P\' one class modulo 7:', ok7, B, flush=True)
print('done: n', n, 'multisets', num, 'failures', nfail, 'seconds', round(time.time() - t0))
for k in sorted(cnt):
    print('  ', k, cnt[k], mx[k])
for k in sorted((k for k in mx if isinstance(k, tuple)), key=str):
    print('   Z by case and 3-split of C:', k, mx[k])
