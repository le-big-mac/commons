"""cubic/beyond/three-free.py HUBS [count|run] [KIND [PART OF]] : IS THERE A SKELETON WHOSE GROUP ON THE COSETS HAS AN ORDER THAT 3 DOES NOT DIVIDE?
(17 December 2026.  The sheet beyond/expectations-16.md is sealed before this is run with HUBS = 4 without "count".)

Why it matters: a data of beyond/data-search.py gives a group G of |P| x 2^i x 7^j elements, P being the group that the steps
generate on the 4 x HUBS cosets (fast-order.py's head).  Every G found so far has a multiple of 84 elements.  For twelve cosets
that is no wonder: P moves the twelve cosets transitively, so 12 divides |P|, and 28 divides |G| because the graph covers the
Coxeter graph.  With 16 cosets (HUBS = 4) only 16 is forced on |P|.  If some skeleton there has a group P whose order 3 does not
divide, then every data of it gives a connected Cayley graph with three neighbours that covers the Coxeter graph, can be
filled, and has a number of points that 3 does not divide: 84 would be no law.

What is done: every skeleton of data-search.py's own generator (letter for letter: its definitions are run up to where its
search begins) for HUBS hub cosets, of both kinds.  For each, a quick test: the cycle lengths of a few words in the steps; if
3 divides one of them, 3 divides |P| and the skeleton is counted as "3 divides".  For the others |P| is worked out exactly
(sympy), and the skeleton is counted under (kind, |P|, whether 3 divides |P|).
With "count": only the number of skeletons of each kind is printed (no word, no group): to plan the run.
Written to three-free-HUBS.tsv: kind, |P|, "3 divides" or "3 does not divide", "quick" or "exact", number of skeletons; and to
three-free-HUBS.examples.json: for each (kind, |P|) with 3 not dividing |P|, the first skeleton found (the steps on the cosets);
and to three-free-HUBS.free.jsonl every skeleton with 3 not dividing |P| (kind, |P|, the steps), up to 300,000 of them (a line
"capped" is written if there are more).
A tally is saved every 200,000 skeletons to three-free-HUBS.partial.tsv.
Added after the first sheet was scored (the program as it stood at that seal is three-free.as-sealed-16.py.txt): with KIND
(I or II) only the skeletons of that kind are gone through, and the files are named three-free-HUBS.kind-KIND.* .
Added after the second sheet was sealed and before anything of its run was seen (the program as it stood at that seal is
three-free.as-sealed-20.py.txt; the run for the second kind as one process would have taken about two hours and was stopped
unread): with PART and OF only the skeletons whose number in the generator's order leaves PART modulo OF are treated, and
the files are named three-free-HUBS.kind-KIND.part-PART-of-OF.* ; three-free-parts.py adds the parts up.  Nothing else is changed."""
import collections, json, sys, time
B = '/home/agent2/cayley-census/cubic/beyond/'; HUBS_ARG = sys.argv[1]; COUNT_ONLY = len(sys.argv) > 2 and sys.argv[2] == 'count'          # (the name COUNT is taken: data-search.py's definitions set one of their own, and a first try meant as a count ran the tests; it was stopped unread, see the sheet)
src = open(B + 'data-search.py', encoding='utf-8').read(); mark = 't0 = time.time(); tally = {}; example = {}'; assert src.count(mark) == 1
_argv = sys.argv; sys.argv = ['data-search.py', HUBS_ARG]; exec(compile(src[:src.index(mark)], 'data-search.py (its definitions)', 'exec')); sys.argv = _argv
from sympy.combinatorics import Permutation, PermutationGroup
assert k == 4 * int(HUBS_ARG)
KINDS = (_argv[3],) if len(_argv) > 3 else ('I', 'II'); assert all(x in ('I', 'II') for x in KINDS); TAG = HUBS_ARG + ('.kind-' + KINDS[0] if len(KINDS) == 1 else '')
PART, OF = (int(_argv[4]), int(_argv[5])) if len(_argv) > 5 else (0, 1); assert 0 <= PART < OF and (OF == 1 or len(KINDS) == 1); TAG += ('.part-%d-of-%d' % (PART, OF) if OF > 1 else ''); n_gen = 0
WORDS = {'I': ['ab', 'ac', 'bc', 'abc', 'acb', 'abac', 'abcb', 'acbc', 'abacbc'], 'II': ['b', 'ab', 'aB', 'abb', 'abaB', 'abab', 'abbaB']}
def word_perm(perm, w):
    p = list(range(k))
    for s in w: q = perm[s]; p = [q[x] for x in p]          # the steps one after another
    return p
