# Referee z20a: Theorem 6 at full depth, on classes of twenty under (H) (i = 1: sizes (6,6,4,4) modulo 5, one class missed),
# modulus 3^4 * 5^2 * 7 = 14175 (or 3^4 * 5^3 = 10125), everything formed from the definitions by zdef.py / parts.py.
# mode "gen": built multisets (a random 3-tree of good splits for the first split of a row, the pattern of Proposition 4 laid on a node
#             of the tree that has a class of at least eight, or on a class of six that parts (4,1,1), residues modulo 7 laid for the kind E or not);
# mode "walk NAME": a walk from Fact 8 (a) or (c): one element takes a new residue modulo 81 (a leaf of the tree), modulo 25 inside its class
#             modulo 5, or modulo 7; two elements exchange residues modulo 81; kept if |Z(C)| does not fall.
# ASSERTED for every multiset with three even classes: |Z(C)| <= the number of its row in Theorem 6 (a) (31816 for (16,2,2)), |Z_III(C)| <= the
# row's III, |Y_5| <= 72, |Y_E| <= II (32 for (16,2,2)), |E(C)| = E; for every other 3-split: |Z(C)| <= 30688.
# usage: full20.py gen SEED SECONDS [MOD]   |   full20.py walk a|c SEED SECONDS
import sys, time, random
import numpy as np
import zdef, parts
from gen import crt
from ii_mine import E as Ek, bound, ROWS

mode = sys.argv[1]
III = {(8, 6, 6): 4544, (16, 2, 2): 8832, (12, 4, 4): 5256, (10, 6, 4): 4968, (14, 4, 2): 7368, (12, 6, 2): 7408, (8, 8, 4): 4512, (10, 8, 2): 7008}
II = {k: bound(k) for k in ROWS}; II[(16, 2, 2)] = 32
ROWB = {k: Ek(k) + III[k] + 72 + II[k] for k in ROWS}
assert ROWB[(8, 6, 6)] == 31850 and ROWB[(16, 2, 2)] == 31816 and max(ROWB.values()) == 31850
SPL = {16: [(6, 6, 4), (6, 6, 4), (10, 4, 2), (8, 4, 4), (12, 2, 2), (8, 6, 2)], 14: [(6, 4, 4), (10, 2, 2), (6, 6, 2), (8, 4, 2)], 12: [(4, 4, 4), (6, 4, 2), (8, 2, 2), (6, 6)],
       10: [(4, 4, 2), (6, 2, 2), (8, 1, 1), (4, 3, 3)], 8: [(4, 2, 2), (4, 2, 2), (6, 1, 1), (2, 2, 2, 2)[:3] + ()], 6: [(2, 2, 2), (2, 2, 2), (4, 1, 1)], 4: [(2, 1, 1), (2, 1, 1), (2, 2)],
       3: [(1, 1, 1)], 2: [(2,)], 1: [(1,)], 5: [(3, 1, 1), (2, 2, 1)], 7: [(3, 2, 2)], 9: [(3, 3, 3)]}
SPL[8][3] = (3, 3, 2)


def tree(rnd, k, depth=4):
    """residues modulo 3^depth for twenty elements, first split k; returns the list of residues and the nodes (level, [positions], [[positions of subclasses]])."""
    r = [0] * 20; nodes = []

    def rec(pos, level, first):
        if level > depth or len(pos) <= 1:
            return
        s = len(pos)
        if first is not None:
            sp = first
        elif s == 2 or rnd.random() < 0.15:
            sp = (s,)                      # no split at this level
        else:
            sp = rnd.choice(SPL[s])
        dig = rnd.sample(range(3), len(sp))
        subs = []; j = 0
        for d, c in zip(dig, sp):
            sub = pos[j:j + c]; j += c
            for x in sub:
                r[x] += d * 3 ** (level - 1)
            subs.append(sub)
        if len(subs) == 3:
            nodes.append((level, pos, subs))
        for sub in subs:
            rec(sub, level + 1, None)
    if rnd.random() < 0.4:
        rec(list(range(20)), 1, k)
        return r, nodes
    # one class parts at each level: the largest class that has not parted (ties at random), by its first (best) split, or by a random one
    classes = []; j = 0
    dig = rnd.sample(range(3), 3)
    for d, c in zip(dig, k):
        sub = list(range(j, j + c)); j += c
        for x in sub:
            r[x] += d
        classes.append(sub)
    nodes.append((1, list(range(20)), [list(c) for c in classes]))
    for level in range(2, depth + 1):
        cand = [c for c in classes if len(c) >= 3]
        if not cand:
            break
        top = max(len(c) for c in cand)
        c = rnd.choice([c for c in cand if len(c) == top]) if rnd.random() < 0.8 else rnd.choice(cand)
        sp = SPL[len(c)][0] if rnd.random() < 0.8 else rnd.choice(SPL[len(c)])
        dig = rnd.sample(range(3), len(sp)); subs = []; j = 0
        for d, cnt in zip(dig, sp):
            sub = c[j:j + cnt]; j += cnt
            for x in sub:
                r[x] += d * 3 ** (level - 1)
            subs.append(sub)
        if len(subs) == 3:
            nodes.append((level, list(c), subs))
        classes.remove(c)
        classes += [s_ for s_ in subs if len(sp) > 1]
        if len(sp) == 1:
            classes.append(c)
    return r, nodes


