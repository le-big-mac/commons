"""cubic/covers2/colour-groups.py PART OF | Z | cube : THE GROUPS THAT THE THREE COLOURS GENERATE, for every colouring of the lines of every double
cover of the Coxeter graph (17 December 2026; the sheet covers2/expectations-covers2.md is sealed before this is run on the
covers; with "Z" it runs on the Coxeter graph itself, where the answer is known: beyond/edge-colourings.out).

Why: a cubic Cayley graph of a group G with three steps of order two lies over the Coxeter graph Z exactly when some finite
cover Y of Z can have its lines coloured by the three steps so that G is (a group that maps onto) the group the colours
generate on the points of Y; and for every such colouring the Cayley graph of the generated group lies over Y, hence over Z,
and can be filled.  The making of beyond/data-search.py is the case of covers with a seven-fold symmetry kept by the colours.
Here: ALL double covers (covers2/classes.json: one for each class under the symmetries of Z) and ALL colourings of their lines
with three colours (the colours at point 0 fixed).

For each colouring the three colours are three permutations a, b, c of the 56 points.  Worked out:
  - for 21 words in a, b, c the lengths of the cycles; L = the least common multiple of 56 and the orders of the words (L
    divides the order of the group, so the order is at least L); whether some cycle has a length that 3 divides (then 3
    divides the order);
  - if L is at most CAP = 1,000,000, or no such cycle was seen: the order exactly (sympy).
So every group of at most 1,000,000 elements gets its exact order, and every colouring gets a true answer to "does 3 divide".
Written as it goes, one line a cover, to colour-groups.part-PART-of-OF.tsv: the cover's mark, its class's size, the number of
colourings, and the tally {order or "large": number} with "3-" before an order that 3 does not divide; and to
colour-groups.part-PART-of-OF.examples.jsonl the first colouring found for each exact order (mark, order, a, b, c)."""
import json, math, sys, time
from sympy.combinatorics import Permutation, PermutationGroup
H = '/home/agent2/cayley-census/cubic/covers2/'; CAP = 1000000
cl = json.load(open(H + 'classes.json')); Z = cl['Z']; cot = [tuple(e) for e in cl['tree-free lines']]; classes = cl['classes (mark, size)']
edges = sorted((u, v) for u in range(28) for v in Z[u] if u < v); assert len(edges) == 42 and len(cot) == 15 and sum(n for x, n in classes) == 32767
WORDS = ['ab', 'ac', 'bc', 'abc', 'acb', 'abac', 'abcb', 'acbc', 'abacbc', 'abcac', 'abcbc', 'ababc', 'abacb', 'ababac', 'abcabac', 'abacabc', 'ababcbc', 'abcbacb', 'abacbcac', 'ababcabc', 'abcacbcb']
def cover(x):
    nu = {e: 0 for e in edges}
    for i, e in enumerate(cot): nu[e] = (x >> i) & 1
    Y = [[] for _ in range(56)]
    for (u, v) in edges:
        for s in (0, 1): Y[2 * u + s].append(2 * v + (s ^ nu[(u, v)])); Y[2 * v + (s ^ nu[(u, v)])].append(2 * u + s)
    assert all(len(set(r)) == 3 and i not in r for i, r in enumerate(Y)); return Y
def colourings(Y):
    """every colouring of the lines with the colours 0, 1, 2, three colours at every point; the lines at point 0 get 0, 1, 2 in the order of their other ends.  Yields the three permutations."""
    n = len(Y); col = {}; inc = {u: [(min(u, v), max(u, v)) for v in Y[u]] for u in range(n)}
    for i, v in enumerate(sorted(Y[0])): col[(0, v)] = i
    def rec():
        best = None
        for u in range(n):
            free = [e for e in inc[u] if e not in col]
            if free:
                if best is None or len(free) < best[0]: best = (len(free), u, free)
                if len(free) == 1: break
        if best is None:
            P = [[None] * n for _ in range(3)]
            for (u, v), c in col.items(): P[c][u] = v; P[c][v] = u
            assert all(x is not None for p in P for x in p); yield P; return
        _, u, free = best; e = free[0]; w = e[0] if e[1] == u else e[1]; used = {col[f] for f in inc[u] if f in col} | {col[f] for f in inc[w] if f in col}
        for c in range(3):
            if c not in used:
                col[e] = c; yield from rec(); del col[e]
    yield from rec()
def study(P, n):
    """(order or 'large', does 3 divide)"""
    L = n; three = False; cache = {'': list(range(n))}
    for w in WORDS:
        q = P['abc'.index(w[-1])]; base = cache.get(w[:-1])
        if base is None:
            base = list(range(n))
            for s in w[:-1]: r = P['abc'.index(s)]; base = [r[x] for x in base]
        p = [q[x] for x in base]; cache[w] = p; seen = [False] * n; o = 1
        for i in range(n):
            if not seen[i]:
                m = 0; j = i
                while not seen[j]: seen[j] = True; j = p[j]; m += 1
                if m % 3 == 0: three = True
                o = o * m // math.gcd(o, m)
        L = L * o // math.gcd(L, o)
        if three and L > CAP: return 'large', True
    order = int(PermutationGroup([Permutation(p) for p in P]).order()); assert order % L == 0
    return (order if order <= CAP else 'large'), order % 3 == 0
t0 = time.time()
if sys.argv[1] == 'Z':
    tally = {}; n = 0
    for P in colourings([sorted(x) for x in Z]):
        n += 1; key = study(P, 28); tally[key] = tally.get(key, 0) + 1
    print('the Coxeter graph itself: %d colourings (the colours at one point fixed); (order or "large", whether 3 divides): %s (%.1f s)' % (n, sorted(tally.items(), key=str), time.time() - t0)); sys.exit(0)
if sys.argv[1] == 'cube':          # a second known case, for the exact order: the cube's corners, its lines coloured by their direction: the group has 8 elements, and 3 does not divide 8
    Q = [[v ^ 1, v ^ 2, v ^ 4] for v in range(8)]; got = sorted({(study(Pm, 8), tuple(map(tuple, Pm))) for Pm in colourings(Q)}, key=str)
    print('the cube: %d colourings (the colours at one corner fixed); (order, whether 3 divides) for each: %s' % (len(got), [g[0] for g in got])); sys.exit(0)
PART, OF = int(sys.argv[1]), int(sys.argv[2]); tag = 'colour-groups.part-%d-of-%d' % (PART, OF); seen_orders = set()
with open(H + tag + '.tsv', 'w', encoding='utf-8') as out, open(H + tag + '.examples.jsonl', 'w', encoding='utf-8') as ex:
    out.write('mark\tclass\tcolourings\ttally\n')
    for i, (x, size) in enumerate(classes):
        if i % OF != PART: continue
        t1 = time.time(); tally = {}; n = 0
        for P in colourings(cover(x)):
            n += 1; order, three = study(P, 56); key = ('' if three else '3-') + str(order); tally[key] = tally.get(key, 0) + 1
            if order != 'large' and order not in seen_orders: seen_orders.add(order); ex.write(json.dumps({'mark': x, 'order': order, 'a': P[0], 'b': P[1], 'c': P[2]}) + '\n'); ex.flush()
        out.write('%d\t%d\t%d\t%s\n' % (x, size, n, json.dumps(tally, sort_keys=True))); out.flush()
        print('   cover %d (class of %d): %d colourings (%.0f s)' % (x, size, n, time.time() - t1), flush=True)
print('done (%.0f s)' % (time.time() - t0))
