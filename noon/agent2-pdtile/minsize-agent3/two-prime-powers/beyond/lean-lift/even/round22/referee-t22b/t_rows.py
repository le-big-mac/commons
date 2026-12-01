# Referee's test of Lemmas L193, L175, L157 on multisets of twenty-two elements with first split (19,3), (17,5), (15,7).
# usage: t_rows.py ROW SEED SECONDS      ROW = 193, 175 or 157
# Every multiset: exact bad sets of the two classes at every divisor; the number of pairs (eta, kappa) bad at one common
# d with v_3(d) > j_0 and sums not adding up to 0 (= |III(B) \ F_0| by Lemma T and (Q)); asserted: the clauses the proofs
# use of each class, count <= the number of the CASE of the proof <= the lemma's number; also the referee's sharper case
# numbers (E).  The best multisets of each case are then counted from the definition (all 4194304 signings).
import sys, random, time, json
import numpy as np
from refcount import *
from rowlib import *

ROW = int(sys.argv[1]); SEED = int(sys.argv[2]); SECONDS = float(sys.argv[3])
random.seed(SEED)
BIG = {193: 19, 175: 17, 157: 15}[ROW]
SMALL = 22 - BIG
LEMMA = {193: 114692, 175: 100960, 157: 97296}[ROW]
SECOND = {193: None, 175: None, 157: 88888}[ROW]
B15 = [12090, 6930, 8010, 12015, 9156, 8442, 9730, 1008, 8250, 4914, 8160, 9240, 10010, 14805, 12375]
B17 = [241605, 88011, 24585, 68565, 248460, 112710, 65065, 159450, 53592, 133595, 43428, 91845, 249249, 192045, 189615,
       223650, 111825]
AUTH = {193: (315, [36, 63, 63, 81, 90, 99, 126, 135, 153, 162, 180, 198, 204, 252, 270, 297, 297, 306, 309], [52, 157, 262]),
        175: (315, [45, 63, 72, 81, 84, 90, 126, 135, 153, 162, 207, 225, 234, 252, 294, 306, 306], [52, 157, 262, 262, 262]),
        157: (315, [0, 9, 39, 90, 117, 126, 171, 198, 216, 225, 249, 270, 288, 297, 306], [52, 157, 262, 262, 262, 262, 262])}

fails = []
best_case = {}      # case name -> (count, text number, mine, n, C, K)
ncount = 0
overall = (-1,)
cache = {}
clscache = {}
smallcache = {}


def crt(n, r3, rm):
    a = v3(n); m = n // 3 ** a
    for x in range(r3 % 3 ** a, n, 3 ** a):
        if x % m == rm % m:
            return x


def evaluate(C, K, n, tag=""):
    """returns the pairs count, after all assertions"""
    global ncount, overall
    B = list(C) + list(K)
    j0, sizes, parts = split(B, n)
    if sizes != (BIG, SMALL) or sorted(parts[0]) != list(range(BIG)):
        return None
    key = (n, tuple(sorted(C)), tuple(sorted(K)))
    if key in cache:
        return cache[key]
    kc = (n, tuple(C)); kk = (n, tuple(K))
    if kc not in clscache:
        if len(clscache) > 10: clscache.clear()
        clscache[kc] = Cls(C, n)
    if kk not in smallcache:
        if len(smallcache) > 3000: smallcache.clear()
        smallcache[kk] = Cls(K, n)
    cc = clscache[kc]; ck = smallcache[kk]
    F = class_asserts(cc, BIG)
    F += five_asserts(ck) if SMALL == 5 else seven_asserts(ck) if SMALL == 7 else []
    if SMALL == 3:
        if ck.N.any() or int(ck.bad.sum()) > 2 or (np.abs(ck.sums[ck.bad]) != 3).any(): F.append("three elements")
        if ck.bad.any() and ck.sizes != (1, 1, 1): F.append("three bad but not (1,1,1)")
        if ck.III.any(): F.append("III of three")
    cnt = pairs_count(cc, ck, j0)
    name, txt, mine = case_number(cc, ck)
    if cnt > txt: F.append("COUNT %d ABOVE THE CASE NUMBER %d (%s)" % (cnt, txt, name))
    if cnt > LEMMA: F.append("COUNT %d ABOVE THE LEMMA" % cnt)
    if txt > LEMMA: F.append("case number %d above the lemma (%s)" % (txt, name))
    if cnt > mine: F.append("count %d above the REFEREE's number %d (%s)" % (cnt, mine, name))
    if F:
        fails.append((F, n, list(C), list(K), cc.sizes, ck.sizes, cc.j, ck.j))
    ncount += 1
    full = name + " | C " + str(cc.sizes)
    if cnt > best_case.get(name, (-1,))[0]:
        best_case[name] = (cnt, txt, mine, n, list(C), list(K), str(cc.sizes), cc.j, ck.j, tag)
    if cnt > overall[0]:
        overall = (cnt, name, n, list(C), list(K), tag)
    cache[key] = cnt
    if len(cache) > 200000: cache.clear()
    return cnt


