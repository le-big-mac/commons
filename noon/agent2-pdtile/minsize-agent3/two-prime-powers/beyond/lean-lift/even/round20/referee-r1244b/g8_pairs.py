# Second look at the (8,8,4) text, Remark P88'': pairs of classes of eight, counted from the definition.
# A pair (eta, eta') of signings of C and K counts if both are bad at one common divisor d of the modulus and not both
# have sum 0.  Exact (f8_t.bad_at).  For each class: its split level j, its 3-split, O (bad, sum not 0), M (sum 0, bad at
# some d with 3^j | d).  usage: g8_pairs.py seed seconds
import sys, time, random
import numpy as np
from f8_t import bad_at, divisors, v_p, signs
seed = int(sys.argv[1]); secs = float(sys.argv[2]); rng = random.Random(seed); t0 = time.time()
S4 = signs(4)
TOT = (S4.sum(1)[:, None] + S4.sum(1)[None, :]).reshape(-1)
Z0 = TOT == 0

def split_of(C, n):
    a = v_p(n, 3)
    for j in range(1, a + 1):
        cl = {}
        for b in C: cl[b % 3 ** j] = cl.get(b % 3 ** j, 0) + 1
        if len(cl) > 1: return j, tuple(sorted(cl.values(), reverse=True))
    return 99, (8,)

