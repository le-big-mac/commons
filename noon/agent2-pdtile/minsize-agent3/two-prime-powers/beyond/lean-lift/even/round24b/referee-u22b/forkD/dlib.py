# Second look, copy D of referee u22b: helpers for the counts against Statement 6 and on moduli divisible by 3.
import sys, re, ast, random
sys.path.insert(0, "/home/agent3/lean/lift-check/even/round24b/referee-u22b")
import uc2 as uc
import fam2 as F

SIX = [(6, 4, 4, 4, 4), (6, 6, 4, 4, 2), (8, 4, 4, 4, 2), (6, 6, 6, 2, 2), (8, 6, 4, 2, 2), (8, 8, 2, 2, 2)]
FIVE = SIX[1:]

def named(path="/home/agent3/lean/lift-check/even/round24b/u22/named-4.out"):
    out = []
    for l in open(path):
        if ": A = [" not in l: continue
        name = l.split(": A = [")[0]
        A = ast.literal_eval("[" + l.split(": A = [")[1].split("]")[0] + "]")
        n = int(re.search(r"on Z_(\d+):", l).group(1))
        out.append((name, A, n))
    return out

def to_res(A, n):
    return {p ** a: [b % p ** a for b in A] for p, a in uc.factor(n).items()}

def by_sizes(sizes, rnd, perm=None):
    """residues 0.. for classes of the given sizes laid over a random order of the 22 places"""
    perm = list(range(22)) if perm is None else perm
    r = [0] * 22; t = 0
    for ci, sz in enumerate(sizes):
        for j in perm[t:t + sz]: r[j] = ci
        t += sz
    assert t == 22
    return r

def rperm(rnd):
    p = list(range(22)); rnd.shuffle(p); return p

def kind17(lst, rnd):
    """the kind 17 beside five equal sums: the six of 17 placed (s - 2)/2 in each class of s elements"""
    cls = F.layout(lst)
    six = []
    for c in cls: six += rnd.sample(c, (len(c) - 2) // 2)
    assert len(six) == 6
    r5 = [0] * 22
    for ci, c in enumerate(cls):
        for j in c: r5[j] = ci
    r7 = [0] * 22; r17 = [0] * 22; t = 1
    for u, j in enumerate(six): r7[j] = u + 1
    for j in range(22):
        if j not in six: r17[j] = t; t += 1
    return {5: r5, 7: r7, 17: r17}

def live_levels(A, n, p):
    a = uc.factor(n).get(p, 0)
    out = []
    for j in range(1, a + 1):
        groups = {}
        for b in A: groups.setdefault(b % p ** (j - 1), set()).add(b % p ** j)
        if any(len(g) == p for g in groups.values()): out.append(j)
    return out

def sign(x, j): return 1 - 2 * ((x >> j) & 1)
