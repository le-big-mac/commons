"""Role T23: builders of multisets of twenty-three elements in the setting M.  digits_single, digits_q, random_plan and
build are the twenty-one-element text's (setm21.py), copied, with twenty-three for the number of elements, the prime 23
added and zq23 for zq21; the functions special_* are written for this text (the structures that are new at twenty-three)."""
import random
import lib23
from zq23 import parts_min2
def digits_single(rng, m, p, a, S, level):
    base = rng.randrange(p ** (level - 1)) if level > 1 else 0
    digs = rng.sample(range(p), len(S) + 1)
    res = []; Sl = list(S)
    for t in range(m):
        d = digs[1 + Sl.index(t)] if t in S else digs[0]
        r = base + d * p ** (level - 1)
        for l in range(level, a): r += rng.randrange(p) * p ** l
        res.append(r)
    return res
def digits_q(rng, m, q, a, order, plan):
    level, k, Ts, Us = plan
    res = [0] * m; pos = 0
    if level == 1:
        assert not Us
        digs = rng.sample(range(q), len(Ts) + k); j = 0
        for t in Ts:
            for x in order[pos:pos + t]: res[x] = digs[j]
            pos += t; j += 1
        for x in order[pos:]: res[x] = digs[j]; j += 1
        if a == 2:
            for x in range(m): res[x] += q * rng.randrange(q)
        return res
    assert a == 2
    d1 = rng.sample(range(q), 3)
    digs = rng.sample(range(q), len(Ts) + k); j = 0
    for t in Ts:
        for x in order[pos:pos + t]: res[x] = d1[0] + q * digs[j]
        pos += t; j += 1
    for u in Us:
        c = rng.choice(d1[1:]); dg = rng.randrange(q)
        for x in order[pos:pos + u]: res[x] = c + q * dg
        pos += u
    for x in order[pos:]: res[x] = d1[0] + q * digs[j]; j += 1
    return res
def random_plan(rng, m, q, a):
    if rng.random() < 0.3 and m - q + 1 >= 2: return (1, q - 1, (m - q + 1,), ())
    level = 2 if (a == 2 and rng.random() < 0.4) else 1
    for _ in range(1000):
        r = rng.choice([0, 1, 1, 1, 2, 2, 3]); k = q - r
        if k < 1 or k + 2 * r > m: continue
        if level == 1:
            tsum = m - k
            cands = [p for p in parts_min2(tsum) if len(p) == r] if r else ([()] if tsum == 0 else [])
            if not cands: continue
            return (1, k, rng.choice(cands), ())
        tsum = rng.randint(2 * r, m - k) if r else 0
        cands = [p for p in parts_min2(tsum) if len(p) == r] if r else [()]
        if not cands: continue
        R = m - k - tsum
        if R == 0: us = ()
        else:
            cu = list(parts_min2(R)) if rng.random() < 0.85 else [(R,)] if R == 1 else [(1,) + p for p in parts_min2(R - 1)] or [(R,)]
            if not cu: continue
            us = rng.choice(cu)
        return (2, k, rng.choice(cands), us)
    return (1, q - 1, (m - q + 1,), ()) if m - q + 1 >= 2 else (1, q, (), ())
def choose_S(rng, m, disjoint):
    els = list(range(m)); rng.shuffle(els)
    if disjoint: return set(els[0:2]), set(els[2:6]), set(els[6:12])
    return set(rng.sample(range(m), 2)), set(rng.sample(range(m), 4)), set(rng.sample(range(m), 6))
def build(rng, exps, disjoint=True, bias=0.6, plans=None, m=23, S=None):
    S3, S5, S7 = S if S else choose_S(rng, m, disjoint)
    mods = []; cols = []
    for p, Sx in ((3, S3), (5, S5), (7, S7)):
        a = exps[p]; mods.append(p ** a); cols.append(digits_single(rng, m, p, a, Sx, rng.randint(1, a)))
    for q in (11, 13, 17, 19, 23):
        a = exps.get(q, 0)
        if not a: continue
        if plans and q in plans and isinstance(plans[q], list):          # explicit residues
            mods.append(q ** a); cols.append(plans[q]); continue
        plan = plans[q] if plans and q in plans else random_plan(rng, m, q, a)
        if rng.random() < bias:
            front = rng.choice([list(S3) + list(S5), list(S3) + list(S5), list(S3) + list(S5), list(S3) + list(S7), list(S5) + list(S7), list(S3), list(S5), list(S3) + list(S5) + list(S7), list(S3) + list(S5) + list(S7)])
            front = list(dict.fromkeys(front)); rng.shuffle(front); rest = [x for x in range(m) if x not in front]; rng.shuffle(rest); order = front + rest
        else:
            order = list(range(m)); rng.shuffle(order)
        mods.append(q ** a); cols.append(digits_q(rng, m, q, a, order, plan))
    n = 1
    for x in mods: n *= x
    B = [lib23.crt([c[t] for c in cols], mods) for t in range(m)]
    sh = rng.randrange(n)
    return [(b + sh) % n for b in B], n
