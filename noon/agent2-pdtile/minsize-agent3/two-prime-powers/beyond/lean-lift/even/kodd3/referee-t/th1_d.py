# Theorem 1 by a sharper proved reduction, for two, three and FOUR primes.  Referee's own program.
# usage: th1_d.py p1 p2 ... pn        (increasing primes; the last one, p, is the direction of the slices)
#
# Let S' = S minus p, g' = g/p, R' = 1 + sum over S' of (q-2).  Suppose p > R' - 1.  From the chain of Lemma R's proof,
# for O in Z_g with A(O) = S and the least rank:  m = 1;  O' (the union of the slices) is an equality set of Z_g';
# every slice is nonempty and sum of (u_x - 1) = rk(O') - 1 = R' - 1 < p, so some slice has u_x = 1: one point y_0;
# M = Q theta^(y_0) lies in every U_x, so the slices of rank 1 are all {y_0}.  For the other slices Y_i put
# B_i = Y_i minus y_0 and e(B) = rk(B + y_0) - 1 = u(Y_i) - 1.  The spaces U_(Y_i)/M add up to (sum U_x)/M of dimension
# rk(O') - 1 = sum e(B_i): a direct sum, so the B_i are pairwise disjoint: a partition of O' minus y_0 with
# sum e(B_i) = rk(O') - 1 ("tight"), and Y_i = B_i + y_0, or B_i when theta^(y_0) is in span(B_i).  Conversely every such
# family of slices has m = 1 and rk_g = R' + p - 2 (step (i) of Lemma R).  So the equality sets of Z_g are exactly the
# sets built in this way that have A(O) = S; all of them are listed here, and rk_g and A(O) are computed exactly
# (th1_lib).  A tight partition has every initial union tight against the rest, which is what the search prunes with.
# For n <= 3 the sets O' are ALL equality sets of Z_g' (found by this program's previous level, and for Z_15, Z_21 by
# brute force in th1_a.py); for n = 4 they are one representative of each class of the equality sets of Z_105 under the
# permutations of the three coordinates (rk, A(.) and trees are invariant under a permutation of any coordinate).
import sys, itertools, random
from collections import Counter
from math import factorial
import th1_lib as L

sys.setrecursionlimit(100000)

def rank_tables(others, y0, ps):
    n = len(others)
    vec = [[x % L.P for x in L.tv(pt, ps)] for pt in others]
    def rec(i, basis, mask, table):
        if i == n:
            table[mask] = len(basis); return
        rec(i + 1, basis, mask, table)
        v = L.reduce_modp(vec[i], basis)
        for j, x in enumerate(v):
            if x:
                inv = pow(x, L.P - 2, L.P)
                rec(i + 1, basis + [(j, [(y * inv) % L.P for y in v])], mask | (1 << i), table)
                return
        rec(i + 1, basis, mask | (1 << i), table)
    v0 = [x % L.P for x in L.tv(y0, ps)]
    j0 = next(j for j, x in enumerate(v0) if x)
    inv = pow(v0[j0], L.P - 2, L.P)
    R = [0] * (1 << n); R0 = [0] * (1 << n)
    rec(0, [(j0, [(y * inv) % L.P for y in v0])], 0, R)
    rec(0, [], 0, R0)
    return R, R0

def tight_partitions(n, R):
    full = (1 << n) - 1
    target = R[full] - 1
    out = []
    def rec(rest, sum_e, blocks):
        if rest == 0:
            assert sum_e == target
            out.append(tuple(blocks)); return
        low = rest & -rest
        r2 = rest ^ low
        sub = r2
        while True:
            B = sub | low
            nr = rest ^ B
            if sum_e + (R[B] - 1) + (R[nr] - 1) == target:
                rec(nr, sum_e + R[B] - 1, blocks + [B])
            if sub == 0:
                break
            sub = (sub - 1) & r2
    rec(full, 0, [])
    return out

