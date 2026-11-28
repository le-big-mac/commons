# Theorem 1, two further exact checks with the functions of th1_d.py (referee's own programs):
#  (i)  Z_385 = Z_5 x Z_7 x Z_11 (three primes, no 3): all equality sets by the reduction of th1_d.py over ALL 70
#       equality sets of Z_35, compared (as classes under permutations of the Z_11 coordinate, and as numbers of sets)
#       with all trees of lines minus multiple points built from the definition.
#  (ii) Z_1155: the NUMBER of equality sets (from the reduction: for each of the 14 classes of O', the size of the
#       class times the number of equality sets over its representative) against the number of different sets T minus N
#       over ALL trees of lines of Z_1155 (every tree is built from its 11-line by adding the other three lines in some
#       order, each through a point of the union so far; duplicates removed).  th1_d.py showed that every equality set
#       is a tree minus multiple points; equal numbers then give equality of the two families.
import sys, itertools
from collections import Counter
import th1_lib as L
src = open(__file__.replace("th1_e.py", "th1_d.py")).read()
exec(src[:src.index("ps = tuple(int(a) for a in sys.argv[1:])")])     # the functions of th1_d.py, not its main part

which = sys.argv[1]
if which == "385":
    ps = (5, 7, 11)
    E5 = {frozenset((x,) for x in range(5))}
    c35 = level((5, 7), sorted(E5, key=sorted), "all equality sets of the level below")
    E35 = expand(c35)
    tm35, nt35 = L.trees_minus((5, 7))
    print(f"  Z_35: equality sets {len(E35)}; trees minus multiple points {len(tm35)}; equal: {E35 == set(tm35)}")
    classes = level(ps, sorted(E35, key=sorted), "all equality sets of the level below")
    tm, ntrees = L.trees_minus(ps)
    def canon(O):
        sl = [[] for _ in range(11)]
        for pt in O:
            sl[pt[2]].append(pt[:2])
        return tuple(sorted(tuple(sorted(s)) for s in sl))
    tree_classes = set(canon(O) for O in tm)
    print(f"  all trees of lines on Z_385: {ntrees}; different sets T minus N: {len(tm)}; classes under permutations of the Z_11 coordinate: {len(tree_classes)}")
    print(f"  the equality classes are EXACTLY the classes of trees minus multiple points: {classes == tree_classes}; numbers of sets: {sum(nsets(k) for k in classes)} and {len(tm)}")
else:
    small = (3, 5, 7); cur = (3, 5, 7, 11)
    tm105, nt = L.trees_minus(small)
    E = set(tm105)                     # = the equality sets of Z_105 (th1_b.py, th1_d.py)
    gens = [(i, a) for i, q in enumerate(small) for a in range(q - 1)]
    def act(O, gen):
        i, a = gen
        return frozenset(pt[:i] + ((a + 1 if pt[i] == a else a if pt[i] == a + 1 else pt[i]),) + pt[i + 1:] for pt in O)
    left = set(E); total = 0; per = []
    least = 1 + sum(q - 2 for q in cur)
    while left:
        r0 = min(left, key=sorted)
        orb = {r0}; stack = [r0]
        while stack:
            x = stack.pop()
            for gen in gens:
                y = act(x, gen)
                if y not in orb:
                    orb.add(y); stack.append(y)
        left -= orb
        cands = candidates(r0, small, 11)
        n_eq = 0
        for key in cands:
            O = build(key)
            r = L.rank(O, cur); A = L.A_by_ranks(O, cur, r)
            if r == least and A == cur:
                n_eq += nsets(key)
        per.append((len(r0), len(orb), len(cands), n_eq))
        total += len(orb) * n_eq
    print("Z_1155: for each class of O' (size of O', number of sets O' in the class, candidate classes over the representative, equality sets over the representative):")
    print("  ", sorted(per))
    print(f"  number of equality sets of Z_1155 by the reduction: {total}")
    sys.stdout.flush()
    # all trees of Z_1155
    def idx(pt):
        return ((pt[0] * 5 + pt[1]) * 7 + pt[2]) * 11 + pt[3]
    def line(i, z):
        return frozenset(z[:i] + (x,) + z[i + 1:] for x in range(cur[i]))
    trees = set()
    for t in itertools.product(range(3), range(5), range(7)):
        l11 = line(3, t + (0,))
        for order in itertools.permutations([0, 1, 2]):
            for z1 in l11:
                la = line(order[0], z1)
                u1 = l11 | la
                for z2 in u1:
                    lb = line(order[1], z2)
                    u2 = u1 | lb
                    for z3 in u2:
                        lc = line(order[2], z3)
                        ls = [None, None, None, l11]
                        ls[order[0]] = la; ls[order[1]] = lb; ls[order[2]] = lc
                        trees.add(tuple(ls))
    sets = set(); multcount = Counter()
    for ls in trees:
        assert L.connected(ls)
        T = set().union(*ls)
        mult = [z for z in T if sum(1 for l in ls if z in l) >= 2]
        multcount[len(mult)] += 1
        base = 0
        for z in T:
            base |= 1 << idx(z)
        for k in range(len(mult) + 1):
            for N in itertools.combinations(mult, k):
                m = base
                for z in N:
                    m ^= 1 << idx(z)
                sets.add(m)
    print(f"  all trees of lines on Z_1155: {len(trees)} (by number of multiple points {dict(sorted(multcount.items()))}); different sets T minus N: {len(sets)}, by size {dict(sorted(Counter(bin(m).count('1') for m in sets).items()))}")
    print(f"  the two numbers are equal: {total == len(sets)}")