def build(rnd, MOD):
    k = rnd.choice(ROWS + [(8, 6, 6)] * 3 + [(16, 2, 2)] * 4)
    r81, nodes = tree(rnd, k)
    a = 2 if MOD == 14175 else 3
    lab = [None] * 20
    cand = [nd for nd in nodes if max(len(s) for s in nd[2]) >= 8 and len(nd[1]) >= 12]
    six = [nd for nd in nodes if sorted(len(s) for s in nd[2]) == [1, 1, 4]]
    style = rnd.choice(['node', 'node', 'node', 'six', 'random'])
    single_home = {}
    if style == 'node' and cand:
        lvl, pos, subs = rnd.choice(cand)
        big = max(subs, key=len); oth = [s for s in subs if s is not big]
        fb = list(big); rnd.shuffle(fb)
        for L in (0, 1):
            ins = [fb.pop() for _ in range(4)]
            outs = []
            for s in oth:
                fr = [x for x in s if lab[x] is None]
                outs.append(rnd.choice(fr))
                lab[outs[-1]] = L
            for x in ins:
                lab[x] = L
            single_home[L] = (ins, outs)
    elif style == 'six' and six:
        chosen = rnd.sample(six, min(2, len(six)))
        for L, (lvl, pos, subs) in enumerate(chosen):
            if any(lab[x] is not None for x in pos):
                continue
            four = [s for s in subs if len(s) == 4][0]
            for x in pos:
                lab[x] = L
            single_home[L] = (list(four), [x for x in pos if x not in four])
    rest = [x for x in range(20) if lab[x] is None]
    need = [L for L in (0, 1, 2, 3) for _ in range((6 if L < 2 else 4) - sum(1 for x in range(20) if lab[x] == L))]
    if rnd.random() < 0.35:
        rnd.shuffle(rest)
    for x, L in zip(rest, need):
        lab[x] = L
    cls5 = rnd.sample(range(5), 4); top = 5 ** (a - 1); r5 = [0] * 20
    for L in range(4):
        X = [x for x in range(20) if lab[x] == L]
        if L in single_home:
            ins, outs = single_home[L]
            kk = rnd.randrange(2, a + 1); pre = rnd.randrange(5 ** (kk - 2)); sub = rnd.sample(range(5), 5)
            hs = {}
            for j, x in enumerate(ins):
                hs[x] = pre + 5 ** (kk - 2) * sub[j] + 5 ** (kk - 1) * rnd.randrange(5 ** (a - kk))
            h4 = pre + 5 ** (kk - 2) * sub[4] + 5 ** (kk - 1) * rnd.randrange(5 ** (a - kk))
            for x in X:
                if x not in hs:
                    hs[x] = h4
            if rnd.random() < 0.15:
                x = rnd.choice(X); hs[x] = rnd.randrange(top)
        else:
            pat = rnd.choice(['same', 'same', 'same', 'pairs81', 'random'])
            if pat == 'same':
                h = rnd.randrange(top); hs = {x: h for x in X}
            elif pat == 'random':
                hs = {x: rnd.randrange(top) for x in X}
            else:
                hh = {}
                hs = {x: hh.setdefault(r81[x], rnd.randrange(top)) for x in X}
        for x in X:
            r5[x] = cls5[L] + 5 * hs[x]
    res = [[r81[x], r5[x]] for x in range(20)]; ms = [81, 5 ** a]
    if MOD == 14175:
        pat = rnd.choice(['zero', 'E', 'E', 'pairs81', 'random'])
        v = [0] * 20
        K = [[x for x in range(20) if r81[x] % 3 == c] for c in range(3)]
        K = [c for c in K if c]
        if pat == 'random':
            v = [rnd.randrange(7) for _ in range(20)]
        elif pat == 'pairs81':
            hh = {}
            v = [hh.setdefault(r81[x], rnd.randrange(7)) for x in range(20)]
        elif pat == 'E':
            prs = [(s, t) for s in range(3) for t in range(s + 1, 3) if len(K[s]) + len(K[t]) >= 14]
            if prs:
                s, t = rnd.choice(prs); r = 3 - s - t
                Us = sorted(K[s] + K[t], key=lambda x: (x in K[t], r81[x]))
                sz = rnd.choice({14: [[2] * 7], 16: [[4] + [2] * 6, [2] * 6 + [4]], 18: [[4, 4] + [2] * 5, [6] + [2] * 6, [2] * 5 + [4, 4], [2] * 6 + [6]]}[len(Us)])
                rs = rnd.sample(range(7), 7); j = 0
                for c7, cnt in zip(rs, sz):
                    for x in Us[j:j + cnt]:
                        v[x] = c7
                    j += cnt
                src = K[t] if len(K[t]) == len(K[r]) else (K[s] if len(K[s]) == len(K[r]) else None)
                if src is not None and rnd.random() < 0.8:
                    for x, y in zip(sorted(K[r], key=lambda x: r81[x]), sorted(src, key=lambda x: r81[x])):
                        v[x] = v[y]
                else:
                    hh = {}
                    for x in K[r]:
                        v[x] = hh.setdefault(r81[x], rnd.randrange(7))
        for x in range(20):
            res[x].append(v[x])
        ms.append(7)
    return [crt(rr, ms) for rr in res]


