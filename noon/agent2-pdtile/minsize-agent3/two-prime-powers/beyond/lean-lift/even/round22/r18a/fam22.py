"""R18a: families of multisets of twenty-two elements with first split (18,2,2); every multiset is counted exactly
(lib22.pieces) and held against EVERY assertion of chk22.check (the clauses of the text).
usage: fam22.py SEED COUNT SECONDS TREE Q:MODE [Q:MODE ...]
 Q:MODE: residues modulo the prime Q (5, 7, 11, 13), dealt at random by MODE = a letter and a size list
        (sizes above 9 in brackets, e.g. p(10)4422):  'e' = deal single elements, 'p' = deal the pairs (elements 2k, 2k+1) together,
        'q' = pairs, P u P' forced into one class of four, 'r' = pairs, P and P' forced into the largest class,
        'g' = pairs, P and P' in two different classes of four, 'b' = pairs, P in the largest class and P' in a class of four,
        'd' = pairs, but P' split over two classes (its elements exchanged with one element of another pair)
        25:MODE = as 5:MODE, and a random second digit of 5 for every element (modulus with 25); 49 alike
        25:G<five sizes of twenty> = twenty elements in the class 0 modulo 5 with these sizes modulo 25 (pairs dealt), one pair
        in the class 1 modulo 5 (a multiset that is not heavy)
 TREE: 3-split of C, e.g. 666, 1422, 1044, 864, with a suffix 'd' (666 only: the classes of six split into pairs at three
       different levels), 's' (666: at one level), 'x' (random deeper tree)
"""
import sys, time, random
import lib22, chk22

seed, count, budget, tree = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
specs = [a.split(':') for a in sys.argv[5:]]
rng = random.Random(seed)
L = 5


def parse_sizes(s):
    out = []; i = 0
    while i < len(s):
        if s[i] == '(':
            j = s.index(')', i); out.append(int(s[i + 1:j])); i = j + 1
        else:
            out.append(int(s[i])); i += 1
    return out


TREES = {'666': [6, 6, 6], '1422': [14, 2, 2], '1044': [10, 4, 4], '864': [8, 6, 4], '1242': [12, 4, 2], '1062': [10, 6, 2],
         '882': [8, 8, 2], '18': [18], '162': [16, 2], '144': [14, 4], '126': [12, 6], '108': [10, 8]}


def subtree(elems, depth, style):
    """digits (base 3) for the elements below depth; returns {elem: [digits depth..L-1]}"""
    k = len(elems)
    if depth >= L or k == 1:
        return {e: [0] * (L - depth) for e in elems}
    if k == 2:
        if style == 'x' and rng.random() < 0.25:
            lev = rng.randrange(depth, L)
            out = {}
            for t, e in enumerate(elems):
                out[e] = [0] * (lev - depth) + [t] + [0] * (L - lev - 1)
            return out
        return {e: [0] * (L - depth) for e in elems}
    if k == 4 and rng.random() < 0.3:
        return {e: [0] * (L - depth) for e in elems}      # four equal elements
    # choose a split of k into at most 3 parts
    opts = []
    for a in range(k, 0, -1):
        for b in range(min(a, k - a), -1, -1):
            c = k - a - b
            if c < 0 or c > b: continue
            parts = [x for x in (a, b, c) if x]
            if len(parts) < 2: continue
            w = 1.0
            if all(x % 2 == 0 for x in parts): w = 12.0
            if len(parts) == 3 and len(set(parts)) == 1: w *= 3
            opts.append((parts, w))
    parts = rng.choices([o[0] for o in opts], weights=[o[1] for o in opts])[0]
    skip = 0
    if style in ('x', 'd'):
        while depth + skip < L - 1 and rng.random() < 0.3: skip += 1
    out = {}
    idx = 0
    digs = [0, 1, 2]; rng.shuffle(digs)
    for t, sz in enumerate(parts):
        sub = elems[idx:idx + sz]; idx += sz
        st = subtree(sub, depth + skip + 1, style)
        for e in sub:
            out[e] = [0] * skip + [digs[t]] + st[e]
    return out


def make_tree(spec):
    name = spec.rstrip('dsx'); style = spec[len(name):] or 's'
    sizes = TREES[name]
    dig = {}
    # elements 0..17 = C, 18,19 = P, 20,21 = P'
    idx = 0
    lev2 = 1 if style != 'x' else rng.choice([1, 1, 2])
    digs = [0, 1, 2]
    for t, sz in enumerate(sizes):
        sub = list(range(idx, idx + sz)); idx += sz
        if sz == 6 and style in ('d', 's') and name == '666':
            # (2,2,2) at level: different levels for 'd'
            lev = (2 + t) if style == 'd' else 2
            for u, e in enumerate(sub):
                d = [0] * (L - 1 - lev2)
                d[lev - lev2 - 1] = u // 2
                dig[e] = [0] + [0] * (lev2 - 1) + [digs[t]] + d
        else:
            st = subtree(sub, lev2 + 1, style if style != 's' else 'x')
            for e in sub:
                dig[e] = [0] + [0] * (lev2 - 1) + [digs[t]] + st[e]
    for e in (18, 19): dig[e] = [1, 0, 0, 0, 0]
    for e in (20, 21): dig[e] = [2, 0, 0, 0, 0]
    if style == 'x':
        for pr in ((18, 19), (20, 21)):
            if rng.random() < 0.2:
                lev = rng.randrange(1, L); dig[pr[1]][lev] = 1
    res = []
    for e in range(22):
        assert len(dig[e]) == L, (e, dig[e])
        res.append(sum(d * 3 ** i for i, d in enumerate(dig[e])))
    return res


