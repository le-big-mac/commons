# gen.py -- builders of structured multisets (the referee's own): a 3-tree with a prescribed first split, and
# residues modulo the part prime to 3 laid in classes.
import random


def crt(a, m, b, r):
    # x = a mod m, x = b mod r, gcd(m, r) = 1
    inv = pow(m, -1, r) if r > 1 else 0
    return (a + m * (((b - a) * inv) % r)) % (m * r) if r > 1 else a % m


def units_of(size, rng, pairs_prob=0.8):
    if rng.random() < pairs_prob:
        u = [2] * (size // 2) + [1] * (size % 2)
        if size >= 4 and rng.random() < 0.15:
            u.remove(2)
            u += [1, 1]
        return u
    return [1] * size


def tree3(nunits, level, k, rng, base=0, stay=0.25):
    """residues modulo 3^k of nunits units that are congruent modulo 3^level (base); random 3-tree below."""
    if nunits == 0:
        return []
    if level >= k or nunits == 1:
        # one unit: any residue below; several at the last level: all equal
        if nunits == 1:
            return [base + sum(rng.randrange(3) * 3 ** j for j in range(level, k))]
        return [base] * nunits
    if rng.random() < stay:
        return tree3(nunits, level + 1, k, rng, base + rng.randrange(3) * 3 ** level, stay)
    while True:
        ch = [rng.randrange(3) for _ in range(nunits)]
        if len(set(ch)) > 1:
            break
    out = []
    for t in range(3):
        cnt = ch.count(t)
        out += tree3(cnt, level + 1, k, rng, base + t * 3 ** level, stay)
    return out


def lay_classes(nunits, p, rng, mode=None):
    """classes modulo p for nunits units: 'full' (all p classes, random sizes), 'few' (2..p-1 classes), 'rand', 'one'."""
    if mode is None:
        mode = rng.choice(['full', 'full', 'few', 'rand', 'one'])
    if mode == 'one' or nunits == 1:
        return [0] * nunits
    if mode == 'full' and nunits >= p:
        cls = list(range(p)) + [rng.randrange(p) for _ in range(nunits - p)]
        rng.shuffle(cls)
        return cls
    if mode == 'few':
        q = rng.randrange(2, p)
        return [rng.randrange(q) for _ in range(nunits)]
    return [rng.randrange(p) for _ in range(nunits)]


def residues_r(nunits, r, rng):
    """residues modulo r (r | 5^2 7^2 11) of the units."""
    res = [0] * nunits
    mod = 1
    rr = r
    for p in (5, 7, 11):
        e = 0
        while rr % p == 0:
            rr //= p
            e += 1
        if e == 0:
            continue
        cls = lay_classes(nunits, p, rng)
        val = cls[:]
        if e == 2:
            m2 = rng.choice(['same', 'rand', 'full'])
            for t in range(p):
                idx = [i for i in range(nunits) if cls[i] == t]
                if m2 == 'same' or len(idx) < 2:
                    continue
                sub = lay_classes(len(idx), p, rng, 'full' if m2 == 'full' else 'rand')
                for i, s in zip(idx, sub):
                    val[i] += p * s
        pe = p ** e
        res = [crt(res[i], mod, val[i], pe) for i in range(nunits)]
        mod *= pe
    return res


def build(split, k, r, rng, level0=1):
    """multiset with 3-split `split` (sizes) at level level0 on Z_(3^k r); returns (list, n)."""
    n = 3 ** k * r
    elems = []
    order = list(range(3))
    rng.shuffle(order)
    allunits = []
    for t, size in enumerate(split):
        if size == 0:
            continue
        us = units_of(size, rng)
        base = sum(rng.randrange(3) * 3 ** j for j in range(level0 - 1)) if False else 0
        res3 = tree3(len(us), level0, k, rng, base=order[t] * 3 ** (level0 - 1))
        for u, a in zip(us, res3):
            allunits.append((u, a))
    rr = residues_r(len(allunits), r, rng)
    for (u, a), b in zip(allunits, rr):
        x = crt(a, 3 ** k, b, r)
        elems += [x] * u
    return elems, n


def partitions3(m):
    out = []
    for a in range(m, 0, -1):
        for b in range(min(a, m - a), -1, -1):
            c = m - a - b
            if c <= b and c >= 0:
                out.append(tuple(x for x in (a, b, c) if x > 0))
    return out
