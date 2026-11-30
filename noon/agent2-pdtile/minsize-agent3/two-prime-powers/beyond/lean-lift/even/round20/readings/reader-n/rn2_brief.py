# Second look (a): the multiset of the brief against the multiset of the box, both on Z_2835, from the definition
# (every signing, every divisor, exact): count, counts by least divisor, the four pieces, the tree of classes modulo powers of 3,
# the classes modulo 5 and 7, and whether a map x -> a x + c with a prime to 2835 takes one onto the other.
import collections
from math import gcd
import numpy as np
from rn_core import kernel_matrix, divisors

N = 2835
BOX = [7, 697, 1060, 1504, 1540, 1878, 1954, 2101, 2228, 2371]
BRIEF = [36, 59, 60, 94, 357, 993, 1836, 1965, 2232, 2598]
rng = np.random.default_rng(202)


def first_bad(B, n):
    m = len(B)
    ar = np.arange(m, dtype=np.int64)
    first = np.zeros(1 << m, dtype=np.int32)
    for d in divisors(n):
        V = kernel_matrix(B, d)
        R = rng.integers(1, 1 << 40, size=V.shape[1], dtype=np.int64)
        h = V @ R
        s = np.zeros(1, dtype=np.int64)
        for i in range(m):
            s = np.concatenate((s + h[i], s - h[i]))
        cand = np.flatnonzero((s == 0) & (first == 0))
        E = 1 - 2 * ((cand[:, None] >> ar) & 1)
        ok = ~(E @ V).any(axis=1)
        first[cand[ok]] = d
    return first


def bad_at(B, ds):
    m = len(B)
    ar = np.arange(m, dtype=np.int64)
    bad = np.zeros(1 << m, dtype=bool)
    for d in ds:
        V = kernel_matrix(B, d)
        R = rng.integers(1, 1 << 40, size=V.shape[1], dtype=np.int64)
        h = V @ R
        s = np.zeros(1, dtype=np.int64)
        for i in range(m):
            s = np.concatenate((s + h[i], s - h[i]))
        cand = np.flatnonzero((s == 0) & ~bad)
        E = 1 - 2 * ((cand[:, None] >> ar) & 1)
        ok = ~(E @ V).any(axis=1)
        bad[cand[ok]] = True
    return bad


def tree(X, level, maxlevel):
    """nested sizes of the classes modulo 3^level, 3^(level+1), ...; with the level at which each class parts"""
    if len(set(X)) <= 1 or level > maxlevel:
        return len(X)
    cl = collections.defaultdict(list)
    for x in X:
        cl[x % 3 ** level].append(x)
    if len(cl) == 1:
        return tree(X, level + 1, maxlevel)
    parts = [tree(c, level + 1, maxlevel) for c in cl.values()]
    return ("L%d" % level, tuple(sorted(parts, key=lambda t: (-size(t), str(t)))))


def size(t):
    return t if isinstance(t, int) else sum(size(u) for u in t[1])


def sizes_mod(X, q):
    return tuple(sorted(collections.Counter(x % q for x in X).values(), reverse=True))


res = {}
for name, half in (("box", BOX), ("brief", BRIEF)):
    B = [x for x in half for _ in (0, 1)]
    m = len(B)
    first = first_bad(B, N)
    by = collections.Counter(first[first > 0].tolist())
    idx = np.arange(1 << m, dtype=np.int64)
    sg = [1 - 2 * ((idx >> i) & 1) for i in range(m)]
    F0 = sum(sg) == 0
    ds = divisors(N)
    Np = bad_at(B, [d for d in ds if d % 3]) & ~F0
    II = bad_at(B, [d for d in ds if d % 3 == 0 and d % 9]) & ~F0
    III = bad_at(B, [d for d in ds if d % 9 == 0]) & ~F0
    cls = sorted(set(b % 3 for b in B))
    sums = [sum(sg[i] for i in range(m) if B[i] % 3 == c) for c in cls]
    eq = (sums[0] == sums[1]) & (sums[1] == sums[2])
    E = II & eq
    S = II & ~eq
    k = E.astype(np.int8) + S.astype(np.int8) + III.astype(np.int8) + Np.astype(np.int8)
    res[name] = dict(count=int((first > 0).sum()), least=tuple(sorted(by.items())), pieces=(int(E.sum()), int(S.sum()), int(III.sum()), int(Np.sum())),
                     in_pieces={int(v): int(c) for v, c in zip(*np.unique(k[k > 0], return_counts=True))},
                     tree=tree(B, 1, 4), mod3=[sizes_mod(B, 3 ** j) for j in (1, 2, 3, 4)], mod5=sizes_mod(B, 5), mod7=sizes_mod(B, 7))
    print(name, "pairs at", half, "on Z_%d" % N)
    for kk, v in res[name].items():
        print("   ", kk, ":", v)
for key in ("count", "least", "pieces", "tree", "mod3", "mod5", "mod7"):
    print("same %s: %s" % (key, res["box"][key] == res["brief"][key]))
units = [a for a in range(1, N) if gcd(a, N) == 1]
found = []
tried = 0
target = set(BRIEF)
for a in units:
    img = [(a * x) % N for x in BOX]
    for t in BRIEF:
        c = (t - img[0]) % N
        tried += 1
        if all(((y + c) % N) in target for y in img):
            found.append((a, c))
print("a prime to 2835: %d values; pairs (a, c) tried: %d; maps that take the box's ten pairs onto the brief's: %s" % (len(units), tried, found))
# which invariant tells them apart, if the maps fail: classes jointly modulo 3^j, 5, 7 (the pattern of the Chinese remainders)
def joint(half):
    return sorted(collections.Counter((x % 5, x % 7) for x in half).values()), sorted(collections.Counter((x % 3, x % 5) for x in half).values()), sorted(collections.Counter((x % 3, x % 7) for x in half).values())
print("joint class patterns (5 with 7; 3 with 5; 3 with 7): box", joint(BOX), "brief", joint(BRIEF))
print("values modulo 405: box", sorted(x % 405 for x in BOX), "brief", sorted(x % 405 for x in BRIEF))