def tree(size, level, a):
    """residues modulo 3^a of `size` elements in one class modulo 3^level (digits above `level` free)"""
    if level == a or size == 1 or rng.random() < 0.35:
        return [0] * size if rng.random() < 0.8 or level == a else [rng.randrange(3 ** (a - level)) * 3 ** level for _ in range(size)]
    while True:
        cut = sorted(rng.randint(0, size) for _ in range(2))
        parts = [cut[0], cut[1] - cut[0], size - cut[1]]
        if rng.random() < 0.5: parts = rng.choice([[size, 0, 0], [size // 2, size - size // 2, 0], parts])
        rng.shuffle(parts)
        break
    out = []
    for c, s in enumerate(parts):
        if s: out += [c * 3 ** level + x for x in tree(s, level + 1, a)]
    return out

PAT = [(8,), (7, 1), (6, 2), (5, 3), (4, 4), (6, 1, 1), (5, 2, 1), (4, 3, 1), (4, 2, 2), (3, 3, 2)]
def make(n):
    a = v_p(n, 3); m = n // 3 ** a
    pat = rng.choice(PAT)
    j = rng.randint(1, a)
    if pat == (8,):
        r3 = tree(8, a, a) if rng.random() < 0.5 else [0] * 8
    else:
        cs = rng.sample(range(3), len(pat)); r3 = []
        for c, s in zip(cs, pat):
            r3 += [c * 3 ** (j - 1) + 3 ** j * x // 3 ** j * 3 ** j if False else c * 3 ** (j - 1) + x * 1 for x in [y * 3 ** 0 for y in [t for t in tree(s, j, a)]]]
        r3 = [x % 3 ** a for x in r3]
    if m > 1:
        u = rng.random()
        if u < 0.4: rm = [0] * 8
        elif u < 0.7:
            k = rng.choice([2, 3, 5, 7]); vals = [rng.randrange(m) for _ in range(k)]; rm = [rng.choice(vals) for _ in range(8)]
        else: rm = [rng.randrange(m) for _ in range(8)]
        P = 3 ** a
        C = [(r * m * pow(m, -1, P) + q * P * pow(P, -1, m)) % n for r, q in zip(r3, rm)]
    else:
        C = r3
    return sorted(C)

class Cls: pass
def analyse(C, n, divs):
    c = Cls(); c.C = C; c.n = n
    c.j, c.split = split_of(C, n)
    A = np.zeros((len(divs), 256), dtype=bool)
    for t, d in enumerate(divs):
        A[t] = Z0 if d == 1 else bad_at(C, d, 4).reshape(-1)
    c.A = A
    bad = A.any(0)
    c.O = bad & ~Z0
    lev = np.array([(c.j != 99 and d % 3 ** c.j == 0) for d in divs])
    c.atlev = A[lev].any(0) if lev.any() else np.zeros(256, dtype=bool)        # bad at some d with 3^j | d
    c.M = int((c.atlev & Z0).sum()); c.o = int(c.O.sum())
    above = np.array([(c.j != 99 and v_p(d, 3) > c.j) for d in divs])
    c.Oabove = int((A[above].any(0) & ~Z0).sum()) if above.any() else 0
    notlev = ~lev
    c.Olow = int((A[notlev].any(0) & ~Z0).sum()) if notlev.any() else 0     # signings of O bad at some d without 3^j | d
    return c

viol = []
def chk(cond, *a):
    if not cond: viol.append(a)
S8LIST = {(6, 2): (4, 40), (5, 3): (8, 6), (4, 3, 1): (6, 0), (4, 2, 2): (8, 24), (3, 3, 2): (6, 4)}
def check_class(c):
    chk(c.o <= 8, "S8: |O| > 8", c.n, c.C, c.o)
    chk(c.Olow == 0, "S8: a signing of O bad at a d without 3^j | d", c.n, c.C)
    if c.split in ((7, 1), (4, 4), (5, 2, 1), (8,)): chk(c.o == 0, "S8: O not empty", c.n, c.C, c.split, c.o)
    if c.split in S8LIST: chk(c.o <= S8LIST[c.split][0] and c.M <= S8LIST[c.split][1], "S8: list", c.n, c.C, c.split, c.o, c.M)
    if c.split == (6, 1, 1): chk(c.o + c.M <= 8, "S8: (6,1,1)", c.n, c.C, c.o, c.M)
    if c.split in ((7, 1), (5, 2, 1)): chk(not c.atlev.any(), "P88'' (a): a signing bad at a d with 3^j | d", c.n, c.C, c.split)
    chk(c.M <= 40, "P88'' (b): M > 40", c.n, c.C, c.split, c.M)
    if c.split == (4, 4): chk(c.M <= 36, "P88'' (b): M > 36 for (4,4)", c.n, c.C, c.M)
    if c.split in ((7, 1), (5, 2, 1), (8,)): chk(c.M == 0, "P88'' (b): M not 0", c.n, c.C, c.split, c.M)
    if c.split == (4, 2, 2): chk(c.Oabove == 0, "Fact S8+: a signing of O bad above its level", c.n, c.C)

best = {}; npairs = 0; classes = 0; bysplit = {}
def pairs(c, k):
    P = (c.A.T.astype(np.int32) @ k.A.astype(np.int32)) > 0
    return int(P.sum()) - int(P[np.ix_(Z0, Z0)].sum())

def check_pair(c, k):
    global npairs
    if c.j > k.j: c, k = k, c
    p = pairs(c, k); npairs += 1
    eq = c.j == k.j
    rel = "equal levels" if eq else "C lower"
    key = (c.split, k.split, rel)
    if key not in best or p > best[key][0]: best[key] = (p, c.n, c.C, k.C)
    info = (c.n, c.C, k.C, c.split, k.split, c.j, k.j, p)
    chk(p <= 752, "more than 752", *info)
    if c.j == 99: chk(p == 0, "both levels infinite and a pair", *info)
    if c.split in ((7, 1), (5, 2, 1)) or (eq and k.split in ((7, 1), (5, 2, 1))): chk(p == 0, "P88'' (a): a pair", *info)
    if c.o == 0:
        chk(p <= 8 * c.M and p <= 320, "P88'' (b): O_C empty and more than 8 M_C or 320", *info)
        if c.split == (4, 4): chk(p <= 288, "P88'' (b): (4,4) lower and more than 288", *info)
    if eq and (c.o == 0 or k.o == 0): chk(p <= 320, "P88'' (b): equal levels, one O empty, more than 320", *info)
    if eq: chk(p <= 448, "P88'' (c): equal levels and more than 448", *info)
    if eq and c.o and k.o: chk(p <= c.o * k.o + k.o * c.M + c.o * k.M, "P88'' (c): the expression", *info)
    if p > 672: chk((not eq) and c.split == (4, 2, 2), "more than 672 without (4,2,2) strictly lower", *info)
    for nm, cond in (("O_C empty (C lower or equal)", c.o == 0), ("equal levels, one O empty", eq and (c.o == 0 or k.o == 0)),
                     ("equal levels, both O not empty", eq and c.o and k.o), ("C = (4,4) lower or equal, O_C empty", c.split == (4, 4)),
                     ("C lower, not (4,2,2)", (not eq) and c.split != (4, 2, 2)), ("C = (4,2,2) strictly lower", (not eq) and c.split == (4, 2, 2)), ("all", True)):
        if cond and (nm not in best or p > best[nm][0]): best[nm] = (p, c.n, c.C, k.C)
    return p

# the three pairs that the text names
def named(n, C, K):
    divs = divisors(n); c = analyse(C, n, divs); k = analyse(K, n, divs); check_class(c); check_class(k)
    p = check_pair(c, k)
    print("named Z_%d" % n, C, c.split, "level", c.j, "|O| =", c.o, "M =", c.M, " with ", K, k.split, "level", k.j, "|O| =", k.o, "M =", k.M, ": pairs", p, flush=True)
named(27, [0,0,0,0,1,1,2,2], [0,0,0,0,0,0,1,1])
named(27, [0,0,0,0,1,1,1,1], [0,0,0,0,3,3,6,6])
named(27, [0,0,0,0,1,1,2,2], [0,0,0,0,3,3,6,6])
named(27, [0,0,0,0,1,1,2,2], [0,0,0,0,1,1,2,2])

MODS = [27, 81, 81, 243, 135, 405, 189, 45, 225, 567, 315]
while time.time() - t0 < secs:
    n = rng.choice(MODS); divs = divisors(n)
    pool = []
    for _ in range(60):
        C = make(n)
        if len(C) != 8: continue
        c = analyse(C, n, divs); check_class(c); pool.append(c); classes += 1
        bysplit[c.split] = bysplit.get(c.split, 0) + 1
    for x in range(len(pool)):
        for y in range(x, len(pool)):
            check_pair(pool[x], pool[y])
        if time.time() - t0 > secs: break

print("seed", seed, "seconds", int(time.time() - t0), "; classes of eight:", classes, "by 3-split", dict(sorted(bysplit.items())), "; pairs of classes counted:", npairs)
print("violations:", len(viol))
for v in viol[:15]: print("   VIOLATION", v)
for nm in ("all", "C = (4,2,2) strictly lower", "C lower, not (4,2,2)", "equal levels, both O not empty", "equal levels, one O empty", "O_C empty (C lower or equal)", "C = (4,4) lower or equal, O_C empty"):
    if nm in best: print("   largest number of pairs,", nm, ":", best[nm][0], "on Z_%d" % best[nm][1], best[nm][2], best[nm][3])
rows = sorted(((k, v) for k, v in best.items() if isinstance(k, tuple)), key=lambda t: -t[1][0])
print("largest number of pairs by (3-split of C, 3-split of K, levels), the twenty largest:")
for k, v in rows[:20]: print("   ", k, v[0])
print("largest with C of 3-split (7,1) or (5,2,1) lower or equal:", max([v[0] for k, v in rows if k[0] in ((7, 1), (5, 2, 1))] + [-1]),
      "; with K of (7,1) or (5,2,1) at equal levels:", max([v[0] for k, v in rows if k[1] in ((7, 1), (5, 2, 1)) and k[2] == "equal levels"] + [-1]),
      "; with K of (7,1) or (5,2,1) strictly higher:", max([v[0] for k, v in rows if k[1] in ((7, 1), (5, 2, 1)) and k[2] == "C lower"] + [-1]))
