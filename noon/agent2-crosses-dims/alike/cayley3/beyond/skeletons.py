"""cubic/beyond/skeletons.py HUBS : a COUNT before any search with more hub cosets: every "skeleton" of beyond/data-search.py for HUBS hub
cosets (the maps of the generators on the 4 x HUBS cosets, of the two kinds, transitive; see data-search.py's head) and the order
of the group P that they generate on the cosets.  No element of the dihedral group is chosen here and no graph is built: this
only says how many skeletons there are and how large their groups on the cosets are, so that a search can be planned.
The generator of skeletons is data-search.py's, letter for letter but for the number of cosets being read here."""
import itertools, sys, time
from sympy.combinatorics import Permutation, PermutationGroup
d = int(sys.argv[1]); k = 4 * d; leaf = lambda c, t: d + (c - 1) * d + t
def involutions(L):
    if not L: yield {}; return
    x = L[0]; rest = L[1:]
    for m in involutions(rest): m2 = dict(m); m2[x] = x; yield m2
    for i, z in enumerate(rest):
        for m in involutions(rest[:i] + rest[i + 1:]): m2 = dict(m); m2[x] = z; m2[z] = x; yield m2
def bijections(A, B):
    for p in itertools.permutations(B): yield dict(zip(A, p))
def skeletons(kind):
    S = 'abc' if kind == 'I' else 'abB'; INVS = {'a': 'a', 'b': 'b', 'c': 'c'} if kind == 'I' else {'a': 'a', 'b': 'B', 'B': 'b'}
    firsts = [(1, 2, 3)] if kind == 'I' else [(1, 2, 3), (2, 1, 3), (3, 1, 2)]
    for p0 in firsts:
        for rest in itertools.product(itertools.permutations((1, 2, 3)), repeat=d - 1):
            pis = [p0] + list(rest); g = {(pi[j], t): S[j] for t, pi in enumerate(pis) for j in range(3)}
            base = {s: [None] * k for s in S}
            for (c, t), s in g.items(): base[s][t] = leaf(c, t); base[INVS[s]][leaf(c, t)] = t
            choices = []
            for c in (1, 2, 3):
                if kind == 'I':
                    for s in S: choices.append([(c, s, m) for m in involutions([t for t in range(d) if g[(c, t)] != s])])
                else:
                    choices.append([(c, 'a', m) for m in involutions([t for t in range(d) if g[(c, t)] != 'a'])])
                    dom = [t for t in range(d) if g[(c, t)] != 'B']; img = [t for t in range(d) if g[(c, t)] != 'b']
                    if len(dom) != len(img): choices = None; break
                    choices.append([(c, 'b', m) for m in bijections(dom, img)])
            if choices is None: continue
            for combo in itertools.product(*choices):
                perm = {s: list(base[s]) for s in S}
                for c, s, m in combo:
                    for t, u in m.items():
                        perm[s][leaf(c, t)] = leaf(c, u)
                        if kind == 'II' and s == 'b': perm['B'][leaf(c, u)] = leaf(c, t)
                if any(x is None for s in S for x in perm[s]) or any(sorted(perm[s]) != list(range(k)) for s in S): continue
                seen_ = {0}; todo = [0]
                for v in todo:
                    for s in S:
                        if perm[s][v] not in seen_: seen_.add(perm[s][v]); todo.append(perm[s][v])
                if len(seen_) == k: yield S, perm
t0 = time.time()
for kind in ('I', 'II'):
    tally = {}; n = 0
    for S, perm in skeletons(kind):
        n += 1; P = int(PermutationGroup([Permutation(perm[s]) for s in (S if kind == 'I' else 'ab')]).order()); tally[P] = tally.get(P, 0) + 1
    print('kind %s, %d hub cosets (%d cosets): %d transitive skeletons (%.0f s); the orders of their groups on the cosets, with the number of skeletons: %s' % (kind, d, k, n, time.time() - t0, sorted(tally.items())), flush=True)
