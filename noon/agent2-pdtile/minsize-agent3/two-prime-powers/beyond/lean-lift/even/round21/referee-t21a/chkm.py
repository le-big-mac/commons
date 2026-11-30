# Referee's test of Propositions M1 and M2 of the text on twenty-one elements.
# Everything is read from the multiset and predicted from the STATEMENTS (definitions of the single structure, a_q, S^q,
# the pieces, F_q(P; v, e), admissible); the exact sets come from xbad.py (all divisors of the modulus, exact).
# The author's programs were not opened.
# usage: chkm.py SEED SECONDS MODE      MODE: mix | top | eleven
import sys, time, random
from math import comb, prod
from itertools import combinations, product
from collections import Counter
import numpy as np
import xbad

M = 21
ALL = np.arange(1 << M, dtype=np.int32)
TOT = np.bitwise_count(ALL).astype(np.int16) * 2 - M
FAILS = []
LAST = {}
STRUCT = {}
STRUCTZ = {}


def check(cond, msg, ctx):
    if not cond:
        FAILS.append((msg, ctx))
        print("FAILURE:", msg, ctx, flush=True)


def mask(items):
    return sum(1 << b for b in items)


def sigma(arr, items):
    return np.bitwise_count(arr & np.int32(mask(items))).astype(np.int16) * 2 - len(items)


# ---------- reading a multiset (definitions) ----------
def classes(B, mod):
    cl = {}
    for b, x in enumerate(B):
        cl.setdefault(x % mod, []).append(b)
    return cl


def full_groups(B, p, i):
    out = []
    for g in classes(B, p ** (i - 1)).values():
        sub = {}
        for b in g:
            sub.setdefault(B[b] % p ** i, []).append(b)
        if len(sub) == p:
            out.append(list(sub.values()))
    return out


def live_levels(B, p, E):
    return [i for i in range(1, E + 1) if full_groups(B, p, i)]


def single_structure(B, p, E):
    for i in range(1, E + 1):
        cl = classes(B, p ** i)
        if len(cl) == 1:
            continue
        sizes = sorted(len(v) for v in cl.values())
        if len(cl) == p and sizes[:-1] == [1] * (p - 1) and sizes[-1] >= 2:
            T = max(cl.values(), key=len)
            S = sorted(v[0] for v in cl.values() if len(v) == 1)
            return i, sorted(T), S
        return None
    return None


# ---------- building multisets (mine) ----------
def crt(res):
    x, mod = 0, 1
    for pe, r in res:
        # x = r modulo pe, keeping x modulo mod
        t = ((r - x) * pow(mod, -1, pe)) % pe
        x += mod * t
        mod *= pe
    return x % mod, mod


def partition_group(total, parts, rng, style):
    sizes = [1] * parts
    extra = total - parts
    if style == 'twos':
        for j in range(extra):
            sizes[j % parts] += 1
    elif style == 'top':
        sizes[0] += extra
    elif style == 'odd':
        w = rng.choice([1, 2, 2, 3, 4])
        while extra >= 2:
            sizes[rng.randrange(w)] += 2
            extra -= 2
        if extra:
            sizes[rng.randrange(parts)] += 1
    else:
        w = rng.choice([1, 2, 3, 5, parts])
        while extra:
            k = rng.randint(1, extra)
            sizes[rng.randrange(w)] += k
            extra -= k
    return sorted(sizes, reverse=True)


