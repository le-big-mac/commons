"""cubic/beyond/three-free-orders.py HUBS : THE GROUPS G of the skeletons that three-free.py found with a group on the cosets whose
order 3 does not divide (the sheet beyond/expectations-16.md, lines S4 and S5; written before the seal, run after three-free.py).

Read: three-free-HUBS.tsv (the tally) and three-free-HUBS.free.jsonl (every skeleton with 3 not dividing |P|, as three-free.py
wrote them: kind, |P|, the steps on the cosets).  Taken: the skeletons with THE SMALLEST such |P| (of either kind).  For each,
every data (the elements h, by data-search.py's own enumeration) and the order of its group G by fast-order.py's way (its
definitions are run up to where its search begins).  The order of the FIRST data of the smallest order found is worked out
again by sympy's program for permutation groups on the pairs (coset, element of D): the two must agree.
Printed: the number of skeletons and data, the orders with the numbers of data, and the line the scorer reads:
  SMALLEST ORDER OF G (among the data of the skeletons with the smallest group on the cosets whose order 3 does not divide): X
Written: three-free-orders-HUBS.tsv (kind, |P|, order of G, data) and three-free-orders-HUBS.example.json (the first data of
the smallest order: the steps on the cosets and the elements h)."""
import collections, json, sys, time
B = '/home/agent2/cayley-census/cubic/beyond/'; HUBS_ARG = sys.argv[1]
rows = [l.rstrip('\n').split('\t') for l in open(B + 'three-free-%s.tsv' % HUBS_ARG, encoding='utf-8')][1:]
free = [(r[0], int(r[1]), int(r[4])) for r in rows if r[2] == '3 does not divide']
if not free:
    print('three-free-%s.tsv has no skeleton whose group on the cosets has an order that 3 does not divide: nothing to do' % HUBS_ARG); sys.exit(0)
PMIN = min(p for kd, p, n in free); want = sum(n for kd, p, n in free if p == PMIN)
src = open(B + 'fast-order.py', encoding='utf-8').read(); mark = 't0 = time.time(); tally = {}; skipped = 0'; assert src.count(mark) == 1
_argv = sys.argv; sys.argv = ['fast-order.py', HUBS_ARG, str(PMIN)]; exec(compile(src[:src.index(mark)], 'fast-order.py (its definitions)', 'exec')); sys.argv = _argv
from sympy.combinatorics import Permutation, PermutationGroup
t0 = time.time(); tally = collections.Counter(); first = {}; nsk = ndata = 0; capped = False
for line in open(B + 'three-free-%s.free.jsonl' % HUBS_ARG, encoding='utf-8'):
    rec = json.loads(line)
    if rec.get('capped'): capped = True; continue
    if rec['P'] != PMIN: continue
    kind = rec['kind']; S = 'abc' if kind == 'I' else 'abB'; INVS = {'a': 'a', 'b': 'b', 'c': 'c'} if kind == 'I' else {'a': 'a', 'b': 'B', 'B': 'b'}; perm = {s: list(rec['perm'][s]) for s in S}
    PG = coset_group(S, perm, PMIN); assert PG is not None and len(PG[0]) == PMIN, 'the group on the cosets is not of the order that three-free.py found'
    nsk += 1
    for h in hs(S, INVS, perm):
        n = order_of(S, h, PG); ndata += 1; tally[(kind, n)] += 1
        if (kind, n) not in first: first[(kind, n)] = (S, INVS, perm, dict(h))
assert not capped or nsk == want, 'the file of skeletons was cut short and does not hold all with the smallest order: %d of %d' % (nsk, want)
assert nsk == want, 'skeletons with |P| = %d: %d in the file, %d in the tally' % (PMIN, nsk, want)
print('%s hub cosets: the smallest order of a group on the cosets that 3 does not divide is %d: %d skeletons, %d data (%.0f s)' % (HUBS_ARG, PMIN, nsk, ndata, time.time() - t0))
print('the orders of G with the numbers of data: %s' % sorted((n, kd, c) for (kd, n), c in tally.items()))
with open(B + 'three-free-orders-%s.tsv' % HUBS_ARG, 'w', encoding='utf-8') as f:
    f.write('kind\tP\tn\tdata\n')
    for (kd, n), c in sorted(tally.items(), key=lambda x: (x[0][1], x[0][0])): f.write('%s\t%d\t%d\t%d\n' % (kd, PMIN, n, c))
if tally:
    X = min(n for kd, n in tally); kd = min(kd for kd, n in tally if n == X); S, INVS, perm, h = first[(kd, X)]; gens = group_gens(S, INVS, perm, h); t1 = time.time()
    ns = int(PermutationGroup([Permutation(list(gens[s])) for s in (S if kd == 'I' else 'ab')]).order())
    print('the first data of the smallest order (kind %s): the fast way gives %d, sympy gives %d: %s (%.0f s)' % (kd, X, ns, 'THE SAME' if ns == X else 'THEY DIFFER', time.time() - t1)); assert ns == X
    print('every order found is a multiple of 28: %s; of 3: %s; of 84: %s' % (all(n % 28 == 0 for kd_, n in tally), all(n % 3 == 0 for kd_, n in tally), all(n % 84 == 0 for kd_, n in tally)))
    json.dump({'what': 'the first data of the smallest order found by beyond/three-free-orders.py: kind %s, %d cosets, a group on the cosets of %d elements, G of %d elements' % (kd, k, PMIN, X), 'steps on the cosets': perm, 'elements h (numbers of the dihedral group: 0 to 6 the rotations r^0 to r^6, 7 to 13 the reflections)': {'%d,%s' % key: v for key, v in h.items()}}, open(B + 'three-free-orders-%s.example.json' % HUBS_ARG, 'w'))
    print('SMALLEST ORDER OF G (among the data of the skeletons with the smallest group on the cosets whose order 3 does not divide): %d' % X)
print('done (%.0f s)' % (time.time() - t0))
