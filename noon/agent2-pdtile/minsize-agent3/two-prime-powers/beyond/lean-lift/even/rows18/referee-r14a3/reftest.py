# reftest.py -- builds multisets with the 3-split (14,2,2) by structure and holds the statements of the
# referee's part against exact counts (refcnt.py).  usage: reftest.py SEED SECONDS MODE
# positions: 0..13 the class of fourteen (0..9 the class of ten, 10,11 = Q, 12,13 = Q', when the tree is the full one),
# 14,15 = P, 16,17 = P'.
import sys, random, time, json
import refcnt as rc

seed = int(sys.argv[1]); secs = float(sys.argv[2]); mode = sys.argv[3]
rng = random.Random(seed)

HEAVY = [(4, 4, 4, 4, 2), (6, 4, 4, 2, 2), (6, 6, 2, 2, 2), (8, 4, 2, 2, 2), (10, 2, 2, 2, 2)]


def choose_split(s, full):
    u = rng.random()
    if s == 14:
        if full or u < 0.75: return [10, 2, 2]
        return rng.choice([[14], [6, 6, 2], [8, 4, 2], [6, 4, 4], [9, 5], [12, 2], [12, 1, 1], [10, 4], [8, 6], [10, 3, 1], [7, 7], [8, 3, 3], [5, 5, 4]])
    if s == 10:
        if full or u < 0.7: return [6, 2, 2]
        return rng.choice([[10], [4, 4, 2], [8, 2], [5, 5], [6, 4], [8, 1, 1], [6, 3, 1], [4, 3, 3], [7, 3]])
    if s == 6:
        if full or u < 0.7: return [2, 2, 2]
        return rng.choice([[6], [4, 2], [3, 3], [4, 1, 1], [5, 1], [3, 2, 1]])
    if s == 2:
        return [2] if (full or u < 0.85) else [1, 1]
    if s == 1:
        return [1]
    if s == 4:
        return rng.choice([[2, 2], [4], [2, 1, 1], [3, 1]])
    if s == 8:
        return rng.choice([[4, 2, 2], [8], [6, 2], [4, 4], [6, 1, 1], [5, 3]])
    if s == 12:
        return rng.choice([[8, 2, 2], [6, 4, 2], [4, 4, 4], [12], [6, 6], [10, 2]])
    a = rng.randrange(0, s + 1)
    return [x for x in (s - a, a) if x] if u < 0.5 else [s]


def tree3(k3, j0, full, skip):
    dig = [[0] * k3 for _ in range(18)]
    for j in range(1, j0):
        d = rng.randrange(3)
        for e in range(18): dig[e][j - 1] = d
    perm = rng.sample(range(3), 3)
    for e in range(14): dig[e][j0 - 1] = perm[0]
    for e in (14, 15): dig[e][j0 - 1] = perm[1]
    for e in (16, 17): dig[e][j0 - 1] = perm[2]

    def rec(elems, level):
        if level > k3: return
        if len(elems) > 2 and rng.random() < skip and level < k3:
            d = rng.randrange(3)
            for e in elems: dig[e][level - 1] = d
            rec(elems, level + 1)
            return
        parts = choose_split(len(elems), full)
        ds = rng.sample(range(3), len(parts))
        pos = 0
        for part, d in zip(parts, ds):
            sub = elems[pos:pos + part]; pos += part
            for e in sub: dig[e][level - 1] = d
            rec(sub, level + 1)
    rec(list(range(14)), j0 + 1); rec([14, 15], j0 + 1); rec([16, 17], j0 + 1)
    return [sum(d * 3 ** j for j, d in enumerate(dg)) for dg in dig]


