# Referee: Propositions M1 and M2 of the nineteen text against exact counts.
# The exact sets come from tens19.bad_at (every divisor of the modulus, all signings with first sign +).
# The predicted sets are written here from the STATEMENTS of the text (definitions of its part 1), read from the
# multiset; nothing is taken from the author's programs.
import sys, time, random, itertools
from math import comb
import numpy as np
from tens19 import factorize, divisors, bad_at, signs_half, crt

M = int(sys.argv[4]) if len(sys.argv) > 4 else 19
QS = [q for q in (11, 13, 17, 19) if q <= M]
XS = [q for q in (13, 17, 19, 23, 29) if q > M]
SH = signs_half(M)                       # 2^18 x 19, first sign +
NEG = None

def classes(B, mod):
    cl = {}
    for j, b in enumerate(B):
        cl.setdefault(b % mod, []).append(j)
    return cl

# ---------- the description, read from the multiset ----------
def single_structure(B, p, amax):
    for i in range(1, amax + 1):
        cl = classes(B, p ** i)
        if len(cl) == 1:
            continue
        sizes = sorted(len(v) for v in cl.values())
        if len(cl) == p and sizes[:-1] == [1] * (p - 1) and sizes[-1] >= 2:
            S = sorted(v[0] for v in cl.values() if len(v) == 1)
            T = sorted(max(cl.values(), key=len))
            return i, S, T
        return None
    return None

def live_levels(B, q, amax):
    out = []
    for a in range(1, amax + 1):
        full = []
        for g, mem in classes(B, q ** (a - 1)).items():
            sub = classes([B[j] for j in mem], q ** a)
            if len(sub) == q:
                full.append(sorted(mem))
        if full:
            out.append((a, full))
    return out

def is_live(B, p, a):
    for g, mem in classes(B, p ** (a - 1)).items():
        if len(classes([B[j] for j in mem], p ** a)) == p:
            return True
    return False

def pieces_of(B, q, amax):
    ll = live_levels(B, q, amax)
    if not ll:
        return None
    assert len(ll) == 1 and len(ll[0][1]) == 1, "the text: one live level, one full group"
    a, (G,) = ll[0]
    Sq, Tp, Up = [], [], []
    for r, mem in classes(B, q ** a).items():
        if mem[0] in G:
            assert all(j in G for j in mem)
            if len(mem) == 1:
                Sq.append(mem[0])
            else:
                Tp.append(sorted(mem))
        else:
            Up.append(sorted(mem))
    assert len(Sq) >= 2 * q - M and len(Sq) >= 2
    return a, sorted(Sq), Tp, Up

def ind(positions):
    v = np.zeros(M, dtype=np.int32)
    for j in positions:
        v[j] = 1
    return v

def sig_with(conds):
    """indices (first sign +) of the signings with: conds = list of (positions, required sum)"""
    cands = np.arange(SH.shape[0], dtype=np.int64)
    multi = []
    for pos, s in conds:
        pos = list(pos)
        if len(pos) == 1:
            j = pos[0]
            if s not in (1, -1):
                return cands[:0]
            if j == 0:
                if s != 1:
                    return cands[:0]
            else:
                cands = cands[((cands >> (j - 1)) & 1) == (1 if s == -1 else 0)]
        else:
            multi.append((pos, s))
    for pos, s in multi:
        if len(cands) == 0:
            break
        cands = cands[(SH[cands] @ ind(pos)) == s]
    return cands

