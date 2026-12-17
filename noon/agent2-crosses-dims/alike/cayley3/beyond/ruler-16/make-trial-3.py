"""cubic/beyond/ruler-16/make-trial-3.py : A TRIAL OF three-free-orders.py ON A CASE WHOSE ANSWER IS KNOWN (before the seal of
expectations-16.md).  With three hub cosets no skeleton has a group on the cosets whose order 3 does not divide, so the orders'
program has nothing true to work on there.  Here its two input files are MADE UP for three hub cosets: every skeleton whose
group on the cosets has 24 elements is written out and labelled, falsely, "3 does not divide".  three-free-orders.py 3 must
then give, for those skeletons, the orders and numbers of data that the search's own table fast-order-3.tsv has in its rows
with a group on the cosets of 24 elements (hold-trial-3.py compares).  Afterwards three-free.py 3 is run again, which puts the
true files back."""
import json, sys
B = '/home/agent2/cayley-census/cubic/beyond/'
src = open(B + 'data-search.py', encoding='utf-8').read(); mark = 't0 = time.time(); tally = {}; example = {}'; assert src.count(mark) == 1
_argv = sys.argv; sys.argv = ['data-search.py', '3']; exec(compile(src[:src.index(mark)], 'data-search.py (its definitions)', 'exec')); sys.argv = _argv
from sympy.combinatorics import Permutation, PermutationGroup
n = {'I': 0, 'II': 0}
with open(B + 'three-free-3.free.jsonl', 'w', encoding='utf-8') as f:
    for kind in ('I', 'II'):
        for S, INVS, perm in skeletons(kind):
            w = perm['a']; x = perm['b']; ab = [x[w[i]] for i in range(k)]; o = 1; p = list(ab)
            while p != list(range(k)) and o < 30: p = [ab[i] for i in p]; o += 1
            if o > 24 or 24 % o: continue          # (a quick cut: the order of ab divides 24 if the group has 24 elements)
            if int(PermutationGroup([Permutation(list(perm[s])) for s in (S if kind == 'I' else 'ab')]).order()) == 24:
                n[kind] += 1; f.write(json.dumps({'kind': kind, 'P': 24, 'perm': {s: list(perm[s]) for s in S}}) + '\n')
with open(B + 'three-free-3.tsv', 'w', encoding='utf-8') as f:
    f.write('kind\tP\tthree\thow\tskeletons\n')
    for kind in ('I', 'II'): f.write('%s\t24\t3 does not divide\texact\t%d\n' % (kind, n[kind]))
print('MADE UP for the trial: %d skeletons of kind I and %d of kind II whose group on the cosets has 24 elements, labelled "3 does not divide" (false: a trial)' % (n['I'], n['II']))
