# Referee: built multisets of sixteen elements on moduli prime to 3, with a prescribed structure at each prime
# (at the first level or one level deeper), then a climb by exchanges of components between elements; every multiset
# counted goes through the whole checker (rcheck.analyse: Lemma N16 (a) to (e), Lemma R16, the other text's lemma).
# usage: rsearch.py MODE SEED SECONDS      MODE: A (primes 5 and 7), B (with 11 and 13), R (two live levels)
import sys, time, random, itertools
import numpy as np
import rlib, rcheck

mode, seed, secs = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
rng = random.Random(seed)
t0 = time.time()
MOD = {'A': [((5, 1), (7, 1)), ((5, 2), (7, 1)), ((5, 1), (7, 2)), ((5, 2), (7, 2)), ((5, 3), (7, 1)), ((5, 2), (7, 1))],
       'B': [((5, 1), (7, 1), (11, 1)), ((5, 1), (7, 1), (13, 1)), ((5, 1), (11, 1)), ((5, 1), (13, 1)), ((7, 1), (11, 1)),
             ((5, 2), (7, 1), (11, 1)), ((5, 1), (7, 1), (11, 1), (13, 1)), ((5, 1), (11, 2)), ((5, 2), (13, 1)),
             ((5, 2), (11, 1)), ((5, 1), (7, 2), (11, 1)), ((7, 1), (13, 1)), ((5, 2), (7, 1), (13, 1))],
       'X': [((5, 1), (7, 2)), ((5, 1), (7, 2)), ((5, 2), (7, 2)), ((5, 1), (7, 2), (11, 1)), ((5, 1), (7, 2), (13, 1))],
       'R': [((5, 2),), ((5, 2), (7, 1)), ((5, 3),), ((5, 3), (7, 1)), ((7, 2),), ((5, 1), (7, 2)), ((5, 2), (7, 2)), ((5, 2), (11, 1))]}[mode]
A5 = list(rcheck.LIST_A)
X5 = [(((12, 1, 1, 1, 1),), 0), (((7, 6, 1, 1, 1),), 0), (((10, 3, 1, 1, 1),), 0), (((5, 5, 2, 2, 2),), 0), (((6, 5, 3, 1, 1),), 0),
      (((8, 3, 3, 1, 1),), 0), (((9, 4, 1, 1, 1),), 0), (((10, 2, 2, 1, 1),), 0), (((8, 4, 2, 1, 1),), 0), (((9, 1, 1, 1, 1),), 3),
      (((7, 1, 1, 1, 1),), 5), (((6, 1, 1, 1, 1),), 6), (((5, 5, 1, 1, 1),), 3), (((7, 3, 2, 2, 2),), 0), (((6, 6, 2, 1, 1),), 0)]
one = lambda p: (1,) * p
C7 = []
for j in range(0, 5):
    for rs in itertools.combinations_with_replacement(range(3, 11), j):
        rs = tuple(sorted(rs, reverse=True))
        G = 7 - j + sum(rs)
        if G <= 16:
            C7.append(((rs + (1,) * (7 - j),), 16 - G))      # the impossible ones (R = 1, 3) are kept: they must give nothing
AB7 = list(rcheck.LIST_7C) + [(((3, 2, 2, 2, 2, 2, 2),), 1), (((5, 2, 2, 2, 2, 2, 1),), 0), (((4, 3, 2, 2, 2, 2, 1),), 0), (((2, 2, 2, 2, 2, 2, 1),), 3)]
S11 = list(rcheck.LIST_11) + [(((3,) + (1,) * 10,), 3), (((5,) + (1,) * 10,), 1), (((3, 3) + (1,) * 9,), 1), (((2,) + (1,) * 10,), 4), (((5, 2) + (1,) * 9,), 0)]
S13 = list(rcheck.LIST_13) + [(((3,) + (1,) * 12,), 1), ((one(13),), 3), (((2, 2, 2) + (1,) * 10,), 0)]


def partition(R):
    if R == 0:
        return []
    if rng.random() < 0.5:
        return [R]
    parts = []
    while R:
        x = rng.choice([2, 2, 4, 5, 6, 7, 1, 3, R])
        x = min(x, R)
        parts.append(x)
        R -= x
    return parts