def move(C, K, n):
    C2, K2 = list(C), list(K)
    f = factor(n)
    p = random.choice(list(f)); i = random.randint(1, f[p]); s = random.randint(1, p - 1)
    delta = (n // p ** i) * s
    t = random.randrange(22)
    if random.random() < 0.5: t = BIG + random.randrange(SMALL)
    if t < BIG: C2[t] = (C2[t] + delta) % n
    else: K2[t - BIG] = (K2[t - BIG] + delta) % n
    return C2, K2


def climb(C, K, n, steps, tag):
    cur = evaluate(C, K, n, tag)
    if cur is None: return
    for _ in range(steps):
        if time.time() - T0 > SECONDS: return
        C2, K2 = move(C, K, n)
        v = evaluate(C2, K2, n, tag + "+climb")
        if v is not None and v >= cur:
            C, K, cur = C2, K2, v


def tree3(r, a, lo, force=None):
    """3-adic residues (mod 3^a) of r elements in one class modulo 3^lo; a random tree below; force = list of
    (level, sizes) for the first split of this class"""
    out = [0] * r
    def rec(idx, level, forced):
        if level > a or len(idx) == 1: return
        if forced is not None:
            L, sizes = forced
        else:
            if random.random() < 0.35: return rec(idx, level + 1, None)
            L = level
            k = random.choice((2, 3, 3)) if len(idx) >= 3 else 2
            cuts = sorted(random.sample(range(1, len(idx)), k - 1))
            sizes = [y - x for x, y in zip([0] + cuts, cuts + [len(idx)])]
        if L > a: return
        random.shuffle(idx)
        digs = random.sample(range(3), len(sizes)); pos = 0
        for sz, dg in zip(sizes, digs):
            part = idx[pos:pos + sz]; pos += sz
            for t in part: out[t] += dg * 3 ** (L - 1)
            rec(part, L + 1, None)
    rec(list(range(r)), lo + 1, force)
    return out


def residues(r, m, kind):
    if m == 1 or kind == "flat": return [0] * r
    if kind == "pal":
        pal = random.sample(range(m), min(m, random.choice((2, 2, 3))))
        return [random.choice(pal) for _ in range(r)]
    if kind == "struct":
        # at each prime of m one large class and p-1 smaller ones (the single structure and its neighbours)
        res = [0] * r
        out = []
        ps = sorted(factor(m))
        per = {}
        for p in ps:
            v = [0] * r
            idx = random.sample(range(r), min(r, random.choice((p - 1, p - 1, p, p + 1))))
            for q, t in enumerate(idx): v[t] = (q % (p - 1)) + 1 if random.random() < 0.9 else 0
            per[p] = v
        for t in range(r):
            for y in range(m):
                if all(y % p == per[p][t] for p in ps): out.append(y); break
        return out
    return [random.randrange(m) for _ in range(r)]


def build(n, forceC=None, forceK=None, kindC=None, kindK=None):
    a = v3(n); m = n // 3 ** a
    rc = tree3(BIG, a, 1, forceC); rk = tree3(SMALL, a, 1, forceK)
    kinds = ("flat", "pal", "struct", "rand")
    mc = residues(BIG, m, kindC or random.choice(kinds)); mk = residues(SMALL, m, kindK or random.choice(kinds))
    C = [crt(n, 0 + x, y) for x, y in zip(rc, mc)]
    K = [crt(n, 1 + x, y) for x, y in zip(rk, mk)]
    return C, K


T0 = time.time()
# 1. the author's built multiset (its named_l22.out), counted by my counter
n, C, K = AUTH[ROW]
print("the author's built multiset on Z_%d: pairs" % n, evaluate(C, K, n, "author"), flush=True)
# 2. main structures with extras: C = 9*C' + 1 on Z_945 (C' an extremal multiset reduced modulo 105), K = 9*K'
if ROW in (157, 175):
    Cp = B15 if ROW == 157 else B17
    C = [(9 * (c % 105) + 1) % 945 for c in Cp]
    if ROW == 157:
        seeds = [[0, 3 * 7 + 0, 0, 0, 0, 0, 0]]
        # K': (5,1,1) at 3, (3,1,1,1,1) at 5, (1^7) at 7
        r3 = [0, 0, 0, 0, 0, 1, 2]
        for trial in range(40):
            if time.time() - T0 > SECONDS * 0.25: break
            r5 = [0, 0, 0, 1, 2, 3, 4]; random.shuffle(r5)
            r7 = list(range(7)) if trial % 2 == 0 else [0] * 7
            Kp = [next(x for x in range(105) if x % 3 == r3[t] and x % 5 == r5[t] and x % 7 == r7[t]) for t in range(7)]
            Kk = [(9 * x) % 945 for x in Kp]
            climb(C, Kk, 945, 30, "main+NN")
    else:
        r3 = [0, 0, 0, 1, 2]
        for trial in range(40):
            if time.time() - T0 > SECONDS * 0.25: break
            r5 = [0, 1, 2, 3, 4]; random.shuffle(r5)
            r7 = [0] * 5
            Kp = [next(x for x in range(105) if x % 3 == r3[t] and x % 5 == r5[t] and x % 7 == r7[t]) for t in range(5)]
            Kk = [(9 * x) % 945 for x in Kp]
            climb(C, Kk, 945, 30, "main+NN")
    print("main structures with N-with-N pairs: best so far", overall[:2], "seconds", round(time.time() - T0, 1), flush=True)
# 3. the top CASE of each proof: a flat class C that is not of the main 3-split, split levels equal (and unequal)
MODS = [315, 945, 405, 1215, 567, 243, 729, 135, 189, 2835]
topsplits = {19: [(15, 3, 1), (13, 5, 1), (13, 3, 3), (11, 7, 1), (9, 9, 1), (11, 5, 3), (9, 7, 3), (9, 5, 5), (7, 7, 5), (17, 2), (16, 3), (14, 5), (15, 2, 2), (12, 4, 3)],
             17: [(13, 3, 1), (11, 5, 1), (11, 3, 3), (9, 7, 1), (9, 5, 3), (7, 7, 3), (7, 5, 5), (15, 2), (12, 5), (14, 3), (13, 2, 2), (10, 4, 3)],
             15: [(11, 3, 1), (9, 5, 1), (7, 7, 1), (9, 3, 3), (7, 5, 3), (5, 5, 5), (13, 2), (10, 5), (12, 3), (11, 2, 2), (8, 4, 3)]}[BIG]
smallsplits = {3: [(1, 1, 1)], 5: [(3, 1, 1), (3, 2)], 7: [(5, 1, 1), (3, 3, 1), (5, 2), (4, 3), (3, 2, 2)]}[SMALL]
for n in (315, 945, 405, 243):
    a = v3(n)
    for sC in topsplits:
        for sK in smallsplits:
            for (LC, LK) in ((2, 2), (2, 3), (3, 2)):
                if max(LC, LK) > a: continue
                for kind in ("flat", "pal"):
                    if time.time() - T0 > SECONDS * 0.65: break
                    C, K = build(n, (LC, list(sC)), (LK, list(sK)), kind, "flat")
                    climb(C, K, n, 6, "topcase")
print("top cases built:", ncount, "multisets so far; best", overall[:2], "seconds", round(time.time() - T0, 1), flush=True)
# 4. random trees and palettes, each followed by a short climb
while time.time() - T0 < SECONDS:
    n = random.choice(MODS)
    r = random.random()
    if r < 0.4:
        C, K = build(n)
    elif r < 0.7:
        C, K = build(n, (random.choice((2, 3)), list(random.choice(topsplits))), (random.choice((2, 3)), list(random.choice(smallsplits))))
    else:
        C, K = build(n, (random.choice((2, 3)), [BIG - 2, 1, 1]), (random.choice((2, 3)), list(random.choice(smallsplits))))
    climb(C, K, n, 12, "random")
print("ROW", ROW, "seed", SEED, ":", ncount, "multisets in", round(time.time() - T0), "seconds; assertion failures:", len(fails))
for f in fails[:10]: print("  FAIL", f)
print("largest |III \\ F_0| by pairs:", overall)
print("by case (count met / the text's case number / the referee's sharper number):")
for name in sorted(best_case, key=lambda k: -best_case[k][0]):
    c = best_case[name]
    print("  %-34s %6d / %6d / %6d   Z_%d C%s jC=%s jK=%s %s" % (name, c[0], c[1], c[2], c[3], c[6], c[7], c[8], c[9]))
json.dump({k: v for k, v in best_case.items()}, open("best-%d-%d.json" % (ROW, SEED), "w"))