def partition_out(R, rng):
    if R == 0:
        return []
    s = rng.random()
    if s < 0.3:
        return [R]
    if s < 0.6:
        out = [2] * (R // 2)
        if R % 2:
            if out and rng.random() < 0.5:
                out[0] += 1
            else:
                out.append(1)
        return out
    out = []
    while R:
        k = rng.randint(1, R)
        out.append(k)
        R -= k
    return out


V2 = False


def rest_all(items, rng):
    r = items[:]
    rng.shuffle(r)
    return r


def build(rng, mode, cap):
    while True:
        E = {3: rng.choice([1, 1, 2, 3]), 5: rng.choice([1, 1, 2]), 7: rng.choice([1, 1, 2])}
        if mode == 'top':
            for q in (11, 13, 17, 19):
                E[q] = rng.choice([1, 1, 1, 0, 2])
        elif mode == 'eleven':
            E[11] = rng.choice([1, 2, 2, 3])
            for q in (13, 17, 19):
                E[q] = rng.choice([0, 0, 1, 2])
        elif mode == 'outside':
            for q in (11, 13, 17, 19):
                E[q] = rng.choice([0, 2, 2, 3])
        else:
            for q in (11, 13, 17, 19):
                E[q] = rng.choice([0, 1, 1, 2, 2, 3])
        if rng.random() < 0.2:
            E[23] = 1
        if rng.random() < 0.06:
            E[29] = 1
        E = {p: e for p, e in E.items() if e}
        if prod(e + 1 for e in E.values()) <= cap:
            break
    items = list(range(M))
    plan = {}
    # the single elements at 3, 5, 7
    r = rng.random()
    if mode == 'top' or r < 0.65:
        perm = items[:]
        rng.shuffle(perm)
        S = {3: perm[:2], 5: perm[2:6], 7: perm[6:12]}
    elif r < 0.85:
        S = {3: rng.sample(items, 2), 5: rng.sample(items, 4), 7: rng.sample(items, 6)}
    else:
        S7 = rng.sample(items, 6)
        S5 = rng.sample(S7, rng.choice([1, 2, 4])) if rng.random() < 0.5 else rng.sample(items, 4)
        S5 = (S5 + [b for b in items if b not in S5 and b not in S7])[:4]
        S3 = rng.sample(S5, rng.choice([1, 2])) if rng.random() < 0.6 else rng.sample(S7, 2)
        S3 = (S3 + [b for b in items if b not in S5 and b not in S7 and b not in S3])[:2]
        S = {3: S3, 5: S5, 7: S7}
    dig = {}
    for p in (3, 5, 7):
        ip = rng.randint(1, E[p])
        const = [rng.randrange(p) for _ in range(ip - 1)]
        t = rng.randrange(p)
        others = [x for x in range(p) if x != t]
        rng.shuffle(others)
        hi = rng.choice(['rand', 'rand', 'zero', 'two'])
        d = []
        for b in items:
            row = const + [others[S[p].index(b)] if b in S[p] else t]
            for _ in range(E[p] - ip):
                row.append(rng.randrange(p) if hi == 'rand' else 0 if hi == 'zero' else rng.randrange(2))
            d.append(row)
        dig[p] = d
    for q in (11, 13, 17, 19):
        if q not in E:
            continue
        if V2 and mode != 'top' and rng.random() < 0.1:
            # the prime in the modulus without a live level: at most three classes in every group
            vals = [rng.sample(range(q), 3) for _ in range(E[q])]
            dig[q] = [[rng.choice(vals[i]) for i in range(E[q])] for _ in items]
            plan[q] = 'no live level'
            continue
        a = rng.randint(1, E[q])
        if mode == 'top':
            a = rng.randint(1, E[q])
            R = 0
            style = 'top' if rng.random() < 0.85 else 'odd'
        else:
            R = 0
            if a >= 2 and rng.random() < 0.6:
                R = rng.choice([1, 2, 2, 2, 3, 4, 4, rng.randint(1, M - q)])
                R = min(R, M - q)
            s = rng.random()
            style = 'top' if s < 0.25 else 'odd' if s < 0.6 else 'any' if s < 0.85 else 'twos'
            if mode == 'eleven' and q == 11:
                s = rng.random()
                style = 'twos' if s < 0.35 else 'top' if s < 0.75 else 'odd'
                if style == 'twos' and rng.random() < 0.7:
                    R = 0
                if style == 'top' and rng.random() < 0.7:
                    R = 0
        if mode == 'outside':
            # many elements outside the full group, in one or two large classes (U-pieces that can hold the sets S_p)
            a = rng.randint(2, E[q])
            R = max(0, M - q - rng.choice([0, 0, 0, 2, 4]))
            style = 'odd'
        gs = partition_group(M - R, q, rng, style)
        us = partition_out(R, rng)
        if mode == 'outside' and R >= 2 and rng.random() < 0.7:
            k = rng.choice([0, 0, 2, 4])
            us = [R - k, k] if 0 < k < R else [R]
        assert sum(gs) + sum(us) == M
        # slots: the pieces first (T-pieces, U-pieces), then the single places
        tp = [('T', j, gs[j]) for j in range(q) if gs[j] >= 2]
        up = [('U', j, us[j]) for j in range(len(us))]
        pieces = (up + tp) if mode == 'outside' else (tp + up)
        if rng.random() < 0.4:
            rng.shuffle(pieces)
        singles = [('T', j, 1) for j in range(q) if gs[j] == 1]
        slots = pieces + singles
        if rng.random() < 0.12:
            rng.shuffle(slots)
        room = [s[2] for s in slots]
        where = {}
        placed = set()
        how = rng.random()
        if mode == 'top':
            prio = [3, 5] if rng.random() < 0.8 else rng.sample([3, 5, 7], 2)
        elif how < 0.7:
            prio = rng.sample([3, 5, 7], rng.choice([1, 2, 2, 2, 3]))
        else:
            prio = []
        last = None
        for p in prio:
            todo = [b for b in S[p] if b not in placed]
            fits = [k for k in range(len(slots)) if room[k] >= len(todo)]
            if not fits or not todo:
                continue
            if last in fits and rng.random() < 0.6:
                k = last
            elif rng.random() < 0.6:
                k = fits[0]
            else:
                k = rng.choice(fits)
            for b in todo:
                where[b] = k
                placed.add(b)
            room[k] -= len(todo)
            last = k
        rest = [b for b in items if b not in placed]
        rng.shuffle(rest)
        free = [k for k in range(len(slots)) for _ in range(room[k])]
        if rng.random() < 0.5:
            rng.shuffle(free)
        if V2 and mode != 'top' and rng.random() < 0.25:
            # aligned: S_3, S_5, S_7 fill the slots one after the other (a set can be a union of whole pieces)
            where = {}
            rest = []
            for b in S[3] + S[5] + S[7] + rest_all(items, rng):
                if b not in rest:
                    rest.append(b)
            free = [k for k in range(len(slots)) for _ in range(slots[k][2])]
        for b, k in zip(rest, free):
            where[b] = k
        # digits
        gpre = [rng.randrange(q) for _ in range(a - 1)]
        gperm = list(range(q))
        rng.shuffle(gperm)
        alt = []
        while a >= 2 and len(alt) < 2:
            c = [rng.randrange(q) for _ in range(a - 1)]
            if c != gpre and c not in alt:
                alt.append(c)
        used = set()
        udig = {}
        for (kind, j, size) in slots:
            if kind == 'U':
                while True:
                    c = rng.choice(alt)
                    x = rng.randrange(q)
                    if (tuple(c), x) not in used:
                        used.add((tuple(c), x))
                        udig[j] = c + [x]
                        break
        big = [k for k in range(len(slots)) if slots[k][2] >= q]
        hi = rng.choice(['rand', 'zero', 'two', 'split', 'split']) if E[q] > a else 'none'
        d = [None] * M
        cnt = Counter()
        for b in items:
            kind, j, size = slots[where[b]]
            row = (gpre + [gperm[j]]) if kind == 'T' else list(udig[j])
            for lev in range(E[q] - a):
                if hi == 'split' and lev == 0 and big and where[b] == big[0]:
                    row.append(cnt[where[b]] % q)
                    cnt[where[b]] += 1
                elif hi in ('rand', 'split'):
                    row.append(rng.randrange(q))
                elif hi == 'two':
                    row.append(rng.randrange(2))
                else:
                    row.append(0)
            d[b] = row
        dig[q] = d
        plan[q] = (a, tuple(gs), tuple(sorted(us, reverse=True)), hi)
    for p in (23, 29):
        if p in E:
            dig[p] = [[rng.randrange(p)] for _ in items]
    if V2 and rng.random() < 0.1:
        # two equal elements (both outside S_3, S_5, S_7, so that the setting M stays)
        outside = [b for b in items if all(b not in S[p] for p in (3, 5, 7))]
        if len(outside) >= 2:
            b1, b2 = rng.sample(outside, 2)
            for p in E:
                dig[p][b2] = list(dig[p][b1])
            plan['equal'] = (b1, b2)
    B = []
    n = 1
    for b in items:
        res = []
        for p in sorted(E):
            r = sum(dig[p][b][i] * p ** i for i in range(E[p]))
            res.append((p ** E[p], r))
        x, n = crt(res)
        B.append(x)
    return B, n, plan


# ---------- one multiset ----------
def union_of(bad, ds):
    mark = np.zeros(1 << M, dtype=bool)
    for d in ds:
        if d in bad:
            mark[bad[d]] = True
    return mark


def nsign(nfree, t):
    if nfree < 0 or (nfree + t) % 2 or abs(t) > nfree:
        return 0
    return comb(nfree, (nfree + t) // 2)


def one(B, n, st):
    ctx = (B, n)
    bad, ds, fac = xbad.all_bad(B, n)
    st['divisors'] += len(ds)
    live = {p: live_levels(B, p, fac[p]) for p in fac}
    for p in fac:
        check(len(live[p]) <= (M - 1) // (p - 1), "(F3)", ctx)
    # the setting M
    ss = {p: single_structure(B, p, fac[p]) for p in (3, 5, 7)}
    assert all(ss[p] is not None for p in (3, 5, 7)), "not in the setting M: builder"
    ip = {p: ss[p][0] for p in ss}
    S = {p: ss[p][2] for p in ss}
    Tp = {p: ss[p][1] for p in ss}
    assert [len(S[p]) for p in (3, 5, 7)] == [2, 4, 6] and [len(Tp[p]) for p in (3, 5, 7)] == [19, 17, 15]
    disj = all(not (set(S[p]) & set(S[r])) for p, r in combinations((3, 5, 7), 2))
    st['disjoint' if disj else 'not disjoint'] += 1
    for p in (3, 5, 7):
        st['live levels of %d: %d' % (p, len(live[p]))] += 1
        st['level i_%d = %d' % (p, ip[p])] += 1

    def D(P):
        return prod(p ** ip[p] for p in P)

    def islive(fd):
        return all(k in live[p] for p, k in fd.items())

    Bad = union_of(bad, [d for d, fd in ds])
    W = union_of(bad, [d for d, fd in ds if all(p <= 7 for p in fd)])
    Zex = {}
    for q in (11, 13, 17, 19):
        Zex[q] = union_of(bad, [d for d, fd in ds if fd and max(fd) == q and islive(fd)])
    # ----- Proposition M1 -----
    Ep = {}
    for p in (3, 5, 7):
        mk = np.int32(mask(S[p]))
        sel = ALL & mk
        Ep[p] = ((sel == mk) & (TOT == p)) | ((sel == 0) & (TOT == -p))
        check(int(Ep[p].sum()) == {3: 184756, 5: 48620, 7: 12870}[p], "|E_p|", ctx)
        check(np.array_equal(np.nonzero(Ep[p])[0], bad.get(D([p]), np.zeros(0, dtype=np.int32))), "E_p = bad at p^(i_p)", ctx)
    E357 = np.zeros(1 << M, dtype=bool)
    if disj:
        K = [b for b in range(M) if all(b not in S[p] for p in (3, 5, 7))]
        check(len(K) == 9, "K", ctx)
        sK = sigma(ALL, K)
        sums = set()
        for e in product((1, -1), repeat=3):
            cond = sK == sum(e)
            for p, ee in zip((3, 5, 7), e):
                mk = np.int32(mask(S[p]))
                cond &= (ALL & mk) == (mk if ee == 1 else 0)
            want = 3 * e[0] + 5 * e[1] + 7 * e[2]
            check(bool(np.all(TOT[cond] == want)), "sum on E_357", ctx)
            check(int(cond.sum()) == (84 if abs(sum(e)) == 3 else 126), "E_357 by pattern", ctx)
            sums.add(want)
            E357 |= cond
        check(sums == {15, -15, 1, -1, 5, -5, 9, -9}, "sums of E_357", ctx)
        check(int(E357.sum()) == 924, "|E_357|", ctx)
    check(np.array_equal(np.nonzero(E357)[0], bad.get(D([3, 5, 7]), np.zeros(0, dtype=np.int32))), "E_357 = bad at D(3,5,7)", ctx)
    for P in combinations((3, 5, 7), 2):
        check(D(P) not in bad, "no signing bad at D(pair)", ctx)
    sets = [Ep[3], Ep[5], Ep[7], E357]
    for x, y in combinations(range(4), 2):
        check(not np.any(sets[x] & sets[y]), "M1: the four sets pairwise disjoint", ctx)
    Wpred = Ep[3] | Ep[5] | Ep[7] | E357
    check(np.array_equal(W, Wpred), "M1: W = E_3 u E_5 u E_7 u E_357", ctx)
    check(int(W.sum()) == 246246 + 924 * disj, "M1: |W|", ctx)
    st['M1 asserted'] += 1
    # ----- Proposition M2 (a) -----
    U4 = W | Zex[11] | Zex[13] | Zex[17] | Zex[19]
    check(np.array_equal(Bad, U4), "M2 (a): Bad = W u Z_11 u Z_13 u Z_17 u Z_19", ctx)
    # ----- Proposition M2 (b), (c), (d) -----
    info = {}
    for q in (11, 13, 17, 19):
        if q not in fac or not live[q]:
            check(not Zex[q].any(), "Z_q empty without a live level", ctx)
            st['q = %d: no live level' % q] += 1
            info[q] = None
            continue
        a = live[q][0]
        st['q = %d: first live level %d' % (q, a)] += 1
        st['q = %d: live levels %d' % (q, len(live[q]))] += 1
        fg = full_groups(B, q, a)
        check(len(fg) == 1, "one full group at level a_q", ctx)
        G = fg[0]
        Sq = sorted(c[0] for c in G if len(c) == 1)
        Tpc = [sorted(c) for c in G if len(c) >= 2]
        inG = set(b for c in G for b in c)
        out = [b for b in range(M) if b not in inG]
        ucl = {}
        for b in out:
            ucl.setdefault(B[b] % q ** a, []).append(b)
        Upc = [sorted(c) for c in ucl.values()]
        check(len(Sq) >= 2 * q - 21 and len(Sq) >= 1, "at least 2q - 21 single elements", ctx)
        sizes = tuple(sorted((len(c) for c in G), reverse=True))
        usz = tuple(sorted((len(c) for c in Upc), reverse=True))
        info[q] = (a, sizes, usz, Sq, Tpc, Upc)
        STRUCT.setdefault(q, set()).add((sizes, usz))
        if Zex[q].any():
            STRUCTZ.setdefault(q, set()).add((sizes, usz))
        one_single = len(Sq) == 1
        if one_single:
            check(q == 11 and sizes == (2,) * 10 + (1,) and not out, "one single element only at ((2^10,1); 0)", ctx)
            st['q = 11: structure ((2^10,1); 0)'] += 1
        uone = any(len(c) == 1 for c in Upc)
        if uone:
            st['q = %d: a U-piece of one element' % q] += 1
        if out:
            st['q = %d: elements outside the full group' % q] += 1
        if len([c for c in Tpc]) >= 2:
            st['q = %d: several T-pieces' % q] += 1
        # Step 0: nothing at a higher level of q (any cofactor)
        for d, fd in ds:
            if fd.get(q, 0) > a:
                check(d not in bad, "Step 0: no signing bad at a divisor with a higher level of q", ctx)
        if len(live[q]) >= 2:
            check(q == 11, "two live levels only for 11", ctx)
            st['q = 11: two live levels'] += 1
        pieces = [('T', c) for c in Tpc] + [('U', c) for c in Upc]
        # relations of S_p to the structure of q
        for p in (3, 5, 7):
            sp = set(S[p])
            if sp & set(Sq):
                st['q = %d: some S_p meets S^q' % q] += 1
            if any(sp & set(c) and not sp <= set(c) for k, c in pieces):
                st['q = %d: some S_p cut by a piece' % q] += 1
            if any(sp <= set(c) for k, c in pieces):
                st['q = %d: some S_p inside a piece' % q] += 1
            if any(sp <= set(c) for k, c in pieces if k == 'U'):
                st['q = %d: some S_p inside a U-piece' % q] += 1
        union = np.zeros(1 << M, dtype=bool)
        total = 0
        nadm = 0
        for v in (1, -1):
            arr = np.array([mask(Sq) if v == 1 else 0], dtype=np.int32)
            for b in range(M):
                if b not in Sq:
                    arr = np.concatenate([arr, arr | np.int32(1 << b)])
            sg = [sigma(arr, c) for k, c in pieces]
            tot = np.bitwise_count(arr).astype(np.int16) * 2 - M
            for r in range(4):
                for P in combinations((3, 5, 7), r):
                    adm = (all(not (set(S[p]) & set(S[r2])) for p, r2 in combinations(P, 2))
                           and all(not (set(S[p]) & set(Sq)) for p in P)
                           and all(any(set(S[p]) <= set(c) for k, c in pieces) for p in P))
                    for e in product((1, -1), repeat=r):
                        ed = dict(zip(P, e))
                        cond = np.ones(len(arr), dtype=bool)
                        for p in P:
                            mk = np.int32(mask(S[p]))
                            cond &= (arr & mk) == (mk if ed[p] == 1 else 0)
                        form = 1
                        for (k, c), s in zip(pieces, sg):
                            inside = [p for p in P if set(S[p]) <= set(c)]
                            target = (v if k == 'T' else 0) + sum(ed[p] * p for p in inside)
                            cond &= s == target
                            form *= nsign(len(c) - sum(p - 1 for p in inside), (v if k == 'T' else 0) + sum(ed[p] for p in inside))
                        F = arr[cond]
                        if one_single or uone:
                            check(len(F) == 0, "bracket of (b): every F_q(P; v, e) empty", ctx)
                        if not adm:
                            if len(F):
                                st['a nonempty F_q(P; v, e) that is not admissible'] += 1
                                st['signings of non-admissible F inside Z_q' if bool(np.all(Zex[q][F])) else 'signings of non-admissible F OUTSIDE Z_q'] += 1
                            continue
                        nadm += 1
                        check(len(F) == form, "M2 (c): |F_q(P; v, e)| = the product", ctx + (q, P, v, e, len(F), form))
                        st['M2 (c) asserted for single (q, P, v, e)'] += 1
                        if len(F):
                            st['nonempty admissible F with |P| = %d' % r] += 1
                            if r == 2:
                                st['q = %d: nonempty admissible F for a pair' % q] += 1
                                if any(set(S[p]) <= set(c) for p in P for k, c in pieces if k == 'U'):
                                    st['nonempty admissible F for a pair with an S_p inside a U-piece'] += 1
                                if a >= 2:
                                    st['nonempty admissible F for a pair at a first live level 2 or 3'] += 1
                            check(r in (0, 2), "only P empty and the pairs occur", ctx)
                            check(bool(np.all(tot[cond] == q * v + sum(ed[p] * p for p in P))), "the sum on F", ctx)
                            dd = q ** a * D(P)
                            check(dd in bad and bool(np.all(np.isin(F, bad[dd]))), "every signing of an admissible F is bad at q^(a_q) D(P)", ctx + (q, P, v, e))
                            check(not np.any(union[F]), "M2 (d): admissible sets of one q disjoint", ctx + (q, P, v, e))
                            union[F] = True
                            total += len(F)
        check(np.array_equal(union, Zex[q]), "M2 (b): Z_q = the union of the admissible F_q(P; v, e)", ctx + (q, int(union.sum()), int(Zex[q].sum())))
        check(total == int(Zex[q].sum()), "M2 (d): |Z_q| = the sum", ctx)
        if one_single:
            check(not Zex[q].any(), "Step 2a: Z_11 empty at ((2^10,1); 0)", ctx)
        if Zex[q].any():
            st['q = %d: Z_q not empty' % q] += 1
        st['M2 (b) asserted for (multiset, q)'] += 1
        st['max |Z_%d|' % q] = max(st['max |Z_%d|' % q], int(Zex[q].sum()))
    # every bad signing is bad at some D(P) (one or three primes) or q^(a_q) D(P) (none or a pair)
    dl = [D(P) for r in (1, 3) for P in combinations((3, 5, 7), r)]
    for q in (11, 13, 17, 19):
        if info.get(q):
            dl += [q ** info[q][0] * D(P) for r in (0, 2) for P in combinations((3, 5, 7), r)]
    check(np.array_equal(Bad, union_of(bad, dl)), "the divisors D(P), q^(a_q) D(P) carry every bad signing", ctx)
    # ----- the theorems (another referee's part; counted here because every count is at hand) -----
    count = int(Bad.sum())
    st['max count'] = max(st['max count'], count)
    if not disj:
        st['max count, S_3, S_5, S_7 not pairwise disjoint'] = max(st['max count, S_3, S_5, S_7 not pairwise disjoint'], count)
        for q in (11, 13):
            st['max |Z_%d|, not pairwise disjoint' % q] = max(st['max |Z_%d|, not pairwise disjoint' % q], int(Zex[q].sum()))
    check(count <= 248462, "MORE THAN 248462", ctx)

    def has(q, sizes):
        return info.get(q) and info[q][1] == sizes and info[q][2] == ()
    c5 = has(11, (11,) + (1,) * 10)
    c6 = has(13, (9,) + (1,) * 12)
    c7 = has(17, (5,) + (1,) * 16)
    c8 = has(19, (3,) + (1,) * 18)
    s35 = set(S[3]) | set(S[5])
    if c5:
        T11 = set(info[11][4][0])
        c5 = s35 <= T11
    if c6:
        T13 = set(info[13][4][0])
        c6 = s35 <= T13
    full8 = disj and c5 and c6 and c7 and c8
    if full8:
        Y = T11 - s35
        Zs = T13 - s35
        T19 = set(info[19][4][0])
        j = len(Zs & T11)
        h = len(T19 & Y)
        check(len(Y) == 5 and len(Zs) == 3, "Y, Z", ctx)
        check(count == 248462 - j * (j + 1) - 2 * h, "Theorem 2: count = 248462 - j(j+1) - 2h", ctx + (j, h, count))
        st['(i) to (viii) hold; (j, h) = %s' % ((j, h),)] += 1
        check((count == 248462) == (j == 0 and h == 0), "Theorem 2", ctx)
    else:
        check(count <= 248460, "Theorem 2: 248462 without (i) to (viii)", ctx + (count,))
    if count == 248462:
        st['count 248462'] += 1
    if count == 248460:
        st['count 248460'] += 1
    st['multisets'] += 1
    LAST.clear()
    LAST.update(Z=Zex, info=info, S=S, disj=disj, count=count, W=W)
    return count


if __name__ == '__main__':
    seed, secs, mode = int(sys.argv[1]), float(sys.argv[2]), sys.argv[3]
    cap = int(sys.argv[4]) if len(sys.argv) > 4 else 300
    V2 = len(sys.argv) > 5 and sys.argv[5] == 'v2'
    rng = random.Random(seed)
    st = Counter()
    t0 = time.time()
    while time.time() - t0 < secs:
        B, n, plan = build(rng, mode, cap)
        st['modulus with a prime above 19'] += any(n % p == 0 for p in (23, 29))
        st['two equal elements'] += len(set(B)) < M
        one(B, n, st)
    print("seed %d, mode %s, %.0f s: multisets of twenty-one elements in the setting M: %d; failures: %d" % (seed, mode, time.time() - t0, st['multisets'], len(FAILS)))
    for k in sorted(st):
        print("  %s: %d" % (k, st[k]))
    for q in sorted(STRUCT):
        print("  q = %d: different structures (sizes; outside classes) met: %d; with Z_q not empty: %d" % (q, len(STRUCT[q]), len(STRUCTZ.get(q, ()))))
    for f in FAILS[:20]:
        print("FAILED:", f)