def deal(sizes, p, place):
    """class index (0..p-1) for each of the 18 positions, by the size list; pairs (2k, 2k+1) kept together if all sizes are even."""
    labels = rng.sample(range(p), len(sizes))
    cls = [None] * 18
    if all(s % 2 == 0 for s in sizes):
        slots = []
        for t, s in enumerate(sizes): slots += [t] * (s // 2)
        units = list(range(9))
        fixed = {}
        if place == 'PPsame':
            cand = [t for t, s in enumerate(sizes) if s >= 4]
            if cand:
                t = rng.choice(cand); fixed[7] = t; fixed[8] = t
        elif place == 'PPdiff4':
            cand = [t for t, s in enumerate(sizes) if s >= 4]
            if len(cand) >= 2:
                a, b = rng.sample(cand, 2); fixed[7] = a; fixed[8] = b
        elif place == 'Pis2':
            cand = [t for t, s in enumerate(sizes) if s == 2]
            if cand:
                fixed[rng.choice([7, 8])] = rng.choice(cand)
        elif place == 'QQPP':
            # P, P' together in the largest class; Q, Q' in classes of at least four
            t = max(range(len(sizes)), key=lambda t: sizes[t]); fixed[7] = t; fixed[8] = t
        for u, t in fixed.items(): slots.remove(t)
        rest = [u for u in units if u not in fixed]
        rng.shuffle(slots)
        for u, t in zip(rest, slots): fixed[u] = t
        for u, t in fixed.items():
            cls[2 * u] = labels[t]; cls[2 * u + 1] = labels[t]
    else:
        slots = []
        for t, s in enumerate(sizes): slots += [labels[t]] * s
        rng.shuffle(slots)
        cls = slots
    return cls


def perturb(cls, p, q_swap, q_pair, q_redraw):
    if rng.random() < q_swap:
        a, b = rng.sample(range(18), 2); cls[a], cls[b] = cls[b], cls[a]
    if rng.random() < q_pair:
        a = rng.choice([14, 15, 16, 17]); b = rng.randrange(18); cls[a], cls[b] = cls[b], cls[a]
    if rng.random() < q_redraw:
        cls[rng.randrange(18)] = rng.randrange(p)
    return cls


L7 = [(4, 4, 2, 2, 2, 2, 2)] * 10 + [(6, 2, 2, 2, 2, 2, 2)] * 3 + [(4, 4, 4, 2, 2, 2), (6, 4, 2, 2, 2, 2), (18,), (8, 2, 2, 2, 2, 2), (5, 3, 2, 2, 2, 2, 2), (4, 3, 3, 2, 2, 2, 2), (4, 4, 3, 3, 2, 1, 1), (12, 1, 1, 1, 1, 1, 1), (9, 4, 1, 1, 1, 1, 1), (10, 3, 1, 1, 1, 1, 1), (3, 3, 3, 3, 2, 2, 2), (4, 4, 4, 4, 2), (14, 4), (10, 4, 4)]
L5o = [(6, 4, 4, 4), (8, 4, 4, 2), (6, 6, 4, 2), (18,), (4, 4, 4, 3, 3), (5, 5, 4, 2, 2), (9, 3, 2, 2, 2), (5, 4, 4, 4, 1), (4, 4, 4, 4, 1, 1)[:5], (14, 1, 1, 1, 1), (7, 5, 2, 2, 2), (12, 2, 2, 1, 1)]
L11 = [(8,) + (1,) * 10, (6, 3) + (1,) * 9, (18,), (5, 4) + (1,) * 9, (4, 4, 2, 2, 2, 2, 2), (16, 2)]
L13 = [(6,) + (1,) * 12, (4, 3) + (1,) * 11, (18,), (16, 2)]


def fix_sizes(sz):
    sz = list(sz)
    d = 18 - sum(sz)
    sz[0] += d
    return tuple(sz)


def residues(p, a, sizes, place, qs):
    """residues modulo p^a of the 18 positions; the structure at level 1 or (a = 2, half the time) at level 2."""
    cls = perturb(deal(sizes, p, place), p, *qs)
    if a == 1:
        return cls, 1
    if rng.random() < 0.5:
        base = rng.randrange(p)
        return [base + p * c for c in cls], 2
    u = rng.random()
    if u < 0.4:
        d2 = {}
        return [c + p * d2.setdefault(c, rng.randrange(p)) for c in cls], 1
    if u < 0.8:
        d2 = [rng.randrange(p) for _ in range(9)]
        return [c + p * d2[e // 2] for e, c in enumerate(cls)], 1
    return [c + p * rng.randrange(p) for c in cls], 1


def crt(parts):
    n = 1; x = [0] * 18
    for mod, res in parts:
        inv = pow(n, -1, mod)
        x = [xi + n * (((ri - xi) * inv) % mod) for xi, ri in zip(x, res)]
        n *= mod
    return n, [xi % n for xi in x]


def build():
    u = rng.random()
    if mode == 'm945':
        shape = (3, 1, 1, None)
    elif mode == 'base':
        shape = (4, 1, 1, None)
    elif mode == 'deep':
        shape = rng.choice([(5, 1, 1, None), (5, 1, 1, None), (5, 1, 0, None), (5, 0, 1, None)])
    elif mode == 'p25':
        shape = (4, 2, 1, None) if u < 0.7 else (4, 2, 0, None)
    elif mode == 'p49':
        shape = (4, 1, 2, None) if u < 0.6 else (4, 0, 2, None)
    elif mode == 'p11':
        shape = rng.choice([(4, 1, 0, 11), (4, 1, 0, 13), (4, 0, 1, 11), (3, 1, 1, 11), (3, 1, 1, 13), (4, 0, 1, 13)])
    else:
        raise SystemExit('mode?')
    k3, a5, a7, ex = shape
    j0 = 1 if (k3 < 5 or rng.random() < 0.5) else 2
    full = rng.random() < 0.6
    parts = [(3 ** k3, tree3(k3, j0, full, 0.0 if k3 - j0 <= 3 else 0.15))]
    meta = {}
    if a5:
        v = rng.random()
        if v < 0.40: s5 = HEAVY[0]
        elif v < 0.70: s5 = HEAVY[1]
        elif v < 0.76: s5 = HEAVY[2]
        elif v < 0.84: s5 = HEAVY[3]
        elif v < 0.90: s5 = HEAVY[4]
        else: s5 = fix_sizes(rng.choice(L5o))
        place = rng.choice(['rand', 'rand', 'PPsame', 'PPsame', 'PPdiff4', 'Pis2', 'QQPP'])
        qs = rng.choice([(0, 0, 0), (0, 0, 0), (0, 0, 0), (0.5, 0.5, 0.0), (0.0, 1.0, 0.0), (0.3, 0.3, 0.4)])
        res, lev = residues(5, a5, s5, place, qs)
        parts.append((5 ** a5, res))
    if a7:
        s7 = fix_sizes(rng.choice(L7))
        place = rng.choice(['rand', 'rand', 'PPsame', 'PPdiff4', 'QQPP'])
        qs = rng.choice([(0, 0, 0), (0, 0, 0), (0, 0, 0), (0.5, 0.3, 0.0), (0.3, 0.3, 0.4)])
        res, lev = residues(7, a7, s7, place, qs)
        parts.append((7 ** a7, res))
    if ex:
        sx = fix_sizes(rng.choice(L11 if ex == 11 else L13))
        res, lev = residues(ex, 1, sx, 'rand', (0.2, 0.2, 0.2))
        parts.append((ex, res))
    n, B = crt(parts)
    return n, B


def check(n, B, r, viol):
    """the statements of the part, each as a line in viol if it fails."""
    def bad(msg):
        viol.append(msg + ' :: Z_%d %s %s' % (n, B, json.dumps(r, default=str)))
    if not r['cover']: bad('COVER (Proposition 1) fails')
    if not r['lemmaT_low_in_N']: bad('Lemma T (low levels) fails')
    if r['T'] > 6006: bad('|T| > 6006')
    if r['S'] > min(r['nA'], r['nA2']): bad('Lemma I fails')
    if max(r['nA'], r['nA2']) > 136: bad('N16 (e) 136 fails')
    if r['NP'] > 544: bad('N18 544 fails')
    heavy4 = (r['heavy'] == (4, 4, 4, 4, 2))
    if not heavy4 and r['NP'] > 512: bad('N18 512 outside (4,4,4,4,2) fails')
    if r['splitC'] == (10, 2, 2):
        if r['mQ'] > 8: bad('m_Q > 8')
        if r['W'] > 4 * (572 + r['mQ']): bad('Lemma W fails')
        if r['S'] + 4 * r['mQ'] + r['NP'] > 680: bad('Theorem R (ii) 680 fails')
        if heavy4:
            if r['Cmisses']:
                if r['mQ'] != 0 or r['nQ'] != 0 or r['nQ2'] != 0: bad('Lemma H1 (a) fails')
            else:
                if r['S'] > 16: bad('Lemma H1 (b) fails: |S| > 16')
                if len(r['Pin']) == 2 or len(r['P2in']) == 2:
                    if r['S'] > 10: bad('Lemma H1 (b) fails: |S| > 10 with a pair over two classes')
                    if len(r['P2in']) == 2 and r['nA'] > 10: bad('Lemma V in place fails (A)')
                    if len(r['Pin']) == 2 and r['nA2'] > 10: bad('Lemma V in place fails (A2)')
            if r['S'] + 4 * r['mQ'] > 136: bad('Lemma H1 (c) fails')
        else:
            if r['S'] + 4 * r['mQ'] + r['NP'] > 672: bad('REFEREE: more than 672 outside (4,4,4,4,2)')
            if r['BAD'] > 8966: bad('REFEREE: more than 8966 outside (4,4,4,4,2)')
    else:
        if r['W'] > 2280: bad('Lemma W (570) fails')
        if r['BAD'] > 8966: bad('Theorem R (i) fails')
    if r['BAD'] > 8974: bad('THEOREM R FAILS: more than 8974')
    if r['BAD'] + r['F0'] > 57604: bad('MORE THAN 57604')


def kind(r):
    h = r['heavy']
    if h == (4, 4, 4, 4, 2) and r['splitC'] == (10, 2, 2):
        if r['Cmisses']:
            k = 'C misses ' + str(r['Cmisses'])
        elif len(r['Pin']) == 2 or len(r['P2in']) == 2:
            k = 'a pair over two classes'
        else:
            k = 'two different classes of four'
        return '(4,4,4,4,2) / ' + k
    if h in HEAVY:
        return str(h) + (' / C (10,2,2)' if r['splitC'] == (10, 2, 2) else ' / C other')
    return 'not heavy' + (' / C (10,2,2)' if r['splitC'] == (10, 2, 2) else ' / C other')


if __name__ == '__main__':
    t0 = time.time()
    stats = {}
    viol = []
    count = 0; skipped = 0
    best = (0, None)
    while time.time() - t0 < secs:
        n, B = build()
        r = rc.pieces(B, n)
        if r is None:
            skipped += 1
            continue
        count += 1
        check(n, B, r, viol)
        k = kind(r)
        st = stats.setdefault(k, {'n': 0, 'BAD': 0, 'S': 0, 'W': 0, 'NP': 0, 'mQ': 0, 'S+4mQ': 0, 'S+4mQ+NP': 0, 'nAmin': 0, 'moduli': set()})
        st['n'] += 1; st['moduli'].add(n)
        mq = r['mQ'] or 0
        for key, val in (('BAD', r['BAD']), ('S', r['S']), ('W', r['W']), ('NP', r['NP']), ('mQ', mq), ('S+4mQ', r['S'] + 4 * mq), ('S+4mQ+NP', r['S'] + 4 * mq + r['NP']), ('nAmin', min(r['nA'], r['nA2']))):
            if val > st[key]:
                st[key] = val
                if key in ('BAD', 'S+4mQ+NP'):
                    st['best ' + key] = 'Z_%d %s' % (n, B)
        if r['BAD'] > best[0]:
            best = (r['BAD'], 'Z_%d %s' % (n, B))
        if len(viol) > 40:
            break
    print('reftest seed %d mode %s: %d multisets with the 3-split (14,2,2) (%d built ones had another split), %.0f seconds; violations: %d' % (seed, mode, count, skipped, time.time() - t0, len(viol)))
    for v in viol[:40]:
        print('VIOLATION', v)
    print('largest Bad outside sum 0:', best)
    for k in sorted(stats):
        st = stats[k]; st['moduli'] = sorted(st['moduli'])
        print(k, '::', json.dumps(st, default=str))