def n_sum(k, s):
    """number of signings of k elements with sum s"""
    if (k + s) % 2 or abs(s) > k:
        return 0
    return comb(k, (k + s) // 2)

def Fq(q, piece, P, v, e, struct):
    a, Sq, Tp, Up = piece
    conds = [([j], v) for j in Sq]
    for p in P:
        conds += [([j], e[p]) for j in struct[p][1]]
    for T in Tp:
        conds.append((T, v + sum(e[p] * p for p in P if set(struct[p][1]) <= set(T))))
    for U in Up:
        conds.append((U, sum(e[p] * p for p in P if set(struct[p][1]) <= set(U))))
    return sig_with(conds)

def Fq_formula(q, piece, P, v, e, struct):
    a, Sq, Tp, Up = piece
    num = 1
    for kind, pcs in (('T', Tp), ('U', Up)):
        for X in pcs:
            inside = [p for p in P if set(struct[p][1]) <= set(X)]
            free = len(X) - sum(len(struct[p][1]) for p in inside)
            num *= n_sum(free, (v if kind == 'T' else 0) + sum(e[p] for p in inside))
    return num

def admissible(piece, P, struct):
    a, Sq, Tp, Up = piece
    sets = [set(struct[p][1]) for p in P]
    for x, y in itertools.combinations(sets, 2):
        if x & y:
            return False
    for s in sets:
        if s & set(Sq):
            return False
        if not any(s <= set(X) for X in Tp + Up):
            return False
    return True

# ---------- the builder (only makes multisets; the description above is read from the multiset) ----------
def build(rnd, mode):
    while True:
        ex = {3: rnd.choice([1, 1, 2, 3]), 5: rnd.choice([1, 1, 2]), 7: rnd.choice([1, 1, 2])}
        for q in QS:
            r = rnd.random()
            if q == 11:
                ex[q] = (rnd.choice([2, 2, 3]) if mode == 'deep' else rnd.choice([1, 1, 2, 2, 3])) if r < 0.9 else 0
            elif q == 13:
                ex[q] = (rnd.choice([2, 2, 3]) if mode == 'deep' else rnd.choice([1, 1, 2, 2, 3])) if r < 0.75 else 0
            elif q == 17:
                ex[q] = (rnd.choice([2, 2, 3]) if mode == 'deep' else rnd.choice([1, 2, 2, 3])) if r < 0.5 else 0
            else:
                ex[q] = rnd.choice([1, 2, 2, 3]) if r < 0.4 else 0
        for q in XS:
            ex[q] = 1 if rnd.random() < 0.15 else 0
        nd = 1
        for a in ex.values():
            nd *= a + 1
        if nd <= 220 and (not QS or any(ex.get(q) for q in QS)):
            break
    info = {'ex': dict(ex)}
    # the single elements of 3, 5, 7
    pos = list(range(M))
    r = rnd.random()
    if M >= 12 and (mode == 'top' or r < 0.6):
        rnd.shuffle(pos)
        S = {3: pos[0:2], 5: pos[2:6], 7: pos[6:12]}
    elif M < 12 or r < 0.8:
        S = {p: rnd.sample(range(M), p - 1) for p in (3, 5, 7)}
    else:
        rnd.shuffle(pos)
        k = rnd.choice(['35', '37', '57', 'nest'])
        if k == '35':
            S = {3: pos[0:2], 5: pos[1:5], 7: pos[6:12]}
        elif k == '37':
            S = {3: pos[0:2], 5: pos[2:6], 7: (pos[0:rnd.choice([1, 2])] + pos[6:12])[:6]}
        elif k == '57':
            c = rnd.choice([1, 2, 3, 4])
            S = {3: pos[0:2], 5: pos[2:6], 7: (pos[6 - c:6] + pos[6:12])[:6]}
        else:
            S = {3: pos[0:2], 5: pos[0:4], 7: pos[0:6]}
    res, mods = [], []
    for p in (3, 5, 7):
        a = ex[p]
        i = rnd.randint(1, a)
        c0 = rnd.randrange(p ** (i - 1))
        digs = list(range(p))
        rnd.shuffle(digs)
        t0, sing = digs[0], digs[1:]
        col = []
        k = 0
        for j in range(M):
            if j in S[p]:
                dg = sing[S[p].index(j)]
            else:
                dg = t0
            hi = rnd.randrange(p ** (a - i)) if a > i else 0
            col.append(c0 + dg * p ** (i - 1) + hi * p ** i)
        res.append(col)
        mods.append(p ** a)
    for q in QS:
        a_max = ex[q]
        if not a_max:
            continue
        col = build_q(rnd, q, a_max, S, mode)
        res.append(col)
        mods.append(q ** a_max)
    for q in XS:
        if ex[q]:
            c = rnd.randint(1, 6)
            vals = rnd.sample(range(q), c)
            res.append([rnd.choice(vals) for _ in range(M)])
            mods.append(q)
    n = 1
    for x in mods:
        n *= x
    B = [crt([col[j] for col in res], mods) for j in range(M)]
    return n, B, info

def build_q(rnd, q, a_max, S, mode):
    r = rnd.random()
    if r < 0.08:
        # no live level: fewer than q classes at level 1, deeper digits in few values
        c = rnd.randint(1, min(q - 1, 8))
        vals = rnd.sample(range(q), c)
        return [rnd.choice(vals) + q * rnd.choice([0, 0, 1]) * (a_max > 1) for _ in range(M)]
    while True:
        a = rnd.randint(2, a_max) if (mode == 'deep' and a_max >= 2) else rnd.randint(1, a_max)
        if mode == 'top' and rnd.random() < 0.6:
            nT = 1 if q < M else 0
        else:
            nT = min(M - q, rnd.choice([0, 0, 1, 1, 2, rnd.randint(0, M - q)])) if mode == 'deep' else rnd.randint(0, M - q)
        k = q - nT
        E = M - q - nT                 # elements beyond one single each and two in each larger subclass
        if a == 1:
            if nT == 0 and E > 0:
                continue
            x = E
        else:
            x = E if (mode == 'top' and rnd.random() < 0.7) else (rnd.choice([0, 0, rnd.randint(0, E)]) if mode == 'deep' else rnd.randint(0, E))
            if nT == 0:
                x = 0
        Tsz = [2] * nT
        for _ in range(x):
            Tsz[rnd.randrange(nT)] += 1
        R = E - x
        Usz = []
        while R > 0:
            s = rnd.choice([R, R, R, 2, 4, 6, 1]) if mode == 'deep' else rnd.choice([1, 2, 2, 2, 3, 4, 4, 6, R, R])
            s = min(s, R)
            Usz.append(s)
            R -= s
        break
    # cells: ('S', None), ('T', size), ('U', size)
    cells = [['S', 1, []] for _ in range(k)] + [['T', s, []] for s in Tsz] + [['U', s, []] for s in Usz]
    placed = {}
    big = [c for c in cells if c[0] != 'S']
    last = None
    order = [3, 5, 7]
    rnd.shuffle(order)
    for p in order:
        if rnd.random() < (0.85 if mode in ('top', 'deep') else 0.7):
            todo = [j for j in S[p] if j not in placed]
            where = set(id(placed[j]) for j in S[p] if j in placed)
            cand = []
            if len(where) > 1:
                continue
            for c in big:
                if where and id(c) not in where:
                    continue
                if c[1] - len(c[2]) >= len(todo):
                    cand.append(c)
            if not cand:
                continue
            if last is not None and any(c is last for c in cand) and rnd.random() < 0.6:
                c = last
            else:
                c = max(cand, key=lambda c: c[1]) if (mode == 'deep' and rnd.random() < 0.7) else rnd.choice(cand)
            for j in todo:
                c[2].append(j)
                placed[j] = c
            last = c
    rest = [j for j in range(M) if j not in placed]
    rnd.shuffle(rest)
    for c in cells:
        while len(c[2]) < c[1]:
            c[2].append(rest.pop())
    assert not rest
    # residues
    g0 = rnd.randrange(q ** (a - 1))
    digs = list(range(q))
    rnd.shuffle(digs)
    col = [None] * M
    gi = 0
    used = set()
    for c in cells:
        if c[0] in 'ST':
            base = g0 + digs[gi] * q ** (a - 1)
            gi += 1
        else:
            while True:
                jpos = rnd.randrange(a - 1)
                delta = rnd.randrange(1, q)
                pre = (g0 + delta * q ** jpos) % (q ** (a - 1))
                if rnd.random() < 0.3:
                    pre = rnd.randrange(q ** (a - 1))
                    if pre == g0:
                        continue
                dg = rnd.randrange(q)
                if (pre, dg) not in used:
                    used.add((pre, dg))
                    break
            base = pre + dg * q ** (a - 1)
        for j in c[2]:
            hi = rnd.randrange(q ** (a_max - a)) if (a_max > a and rnd.random() < 0.5) else 0
            col[j] = base + hi * q ** a
    return col

# ---------- one multiset ----------
def check(n, B, stats):
    fac = factorize(n)
    struct = {}
    for p in (3, 5, 7):
        st = single_structure(B, p, fac.get(p, 0))
        assert st is not None, "builder: not in the setting M"
        struct[p] = st
    disj = all(not (set(struct[p][1]) & set(struct[r][1])) for p, r in ((3, 5), (3, 7), (5, 7)))
    D = {p: p ** struct[p][0] for p in (3, 5, 7)}
    # exact sets
    bad = {}
    for d in divisors(n):
        bad[d] = bad_at(B, d)
    allbad = set()
    for d in bad:
        allbad |= set(bad[d].tolist())
    assert M != 19 or 2 * len(allbad) <= 65526, ("MORE THAN 65526", n, B, 2 * len(allbad))
    W = set()
    Z = {q: set() for q in QS}
    for d in bad:
        fd = factorize(d)
        if all(p in (3, 5, 7) for p in fd):
            W |= set(bad[d].tolist())
        else:
            q = max(fd)
            if q in Z and all(is_live(B, p, a) for p, a in fd.items()):
                Z[q] |= set(bad[d].tolist())
    # ----- Proposition M1 -----
    # general form, for any number of elements: Lemma K' (b) with A = B for every P inside {3, 5, 7}
    predW = set()
    nparts = 0
    for k in range(4):
        for P in itertools.combinations((3, 5, 7), k):
            sets = [set(struct[p][1]) for p in P]
            dj = all(not (x & y) for x, y in itertools.combinations(sets, 2))
            dP = 1
            for p in P:
                dP *= D[p]
            part = set()
            if dj:
                for es in itertools.product((1, -1), repeat=k):
                    s = sig_with([([j], e) for p, e in zip(P, es) for j in struct[p][1]] +
                                 [(range(M), sum(e * p for p, e in zip(P, es)))])
                    part |= set(s.tolist())
            assert part == set(bad[dP].tolist()), ("bad at D(P) differs from the formula", n, B, P)
            if part:
                assert (k + M) % 2 == 0
                stats[f'W: nonempty part with {k} primes'] += 1
            if M == 19 and k == 1:
                assert 2 * len(part) == {3: 48620, 5: 12870, 7: 3432}[P[0]]
            if M == 19 and k == 3:
                assert 2 * len(part) == 252 * disj
            predW |= part
            nparts += len(part)
    assert W == predW, ("M1: W differs", n, B)
    assert nparts == len(W), ("M1: not disjoint", n, B)
    if M == 19:
        assert 2 * len(W) == 64922 + 252 * disj, ("M1: |W|", n, B, 2 * len(W))
    stats['disjoint' if disj else 'not disjoint'] += 1
    # ----- Proposition M2 (a) -----
    assert allbad == W.union(*Z.values()), ("M2 (a)", n, B)
    # ----- Proposition M2 (b), (c) -----
    conds8 = {'iv': disj}
    for q in QS:
        piece = pieces_of(B, q, fac.get(q, 0)) if q in fac else None
        if piece is None:
            assert not Z[q], ("M2 (b): no live level but Z_q not empty", n, B, q)
            stats[f'{q}: no live level'] += 1
            continue
        a, Sq, Tp, Up = piece
        stats[f'{q}: live level {a}'] += 1
        stats[f'{q}: larger subclasses {len(Tp)}'] += 1
        if Up:
            stats[f'{q}: with elements outside the full group'] += 1
        one = any(len(U) == 1 for U in Up)
        if one:
            stats[f'{q}: an outside subclass of one element'] += 1
        for p in (3, 5, 7):
            sp = set(struct[p][1])
            if sp & set(Sq) and not sp <= set(Sq):
                stats[f'{q}: some S_p cut by the single elements of q'] += 1
            elif sp & set(Sq):
                stats[f'{q}: some S_p inside the single elements of q'] += 1
            elif not any(sp <= set(X) for X in Tp + Up):
                stats[f'{q}: some S_p cut by the pieces'] += 1
        pred = set()
        halfsum = 0
        for k in range(4):
            for P in itertools.combinations((3, 5, 7), k):
                adm = admissible(piece, P, struct)
                if not adm:
                    stats['(q, P) not admissible (taken as empty)'] += 1
                    continue
                cache = {}
                for v in (1, -1):
                    for es in itertools.product((1, -1), repeat=k):
                        cache[(v, es)] = Fq(q, piece, P, v, dict(zip(P, es)), struct)
                for v in (1, -1):
                    for es in itertools.product((1, -1), repeat=k):
                        e = dict(zip(P, es))
                        F = cache[(v, es)]
                        Fneg = cache[(-v, tuple(-x for x in es))]
                        if adm:
                            # (c)
                            assert len(F) + len(Fneg) == Fq_formula(q, piece, P, v, e, struct), ("M2 (c)", n, B, q, P, v, e)
                            stats['(c) asserted: admissible (q, P, v, e)'] += 1
                            if len(F):
                                # the sum
                                assert set(SH[F].sum(axis=1).tolist()) == {q * v + sum(e[p] * p for p in P)}
                                assert (k + M) % 2 == 1, ("M2 (b): P with an odd number of primes occurs", n, B, q, P)
                                if not one:
                                    # the proof: bad at q^(a_q) D(P)
                                    dd = q ** a
                                    for p in P:
                                        dd *= D[p]
                                    assert set(F.tolist()) <= set(bad[dd].tolist()), ("M2 (b) contains: not bad at q^a D(P)", n, B, q, P)
                                    stats[f'nonempty admissible F_q(P; v, e) with {k} primes in P'] += 1
                                    if k == 2:
                                        stats[f'{q}: nonempty F_q(pair) at level {a}' + (', U-pieces present' if Up else '') + (', several T-pieces' if len(Tp) > 1 else '')] += 1
                                        inU = any(set(struct[p][1]) <= set(U) for p in P for U in Up)
                                        if inU:
                                            stats[f'{q}: nonempty F_q(pair) with an S_p inside a U-piece'] += 1
                            pred |= set(F.tolist())
                            halfsum += len(F)
        if one:
            assert not Z[q], ("M2 (b): a U-piece of one element but Z_q not empty", n, B, q)
            assert not pred
        else:
            assert Z[q] == pred, ("M2 (b): Z_q differs from the union of the admissible F_q", n, B, q,
                                  len(Z[q] - pred), len(pred - Z[q]))
            assert len(Z[q]) == halfsum, ("the admissible F_q(P; v, e) of one q are not pairwise disjoint", n, B, q)
            stats["|Z_q| = the sum of the sizes of the admissible F_q(P; v, e): asserted"] += 1
        stats['Z_q held against the prediction (q with a live level)'] += 1
        if Z[q]:
            stats[f'{q}: Z_q not empty'] += 1
        stats[f'max |Z_{q}|'] = max(stats[f'max |Z_{q}|'], 2 * len(Z[q]))
        szT = sorted((len(T) for T in Tp), reverse=True)
        if q == 11:
            T9 = Tp[0] if szT == [9] and not Up else None
            conds8['v'] = T9 is not None and set(struct[3][1]) | set(struct[5][1]) <= set(T9)
            T11 = T9
        if q == 13:
            T7 = Tp[0] if szT == [7] and not Up else None
            conds8['vi'] = T7 is not None and set(struct[3][1]) | set(struct[5][1]) <= set(T7)
            T13 = T7
        if q == 17:
            conds8['vii'] = szT == [3] and not Up
    cnt = 2 * len(allbad)
    stats['max count'] = max(stats['max count'], cnt)
    c5 = M == 19 and conds8['iv'] and conds8.get('v', False) and conds8.get('vi', False) and conds8.get('vii', False)
    if c5:
        z = [j for j in T13 if j not in struct[3][1] and j not in struct[5][1]]
        assert len(z) == 1
        viii = z[0] not in T11
        assert cnt == (65526 if viii else 65524), ("Theorem 2 count", n, B, cnt)
        stats['conditions (iv) to (vii) hold'] += 1
        if viii:
            stats['all eight conditions: 65526'] += 1
    else:
        assert M != 19 or cnt <= 65524, ("without the conditions more than 65524", n, B, cnt)
    stats[f'modulus with a further prime'] += any(q in fac for q in XS)
    stats['multisets'] += 1

def main():
    seed, seconds, mode = int(sys.argv[1]), float(sys.argv[2]), (sys.argv[3] if len(sys.argv) > 3 else 'mixed')
    rnd = random.Random(seed)
    from collections import Counter
    stats = Counter()
    t0 = time.time()
    while time.time() - t0 < seconds:
        n, B, info = build(rnd, mode)
        try:
            check(n, B, stats)
        except AssertionError as ex:
            print("FAILURE", ex.args, flush=True)
            print("n =", n, "B =", B, flush=True)
            raise
    print(f"seed {seed}, mode {mode}, {int(time.time() - t0)} s; no failure")
    for k in sorted(stats, key=str):
        print("  ", k, ":", stats[k])

main()