def deal(mode, p):
    """residues modulo p for the 22 elements"""
    if mode == '-': return None
    kind, sizes = mode[0], parse_sizes(mode[1:])
    assert sum(sizes) == 22 and len(sizes) <= p
    rs = list(range(p)); rng.shuffle(rs)
    if kind == 'e':
        slots = [rs[t] for t, sz in enumerate(sizes) for _ in range(sz)]
        rng.shuffle(slots)
        return slots
    assert all(sz % 2 == 0 for sz in sizes)
    slots = [rs[t] for t, sz in enumerate(sizes) for _ in range(sz // 2)]
    if kind == 'p':
        rng.shuffle(slots)
    elif kind == 'q':   # P u P' one class of four
        t4 = [t for t, sz in enumerate(sizes) if sz == 4]
        t = rng.choice(t4)
        rest = [rs[u] for u, sz in enumerate(sizes) for _ in range((sz - (4 if u == t else 0)) // 2)]
        rng.shuffle(rest)
        slots = rest + [rs[t], rs[t]]
    elif kind == 'r':   # P and P' in the largest class
        t = max(range(len(sizes)), key=lambda u: sizes[u])
        rest = [rs[u] for u, sz in enumerate(sizes) for _ in range((sz - (4 if u == t else 0)) // 2)]
        rng.shuffle(rest)
        slots = rest + [rs[t], rs[t]]
    elif kind in ('g', 'b', 'd'):
        t4 = [t for t, sz in enumerate(sizes) if sz == 4]
        tbig = max(range(len(sizes)), key=lambda u: sizes[u])
        if kind == 'g':
            ta, tb = rng.sample(t4, 2)
        elif kind == 'b':
            ta, tb = tbig, rng.choice([t for t in t4 if t != tbig])
        else:
            ta, tb = rng.sample(range(len(sizes)), 2)
            if sizes[ta] < 4: ta, tb = tb, ta
        left = list(sizes); left[ta] -= 2; left[tb] -= 2
        if min(left) < 0: return deal(mode, p)
        rest = [rs[u] for u, sz in enumerate(left) for _ in range(sz // 2)]
        rng.shuffle(rest)
        slots = rest + [rs[ta], rs[tb]]
        out = [slots[e // 2] for e in range(22)]
        if kind == 'd':
            k = rng.randrange(20)
            if out[k] == out[21]: return deal(mode, p)
            out[k], out[21] = out[21], out[k]
        return out
    else:
        raise ValueError(kind)
    return [slots[e // 2] for e in range(22)]


def crt(mods, res):
    n = 1
    for m in mods: n *= m
    x = 0
    for m, r in zip(mods, res):
        M = n // m
        x += r * M * pow(M, -1, m)
    return x % n, n


t0 = time.time(); done = 0; best = 0; mx = {}
for it in range(count):
    if time.time() - t0 > budget: break
    r3 = make_tree(tree)
    mods = [3 ** L]; cols = [r3]
    for q, mode in specs:
        q = int(q)
        if q == 25 and mode[0] == 'G':
            sizes = parse_sizes(mode[1:]); assert sum(sizes) == 20
            out_pair = rng.choice([9, 10, 10, rng.randrange(9)])      # P, P' (twice as often) or a pair of C lies outside the group
            rs = list(range(5)); rng.shuffle(rs)
            slots = [rs[t] for t, sz in enumerate(sizes) for _ in range(sz // 2)]
            rng.shuffle(slots)
            d = []
            it2 = iter(slots)
            for pr in range(11):
                if pr == out_pair:
                    x = 1 + 5 * rng.randrange(5); d += [x, x]
                else:
                    y = 5 * next(it2); d += [y, y]
        elif q in (25, 49):
            p = 5 if q == 25 else 7
            d = deal(mode, p)
            d = [x + p * rng.randrange(p) for x in d]
            if mode[0] != 'e':
                d = [d[2 * (e // 2)] if rng.random() < 0.8 else d[e] for e in range(22)]
        else:
            d = deal(mode, q)
        mods.append(q); cols.append(d)
    n = 1
    for m in mods: n *= m
    B = [crt(mods, [c[e] for c in cols])[0] for e in range(22)]
    j0, parts = lib22.split3(B)
    assert [len(x) for x in parts] == [18, 2, 2], [len(x) for x in parts]
    r, tags = chk22.check(B, n, mx)
    done += 1
    flag = ' RECORD BEATEN' if r['out0'] > 131498 else ''
    if r['out0'] >= best or r['XW'] > 8432 or r['ExcA'] or r['ExcA2'] or r['eta_max_mult'] > 1 or flag or it < 2:
        best = max(best, r['out0'])
        print('%d %s %s splitC=%s %s Bn=%d:=%s%s' % (it, tags[0], lib22.line(r), r['splitC'], [lib22.classes(B, q) for q in (5, 7) if n % q == 0],
              n, ','.join(map(str, r['B'])), flag), flush=True)
print('done %d multisets in %.0f s; no assertion failed' % (done, time.time() - t0))
for k in sorted(mx, key=str): print('   max', k, mx[k])
