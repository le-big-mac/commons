"""Referee's own exact counts for fifteen elements (from the definition).
bad at d  <=>  f(X)=sum eps_b X^(b mod d) vanishes at the primitive d-th roots
          <=>  f * prod_{p|d} (1 - X^(d/p)) = 0 in Z[X]/(X^d - 1)   (integer vectors, exact)."""
import sys, random, time, json, cmath
import numpy as np
from math import comb

def factor(n):
    f = {}; p = 3
    while p * p <= n:
        while n % p == 0: f[p] = f.get(p, 0) + 1; n //= p
        p += 2
    if n > 1: f[n] = f.get(n, 0) + 1
    return f
def divisors(n):
    ds = [1]
    for p, a in factor(n).items(): ds = [d * p ** k for d in ds for k in range(a + 1)]
    return sorted(ds)
NPRNG = np.random.default_rng(12345)
def bad_at(B, d):
    """bool array over the 2^(m-1) signings with first sign +; bit j-1 of the index set <=> element j has sign -"""
    m = len(B)
    if d == 1: V = np.ones((m, 1), dtype=np.int64)
    else:
        terms = [(0, 1)]
        for p in factor(d): terms = terms + [((s + d // p) % d, -c) for (s, c) in terms]
        pos = {}; rows = []
        for b in B:
            row = {}
            for s, c in terms:
                r = (b + s) % d; row[r] = row.get(r, 0) + c
            rows.append(row)
            for r in row: pos.setdefault(r, len(pos))
        V = np.zeros((m, len(pos)), dtype=np.int64)
        for j, row in enumerate(rows):
            for r, c in row.items(): V[j, pos[r]] = c
    rho = NPRNG.integers(-(1 << 38), 1 << 38, size=V.shape[1])
    h = V @ rho
    arr = np.array([h[0]], dtype=np.int64)
    for j in range(1, m): arr = np.concatenate([arr + h[j], arr - h[j]])
    cand = np.nonzero(arr == 0)[0]
    out = np.zeros(1 << (m - 1), dtype=bool)
    if len(cand):
        S = np.ones((len(cand), m), dtype=np.int64)
        for j in range(1, m): S[:, j] = 1 - 2 * ((cand >> (j - 1)) & 1)
        ok = ~((S @ V).any(axis=1))
        out[cand[ok]] = True
    return out
def signs(m):
    idx = np.arange(1 << (m - 1))
    S = np.ones((len(idx), m), dtype=np.int64)
    for j in range(1, m): S[:, j] = 1 - 2 * ((idx >> (j - 1)) & 1)
    return S
SG = signs(15)
# ---------------- levels and structures, from the residues
def levels(B, p, a):
    out = {}; m = len(B)
    for i in range(1, a + 1):
        groups = {}
        for j, b in enumerate(B): groups.setdefault(b % p ** (i - 1), {}).setdefault(b % p ** i, []).append(j)
        fulls = []
        for g, subs in groups.items():
            if len(subs) == p:
                sizes = tuple(sorted((len(v) for v in subs.values()), reverse=True))
                fulls.append((sizes, m - sum(sizes), subs))
        out[i] = fulls
    return out
# ---------------- my tables, from the text's two tools
def parts(tot, maxpart=None):
    if maxpart is None: maxpart = tot
    if tot == 0: yield (); return
    for a in range(min(tot, maxpart), 0, -1):
        for rest in parts(tot - a, a): yield (a,) + rest
def pure5_bound(fullsizes, R):
    if R % 2: return 0
    tot = 1
    for g in fullsizes:
        if len({r % 2 for r in g}) != 1: return 0
        acc = 0
        for s in range(-min(g), min(g) + 1):
            if (s - g[0]) % 2: continue
            w = 1
            for r in g: w *= comb(r, (r + s) // 2)
            acc += w
        tot *= acc
    return tot * comb(R, R // 2)
N5P = {2: 0, 3: 3, 4: 1, 5: 10, 6: 3, 7: 35, 8: 10, 9: 127}; O5P = {1: 0, 2: 2, 3: 0, 4: 6, 5: 2, 6: 20, 7: 6, 8: 70}
NAN = {2: 0, 3: 3, 4: 1, 5: 10}; OAN = {1: 0, 2: 2, 3: 0, 4: 6}
def fullval(q, s, nn, R):
    if 1 not in s:
        if q == 7 and s == (3, 2, 2, 2, 2, 2, 2): return 2
        if q == 7 and s == (2,) * 7: return 2
        raise SystemExit(('no single', q, s))
    w = 2
    for r in s:
        if r >= 2: w *= nn[r]
    return w
def Wout(q, R, nn, om, memo):
    if R in memo: return memo[R]
    best = 0
    for pt in parts(R):
        w = 1
        for u in pt: w *= om[u]
        best = max(best, w)
    if R == 0: best = 1
    for tot in range(q, R + 1):
        for s in parts(tot):
            if len(s) == q: best = max(best, fullval(q, s, nn, R - tot) * Wout(q, R - tot, nn, om, memo))
    memo[R] = best; return best
def level_table(q, m, nn, om):
    memo = {}; out = {}
    for tot in range(q, m + 1):
        for s in parts(tot):
            if len(s) == q: out[(s, m - tot)] = fullval(q, s, nn, m - tot) * Wout(q, m - tot, nn, om, memo)
    return out
T7 = level_table(7, 15, N5P, O5P); T11 = level_table(11, 15, NAN, OAN); T13 = level_table(13, 15, NAN, OAN)
def pure5_table(m):
    gs = [s for tot in range(5, m + 1) for s in parts(tot) if len(s) == 5 and len({r % 2 for r in s}) == 1]
    out = {}
    def rec(start, chosen, left):
        if chosen: out[(tuple(chosen), left)] = pure5_bound(chosen, left)
        for t in range(start, len(gs)):
            if sum(gs[t]) <= left: rec(t, chosen + [gs[t]], left - sum(gs[t]))
    rec(0, [], m); return out
# ---------------- the analysis of one multiset of fifteen elements
HEAVY = {5: (11, 1, 1, 1, 1), 7: (9,) + (1,) * 6, 11: (5,) + (1,) * 10, 13: (3,) + (1,) * 12}
def named_event(subs):
    S = [v[0] for v in subs.values() if len(v) == 1]; T = [j for v in subs.values() if len(v) > 1 for j in v]
    sv = SG[:, S]; v = sv[:, 0]
    return (sv == v[:, None]).all(axis=1) & (SG[:, T].sum(axis=1) == v)
def analyse(B, n, stats, fails, tag):
    f = factor(n); lev = {p: levels(B, p, a) for p, a in f.items()}
    Z = lambda: np.zeros(1 << 14, dtype=bool)
    total = Z(); N = Z(); Nq = {}; pure = {}; n7lev = {}; nqlev = {}
    for d in divisors(n):
        bd = bad_at(B, d)
        if not bd.any(): continue
        total |= bd
        if d % 3: 
            N |= bd
            fd = factor(d)
            if d > 1 and len(fd) == 1 and 5 in fd: pure[fd[5]] = bd
            if d > 1 and all(len(lev[p][i]) > 0 for p, i in fd.items()):
                q = max(fd); Nq[q] = Nq.get(q, Z()) | bd
                nqlev.setdefault(q, {}); nqlev[q][fd[q]] = nqlev[q].get(fd[q], Z()) | bd
    def fail(msg): fails.append((tag, msg, n, list(B)))
    c = lambda x: 2 * int(x.sum())
    if bad_at(B, 1).any(): fail('sum 0')
    U = Z()
    for q, s in Nq.items():
        U |= s
        if q not in (5, 7, 11, 13): fail('Nq with q=%d' % q)
    if not (U == N).all(): fail('N is not the union of the N_q')
    heavy = {}
    for p in (5, 7, 11, 13):
        heavy[p] = None
        if p in f:
            for i, fulls in lev[p].items():
                for (sizes, R, subs) in fulls:
                    if sizes == HEAVY[p] and R == 0: heavy[p] = (i, subs)
    n5 = c(Nq[5]) if 5 in Nq else 0; n7 = c(Nq[7]) if 7 in Nq else 0; n11 = c(Nq[11]) if 11 in Nq else 0; n13 = c(Nq[13]) if 13 in Nq else 0
    # (B5)
    if len(pure) > 1: fail('two pure levels of 5: %s' % sorted(pure))
    for i, bd in pure.items():
        b5 = pure5_bound([s for (s, R, subs) in lev[5][i]], 15 - sum(sum(s) for (s, R, subs) in lev[5][i]))
        if c(bd) > b5: fail('pure level %d: %d > %d' % (i, c(bd), b5))
    if n5 > 924: fail('N5 %d' % n5)
    if heavy[5]:
        if n5 != 924 or not (Nq[5] == named_event(heavy[5][1])).all(): fail('heavy at 5: N5 is not the event (%d)' % n5)
    elif n5 > 756: fail('not heavy at 5, N5 = %d' % n5)
    # (B7)
    if n7 > 254: fail('N7 %d' % n7)
    if 7 in nqlev:
        first = min(i for i in lev[7] if lev[7][i])
        for l, bd in nqlev[7].items():
            if l != first: fail('N7 at a later live level %d' % l)
        for (sizes, R, subs) in lev[7][first]:
            if n7 > T7[(sizes, R)]: fail('N7 = %d above its structure %s: %d' % (n7, (sizes, R), T7[(sizes, R)]))
    if heavy[7]:
        ev = named_event(heavy[7][1])
        if 7 not in Nq or (ev & ~Nq[7]).any() or c(ev) != 252 or n7 not in (252, 254): fail('heavy at 7: N7 = %d' % n7)
        if heavy[5] and not (Nq[7] == ev).all(): fail('heavy at 5 and 7: N7 = %d is not the event' % n7)
    elif n7 > 210: fail('not heavy at 7: N7 = %d' % n7)
    if heavy[5] and n7 > 252: fail('heavy at 5: N7 = %d' % n7)
    # (B11), (B13)
    for q, nq, top, second, TT in ((11, n11, 20, 18, T11), (13, n13, 6, 4, T13)):
        if nq > top: fail('N%d = %d' % (q, nq))
        if q in nqlev:
            if len(nqlev[q]) > 1: fail('two levels of %d' % q)
            for l in nqlev[q]:
                for (sizes, R, subs) in lev[q][l]:
                    if nq > TT[(sizes, R)]: fail('N%d = %d above its structure %s' % (q, nq, (sizes, R)))
        if heavy[q]:
            if nq != top or not (Nq[q] == named_event(heavy[q][1])).all(): fail('heavy at %d: N = %d' % (q, nq))
        elif nq > second: fail('not heavy at %d: N = %d' % (q, nq))
    nN = c(N); tot = c(total)
    if nN > 1204: fail('N = %d' % nN)
    if tot > 4654: fail('REFUTATION: %d bad signings' % tot)
    st = stats.setdefault(tag, {'multisets': 0, 'by_modulus': {}, 'heavy5': 0, 'heavy7': 0, 'heavy57': 0, 'N7_254': 0, 'N7_252_heavy57': 0,
        'max_N7': 0, 'max_N7_heavy5': 0, 'max_N7_not_heavy7': 0, 'max_N5_not_heavy5': 0, 'max_N': 0, 'max_total': 0, 'N11': {}, 'N13': {}, 'N7': {},
        'max_N5_with_254': 0, 'max_total_with_254': 0, 'second7': 0, 'max_N11_not_heavy': 0, 'max_N13_not_heavy': 0})
    st['multisets'] += 1; st['by_modulus'][n] = st['by_modulus'].get(n, 0) + 1
    st['heavy5'] += bool(heavy[5]); st['heavy7'] += bool(heavy[7]); st['heavy57'] += bool(heavy[5] and heavy[7])
    st['N7_254'] += (n7 == 254); st['max_N7'] = max(st['max_N7'], n7)
    if heavy[5] and heavy[7] and n7 == 252: st['N7_252_heavy57'] += 1
    if heavy[5]: st['max_N7_heavy5'] = max(st['max_N7_heavy5'], n7)
    else: st['max_N5_not_heavy5'] = max(st['max_N5_not_heavy5'], n5)
    if not heavy[7]: st['max_N7_not_heavy7'] = max(st['max_N7_not_heavy7'], n7)
    if not heavy[11]: st['max_N11_not_heavy'] = max(st['max_N11_not_heavy'], n11)
    if not heavy[13]: st['max_N13_not_heavy'] = max(st['max_N13_not_heavy'], n13)
    if n7 == 254: st['max_N5_with_254'] = max(st['max_N5_with_254'], n5); st['max_total_with_254'] = max(st['max_total_with_254'], tot)
    st['max_N'] = max(st['max_N'], nN); st['max_total'] = max(st['max_total'], tot)
    st['N11'][n11] = st['N11'].get(n11, 0) + 1; st['N13'][n13] = st['N13'].get(n13, 0) + 1; st['N7'][n7] = st['N7'].get(n7, 0) + 1
    if 7 in f and sum(1 for i in lev[7] if lev[7][i]) > 1: st['second7'] += 1
    return {'n5': n5, 'n7': n7, 'n11': n11, 'n13': n13, 'N': nN, 'total': tot, 'heavy': heavy}
# ---------------- building multisets
def crt(f):
    n = 1
    for p, a in f.items(): n *= p ** a
    co = {}
    for p, a in f.items():
        q = p ** a; M = n // q; co[p] = M * pow(M, -1, q) % n
    return n, co
def build(lay, f):
    n, co = crt(f)
    return [sum(co[p] * lay[p][j] for p in f) % n for j in range(15)], n
def tree(idxs, p, a, rnd, level, base, res):
    idxs = list(idxs)
    if not idxs: return
    if level > a:
        for j in idxs: res[j] = base
        return
    k = len(idxs); mode = rnd.random(); classes = list(range(p)); rnd.shuffle(classes)
    if mode < 0.3 or k == 1: pts = [idxs]
    elif mode < 0.7 and k >= p:
        rnd.shuffle(idxs); pts = [[idxs[t]] for t in range(p)]; rest = idxs[p:]; sub = rnd.random()
        if sub < 0.4: pts[0] += rest
        elif sub < 0.7:
            for j in rest: pts[rnd.randrange(2)].append(j)
        else:
            for j in rest: pts[rnd.randrange(p)].append(j)
    else:
        nc = rnd.randint(1, min(p, k)); pts = [[] for _ in range(nc)]
        for j in idxs: pts[rnd.randrange(nc)].append(j)
    for cl, part in zip(classes, pts): tree(part, p, a, rnd, level + 1, base + cl * p ** (level - 1), res)
def rtree(p, a, rnd, idxs=range(15)):
    res = [0] * 15; tree(idxs, p, a, rnd, 1, 0, res); return res
def heavy_lay(p, a, l, singles, rnd):
    res = [0] * 15; base = rnd.randrange(p ** (l - 1)); digs = list(range(p)); rnd.shuffle(digs)
    T = [j for j in range(15) if j not in singles]
    tree(T, p, a, rnd, l + 1, base + digs[0] * p ** (l - 1), res)
    for t, j in enumerate(singles): res[j] = base + digs[1 + t] * p ** (l - 1) + rnd.randrange(p ** (a - l)) * p ** l
    return res
def lay5_for_h7(a, T7s, S7s, rnd):
    """residues modulo 5^a: the ten elements T_7 + b_0 by a layout, the other single elements of 7 mostly congruent to b_0"""
    res = [0] * 15; b0 = S7s[0]; A = list(T7s) + [b0]; rnd.shuffle(A); mode = rnd.random(); k = rnd.randint(1, a)
    if mode < 0.25:      # (2,2,2,2,2) at level k
        base = rnd.randrange(5 ** (k - 1))
        for t in range(5): tree(A[2 * t:2 * t + 2], 5, a, rnd, k + 1, base + t * 5 ** (k - 1), res)
    elif mode < 0.5 and a >= 2:   # two full groups (1,1,1,1,1) at level k >= 2
        k = rnd.randint(2, a); b1 = rnd.randrange(5 ** (k - 1)); b2 = rnd.randrange(5 ** (k - 1))
        while b2 == b1: b2 = rnd.randrange(5 ** (k - 1))
        for t in range(5):
            tree([A[t]], 5, a, rnd, k + 1, b1 + t * 5 ** (k - 1), res); tree([A[5 + t]], 5, a, rnd, k + 1, b2 + t * 5 ** (k - 1), res)
    elif mode < 0.6:     # (6,1,1,1,1) or (4,3,1,1,1)... a full group at level k with all ten
        base = rnd.randrange(5 ** (k - 1)); cut = sorted(rnd.sample(range(1, 10), 4)); pts = [A[i:j] for i, j in zip([0] + cut, cut + [10])]
        for t in range(5): tree(pts[t], 5, a, rnd, k + 1, base + t * 5 ** (k - 1), res)
    else: tree(A, 5, a, rnd, 1, 0, res)
    for j in S7s[1:]:
        u = rnd.random()
        if u < 0.6: res[j] = res[b0]
        elif u < 0.85:
            kk = rnd.randint(1, a); res[j] = res[b0] % 5 ** kk + rnd.randrange(5 ** (a - kk)) * 5 ** kk
        else: res[j] = rnd.randrange(5 ** a)
    return res
def lay3(a, rnd):
    if rnd.random() < 0.5:   # (13,1,1)
        l = rnd.randint(1, a); return heavy_lay3(a, l, rnd)
    return rtree(3, a, rnd)
def heavy_lay3(a, l, rnd):
    res = [0] * 15; base = rnd.randrange(3 ** (l - 1)); ids = list(range(15)); rnd.shuffle(ids); digs = [0, 1, 2]; rnd.shuffle(digs)
    tree(ids[2:], 3, a, rnd, l + 1, base + digs[0] * 3 ** (l - 1), res)
    for t in (0, 1): res[ids[t]] = base + digs[1 + t] * 3 ** (l - 1) + rnd.randrange(3 ** (a - l)) * 3 ** l
    return res
def gen(family, f, rnd):
    lay = {}; ids = list(range(15)); rnd.shuffle(ids)
    for p, a in f.items():
        if p == 3: lay[3] = lay3(a, rnd); continue
        if family == 'h7' and p == 7: l = rnd.randint(1, a); lay[7] = heavy_lay(7, a, l, ids[:6], rnd)
        elif family == 'h7' and p == 5: lay[5] = lay5_for_h7(a, ids[6:], ids[:6], rnd)
        elif family == 'h57' and p == 7: l = rnd.randint(1, a); lay[7] = heavy_lay(7, a, l, ids[:6], rnd)
        elif family == 'h57' and p == 5:
            l = rnd.randint(1, a); u = rnd.random()
            if u < 0.5: s5 = rnd.sample(ids[6:], 4)                 # S_5 inside T_7
            elif u < 0.75: s5 = rnd.sample(ids, 4)
            else: s5 = [ids[0]] + rnd.sample(ids[6:], 3)
            lay[5] = heavy_lay(5, a, l, s5, rnd)
        elif family in ('h7', 'h57', 'heavyall', 'sq') and p in (11, 13) and rnd.random() < 0.7:
            l = rnd.randint(1, a); lay[p] = heavy_lay(p, a, l, rnd.sample(range(15), p - 1), rnd)
        elif family == 'heavyall' and p in (5, 7) and rnd.random() < 0.8:
            l = rnd.randint(1, a); lay[p] = heavy_lay(p, a, l, rnd.sample(range(15), p - 1), rnd)
        elif family == 'sq' and p in (11, 13):   # other structures: (1^q; R) at level 2, (3,3,1^9), (3,1^10;2) ...
            res = [0] * 15; l = rnd.randint(1, a); base = rnd.randrange(p ** (l - 1)); jj = list(range(15)); rnd.shuffle(jj)
            ng = rnd.choice([p, p, p + 2, 13, 15]); ng = max(p, min(15, ng)); digs = list(range(p)); rnd.shuffle(digs)
            for t in range(ng): tree([jj[t]], p, a, rnd, l + 1, base + digs[t % p] * p ** (l - 1), res) if t < p else None
            extra = jj[p:ng]
            for j in extra: res[j] = base + digs[rnd.randrange(3)] * p ** (l - 1) + (rnd.randrange(p ** (a - l)) * p ** l if rnd.random() < 0.5 else 0)
            for j in jj[ng:]:   # outside the group (needs l >= 2), mostly together
                if l >= 2:
                    ob = (base + (1 + rnd.randrange(2)) ) % p ** (l - 1) if p ** (l - 1) > 1 else 0
                    res[j] = ob + rnd.randrange(2) * p ** (l - 1) * 0 + (rnd.randrange(p) * p ** (l - 1) if rnd.random() < 0.3 else 0)
                else: res[j] = base + digs[0] * p ** (l - 1)
            lay[p] = res
        else: lay[p] = rtree(p, a, rnd)
    return lay
def mutate(lay, f, rnd):
    lay = {p: list(v) for p, v in lay.items()}
    for _ in range(rnd.choice([1, 1, 2, 3])):
        p = rnd.choice(list(f)); a = f[p]; j = rnd.randrange(15); u = rnd.random()
        if u < 0.4: lay[p][j] = rnd.randrange(p ** a)
        elif u < 0.8: lay[p][j] = lay[p][rnd.randrange(15)]
        else:
            k = rnd.randrange(a); lay[p][j] = (lay[p][j] + rnd.randrange(1, p) * p ** k) % p ** a
    return lay
def selftest():
    rnd = random.Random(7); cnt = 0; nbad = 0
    for trial in range(400):
        n = rnd.choice([5, 7, 9, 15, 21, 25, 35, 45, 49, 63, 75, 105, 175, 225, 245, 315]); m = rnd.randint(2, 9)
        if rnd.random() < 0.5: B = [rnd.randrange(n) for _ in range(m)]
        else:
            f = factor(n); co = crt(f)[1]; B = [0] * m
            for p, a in f.items():
                res = [0] * 15; tree(range(m), p, a, rnd, 1, 0, res)
                for j in range(m): B[j] = (B[j] + co[p] * res[j]) % n
        S = signs(m)
        for d in divisors(n):
            z = np.array([cmath.exp(2j * cmath.pi * b / d) for b in B]); fl = np.abs(S @ z) < 1e-9; ex = bad_at(B, d)
            cnt += len(ex); nbad += int(ex.sum())
            if not (fl == ex).all(): raise SystemExit(('SELFTEST DIFFERENCE', B, n, d))
    B = [12090, 6930, 8010, 12015, 9156, 8442, 9730, 1008, 8250, 4914, 8160, 9240, 10010, 14805, 12375]; tot = np.zeros(1 << 14, dtype=bool); per = {}
    for d in divisors(15015):
        bd = bad_at(B, d)
        if bd.any(): per[d] = 2 * int(bd.sum()); tot |= bd
    print('selftest: signings compared with floating evaluation:', cnt, 'bad:', nbad, 'differences: 0')
    print('the brief\'s multiset:', per, 'total', 2 * int(tot.sum()))
    st = {}; fl = []; r = analyse(B, 15015, st, fl, 'brief'); print('analysed:', {k: v for k, v in r.items() if k != 'heavy'}, 'failures', fl)
if __name__ == '__main__':
    what = sys.argv[1]
    if what == 'selftest': selftest(); sys.exit()
    if what == 'tables':
        top = lambda d, k: sorted(d.items(), key=lambda kv: (-kv[1], kv[0]))[:k]
        P15 = pure5_table(15); P9 = pure5_table(9); P7 = pure5_table(7)
        print('pure5, fifteen:', top(P15, 10)); print('pure5, nine:', top(P9, 6)); print('pure5, seven:', top(P7, 4))
        print('level of 7, fifteen:', top(T7, 14)); print('level of 11:', top(T11, 6)); print('level of 13:', top(T13, 5))
        print('second values:', sorted(set(P15.values()))[-2:], sorted(set(T7.values()))[-2:], sorted(set(T11.values()))[-2:], sorted(set(T13.values()))[-2:])
        print('numbers of structures:', len(P15), len(T7), len(T11), len(T13), ' sum of the tops:', max(P15.values()) + max(T7.values()) + max(T11.values()) + max(T13.values()))
        print('structures of 7 without a single element:', [k for k in T7 if 1 not in k[0]])
        sys.exit()
    seed = int(sys.argv[2]); budget = float(sys.argv[3]); moduli = [int(x) for x in sys.argv[4].split(',')]; fams = sys.argv[5].split(',')
    rnd = random.Random(seed); stats = {}; fails = []; t0 = time.time(); it = 0
    if what == 'run':
        while time.time() - t0 < budget and len(fails) < 20:
            n = moduli[it % len(moduli)]; fam = fams[(it // len(moduli)) % len(fams)]; it += 1; f = factor(n)
            near = fam.endswith('~'); lay = gen(fam.rstrip('~'), f, rnd)
            if near: lay = mutate(lay, f, rnd)
            B, n = build(lay, f); analyse(B, n, stats, fails, fam)
    elif what == 'search':   # hill climbing: objective from the family name
        best_overall = {}
        while time.time() - t0 < budget and len(fails) < 20:
            n = moduli[it % len(moduli)]; fam = fams[(it // len(moduli)) % len(fams)]; it += 1; f = factor(n)
            obj, start = fam.split(':'); lay = gen(start, f, rnd); B, n = build(lay, f); r = analyse(B, n, stats, fails, fam)
            score = lambda r: r['n7'] + (300 if (r['heavy'][5] and obj == 'n7h5') else 0) if obj in ('n7', 'n7h5') else (r['N'] if obj == 'N' else r['total'])
            cur = score(r)
            for step in range(60):
                lay2 = mutate(lay, f, rnd); B, n = build(lay2, f); r2 = analyse(B, n, stats, fails, fam); s2 = score(r2)
                if s2 >= cur: lay, cur = lay2, s2
                if time.time() - t0 > budget: break
            best_overall[fam] = max(best_overall.get(fam, 0), cur)
        stats['best_scores'] = best_overall
    print(json.dumps({'what': what, 'seed': seed, 'seconds': round(time.time() - t0, 1), 'stats': stats, 'failures': fails[:20], 'number_of_failures': len(fails)}, default=str))
