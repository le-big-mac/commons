"""Z20 (after the referees' reports), test of Proposition 5+ (the form of Y_E for the first split (8,6,6) under (H)):
C of twenty elements under (H) with i = 1 (classes (6,6,4,4,0) modulo 5), classes K_8, K_6, K_6' modulo 3, on
Z_105, Z_525 and Z_735 = Z_(3*5*49).  FORM(l): each of U = K_8 u K_6 and U' = K_8 u K_6' has, in every class modulo
7^(l-1) that it meets, the same number of elements in all seven classes modulo 7^l.
For EVERY multiset the program ASSERTS (exact counts, zcnt):  Y_E(C) is not empty exactly if FORM(l) holds for some l;
then |Y_E(C)| = 2, its signings are + on K_8 and - on both classes of six and the negative, their least witness
divisor is 3 * 7^l, and C has one of the two shapes: (A) one class modulo 7^(l-1), with 4 - n_q elements in the seven
classes modulo 7^l (n_q the number of elements of K_8 there, 0, 1 or 2), K_6 and K_6' with 2 - n_q each; (B) two classes
modulo 7^(l-1), fourteen classes modulo 7^l: eight with one element of K_8, six with one element of each class of six.
Kinds of multisets: built (A) at level 1 and at level 2, built (B) at level 2, each also with one or two residues or
classes changed, and random.   test_e2.py: with Z_5145 and the assertion on the one live level (see patch_e2.py).   usage: test_e2.py SEED SECONDS"""
import sys, time, random
import numpy as np
import zcnt, zparts
seed = int(sys.argv[1]); secs = float(sys.argv[2]); rng = random.Random(seed)
def form(C, n):
    K = [[x for x in C if x % 3 == r] for r in range(3)]
    l = 1; out = []
    while n % 7 ** l == 0:
        ok = True
        for U in (K[0] + K[1], K[0] + K[2]):
            groups = {}
            for x in U: groups.setdefault(x % 7 ** (l - 1), []).append(x % 7 ** l)
            for g in groups.values():
                cnt = [g.count(r) for r in set(g)]
                if len(set(g)) != 7 or len(set(cnt)) != 1: ok = False
        if ok: out.append(l)
        l += 1
    return out
def shape(C, l):
    K = [[x for x in C if x % 3 == r] for r in range(3)]
    q0 = 7 ** (l - 1); q1 = 7 ** l
    groups = sorted(set(x % q0 for x in C))
    cls = sorted(set(x % q1 for x in C))
    n8 = {c: sum(1 for x in K[0] if x % q1 == c) for c in cls}
    n6 = {c: sum(1 for x in K[1] if x % q1 == c) for c in cls}; n6b = {c: sum(1 for x in K[2] if x % q1 == c) for c in cls}
    if len(groups) == 1 and len(cls) == 7 and all(n6[c] == n6b[c] == 2 - n8[c] for c in cls): return 'A', tuple(sorted((4 - n8[c] for c in cls), reverse=True))
    if len(groups) == 2 and len(cls) == 14 and sorted(n8.values()) == [0] * 6 + [1] * 8 and all(n6[c] == n6b[c] == 1 - n8[c] for c in cls): return 'B', tuple(sorted(sum(1 for x in K[0] if x % q0 == g) for g in groups))
    return None, None
