# Referee's generator of classes with a 3-adic tree (so that signings bad at divisors with high powers of 3 exist).
# An element is (t, r5, r7): t its 3-adic part in [0, 3^depth), r5, r7 residues modulo 5 and 7 (CRT gives the element).
import random

def crt(t, r5, r7, p3, use5, use7):
    n = p3 * (5 if use5 else 1) * (7 if use7 else 1)
    for b in range(t, n, p3):
        if (not use5 or b % 5 == r5) and (not use7 or b % 7 == r7):
            return b
    raise ValueError

def parts(size, rng, maxparts=3):
    # a random split of size into 2 or 3 positive parts (ordered at random), biased to structured ones
    cands = []
    for a in range(1, size):
        b = size - a
        if a >= b:
            cands.append((a, b))
        for c in range(1, b):
            bb = b - c
            if a >= bb >= c:
                cands.append((a, bb, c))
    # weights: prefer splits with many classes of size <= 2 or all even or (x,1,1) or (3,3),(3,2)
    def w(p):
        s = 1.0
        if len(p) == 3 and p[1] == 1 and p[2] == 1:
            s += 4
        if all(x % 2 == 0 for x in p):
            s += 4
        if len(p) == 3 and p[1] == p[2]:
            s += 2
        if len(p) == 3:
            s += 1
        if all(x <= 3 for x in p):
            s += 3
        return s
    p = rng.choices(cands, weights=[w(c) for c in cands])[0]
    p = list(p)
    return p

def tree(size, level, depth, rng, pstop=0.25, pskip=0.3):
    # 3-adic parts of `size` elements that agree below `level`; digits at levels level..depth-1
    if size == 1 or level >= depth or rng.random() < pstop:
        return [0] * size
    if rng.random() < pskip:
        return tree(size, level + 1, depth, rng, pstop, pskip)   # digit 0 at this level for all
    p = parts(size, rng)
    digs = rng.sample([0, 1, 2], len(p))
    out = []
    for sz, dg in zip(p, digs):
        sub = tree(sz, level + 1, depth, rng, pstop, pskip)
        out += [dg * 3 ** level + x for x in sub]
    return out

def gen_class(size, depth, rng, paired=None):
    # returns list of (t, r5, r7)
    if paired is None:
        paired = (size % 2 == 0 and rng.random() < 0.6)
    pal5 = rng.sample(range(5), rng.choice([1, 2, 2, 3, 5]))
    pal7 = rng.sample(range(7), rng.choice([1, 1, 2, 3, 7]))
    if paired:
        half = tree(size // 2, 0, depth, rng)
        els = []
        for t in half:
            e = (t, rng.choice(pal5), rng.choice(pal7))
            els += [e, e]
        return els
    ts = tree(size, 0, depth, rng)
    return [(t, rng.choice(pal5), rng.choice(pal7)) for t in ts]

def mutate(els, depth, rng):
    els = list(els)
    i = rng.randrange(len(els))
    t, r5, r7 = els[i]
    # move identical copies together half of the time
    same = [k for k, e in enumerate(els) if e == els[i]]
    kind = rng.random()
    if kind < 0.6:
        lv = rng.randrange(depth)
        dg = (t // 3 ** lv) % 3
        nd = rng.choice([x for x in range(3) if x != dg])
        t2 = t + (nd - dg) * 3 ** lv
        new = (t2, r5, r7)
    elif kind < 0.8:
        new = (t, rng.randrange(5), r7)
    else:
        new = (t, r5, rng.randrange(7))
    if rng.random() < 0.5:
        for k in same:
            els[k] = new
    else:
        els[i] = new
    return els

def to_mod(els, depth, use5, use7, shift=None):
    # elements of Z_n, n = 3^depth * (5) * (7); if shift = (cls, 1): 3-adic part cls + 3 t on 3^(depth+1)
    out = []
    if shift is None:
        p3 = 3 ** depth
        for t, r5, r7 in els:
            out.append(crt(t, r5, r7, p3, use5, use7))
    else:
        p3 = 3 ** (depth + 1)
        for t, r5, r7 in els:
            out.append(crt(shift + 3 * t, r5, r7, p3, use5, use7))
    return out