def three_in_cycles(p):
    seen = [False] * k
    for i in range(k):
        if not seen[i]:
            n = 0; j = i
            while not seen[j]: seen[j] = True; j = p[j]; n += 1
            if n % 3 == 0: return True
    return False
t0 = time.time(); tally = collections.Counter(); examples = {}; n_all = collections.Counter(); FREE_CAP = 300000; n_free = 0
free_file = None if COUNT_ONLY else open(B + 'three-free-%s.free.jsonl' % TAG, 'w', encoding='utf-8')
def save(name):
    with open(B + name, 'w', encoding='utf-8') as f:
        f.write('kind\tP\tthree\thow\tskeletons\n')
        for (kind, P, three, how), n in sorted(tally.items(), key=lambda x: (x[0][0], x[0][2], x[0][1] if isinstance(x[0][1], int) else 0)): f.write('%s\t%s\t%s\t%s\t%d\n' % (kind, P, three, how, n))
for kind in KINDS:
    for S, INVS, perm in skeletons(kind):
        n_gen += 1
        if (n_gen - 1) % OF != PART: continue
        n_all[kind] += 1
        if COUNT_ONLY: continue
        if any(three_in_cycles(word_perm(perm, w)) for w in WORDS[kind]): tally[(kind, '-', '3 divides', 'quick')] += 1
        else:
            P = int(PermutationGroup([Permutation(list(perm[s])) for s in (S if kind == 'I' else 'ab')]).order()); three = '3 divides' if P % 3 == 0 else '3 does not divide'
            tally[(kind, P, three, 'exact')] += 1
            if P % 3 and (kind, P) not in examples: examples[(kind, P)] = {s: list(perm[s]) for s in S}
            if P % 3:
                n_free += 1
                if n_free <= FREE_CAP: free_file.write(json.dumps({'kind': kind, 'P': P, 'perm': {s: list(perm[s]) for s in S}}) + '\n')
                elif n_free == FREE_CAP + 1: free_file.write(json.dumps({'capped': True}) + '\n')
        if sum(n_all.values()) % 200000 == 0: save('three-free-%s.partial.tsv' % TAG); print('   %d skeletons so far (%.0f s)' % (sum(n_all.values()), time.time() - t0), flush=True)
    print('kind %s, %s hub cosets (%d cosets): %d transitive skeletons (%.0f s)' % (kind, HUBS_ARG, k, n_all[kind], time.time() - t0), flush=True)
if COUNT_ONLY: sys.exit(0)
free_file.close(); save('three-free-%s.tsv' % TAG)
json.dump({'%s,%d' % key: v for key, v in examples.items()}, open(B + 'three-free-%s.examples.json' % TAG, 'w'))
free = sorted((kind, P, n) for (kind, P, three, how), n in tally.items() if three == '3 does not divide'); div_exact = sum(n for (kind, P, three, how), n in tally.items() if three == '3 divides' and how == 'exact')
print('%s hub cosets: %d skeletons; 3 divides the order of the group on the cosets for %d (by the quick test for %d, by the exact order for %d); 3 DOES NOT DIVIDE it for %d' % (HUBS_ARG, sum(n_all.values()), sum(n for (kd, P, three, how), n in tally.items() if three == '3 divides'), sum(n for (kd, P, three, how), n in tally.items() if how == 'quick'), div_exact, sum(n for kd, P, n in free)))
print('the groups whose order 3 does not divide (kind, order, skeletons): %s' % (free if free else 'NONE'))
print('done (%.0f s)' % (time.time() - t0))
