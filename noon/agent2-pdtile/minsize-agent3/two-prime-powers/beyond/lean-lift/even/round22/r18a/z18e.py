"""R18a: Lemma Z18 and Fact Z14 against exact counts on multisets of eighteen elements (classes C of the row).
For every multiset: Z(C) from the definition (lib22.Zset: every signing, every divisor) and, for the 3-split (14,2,2),
Z(C_14) of its class of fourteen.  ASSERTS: |Z(C)| <= the number of Lemma Z18 for the 3-split of C; |Z(C_14)| <= 580;
Z(C) lies in (II u III) minus F_0 of C; and if C has exactly the four classes (6,4,4,4) modulo 5 (the case alpha of
Lemma H22): |Z(C)| <= 8432, with 8334, 8330, 8304 for (14,2,2), (10,4,4), (8,6,4).
usage: z18.py SEED COUNT SECONDS TREE MODE5 MODE7 [m11]
  TREE as in fam22.py; MODE5: letter and size list for eighteen elements, e.g. e6444 (four classes), p44442, e64422;
  a leading 'P' deals a modulus with 25: second digits at random"""
import sys, time, random
import numpy as np
import lib22
sys.argv_backup = sys.argv
seed, count, budget, tree, m5, m7 = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), sys.argv[4], sys.argv[5], sys.argv[6]
m11 = sys.argv[7] if len(sys.argv) > 7 else None
rng = random.Random(seed)
L = 4
TREES = {'666': [6, 6, 6], '1422': [14, 2, 2], '1044': [10, 4, 4], '864': [8, 6, 4], '1242': [12, 4, 2], '1062': [10, 6, 2], '882': [8, 8, 2], '153': [15, 3], '774': [7, 7, 4]}
ZMAX = {(6, 6, 6): 8512, (14, 2, 2): 8462, (10, 4, 4): 8498, (8, 6, 4): 8482}
ALPHA = {(6, 6, 6): 8432, (14, 2, 2): 8302, (10, 4, 4): 8330, (8, 6, 4): 8304}


def parse_sizes(s):
    out = []; i = 0
    while i < len(s):
        if s[i] == '(':
            j = s.index(')', i); out.append(int(s[i + 1:j])); i = j + 1
        else:
            out.append(int(s[i])); i += 1
    return out


def subtree(elems, depth, good):
    k = len(elems)
    if depth >= L or k == 1:
        return {e: [0] * (L - depth) for e in elems}
    if k == 2:
        if rng.random() < 0.15:
            lev = rng.randrange(depth, L)
            return {e: [0] * (lev - depth) + [t] + [0] * (L - lev - 1) for t, e in enumerate(elems)}
        return {e: [0] * (L - depth) for e in elems}
    if k == 4 and rng.random() < 0.4:
        return {e: [0] * (L - depth) for e in elems}
    opts = []
    for a in range(k, 0, -1):
        for b in range(min(a, k - a), -1, -1):
            c = k - a - b
            if c < 0 or c > b: continue
            parts = [x for x in (a, b, c) if x]
            if len(parts) < 2: continue
            w = 1.0
            if all(x % 2 == 0 for x in parts): w = 15.0
            if len(parts) == 3 and (parts[1] == 2 and parts[2] == 2): w *= 3
            opts.append((parts, w))
    parts = rng.choices([o[0] for o in opts], weights=[o[1] for o in opts])[0]
    skip = 0
    while depth + skip < L - 1 and rng.random() < 0.25: skip += 1
    out = {}; idx = 0
    digs = [0, 1, 2]; rng.shuffle(digs)
    for t, sz in enumerate(parts):
        sub = elems[idx:idx + sz]; idx += sz
        st = subtree(sub, depth + skip + 1, good)
        for e in sub: out[e] = [0] * skip + [digs[t]] + st[e]
    return out


def make_tree(spec):
    name = spec.rstrip('dx'); style = spec[len(name):]
    sizes = TREES[name]; dig = {}; idx = 0
    for t, sz in enumerate(sizes):
        sub = list(range(idx, idx + sz)); idx += sz
        if name == '666' and style == 'd':
            for u, e in enumerate(sub):
                d = [0] * (L - 1); d[t] = u // 2
                dig[e] = [t] + d
        else:
            st = subtree(sub, 1, True)
            for e in sub: dig[e] = [t] + st[e]
    return [sum(d * 3 ** i for i, d in enumerate(dig[e])) for e in range(18)]


