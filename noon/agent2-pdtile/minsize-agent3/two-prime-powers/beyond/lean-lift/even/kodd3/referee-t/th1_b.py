# Theorem 1 on Z_105 = Z_3 x Z_5 x Z_7: ALL subsets, by a proved reduction.  Referee's own program.
#
# Reduction (from the chain in the proof of Lemma R, first text, section 3, with p = 7; O_x the slices, u_x = rk_15(O_x),
# M the intersection of the spans U_x, m = dim M, O' the union of the slices):
#   rk_105(O) = sum u_x - m >= rk_15(O') + 5 m >= 5 + 1 + sum over A(O') of (q-2) >= 10 when A(O) = {3,5,7}.
# If rk_105(O) = 10 and A(O) = {3,5,7}:  m = 1;  A(O') = {3,5} and rk_15(O') = 5 (so O' is one of the equality sets of
# Z_15, found here again by brute force);  sum u_x = 11, every slice nonempty (7 in A(O) gives a relation with every
# slice value nonzero).  Seven numbers >= 1 with sum 11: at least three are 1; a slice of rank 1 is one point y (all pairs
# of points have rank 2: checked below), its span Q theta^y contains M, so M = Q theta^y: all slices of rank 1 are the
# same point y_0, and theta^(y_0) lies in every U_x.  rk and A(.) do not change under a permutation of the Z_7 coordinate
# (K_g = { a : all slice values equal }), nor does the set of trees; so candidates are multisets of slices:
#   (7 - k) times {y_0}, and k <= 4 subsets Y of O' with u(Y) >= 2, theta^(y_0) in span(Y), sum of (u(Y) - 1) = 4,
#   union = O'.
# Every candidate gets rk_105 and A(O) computed exactly (th1_lib: rank modulo 2^61 - 1 with the Hadamard bound).
import sys, itertools, random
from math import factorial
from collections import Counter
import th1_lib as L

ps = (3, 5, 7); ps15 = (3, 5)
pts15 = L.all_points(ps15)
bit = {pt: 1 << i for i, pt in enumerate(pts15)}

# 1. the equality sets of Z_15, by brute force over all subsets
E15 = []
for mask in range(1, 1 << 15):
    O = [pt for pt in pts15 if mask & bit[pt]]
    if len(O) < 5:
        continue                      # rank <= size < 5... size 5 with rank 5 has no relation; kept out below anyway
    r = L.rank(O, ps15)
    if r != 5:
        continue
    if L.A_by_ranks(O, ps15, r) == (3, 5):
        E15.append(frozenset(O))
print(f"Z_15: {len(E15)} subsets with A = {{3,5}} and rank 5 (brute force over all subsets), sizes {dict(Counter(len(O) for O in E15))}")
assert all(L.rank([a, b], ps15) == 2 for a, b in itertools.combinations(pts15, 2))
print("  every pair of points of Z_15 has rank 2: True")

def mask15(Y):
    m = 0
    for pt in Y:
        m |= bit[pt]
    return m

cands = {}          # canonical sorted tuple of 7 slice masks -> (rank, A)
ncand_raw = 0
for Op in E15:
    Opl = sorted(Op)
    subs = []
    for k in range(1, len(Opl) + 1):
        for Y in itertools.combinations(Opl, k):
            subs.append(frozenset(Y))
    for y0 in Opl:
        opts = {1: [], 2: [], 3: [], 4: []}
        for Y in subs:
            u = L.rank(Y, ps15)
            if u < 2 or u > 5:
                continue
            if L.rank(Y | {y0}, ps15) != u:
                continue
            opts[u - 1].append(Y)
        full = mask15(Op)
        m0 = bit[y0]
        def emit(chosen):
            global ncand_raw
            un = m0
            for Y in chosen:
                un |= mask15(Y)
            if un != full:
                return
            ncand_raw += 1
            key = tuple(sorted([m0] * (7 - len(chosen)) + [mask15(Y) for Y in chosen]))
            cands.setdefault(key, None)
        for part in [(4,), (3, 1), (2, 2), (2, 1, 1), (1, 1, 1, 1)]:
            # multisets: for equal excesses use combinations with replacement
            groups = Counter(part)
            lists = []
            for e, mult in sorted(groups.items()):
                lists.append(list(itertools.combinations_with_replacement(opts[e], mult)))
            for combo in itertools.product(*lists):
                chosen = [Y for grp in combo for Y in grp]
                emit(chosen)
print(f"candidates (classes under permutations of the Z_7 coordinate; multisets of 7 slices): {len(cands)} (raw emissions {ncand_raw})")
sys.stdout.flush()

def build(key):
    O = []
    for c, m in enumerate(key):
        for pt in pts15:
            if m & bit[pt]:
                O.append(pt + (c,))
    return O