def flat(p, a):
    k = rng.randrange(1, min(p - 1, 5) + 1)
    vals = [rng.randrange(p ** a) for _ in range(k)]
    return [rng.choice(vals) for _ in range(16)]


def lift(res, p, a, lev):
    """digits above level lev: constant, two values, or random"""
    if a <= lev:
        return res
    style = rng.randrange(4)
    out = []
    for r in res:
        u = 0 if style <= 1 else (rng.randrange(2) if style == 2 else rng.randrange(p ** (a - lev)))
        out.append(r + p ** lev * u)
    return out


def profile(p, a, full, R):
    """16 residues modulo p^a with the full groups `full` and R further elements at the first live level"""
    single = (len(full) == 1 and R == 0)
    deep = (not single) or (a >= 2 and rng.random() < 0.4)
    if not deep:
        cls = list(range(p)); rng.shuffle(cls)
        res = [c for c, s in zip(cls, full[0]) for _ in range(s)]
        return lift(res, p, a, 1)
    if a < 2:
        return None
    cls = list(range(p)); rng.shuffle(cls)
    res = []
    for t, sizes in enumerate(full):
        digs = list(range(p)); rng.shuffle(digs)
        for dg, s in zip(digs, sizes):
            res += [cls[t] + p * dg] * s
    avail = cls[len(full):p - 1]
    used = {}
    for part in partition(R):
        ok = [c for c in avail if len(used.get(c, ())) < p - 1]
        if not ok:
            return None
        c = rng.choice(ok)
        free = [dg for dg in range(p) if dg not in used.get(c, set())]
        dg = rng.choice(free)
        used.setdefault(c, set()).add(dg)
        res += [c + p * dg] * part
    return lift(res, p, a, 2)


def comp(total, k):
    cuts = sorted(rng.sample(range(1, total), k - 1))
    return [b - a for a, b in zip([0] + cuts, cuts + [total])]


def twolevel(p, a):
    """level 1 full; classes with at least p elements are spread again at level 2"""
    if a < 2:
        return None
    while True:
        s = comp(16, p)
        if max(s) >= p:
            break
    if p == 5 and rng.random() < 0.5:
        s = list(rng.choice([(5, 5, 2, 2, 2), (8, 2, 2, 2, 2), (7, 3, 2, 2, 2), (6, 4, 2, 2, 2), (5, 5, 4, 1, 1), (9, 2, 2, 2, 1), (5, 4, 3, 2, 2), (7, 2, 2, 2, 3), (10, 2, 2, 1, 1), (5, 5, 3, 2, 1), (12, 1, 1, 1, 1), (6, 5, 2, 2, 1)]))
    if p == 7 and rng.random() < 0.5:
        s = list(rng.choice([(10, 1, 1, 1, 1, 1, 1), (9, 2, 1, 1, 1, 1, 1), (8, 3, 1, 1, 1, 1, 1), (7, 2, 2, 2, 1, 1, 1), (7, 4, 1, 1, 1, 1, 1), (8, 2, 2, 1, 1, 1, 1)]))
    cls = list(range(p)); rng.shuffle(cls)
    res = []
    for c, size in zip(cls, s):
        if size >= p and rng.random() < 0.85:
            sub = comp(size, p)
            for dg, x in enumerate(sub):
                res += [c + p * dg] * x
        else:
            k = rng.choice([1, 1, 2])
            digs = [rng.randrange(p) for _ in range(k)]
            res += [c + p * rng.choice(digs) for _ in range(size)]
    return lift(res, p, a, 2)