def deal(mode, p):
    kind, sizes = mode[0], parse_sizes(mode[1:])
    assert sum(sizes) == 18 and len(sizes) <= p
    rs = list(range(p)); rng.shuffle(rs)
    if kind == 'e':
        slots = [rs[t] for t, sz in enumerate(sizes) for _ in range(sz)]
        rng.shuffle(slots); return slots
    slots = [rs[t] for t, sz in enumerate(sizes) for _ in range(sz // 2)]
    rng.shuffle(slots)
    return [slots[e // 2] for e in range(18)]


def crt(mods, res):
    n = 1
    for m in mods: n *= m
    x = 0
    for m, r in zip(mods, res):
        M = n // m; x += r * M * pow(M, -1, m)
    return x % n


t0 = time.time(); done = 0; mx = {}
p25 = m5.startswith('P')
if p25: m5 = m5[1:]
for it in range(count):
    if time.time() - t0 > budget: break
    mods = [3 ** L]; cols = [make_tree(tree)]
    d5 = deal(m5, 5)
    if p25:
        d5 = [x + 5 * rng.randrange(5) for x in d5]; mods.append(25)
    else:
        mods.append(5)
    cols.append(d5)
    if m7 != '-': mods.append(7); cols.append(deal(m7, 7))
    if m11: mods.append(11); cols.append(deal(m11, 11))
    n = 1
    for m in mods: n *= m
    C = [crt(mods, [c[e] for c in cols]) for e in range(18)]
    Z, Bad, F0, Np, bs = lib22.Zset(C, n)
    j1, parts = lib22.split3(C)
    sp = tuple(len(p) for p in parts)
    z = int(Z.sum())
    assert z <= ZMAX.get(sp, 8412), (sp, z, C, n)
    # Remark Z18' (the first referee's E3): finer numbers by the 3-tree
    if sp == (10, 4, 4):
        D = [C[i] for i in parts[0]]
        sp2 = tuple(len(p) for p in lib22.split3(D)[1]) if len(set(D)) > 1 else (10,)
        if sp2 != (6, 2, 2): assert z <= 8426, ('E3 1044', sp2, z, C, n)
        k2 = "Z18' (10,4,4), class of ten %s(6,2,2)" % ('' if sp2 == (6, 2, 2) else 'not ')
        mx[k2] = max(mx.get(k2, 0), z)
    if sp == (14, 2, 2):
        D = [C[i] for i in parts[0]]
        sp2 = tuple(len(p) for p in lib22.split3(D)[1]) if len(set(D)) > 1 else (14,)
        lim = 8422
        if sp2 == (10, 2, 2):
            D10 = [D[i] for i in lib22.split3(D)[1][0]]
            sp3 = tuple(len(p) for p in lib22.split3(D10)[1]) if len(set(D10)) > 1 else (10,)
            lim = 8462 if sp3 == (6, 2, 2) else 8430
        assert z <= lim, ('E3 1422', sp2, z, C, n)
        k2 = "Z18' (14,2,2), limit %d" % lim
        mx[k2] = max(mx.get(k2, 0), z)
    assert not (Z & F0).any()
    c5 = sorted(lib22.classes(C, 5), reverse=True)
    alpha = (c5 == [6, 4, 4, 4])
    if alpha:
        assert z <= ALPHA.get(sp, 8412), ('alpha', sp, z, C, n)
    if alpha:      # Lemma L5 for the unions of two classes of the 3-split of C
        for a in range(len(parts)):
            for b in range(a + 1, len(parts)):
                U = [C[i] for i in parts[a] + parts[b]]
                if len(U) % 2 or len(U) > 16: continue
                NpU = lib22.exc(U, n)[0]
                idx = set(np.flatnonzero(NpU).tolist())
                if len(U) <= 12: assert not idx, ('L5', len(U), U, n)
                elif len(U) == 14: assert idx <= {0, (1 << 14) - 1}, ('L5 14', U, n)
                else: assert len(idx) <= 8, ('L5 16', U, n)
                mx[('L5 unions', len(U))] = mx.get(('L5 unions', len(U)), 0) + 1
                mx[('L5 N\'(U) largest', len(U))] = max(mx.get(('L5 N\'(U) largest', len(U)), 0), len(idx))
    key = (sp, 'alpha' if alpha else 'any')
    mx[key] = max(mx.get(key, 0), z); mx[(key, 'n')] = mx.get((key, 'n'), 0) + 1
    if sp == (14, 2, 2):
        D = [C[i] for i in parts[0]]
        ZD = lib22.Zset(D, n)[0]
        zd = int(ZD.sum())
        assert zd <= 580, (zd, D, n)
        mx['Z14'] = max(mx.get('Z14', 0), zd)
    done += 1
    if z > 8432 or it < 2:
        print('%d split=%s Z=%d N\'(C)=%d Z&N\'=%d c5=%s C on Z_%d: %s' % (it, sp, z, int(Np.sum()), int((Z & Np).sum()), c5, n, C), flush=True)
print('done %d multisets in %.0f s; no assertion failed' % (done, time.time() - t0))
for k in sorted(mx, key=str): print('   max', k, mx[k])