def candidates(Oprime, ps_small, p):
    res = set()
    Ol = sorted(Oprime)
    for y0 in Ol:
        others = [z for z in Ol if z != y0]
        R, R0 = rank_tables(others, y0, ps_small)
        assert R[(1 << len(others)) - 1] - 1 < p
        for blocks in tight_partitions(len(others), R):
            k = len(blocks)
            assert k < p
            opts = []
            for B in blocks:
                Bset = tuple(others[i] for i in range(len(others)) if B >> i & 1)
                o = [tuple(sorted(Bset + (y0,)))]
                if R0[B] == R[B]:
                    o.append(tuple(sorted(Bset)))
                opts.append(o)
            for combo in itertools.product(*opts):
                res.add(tuple(sorted(list(combo) + [(y0,)] * (p - k))))
    return res

def build(key):
    return [pt + (c,) for c, Y in enumerate(key) for pt in Y]

def nsets(key):
    n = factorial(len(key))
    for mult in Counter(key).values():
        n //= factorial(mult)
    return n

def is_tree_minus(O, ps):
    """decides from the definition whether O = T minus N, T a tree of lines, N a set of multiple points of T.
    Only pruning: a line of T has at most n - 1 multiple points (two lines of different directions share at most one
    point), so it keeps at least p - (n - 1) of its points in O."""
    O = set(O); n = len(ps)
    cand = []
    for i, p in enumerate(ps):
        need = p - (n - 1)
        if need <= 0:
            keys = list(itertools.product(*[range(q) for j, q in enumerate(ps) if j != i]))
        else:
            cnt = Counter(pt[:i] + pt[i + 1:] for pt in O)
            keys = [t for t, c in cnt.items() if c >= need]
        cand.append([frozenset(t[:i] + (x,) + t[i:] for x in range(p)) for t in keys])
    for ls in itertools.product(*cand):
        T = set().union(*ls)
        if not O <= T:
            continue
        if not L.connected(ls):
            continue
        if all(sum(1 for l in ls if z in l) >= 2 for z in T - O):
            return True
    return False

def expand(classes):
    """all arrangements of the slices of the classes, as frozensets of points"""
    out = set()
    for key in classes:
        for perm in set(itertools.permutations(key)):
            out.add(frozenset(build(perm)))
    return out

def level(ps, Oprimes, note):
    """Oprimes: the sets O' to use.  Returns the classes (under permutations of the last coordinate) of equality sets."""
    p = ps[-1]; small = ps[:-1]
    least = 1 + sum(q - 2 for q in ps)
    cands = set()
    for Op in Oprimes:
        cands |= candidates(Op, small, p)
    eq = set()
    rk_hist = Counter(); A_hist = Counter(); size_hist = Counter()
    notree_eq = []; tree_noneq = []
    for key in cands:
        O = build(key)
        r = L.rank(O, ps)
        A = L.A_by_ranks(O, ps, r)
        rk_hist[r] += 1; A_hist[A] += 1
        if r < 1 + sum(q - 2 for q in A):
            print("LEMMA R FAILS at", sorted(O))
        tree = is_tree_minus(O, ps)
        iseq = (r == least and A == ps)
        if iseq:
            eq.add(key); size_hist[len(O)] += 1
            if not tree:
                notree_eq.append(sorted(O))
        elif tree:
            tree_noneq.append(sorted(O))
    g = 1
    for q in ps:
        g *= q
    print(f"Z_{g} (primes {ps}), slices in the direction {p}; O' ranges over {len(Oprimes)} sets ({note})")
    print(f"  candidates (classes under permutations of the Z_{p} coordinate): {len(cands)}; their ranks {dict(rk_hist)} (the reduction predicts {least} for all); their A(O) {dict(A_hist)}")
    print(f"  classes with A(O) = all primes and the least rank {least}: {len(eq)}, by size {dict(sorted(size_hist.items()))}; as sets: {sum(nsets(k) for k in eq)}")
    print(f"  of these, NOT a tree of lines minus multiple points (recogniser from the definition): {len(notree_eq)}; candidates that are such a tree but not an equality set: {len(tree_noneq)}")
    for O in notree_eq[:3]:
        print("   EQUALITY SET THAT IS NOT A TREE:", O)
    for O in tree_noneq[:3]:
        print("   TREE THAT IS NOT AN EQUALITY SET:", O)
    sys.stdout.flush()
    return eq

