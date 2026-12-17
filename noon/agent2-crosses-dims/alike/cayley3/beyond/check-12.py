"""cubic/beyond/check-12.py : THE FAST ORDER HELD AGAINST THE GENERAL PROGRAM ON TWELVE COSETS, and two graphs built and checked.
fast-order.py's way of working out the group's order was held against sympy's for four cosets and for eight, not for twelve.
Here, for three hub cosets and the skeletons whose group on the cosets has at most 108 elements: for the first data that
fast-order.py gives each of the orders 2,352, 57,624, 172,872 and 259,308 (of each kind of generators that has it), the order
is worked out again by sympy's program for permutation groups on the 168 pairs (coset, element of D); and the graphs of 2,352
points and of 259,308 points are BUILT AND CHECKED by data-search.py's own function (the elements listed; three neighbours;
connected; left multiplication a symmetry that moves every point; the map onto the Coxeter graph a covering by the definition;
the Coxeter graph's filling pulled back a perfect packing by the definition, and none with a centre taken away).
The definitions are fast-order.py's and data-search.py's own sources, run up to where their searches begin."""
import json, sys, time
B = '/home/agent2/cayley-census/cubic/beyond/'
src = open(B + 'fast-order.py', encoding='utf-8').read(); cut = src.index('t0 = time.time(); tally = {}; skipped = 0'); assert src.count('t0 = time.time(); tally = {}; skipped = 0') == 1
sys.argv = ['fast-order.py', '3', '108']; exec(compile(src[:cut], 'fast-order.py (its definitions)', 'exec'))
from sympy.combinatorics import Permutation, PermutationGroup
TARGETS = (2352, 57624, 172872, 259308); BUILD = (2352, 259308); seen = {}; t0 = time.time(); nsk = 0
for kind in ('I', 'II'):
    for S, INVS, perm in skeletons(kind):
        nsk += 1; PG = coset_group(S, perm, 108)
        if PG is None: continue
        for h in hs(S, INVS, perm):
            n = order_of(S, h, PG)
            if n in TARGETS and (kind, n) not in seen: seen[(kind, n)] = (S, INVS, {s: list(perm[s]) for s in S}, dict(h), len(PG[0]))
print('three hub cosets, groups on the cosets of at most 108 elements: %d skeletons looked at; the orders sought, found by the fast way: %s (%.0f s)' % (nsk, sorted(seen), time.time() - t0), flush=True)
for (kind, n) in sorted(seen, key=lambda x: (x[1], x[0])):
    S, INVS, perm, h, P = seen[(kind, n)]; gens = group_gens(S, INVS, perm, h); t1 = time.time()
    ns = int(PermutationGroup([Permutation(list(gens[s])) for s in (S if kind == 'I' else 'ab')]).order())
    print('kind %s, the group on the cosets has %d elements: the fast way gives %d, sympy gives %d: %s (%.0f s)' % (kind, P, n, ns, 'THE SAME' if ns == n else 'THEY DIFFER', time.time() - t1), flush=True); assert ns == n
for n in BUILD:
    for kind in ('I', 'II'):
        if (kind, n) not in seen: continue
        S, INVS, perm, h, P = seen[(kind, n)]; gens = group_gens(S, INVS, perm, h); t1 = time.time(); nbr, code = build_and_check(S, perm, h, gens, n)
        print('BUILT AND CHECKED: kind %s, twelve cosets, the group on the cosets has %d elements, the group %d: three neighbours, connected, the group acts by symmetries that move every point, the map onto the Coxeter graph IS A COVERING, the filling pulled back (%d centres) IS A PERFECT PACKING and is none with a centre taken away; a multiple of 336: %s; of 168: %s; of 84: %s; of 14: %s (%.0f s)' % (kind, P, n, len(code), n % 336 == 0, n % 168 == 0, n % 84 == 0, n % 14 == 0, time.time() - t1), flush=True)
        json.dump({'what': 'a graph of beyond/check-12.py: kind %s, twelve cosets, %d points; the neighbours of a point in the order of the steps %s' % (kind, n, ', '.join(S)), 'layers': 3, 'points': n, 'neighbours': nbr, 'centres': code, 'steps on the cosets': perm, 'elements h (numbers of the dihedral group: 0 to 6 the rotations r^0 to r^6, 7 to 13 the reflections)': {'%d,%s' % key: v for key, v in h.items()}}, open(B + 'check-12.kind-%s.%d-points.h-3.packing.json' % (kind, n), 'w'))
        break
print('done (%.0f s)' % (time.time() - t0))