def check(C, n, rng, st, tag):
    P = zdef.zparts(C, n, rng)
    z = int(P['Z'].sum())
    res = parts.parts3(C, n, P)
    k = res.get('sizes')
    c5 = sorted([sum(1 for b in C if b % 5 == c) for c in range(5)], reverse=True)
    assert c5 == [6, 6, 4, 4, 0], c5
    s = st.setdefault(k, dict(n=0, maxZ=0, maxIII=0, max5=0, maxE=0, atZ=None))
    s['n'] += 1
    if k in ROWB:
        y5, yE, z3 = len(res['Y5']), len(res['YE']), int(res['ZIII'].sum())
        assert int(res['E'].sum()) == Ek(k), (C, n)
        assert z <= ROWB[k], ("REFUTATION of the row", tag, C, n, k, z)
        assert z3 <= III[k], ("REFUTATION of III", tag, C, n, k, z3)
        assert y5 <= 72 and yE <= II[k], ("REFUTATION of Y", tag, C, n, k, y5, yE)
        assert z <= Ek(k) + z3 + y5 + yE, (C, n)
        s['maxIII'] = max(s['maxIII'], z3); s['max5'] = max(s['max5'], y5); s['maxE'] = max(s['maxE'], yE)
    else:
        assert z <= 30688, ("REFUTATION, another 3-split", tag, C, n, k, z)
    if z > s['maxZ']:
        s['maxZ'] = z; s['atZ'] = list(C)
    return z, k


def show(st):
    for k in sorted(st, key=lambda x: (x is None, x)):
        s = st[k]
        print("   3-split %s: %d multisets; largest |Z(C)| %d (row: %s); largest |Z_III| %d (%s), |Y_5| %d, |Y_E| %d; at %s" % (
            k, s['n'], s['maxZ'], ROWB.get(k, 30688), s['maxIII'], III.get(k, '-'), s['max5'], s['maxE'], s['atZ']), flush=True)


if mode == 'gen':
    seed = int(sys.argv[2]); secs = float(sys.argv[3]); MOD = int(sys.argv[4]) if len(sys.argv) > 4 else 14175
    rnd = random.Random(seed); rng = np.random.default_rng(seed); st = {}; t0 = time.time(); nm = 0
    while time.time() - t0 < secs:
        C = build(rnd, MOD); check(C, MOD, rng, st, 'gen'); nm += 1
    print("gen, modulus %d, seed %d: %d multisets in %d s; every assertion held" % (MOD, seed, nm, time.time() - t0)); show(st)
else:
    name = sys.argv[2]; seed = int(sys.argv[3]); secs = float(sys.argv[4])
    START = {'a': [1717, 5654, 5654, 5879, 5879, 7503, 7503, 9020, 9420, 9550, 10203, 10203, 10360, 10507, 11980, 12127, 12422, 12790, 12822, 13462],
             'c': [261, 978, 978, 1677, 1677, 2115, 2430, 3027, 3027, 4375, 5931, 6076, 8346, 8750, 9078, 9078, 10451, 10620, 10935, 14016]}[name]
    n = 14175; rnd = random.Random(seed); rng = np.random.default_rng(seed); st = {}; t0 = time.time()
    cur = [[b % 81, b % 25, b % 7] for b in START]
    z, k = check([crt(r, [81, 25, 7]) for r in cur], n, rng, st, 'walk'); z0 = z; nm = 0; kept = 0; hist = {}
    leaves = sorted(set(r[0] for r in cur))
    while time.time() - t0 < secs:
        new = [list(r) for r in cur]
        for _ in range(rnd.choice([1, 1, 2])):
            mv = rnd.randrange(5); x, y = rnd.sample(range(20), 2)
            if mv == 0:
                new[x][0] = rnd.choice(leaves)                    # a new leaf of the tree (the tree changes)
            elif mv == 1:
                new[x][0], new[y][0] = new[y][0], new[x][0]
            elif mv == 2:
                new[x][1] = new[x][1] % 5 + 5 * rnd.randrange(5)
            elif mv == 3:
                new[x][2] = rnd.randrange(7)
            else:
                new[x][2], new[y][2] = new[y][2], new[x][2]
        if new == cur:
            continue
        zz, kk = check([crt(r, [81, 25, 7]) for r in new], n, rng, st, 'walk'); nm += 1
        hist[(zz, kk)] = hist.get((zz, kk), 0) + 1
        if zz >= z:
            cur, z = new, zz; kept += 1
    top = sorted(hist.items(), reverse=True)[:8]
    print("walk from Fact 8 (%s), seed %d: start %d; %d multisets in %d s, %d moves kept; every assertion held; largest values (value, 3-split): number of multisets: %s" % (name, seed, z0, nm, time.time() - t0, kept, top)); show(st)