ps = tuple(int(a) for a in sys.argv[1:])
n = len(ps)
# level 1: the only equality set of Z_p is Z_p itself (a relation with nonzero common value is a nonzero constant)
E = {frozenset((x,) for x in range(ps[0]))}
for lv in range(2, n + 1):
    cur = ps[:lv]
    if lv <= 3:
        classes = level(cur, sorted(E, key=sorted), "all equality sets of the level below")
        if lv <= 3 and (lv < n or lv <= 3):
            # compare with all trees minus multiple points, built from the definition
            tm, ntrees = L.trees_minus(cur)
            Eset = expand(classes)
            print(f"  all trees of lines: {ntrees}; different sets T minus N: {len(tm)}; the equality sets are EXACTLY these: {Eset == set(tm)}")
            sys.stdout.flush()
            E = Eset
    else:
        # representatives of the equality sets of the level below under the permutations of each coordinate
        small = cur[:-1]
        gens = []
        for i, q in enumerate(small):
            for a in range(q - 1):
                gens.append((i, a))
        def act(O, gen):
            i, a = gen
            return frozenset(pt[:i] + ((a + 1 if pt[i] == a else a if pt[i] == a + 1 else pt[i]),) + pt[i + 1:] for pt in O)
        left = set(E); reps = []; orbit_sizes = []
        while left:
            r0 = min(left, key=sorted)
            orb = {r0}; stack = [r0]
            while stack:
                x = stack.pop()
                for gen in gens:
                    y = act(x, gen)
                    if y not in orb:
                        orb.add(y); stack.append(y)
            assert orb <= left
            left -= orb
            reps.append(r0); orbit_sizes.append(len(orb))
        print(f"the {len(E)} equality sets of the level below fall into {len(reps)} classes under permutations of the coordinates, of sizes {sorted(orbit_sizes)}")
        classes = level(cur, reps, "one representative of each class under permutations of the coordinates of the level below")
        # the 'if' part on random trees minus N, and the recogniser on them
        rnd = random.Random(7)
        lines = L.lines(cur)
        bad = 0; ntest = 0; kinds = Counter()
        for trial in range(400):
            order = list(range(lv)); rnd.shuffle(order)
            ls = [None] * lv
            first = order[0]
            ls[first] = rnd.choice(lines[first])
            union = set(ls[first])
            star = (trial % 4 == 0)       # every later line through a point of the first line (a star), else random
            for i in order[1:]:
                z = rnd.choice(sorted(ls[first] if star else union))
                ls[i] = frozenset(z[:i] + (x,) + z[i + 1:] for x in range(cur[i]))
                union |= ls[i]
            assert L.connected(ls)
            mult = [z for z in union if sum(1 for l in ls if z in l) >= 2]
            N = [z for z in mult if rnd.random() < (1.0 if trial % 8 == 0 else 0.5)]
            O = union - set(N)
            r = L.rank(O, cur); A = L.A_by_ranks(O, cur, r)
            ok = (r == 1 + sum(q - 2 for q in cur) and A == cur and len(O) - r == lv - len(N) and is_tree_minus(O, cur))
            ntest += 1; kinds[(len(mult), len(N))] += 1
            if not ok:
                bad += 1
                print("   'IF' PART FAILS at", sorted(O))
        print(f"  'if' part: {ntest} random trees minus random sets N of multiple points (by (number of multiple points, #N): {dict(sorted(kinds.items()))}): rank least, A = all, relations of dimension n - #N, recognised: failures {bad}")
