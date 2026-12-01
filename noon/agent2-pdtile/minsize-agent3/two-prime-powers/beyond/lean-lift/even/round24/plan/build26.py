"""Further task: twenty-six elements.  Variants of section 42's multiset (final24.json), counted exactly by the
coordinator's exactmulti.count_multi (residues with multiplicities; the forms of exactn).
 fix   : all pairs; two pairs get another class modulo 25 inside their class modulo 5, so that every class of four
         modulo 5 lies in ONE class modulo 25 (P' from 24 to 14; the pair at 10602747 from 22 to 7).
         Expectation written before the run: 12324942 + 1440 = 12326382 (the signings bad at 25: 2*6^4 for 2*6*6*4*4).
 s2    : the list (6,6,6,4,4) at 5 with two classes of six as full groups (2,1,1,1,1) modulo 25, their eight single
         elements in the class of eighteen, their two other elements one in each pair of the second level (the move of
         part 3.3 at a level where two pairs peel off).  Expectation before the run: 12324942 + 600 = 12325542.
usage: build26.py fix|s2|record"""
import sys, json, time
sys.path.insert(0, '/home/agent3/lean/lift-check/even/twenty-four')
import exactmulti
from full24 import crt
J = json.load(open('/home/agent3/lean/lift-check/even/twenty-four/final24.json'))
E = J['26']; n = E['n']; P = E['pairs']; assert n == 729 * 25 * 7 * 11 * 13
which = sys.argv[1]
def elem(p, r25): return crt([p % 729, r25, p % 7, p % 11, p % 13], [729, 25, 7, 11, 13])
els = []          # list of elements
if which == 'record':
    for p in P: els += [p, p]
elif which == 'fix':
    new25 = {16561424: 14, 10602747: 7}
    for p in P: els += [elem(p, new25.get(p, p % 25))] * 2
elif which == 's2':
    # the tree: P = 8545339, P' = 16561424 (first level); Q = 9788286, Q' = 6064557 (second level); the eighteen: the nine others
    # sixes of the eighteen modulo 27: {14477211, 1315143, 4998078}, {5358888, 17973585, 10602747}, {8689698, 7412733, 3291210}
    r = {}
    D1 = [(14477211, 0), (14477211, 1), (1315143, 0), (1315143, 1)]          # four single elements of the class 0 modulo 5
    D2 = [(4998078, 0), (4998078, 1), (5358888, 0), (5358888, 1)]            # four single elements of the class 2 modulo 5
    for i, k in enumerate(D1): r[k] = 0 + 5 * i            # 0, 5, 10, 15
    for i, k in enumerate(D2): r[k] = 2 + 5 * i            # 2, 7, 12, 17
    r[(9788286, 0)] = 20; r[(6064557, 0)] = 20             # one element of Q and one of Q' in the class 0, together
    r[(9788286, 1)] = 22; r[(6064557, 1)] = 22             # the other two in the class 2, together
    for p in (17973585, 10602747, 8689698):                # the third class of six, in one class modulo 25
        r[(p, 0)] = r[(p, 1)] = 3
    for p in (7412733, 3291210):                           # a class of four of the eighteen
        r[(p, 0)] = r[(p, 1)] = 4
    for p in (8545339, 16561424):                          # P u P': the fifth class
        r[(p, 0)] = r[(p, 1)] = 1
    assert len(r) == 26
    for (p, k), x in sorted(r.items()): els.append(elem(p, x))
items = {}
for x in els: items[x] = items.get(x, 0) + 1
t0 = time.time()
tot, first = exactmulti.count_multi(sorted(items.items()), n)
cl = lambda q: sorted((sum(1 for x in els if x % q == c) for c in set(x % q for x in els)), reverse=True)
print('%s: Z_%d, %d elements %s' % (which, n, len(els), sorted(els)))
print('   classes modulo 3, 9, 27: %s, %s, %s; modulo 5: %s; modulo 25: %s; modulo 7: %s; 11: %s; 13: %s' % (cl(3), cl(9), cl(27), cl(5), cl(25), cl(7), cl(11), cl(13)))
print('   %d bad signings of 2^26 (exact, exactmulti.count_multi), %+d against section 42\'s %d; first bad at: %s; %d s' % (tot, tot - E['count'], E['count'], ', '.join('%d: %d' % kv for kv in sorted(first.items())), time.time() - t0), flush=True)
