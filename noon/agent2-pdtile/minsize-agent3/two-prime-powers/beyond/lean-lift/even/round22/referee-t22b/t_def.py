# Random built multisets of twenty-two elements with first split (19,3), (17,5), (15,7), each counted FROM THE DEFINITION
# (all 4194304 signings, every divisor, integer vectors) and by pairs.  Asserted on every multiset: the two counts of
# |III(B) \ F_0| are equal; Lemma T for B ((R0); II in N(B)); |N'(B)| <= 8206; |III \ F_0| <= the number of its case
# <= the lemma's number; bad outside F_0 <= |III \ F_0| + |N'(B)| and <= the lemma's row.
# usage: t_def.py SEED SECONDS
import sys, random, time
import numpy as np
from refcount import *
from rowlib import *
SEED = int(sys.argv[1]); SECONDS = float(sys.argv[2]); random.seed(SEED)
LEM = {19: 114692, 17: 100960, 15: 97296}
MODS = [315, 945, 405, 243, 135, 189, 567, 1215]

def crt(n, r3, rm):
    a = v3(n); m = n // 3 ** a
    for x in range(r3 % 3 ** a, n, 3 ** a):
        if x % m == rm % m: return x

def tree3(r, a, force):
    out = [0] * r
    def rec(idx, level, forced):
        if level > a or len(idx) == 1: return
        if forced is not None: L, sizes = forced
        else:
            if random.random() < 0.35: return rec(idx, level + 1, None)
            L = level; k = random.choice((2, 3, 3)) if len(idx) >= 3 else 2
            cuts = sorted(random.sample(range(1, len(idx)), k - 1))
            sizes = [y - x for x, y in zip([0] + cuts, cuts + [len(idx)])]
        if L > a: return
        random.shuffle(idx); digs = random.sample(range(3), len(sizes)); pos = 0
        for sz, dg in zip(sizes, digs):
            part = idx[pos:pos + sz]; pos += sz
            for t in part: out[t] += dg * 3 ** (L - 1)
            rec(part, L + 1, None)
    rec(list(range(r)), 2, force)
    return out

def residues(r, m):
    if m == 1 or random.random() < 0.5: return [0] * r
    pal = random.sample(range(m), min(m, random.choice((2, 2, 3))))
    return [random.choice(pal) for _ in range(r)]

MAINK = {3: [(1, 1, 1)], 5: [(3, 1, 1), (3, 2)], 7: [(5, 1, 1), (3, 3, 1), (5, 2), (4, 3), (3, 2, 2)]}
T0 = time.time(); n_ok = 0; fails = []; pos = 0; best = {19: (-1,), 17: (-1,), 15: (-1,)}; topbad = (-1,)
while time.time() - T0 < SECONDS:
    BIG = random.choice((19, 17, 15)); SMALL = 22 - BIG
    n = random.choice(MODS); a = v3(n); m = n // 3 ** a
    lc, lk = random.choice((2, 2, 3)), random.choice((2, 2, 3))
    if max(lc, lk) > a: continue
    r = random.random()
    sC = [BIG - 2, 1, 1] if r < 0.5 else None
    if r >= 0.5 and random.random() < 0.6:
        x = random.choice((3, 5, 7)); y = random.choice((1, 2, 3))
        if BIG - x - y >= x: sC = [BIG - x - y, x, y]
    C = [crt(n, x, y) for x, y in zip(tree3(BIG, a, (lc, sC) if sC else None), residues(BIG, m))]
    K = [crt(n, 1 + x, y) for x, y in zip(tree3(SMALL, a, (lk, list(random.choice(MAINK[SMALL])))), residues(SMALL, m))]
    B = C + K
    j0, sizes, parts = split(B, n)
    if sizes != (BIG, SMALL): continue
    cc, ck = Cls(C, n), Cls(K, n)
    pc = pairs_count(cc, ck, j0)
    name, txt, mine = case_number(cc, ck)
    f = full_count(B, n)
    ok = (f["III_out"] == pc and f["lemT"] and f["R0"] and f["II_in_N"] and f["Np"] <= 8206 and pc <= mine and pc <= txt <= LEM[BIG]
          and f["bad_out"] <= f["III_out"] + f["Np"] and f["bad_out"] <= LEM[BIG] + 8206 and f["F0"] == 705432)
    if not ok: fails.append((n, C, K, pc, f, name, txt, mine))
    n_ok += 1; pos += pc > 0
    if pc > best[BIG][0]: best[BIG] = (pc, name, n, C, K)
    if f["bad"] > topbad[0]: topbad = (f["bad"], n, B)
print("seed", SEED, ":", n_ok, "multisets counted from the definition in", round(time.time() - T0), "seconds;", pos, "of them with a signing in III outside F_0; failures:", len(fails))
for x in fails[:5]: print("  FAIL", x)
for BIG in (19, 17, 15): print("  class of", BIG, ": largest |III \\ F_0|", best[BIG][:3])
print("  the largest number of bad signings among them:", topbad[0], "(836930 is the count to beat)")
