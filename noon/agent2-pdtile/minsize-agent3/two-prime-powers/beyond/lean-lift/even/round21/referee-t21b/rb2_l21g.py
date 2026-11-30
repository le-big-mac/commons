# Second look: Remark L21' (a), the clause "only in the four structures", for every cofactor prime to 21.
# Multisets with a first live level of 7 of several structures (the four of Lemma L21 and others near them) and a
# further live level inside the class of at least seven elements; the deeper digits of the other classes and the
# residues at 25, 11, 13 in few classes.  L' = the signings bad at 7^(l')*e'' for a live level l' above the first and
# any e'' prime to 21 dividing the modulus.  usage: rb2_l21g.py SEED SECONDS      (referee's own)
import sys, time, random
from math import prod
import numpy as np
import rb_cnt as C

seed = int(sys.argv[1])
limit = float(sys.argv[2])
rng = random.Random(seed)
t0 = time.time()
M = 21
FOUR = {((9, 2, 2, 2, 2, 2, 2), ()): 384, ((7, 4, 2, 2, 2, 2, 2), ()): 384, ((7, 2, 2, 2, 2, 2, 2), (2,)): 256, ((2, 2, 2, 2, 2, 2, 2), (7,)): 256}
STRUCTS = [('in', [9, 2, 2, 2, 2, 2, 2], []), ('in', [7, 4, 2, 2, 2, 2, 2], []), ('in', [8, 3, 2, 2, 2, 2, 2], []),
           ('in', [7, 3, 3, 2, 2, 2, 2], []), ('in', [7, 2, 2, 2, 2, 2, 2], [2]), ('in', [7, 2, 2, 2, 2, 2, 2], [1, 1]),
           ('out', [2, 2, 2, 2, 2, 2, 2], [7]), ('in', [8, 2, 2, 2, 2, 2, 2], [1]), ('in', [9, 3, 2, 2, 2, 2, 1], []),
           ('in', [10, 2, 2, 2, 2, 2, 1], []), ('in', [7, 5, 2, 2, 2, 2, 1], []), ('in', [7, 6, 2, 2, 2, 1, 1], []),
           ('out', [3, 2, 2, 2, 2, 2, 1], [7]), ('out', [2, 2, 2, 2, 2, 1, 1], [9]), ('in', [7, 2, 2, 2, 2, 2, 1], [3]),
           ('in', [8, 2, 2, 2, 2, 2, 2], [1]), ('in', [7, 2, 2, 2, 2, 2, 2], [2])]


def surj(k):
    lab = list(range(7)) + [rng.randrange(7) for _ in range(k - 7)]
    rng.shuffle(lab)
    return lab


def deeper(cls):
    """digits of the next level for one class that is not K: together, or split in two"""
    if rng.random() < 0.75 or len(cls) < 2:
        d = rng.randrange(7)
        return [d] * len(cls)
    a, b = rng.sample(range(7), 2)
    return [rng.choice([a, b]) for _ in cls]


def crt(resid, mods):
    n = prod(mods)
    out = [0] * M
    for r, mo in zip(resid, mods):
        c = n // mo
        inv = pow(c, -1, mo)
        for i in range(M):
            out[i] = (out[i] + r[i] * c * inv) % n
    return out, n


stat = {}
n_ms = 0
n_non = 0
it = 0
while time.time() - t0 < limit:
    where, sizes, outside = STRUCTS[it % len(STRUCTS)]
    it += 1
    idx = list(range(M))
    rng.shuffle(idx)
    assert sum(sizes) + sum(outside) == M
    cls = list(range(7))
    rng.shuffle(cls)
    classes = []
    pos = 0
    for s in sizes:
        classes.append(idx[pos:pos + s])
        pos += s
    outs = []
    for s in outside:
        outs.append(idx[pos:pos + s])
        pos += s
    r = [0] * M
    if not outside:
        # level 1 is the first live level; K = the first class; level 2 inside K is live
        for c, cl in zip(cls, classes):
            dd = surj(len(cl)) if cl is classes[0] else deeper(cl)
            for i, x in zip(cl, dd):
                r[i] = c + 7 * x
        lv = 2
    else:
        a, b = rng.sample(range(7), 2)
        K = classes[0] if where == 'in' else outs[0]
        for c, cl in zip(cls, classes):
            dd = surj(len(cl)) if cl is K else deeper(cl)
            for i, x in zip(cl, dd):
                r[i] = a + 7 * c + 49 * x
        d2s = rng.sample(range(7), len(outs))
        for d2, cl in zip(d2s, outs):
            dd = surj(len(cl)) if cl is K else deeper(cl)
            for i, x in zip(cl, dd):
                r[i] = b + 7 * d2 + 49 * x
        lv = 3
    others = [25, 11, 13]
    res = [r]
    plain = rng.random() < 0.3
    for mo in others:
        if plain:
            res.append([0] * M)
        else:
            cl = rng.sample(range(mo), rng.choice([1, 2, 2, 3]))
            res.append([rng.choice(cl) for _ in range(M)])
    B, n = crt(res, [7 ** lv] + others)
    live = C.live_levels(B, 7, n)
    assert len(live) >= 2 and live[0] == lv - 1, (sizes, outside, live)
    a_, singles, T, U = C.q_structure(B, 7, n)
    key = (tuple(sorted([len(t) for t in T] + [1] * len(singles), reverse=True)), tuple(sorted(len(u) for u in U)))
    half = 1 << (M - 1)
    Lg = np.zeros(half, dtype=bool)
    for dv in C.divisors(n):
        f = C.factor(dv)
        if f.get(7, 0) in live[1:]:
            mk = C.mask_at(B, dv)
            if mk is not None:
                Lg |= mk
    cg = 2 * int(Lg.sum())
    if cg:
        assert key in FOUR, ("REFUTATION: signings at a further level outside the four structures", key, cg, B, n)
        assert cg <= FOUR[key], ("REFUTATION of the bound", key, cg, B, n)
        n_non += 1
    s = stat.setdefault(key, [0, 0, 0])
    s[0] += 1
    s[1] += cg > 0
    s[2] = max(s[2], cg)
    n_ms += 1
print("seed %d: %d multisets with a further live level of 7; L' (any cofactor prime to 21 in the modulus) nonempty in %d; in every one: L' nonempty only at the four structures of Lemma L21 and then at most 384, 384, 256, 256 (asserted); seconds %.0f"
      % (seed, n_ms, n_non, time.time() - t0))
for key in sorted(stat):
    s = stat[key]
    print("   first live level %s, outside classes %s%s: %d multisets, L' nonempty %d times, largest %d" % (key[0], key[1], "  [one of the four]" if key in FOUR else "", s[0], s[1], s[2]))
