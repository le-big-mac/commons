# Theorem 1 and Lemma R on Z_105 by DIRECT computation (no reduction) on random and adversarial subsets of 11 to 24
# points.  Referee's own program.  usage: th1_c.py seed count
import sys, random, itertools
from collections import Counter
import th1_lib as L

ps = (3, 5, 7); S = ps
seed, count = int(sys.argv[1]), int(sys.argv[2])
rnd = random.Random(seed)
pts = L.all_points(ps)
lines = L.lines(ps)
alllines = [l for Ls in lines for l in Ls]
tm, ntrees = L.trees_minus(ps)
treesets = set(tm)
treelist = sorted(tm, key=sorted)

def line_through(i, z):
    return frozenset(z[:i] + (x,) + z[i + 1:] for x in range(ps[i]))

def gen(kind):
    if kind == "random":
        return set(rnd.sample(pts, rnd.randint(11, 20)))
    if kind == "lines":
        O = set()
        for _ in range(rnd.randint(3, 5)):
            O |= rnd.choice(alllines)
        return O
    if kind == "lines-chained":
        O = set(rnd.choice(alllines))
        for _ in range(rnd.randint(2, 4)):
            z = rnd.choice(sorted(O)); O |= line_through(rnd.randrange(3), z)
        return O
    if kind == "lines+-":
        O = gen("lines-chained")
        for _ in range(rnd.randint(0, 2)):
            O.discard(rnd.choice(sorted(O)))
        for _ in range(rnd.randint(0, 2)):
            O.add(rnd.choice(pts))
        return O
    if kind == "support":
        a = Counter()
        cur = [rnd.choice(pts)]
        for _ in range(rnd.randint(3, 6)):
            z = rnd.choice(cur) if rnd.random() < 0.8 else rnd.choice(pts)
            c = rnd.choice([1, -1, 1, -1, 2, -2])
            for y in line_through(rnd.randrange(3), z):
                a[y] += c
            cur = sorted(a)
        return set(y for y, v in a.items() if v != 0)
    T = set(rnd.choice(treelist))
    if kind == "tree-N":
        return T
    if kind == "tree-N+pt":
        T.add(rnd.choice(pts)); return T
    if kind == "tree-N-pt":
        T.discard(rnd.choice(sorted(T))); return T
    if kind == "tree-N+line":
        z = rnd.choice(sorted(T)) if rnd.random() < 0.7 else rnd.choice(pts)
        return T | line_through(rnd.randrange(3), z)
    if kind == "tree-N moved point":
        z = rnd.choice(sorted(T)); T.discard(z)
        i = rnd.randrange(3); z2 = list(z); z2[i] = (z2[i] + 1 + rnd.randrange(ps[i] - 1)) % ps[i]
        T.add(tuple(z2)); return T
    if kind == "three lines apart":
        return set().union(*[rnd.choice(lines[i]) for i in range(3)])
    if kind == "box":
        A = rnd.sample(range(3), rnd.randint(1, 3)); B = rnd.sample(range(5), rnd.randint(1, 4)); C = rnd.sample(range(7), rnd.randint(1, 5))
        O = set(itertools.product(A, B, C))
        if rnd.random() < 0.5:
            O |= line_through(rnd.randrange(3), rnd.choice(sorted(O)))
        return O
kinds = ["random", "lines", "lines-chained", "lines+-", "support", "tree-N", "tree-N+pt", "tree-N-pt", "tree-N+line", "tree-N moved point", "three lines apart", "box"]
st = Counter(); full = Counter(); eq = Counter(); fails = 0; excess = Counter(); seen = set()
for trial in range(count):
    kind = kinds[trial % len(kinds)]
    O = gen(kind)
    if not O or len(O) > 24:
        continue
    fo = frozenset(O)
    r = L.rank(O, ps)
    A = L.A_by_ranks(O, ps, r)
    st[kind] += 1; seen.add(fo)
    if r < 1 + sum(p - 2 for p in A):
        fails += 1; print("LEMMA R FAILS", sorted(O))
    iseq = (A == S and r == 10)
    if A == S:
        full[kind] += 1
        if not iseq:
            excess[r - 10] += 1
    if iseq:
        eq[kind] += 1
    if iseq != (fo in treesets):
        fails += 1; print("THEOREM 1 FAILS", kind, sorted(O), r, A, fo in treesets)
print(f"Z_105, seed {seed}: {sum(st.values())} sets of at most 24 points ({len(seen)} different), by kind {dict(st)}")
print(f"  A(O) = all primes: {dict(full)}")
print(f"  equality sets (A = all, rank 10): {dict(eq)}; every one is a tree minus multiple points and no other tested set is: failures {fails}")
print(f"  rank excess among the other sets with A(O) = all primes: {dict(sorted(excess.items()))}")