def consx(mods):
    """case (C) of 7 at level 2 of 7 (the full group in the class 0 modulo 7, the further elements in the class 1); the single
    elements in one class c0 of 5; every other subclass T with classes of 5 such that T and a single element can have five
    equal sums; the further elements in subclasses with classes of 5 of even size, or five or seven elements spread"""
    full, R = rng.choice([s for s in C7 if s[1] not in (1, 3)])
    sizes = full[0]
    res5, res7 = [], []
    col = 0
    for r in sizes:
        if r == 1:
            cnt = [1, 0, 0, 0, 0]
        elif r % 2:
            k0 = rng.choice(range(1, r + 1, 2))
            cnt = [k0, 0, 0, 0, 0]
            for _ in range((r - k0) // 2):
                cnt[rng.randrange(1, 5)] += 2
        else:
            k0 = rng.choice(range(0, r - 3, 2))
            cnt = [k0, 1, 1, 1, 1]
            for _ in range((r - k0 - 4) // 2):
                cnt[rng.randrange(1, 5)] += 2
        for c in range(5):
            res5 += [c] * cnt[c]
        res7 += [7 * col] * r
        col += 1
    dg = 0
    while R:
        x = rng.choice([u for u in (2, 4, 5, 6, 7, 9, R) if u <= R and R - u not in (1, 3)])
        if x == 5:
            cnt = [1, 1, 1, 1, 1]
        elif x == 7:
            cnt = rng.choice([[3, 1, 1, 1, 1], [1, 1, 1, 1, 3]])
        elif x == 9:
            cnt = rng.choice([[5, 1, 1, 1, 1], [3, 3, 1, 1, 1], [1, 1, 1, 3, 3]])
        else:
            cnt = [0] * 5
            for _ in range(x // 2):
                cnt[rng.randrange(5)] += 2
        for c in range(5):
            res5 += [c] * cnt[c]
        res7 += [1 + 7 * dg] * x
        dg += 1
        R -= x
    perm = list(range(5)); rng.shuffle(perm)
    comps = {5: [perm[c] for c in res5], 7: res7}
    for p, a in mods:
        if p == 5 and a > 1:
            comps[5] = lift(comps[5], 5, a, 1)
        if p in (11, 13):
            menu = [s for s in (S11 if p == 11 else S13) if s[1] == 0]
            pr = profile(p, a, *rng.choice(menu)) if rng.random() < 0.7 else flat(p, a)
            if rng.random() < 0.5:
                pr = sorted(pr); k = rng.randrange(16); pr = pr[k:] + pr[:k]
            else:
                rng.shuffle(pr)
            comps[p] = pr
    return comps, {"built": (full, R)}


def start(mods):
    if mode == "X" and rng.random() < 0.8:
        return consx(mods)
    comps = {}
    tags = {}
    for p, a in mods:
        r = rng.random()
        pr = None
        if mode == 'R' and r < 0.8:
            pr = twolevel(p, a); tags[p] = 'two'
        if pr is None:
            if p == 5:
                menu = A5 if r < 0.6 else X5
            elif p == 7:
                menu = C7 if r < 0.55 else AB7
            elif p == 11:
                menu = S11
            else:
                menu = S13
            if rng.random() < 0.12:
                pr = flat(p, a); tags[p] = 'flat'
            else:
                full, R = rng.choice(menu)
                pr = profile(p, a, full, R); tags[p] = (full, R)
                if pr is None:
                    pr = flat(p, a); tags[p] = 'flat'
        if rng.random() < 0.5:
            pr = sorted(pr)
            k = rng.randrange(16)
            pr = pr[k:] + pr[:k]
        else:
            rng.shuffle(pr)
        comps[p] = pr
    if 5 in comps and 7 in comps and rng.random() < 0.6:
        align(comps, dict(mods)[5])
        tags["aligned"] = True
    return comps, tags


def align(comps, a5):
    """the elements alone in their class of 7 get components of 5 from one class modulo 5^(first live level)"""
    pr7, pr5 = comps[7], comps[5]
    cnt = {}
    for r in pr7:
        cnt[r] = cnt.get(r, 0) + 1
    singles = [i for i, r in enumerate(pr7) if cnt[r] == 1]
    tr = rlib.tree(pr5, 5, a5)
    lv = [i for i in sorted(tr) if tr[i][0]]
    if not lv or not singles:
        return
    q = 5 ** lv[0]
    cl = {}
    for idx, r in enumerate(pr5):
        cl.setdefault(r % q, []).append(idx)
    ok = [c for c in cl.values() if len(c) >= len(singles)] or [max(cl.values(), key=len)]
    c = rng.choice(ok)
    take = rng.sample(c, min(len(c), len(singles)))
    rest = [i for i in range(16) if i not in take]
    rng.shuffle(rest)
    new5 = [None] * 16
    sl = list(singles)
    rng.shuffle(sl)
    for pos, src in zip(sl, take):
        new5[pos] = pr5[src]
    free = [i for i in range(16) if new5[i] is None]
    for pos, src in zip(free, rest):
        new5[pos] = pr5[src]
    comps[5] = new5


def build(comps, mods):
    qs = [p ** a for p, a in mods]
    return [rlib.crt([comps[p][i] for p, a in mods], qs) for i in range(16)]


OBJ = ['np', 'extra', 'o7', 'np0', 'x', 'n11']
def objective(kind, info):
    bad = info['bad']
    sec = 0
    for d, mk in bad.items():
        if d > 1 and (d % 7 == 0 or d % 11 == 0 or d % 13 == 0):
            sec += int(mk.sum())
    sec = min(sec, 5000) * 1e-4
    if kind == 'np': return info['Np'] + sec
    if kind == 'extra': return (info['Np'] - info['N5'] + 1000 if info['N5'] else info['Np'] * 0.01) + sec
    if kind == 'o7': return info['o7'] + sec
    if kind == 'np0': return (info['Np'] if not info['N5'] else -1) + sec
    if kind == 'x': return (info['N7x_out'] + 1000 if info['N5'] else info['N7x'] * 0.01) + sec
    return info['N11'] + info['N13'] + (500 if info['N5'] else 0) + sec


seen = set()
stat = dict(multisets=0, bymod={}, by5={}, max7x=(0, None), maxo7=(0, None), maxnp0=(0, None), maxE5=(0, None), two5=0, two5hit=0, two7=0,
            max11={}, n7x_any=0, n7x_with5=0, aligned=0, max13=(0, None), n11with5=(0, None), by7c={}, pairs=set(), n7x_by7={}, fails=0, ofails=0, rfails=0)
failtypes = {}


def evaluate(B, n):
    key = (n, tuple(sorted(B)))
    new = key not in seen
    f, fo, fr, info = rcheck.analyse(B, n)
    if new:
        seen.add(key)
        stat['multisets'] += 1
        stat['bymod'][n] = stat['bymod'].get(n, 0) + 1
        for kind, lst in (('N16', f), ('other', fo), ('R16', fr)):
            for msg in lst:
                t = kind + ': ' + msg.split(':')[0] + ':' + msg.split(':')[1][:40] if ':' in msg else kind + ': ' + msg
                failtypes.setdefault(t, [])
                if len(failtypes[t]) < 3:
                    failtypes[t].append((msg, n, sorted(B)))
                    print('FAILURE %s: %s: Z_%d %s' % (kind, msg, n, sorted(B)), flush=True)
        stat['fails'] += bool(f); stat['ofails'] += bool(fo); stat['rfails'] += bool(fr)
        s5 = info['s5']
        e = stat['by5'].setdefault(s5, [0, 0, 0, -1, 0])   # multisets, max N', max N_5, max N' - N_5 (N_5 not empty), max |N_7x minus N_5|
        e[0] += 1; e[1] = max(e[1], info['Np']); e[2] = max(e[2], info['N5'])
        if info['N5']:
            e[3] = max(e[3], info['Np'] - info['N5']); e[4] = max(e[4], info['N7x_out'])
            stat['pairs'].add((s5, info['s7']))
            if info['N11'] > stat['n11with5'][0]: stat['n11with5'] = (info['N11'], (n, sorted(B)))
        if info['N7x'] > stat['max7x'][0]: stat['max7x'] = (info['N7x'], (n, sorted(B)))
        stat["n7x_any"] += bool(info["N7x"]); stat["n7x_with5"] += bool(info["N7x"] and info["N5"])
        if info["N7x"]:
            stat["n7x_by7"][info['s7']] = max(stat['n7x_by7'].get(info['s7'], 0), info['N7x'])
        if info['N7c']:
            stat['by7c'][info['s7']] = max(stat['by7c'].get(info['s7'], 0), info['N7c'])
        if info['o7'] > stat['maxo7'][0]: stat['maxo7'] = (info['o7'], (n, sorted(B)))
        if not info['N5'] and info['Np'] > stat['maxnp0'][0]: stat['maxnp0'] = (info['Np'], (n, sorted(B), info['E5'], info['N7c'], info['N7x'], info['N11'], info['N13']))
        if info['E5'] > stat['maxE5'][0]: stat['maxE5'] = (info['E5'], (n, sorted(B)))
        if info['two5']:
            stat['two5'] += 1
            stat['two5hit'] += bool(info['E5'])
        stat['two7'] += info['two7']
        if info['N11']:
            stat['max11'][info['s11']] = max(stat['max11'].get(info['s11'], 0), info['N11'])
        if info['N13'] > stat['max13'][0]: stat['max13'] = (info['N13'], (n, sorted(B)))
    return info


starts = 0
while time.time() - t0 < secs:
    mods = rng.choice(MOD)
    n = 1
    for p, a in mods:
        n *= p ** a
    comps, tags = start(mods)
    kind = rng.choice(OBJ)
    starts += 1
    stat["aligned"] += bool(tags.get("aligned"))
    info = evaluate(build(comps, mods), n)
    cur = objective(kind, info)
    steps = 60 if mode in ("R", "X") else 120
    for step in range(steps):
        if time.time() - t0 > secs:
            break
        new = {p: list(v) for p, v in comps.items()}
        p, a = rng.choice(mods)
        r = rng.random()
        i, j = rng.sample(range(16), 2)
        if r < 0.75:
            if new[p][i] == new[p][j]:
                continue
            new[p][i], new[p][j] = new[p][j], new[p][i]
        elif r < 0.9:
            if new[p][i] == new[p][j]:
                continue
            new[p][i] = new[p][j]
        else:
            new[p][i] = (new[p][i] + p ** rng.randrange(a) * rng.randrange(1, p)) % p ** a
        info = evaluate(build(new, mods), n)
        val = objective(kind, info)
        if val >= cur or rng.random() < 0.02:
            comps, cur = new, val

print('mode %s seed %d: %d starts, %d different multisets counted, %.0f seconds; multisets with a failure: Lemma N16 %d, the other text\'s lemma %d, Lemma R16 %d'
      % (mode, seed, starts, stat['multisets'], time.time() - t0, stat['fails'], stat['ofails'], stat['rfails']))
print('by modulus:', dict(sorted(stat['bymod'].items())))
print('by the structure of the first live level of 5 [multisets, largest N\', largest N_5, largest N\' - N_5 when N_5 is not empty (-1: never), largest |N_7x minus N_5|]:')
for k in sorted(stat['by5'], key=lambda k: (-stat['by5'][k][2], -stat['by5'][k][1], str(k))):
    e = stat['by5'][k]
    if e[2] or e[1] >= 40 or k in rcheck.LIST_A:
        print('   %s%s: %s' % (k, ' (a)' if k in rcheck.LIST_A else '', e))
print('pairs (structure of 5 of the list (a) with N_5 not empty, structure of the first live level of 7) met: %d; structures of 7 among them: %d' % (len(stat['pairs']), len({b for a, b in stat['pairs']})))
print("starts with the single elements of 7 put into one class of 5: %d; multisets with N_7x not empty: %d; with N_7x and N_5 both not empty: %d" % (stat["aligned"], stat["n7x_any"], stat["n7x_with5"]))
print("largest |N_7x|: %d at %s" % stat["max7x"])
print('largest |N_7x| by the structure of 7:', {str(k): v for k, v in sorted(stat['n7x_by7'].items(), key=lambda kv: -kv[1])})
print('largest |N_7c| by the structure of 7:', {str(k): v for k, v in stat['by7c'].items()})
print('largest number of signings outside F_0 bad at a live divisor with largest prime 7 (the other text\'s N_7): %d at %s' % stat['maxo7'])
print('largest N\' with N_5 empty: %d at %s (modulus, multiset, E_5, N_7c, N_7x, N_11, N_13)' % stat['maxnp0'])
print('largest |E_5|: %d at %s' % stat['maxE5'])
print('multisets with two live levels of 5: %d, of them with E_5 not empty: %d; with two live levels of 7: %d' % (stat['two5'], stat['two5hit'], stat['two7']))
print('largest |N_11| by the structure of 11:', {str(k): v for k, v in stat['max11'].items()})
print('largest |N_11| with N_5 not empty: %d at %s' % stat['n11with5'])
print('largest |N_13|: %d at %s' % stat['max13'])
print('failure types:', {k: len(v) for k, v in failtypes.items()})
print('false positives of the modular filter:', rlib.FALSEPOS[0])