S = (3, 5, 7)
eq_classes = set()
rk_hist = Counter(); A_hist = Counter()
bad_reduction = 0
size_hist = Counter()
for key in cands:
    O = build(key)
    r = L.rank(O, ps)
    A = L.A_by_ranks(O, ps, r)
    cands[key] = (r, A)
    rk_hist[r] += 1; A_hist[A] += 1
    if r != 10 or 7 not in A:
        bad_reduction += 1
    if r < 1 + sum(p - 2 for p in A):
        print("LEMMA R FAILS at", O)
    if r == 10 and A == S:
        eq_classes.add(key)
        size_hist[len(O)] += 1
def nsets(key):
    n = factorial(7)
    for mult in Counter(key).values():
        n //= factorial(mult)
    return n
print(f"  ranks of the candidates {dict(rk_hist)}; A(O) of the candidates {dict(A_hist)}; candidates whose rank is not 10 or with 7 not in A(O) (the reduction predicts none): {bad_reduction}")
print(f"  classes with A(O) = {{3,5,7}} and rank 10: {len(eq_classes)}, by size {dict(sorted(size_hist.items()))}; as sets (arrangements of the slices): {sum(nsets(k) for k in eq_classes)}")
sys.stdout.flush()

# 2. the trees of lines minus multiple points of Z_105, from the definition
tm, ntrees = L.trees_minus(ps)
def canon(O):
    sl = [0] * 7
    for (a, b, c) in O:
        sl[c] |= bit[(a, b)]
    return tuple(sorted(sl))
tree_classes = set(canon(O) for O in tm)
print(f"trees of lines on Z_105: {ntrees}; different sets T minus N: {len(tm)}, by size {dict(sorted(Counter(len(O) for O in tm).items()))}; with more than one description (T, N): {sum(1 for v in tm.values() if len(v) > 1)}; classes under permutations of the Z_7 coordinate: {len(tree_classes)}")
print(f"  the classes of least rank with A = all primes are EXACTLY the classes of trees minus multiple points: {eq_classes == tree_classes}")
if eq_classes != tree_classes:
    d1 = sorted(eq_classes - tree_classes); d2 = sorted(tree_classes - eq_classes)
    print(f"   least rank, not a tree: {len(d1)} classes, e.g.", [sorted(build(k)) for k in d1[:3]])
    print(f"   tree, not found of least rank: {len(d2)} classes, e.g.", [sorted(build(k)) for k in d2[:3]])
print(f"  number of sets: least rank {sum(nsets(k) for k in eq_classes)}, trees minus multiple points {len(tm)}")
sys.stdout.flush()

# 3. the "if" part directly, for every T minus N: rank 10, A = all, dimension of the relations 3 - #N, and every relation
#    is a_u = sum u_p 1_(l_p) with C_z(u) = 0 on N
bad_if = 0; bad_rel = 0; nrel = 0
for O, descr in tm.items():
    r = L.rank(O, ps)
    A = L.A_by_ranks(O, ps, r)
    ls, N = descr[0]
    if r != 10 or A != S or len(O) - r != 3 - len(N):
        bad_if += 1
    ker = L.kernel_fraction(sorted(O), ps)
    if len(ker) != 3 - len(N):
        bad_rel += 1
    T = set().union(*ls)
    for a in ker:
        nrel += 1
        val = lambda z: a.get(z, 0)
        u = []
        for l in ls:
            simple = [z for z in l if sum(1 for l2 in ls if z in l2) == 1]
            vals = set(val(z) for z in simple)
            if len(vals) != 1:
                bad_rel += 1; u.append(0)
            else:
                u.append(vals.pop())
        for z in T:
            if val(z) != sum(u[i] for i, l in enumerate(ls) if z in l):
                bad_rel += 1; break
print(f"  'if' part, all {len(tm)} sets T minus N: rank 10, A = all, relations of dimension 3 - #N: failures {bad_if}; {nrel} basis relations (in fractions) checked to be a_u with C_z(u) = 0 on N: failures {bad_rel}")

# 4. the invariance used: random permutations of the slices of random candidates, direct recomputation
rnd = random.Random(5)
keys = list(cands)
badinv = 0; ninv = 0
for key in rnd.sample(keys, min(300, len(keys))):
    perm = list(key); rnd.shuffle(perm)
    O = build(tuple(perm))
    r = L.rank(O, ps); A = L.A_by_ranks(O, ps, r)
    ninv += 1
    if (r, A) != cands[key]:
        badinv += 1
print(f"  invariance under permutations of the Z_7 coordinate: {ninv} random candidates with their slices shuffled, rank or A(O) changed in {badinv}")