def build():
    mods = rng.choice(([5, 7], [5, 49], [5, 49], [5, 343], [5, 343], [5, 343]))
    c5 = [0] * 6 + [1] * 6 + [2] * 4 + [3] * 4; rng.shuffle(c5)
    r5 = [c + 5 * rng.randrange(mods[0] // 5) for c in c5]
    cls3 = [0] * 8 + [1] * 6 + [2] * 6
    q = mods[1]; kind = rng.choice(('A1', 'A1', 'A2', 'B2', 'B2', 'random', 'pairs', 'deep'))
    if q == 7 and kind in ('A2', 'B2'): kind = 'A1'
    top = q // 7                 # the level below the top one: shapes (A2), (B2) are laid at the TOP level of 7 of the modulus
    r7 = [0] * 20
    if kind in ('A1', 'A2'):
        while True:
            nq = [rng.choice((0, 1, 2)) for _ in range(7)]
            if sum(nq) == 8: break
        lst8 = [c for c in range(7) for _ in range(nq[c])]; lst6 = [c for c in range(7) for _ in range(2 - nq[c])]
        base = rng.randrange(7)
        base = rng.randrange(top) if top > 1 else 0
        lift = (lambda c: c) if kind == 'A1' and q == 7 else (lambda c: c + 7 * rng.randrange(q // 7)) if kind == 'A1' else (lambda c: base + top * c)
        r7 = [lift(c) for c in lst8] + [lift(c) for c in lst6] + [lift(c) for c in lst6]
    elif kind == 'B2':
        g1, g2 = rng.sample(range(top), 2); a1 = rng.randrange(1, 8)
        cl14 = [g1 + top * c for c in range(7)] + [g2 + top * c for c in range(7)]
        pick = rng.sample(range(7), a1) + [7 + c for c in rng.sample(range(7), 8 - a1)]
        r8 = [cl14[t] for t in pick]; r6 = [cl14[t] for t in range(14) if t not in pick]
        r7 = r8 + r6 + r6
    elif kind == 'deep':          # many elements together at the lower levels: several live levels of 7 are possible
        r7 = [7 * j * (q > 7) + 49 * rng.randrange(7) * (q > 49) for j in range(7)] + [1 + (t % 6) + 7 * rng.randrange(7) * (q > 7) + 49 * rng.randrange(7) * (q > 49) for t in range(13)]
        rng.shuffle(r7)
    elif kind == 'pairs':
        r7 = [(t // 2) % 7 + 7 * rng.randrange(q // 7) for t in range(20)]; rng.shuffle(r7)
    else:
        r7 = [rng.randrange(q) for _ in range(20)]
    tag = kind
    if rng.random() < 0.35:
        tag += '+changed'
        for _ in range(rng.choice((1, 1, 2))):
            if rng.random() < 0.6: r7[rng.randrange(20)] = rng.randrange(q)
            else:
                a, b = rng.sample(range(20), 2); cls3[a], cls3[b] = cls3[b], cls3[a]
    n = 3 * mods[0] * q
    C = [zcnt.crt([a, b, c], [3, mods[0], q]) for a, b, c in zip(cls3, r5, r7)]
    return C, n, tag
MULTI = [0]
t0 = time.time(); num = 0; withE = 0; shapes = {}; tags = {}; levels = {}
while time.time() - t0 < secs:
    C, n, tag = build(); num += 1
    p = zparts.parts(C, n, want=True)
    assert p['k'] == (8, 6, 6) and sorted(sum(1 for x in C if x % 5 == r) for r in range(5)) == [0, 4, 4, 6, 6]
    ls = form(C, n)
    live = []; lv = 1
    while n % 7 ** lv == 0:
        groups = {}
        for x in C: groups.setdefault(x % 7 ** (lv - 1), set()).add(x % 7 ** lv)
        if any(len(g) == 7 for g in groups.values()): live.append(lv)
        lv += 1
    if ls: assert live == ls, (C, n, ls, live)            # FORM(l): l is the only live level of 7 of C
    else: MULTI[0] += len(live) >= 2
    assert (p['YE'] > 0) == (len(ls) > 0), (C, n, p['YE'], ls)
    if p['YE'] > 0:
        withE += 1; tags[tag] = tags.get(tag, 0) + 1
        assert p['YE'] == 2 and len(ls) == 1, (C, n, p['YE'], ls)
        l = ls[0]; cls = p['cls']; k8 = [c for c in cls if len(c) == 8][0]; k6 = [x for c in cls if len(c) == 6 for x in c]
        for e in p['YE_signs']:
            t = int(e[k8[0]]); assert all(int(e[x]) == t for x in k8) and all(int(e[x]) == -t for x in k6), (C, n)
        Zidx = set(int(v) for v in p['YE_idx'])
        S = zparts._S[20]
        b = S.bad_at(C, 3 * 7 ** l); assert all(b[v] for v in Zidx), (C, n, l)
        for l2 in range(1, l): assert not any(S.bad_at(C, 3 * 7 ** l2)[v] for v in Zidx), (C, n, l2)
        sh, det = shape(C, l); assert sh in ('A', 'B'), (C, n, l)
        shapes[(sh, l, det)] = shapes.get((sh, l, det), 0) + 1; levels[l] = levels.get(l, 0) + 1
print('seed %d: %d multisets in %d s; with Y_E not empty: %d; every assertion held (Y_E not empty exactly if FORM(l) for some l; then two signings of the form, least witness divisor 3*7^l, shape (A) or (B))' % (seed, num, time.time() - t0, withE))
print('   added assertion held: whenever FORM(l) holds, l is the only live level of 7 of C; multisets WITHOUT FORM that have two or more live levels of 7: %d' % MULTI[0])
print('   by the kind of multiset (those with Y_E not empty): %s; by the level l: %s' % (sorted(tags.items()), sorted(levels.items())))
print('   shapes met ((A), l, sizes of the seven classes) or ((B), l, elements of K_8 in the two classes): %s' % sorted(shapes.items(), key=lambda kv: str(kv[0])))