# ---------------------------------------------------------------- the structures that are new at twenty-three
def by_classes(rng, q, classes, m=23, level=1, base=0):
    """residues modulo q^level: the listed classes (lists of elements) get different last digits"""
    digs = rng.sample(range(q), len(classes)); res = [None] * m
    for c, d in zip(classes, digs):
        for t in c: res[t] = base + d * q ** (level - 1)
    return res
def special(rng, kind, right=True, disjoint=True, extra=None, m=23):
    """kind 'two11': 11 with two full groups (2,1^10), (1^11) at level 2; 'nosingle11': 11 with (3,2^10);
    'x13a': 13 with (11,1^12) and 11 with (12,2,1^9), the twelve single elements of 13 in one class;
    'x13b': 13 with (10,2,1^11) and 11 with (13,1^10).  right: S_3 lies where the extra signings need it."""
    S3, S5, S7 = choose_S(rng, m, disjoint)
    others = [t for t in range(m) if t not in S3]; rng.shuffle(others)
    if not right:
        a, b = rng.sample(others, 1)[0], rng.choice(sorted(S3))
        pairS = [a, b]; others2 = [t for t in range(m) if t not in pairS]; rng.shuffle(others2)
    else:
        pairS = sorted(S3); others2 = others
    plans = {}; exps = {3: 1, 5: 1, 7: 1}
    if kind == 'two11':
        g1 = pairS + others2[:10]; g2 = others2[10:]
        c1, c2 = rng.sample(range(11), 2)
        r1 = by_classes(rng, 11, [pairS] + [[t] for t in others2[:10]], level=2, base=c1)
        r2 = by_classes(rng, 11, [[t] for t in g2], level=2, base=c2)
        plans[11] = [r1[t] if r1[t] is not None else r2[t] for t in range(m)]; exps[11] = 2
    elif kind == 'nosingle11':
        tri = pairS + others2[:1]; rest = others2[1:]
        plans[11] = by_classes(rng, 11, [tri] + [rest[2 * i:2 * i + 2] for i in range(10)]); exps[11] = 1
    elif kind == 'x13a':
        T = pairS + others2[:9]; S13 = others2[9:]
        plans[13] = by_classes(rng, 13, [T] + [[t] for t in S13]); exps[13] = 1
        plans[11] = by_classes(rng, 11, [S13, pairS] + [[t] for t in others2[:9]]); exps[11] = 1
    elif kind == 'x13b':
        T10 = others2[:10]; S13 = others2[10:]
        plans[13] = by_classes(rng, 13, [T10, pairS] + [[t] for t in S13]); exps[13] = 1
        plans[11] = by_classes(rng, 11, [S13 + pairS] + [[t] for t in T10]); exps[11] = 1
    if extra:
        for q in extra: exps[q] = 1
    return build(rng, exps, plans=plans, S=(S3, S5, S7))
# ---------------------------------------------------------------- added after the first runs (kind "deep" of test_m23.py)
def deep11(rng, m=23, bias=True):
    """the setting M on 3.5.7.121 with TWO live levels of 11: level 1 with a class T of thirteen (or twelve and two) and
    single elements, level 2 a full group inside T ((3,1^10), or (2,1^10) for twelve)"""
    S3, S5, S7 = choose_S(rng, m, True)
    front = list(S3) + list(S5) + (list(S7) if rng.random() < 0.5 else [])
    rest = [t for t in range(m) if t not in front]; rng.shuffle(rest); rng.shuffle(front)
    order = (front + rest) if bias and rng.random() < 0.7 else rng.sample(range(m), m)
    if rng.random() < 0.6: T, others = order[:13], order[13:]; cls1 = [T] + [[t] for t in others]
    else: T, others = order[:12], order[12:]; cls1 = [T, others[:2]] + [[t] for t in others[2:]]
    r1 = by_classes(rng, 11, cls1)
    extra = len(T) - 11; sub = [T[:1 + extra]] + [[t] for t in T[1 + extra:]]; rng.shuffle(sub)
    d2 = rng.sample(range(11), 11); res = [None] * m
    for c, d in zip(sub, d2):
        for t in c: res[t] = r1[t] + 11 * d
    for t in range(m):
        if res[t] is None: res[t] = r1[t] + 11 * rng.randrange(11)
    return build(rng, {3: 1, 5: 1, 7: 1, 11: 2}, plans={11: res}, S=(S3, S5, S7))
