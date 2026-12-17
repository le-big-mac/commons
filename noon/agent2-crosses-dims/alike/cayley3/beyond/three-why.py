"""cubic/beyond/three-why.py HUBS : LOOKING FOR THE REASON why 3 divides the order of every group on the cosets (after the sheet
expectations-16.md was scored: three-free.py found no skeleton with 4, 8, 12 or 16 cosets whose group P has an order that 3
does not divide).  For every skeleton of kind I: which of the words ab, ac, bc has a cycle whose length is a multiple of 3 on
the cosets; and for the skeletons where none of the three has one, the orders of ab, ac, bc and the cycle lengths of abc.
An exploration: it proves nothing; it says where to look."""
import collections, sys, time
B = '/home/agent2/cayley-census/cubic/beyond/'; HUBS_ARG = sys.argv[1]
src = open(B + 'data-search.py', encoding='utf-8').read(); mark = 't0 = time.time(); tally = {}; example = {}'; assert src.count(mark) == 1
_argv = sys.argv; sys.argv = ['data-search.py', HUBS_ARG]; exec(compile(src[:src.index(mark)], 'data-search.py (its definitions)', 'exec')); sys.argv = _argv
def cycles(p):
    seen = [False] * k; out = []
    for i in range(k):
        if not seen[i]:
            n = 0; j = i
            while not seen[j]: seen[j] = True; j = p[j]; n += 1
            out.append(n)
    return tuple(sorted(out))
def mul(perm, w):
    p = list(range(k))
    for s in w: q = perm[s]; p = [q[x] for x in p]
    return p
t0 = time.time(); tally = collections.Counter(); rest = collections.Counter(); n = 0; shown = 0
for S, INVS, perm in skeletons('I'):
    n += 1; c = {w: cycles(mul(perm, w)) for w in ('ab', 'ac', 'bc')}; hit = tuple(w for w in ('ab', 'ac', 'bc') if any(x % 3 == 0 for x in c[w]))
    tally[len(hit)] += 1
    if not hit:
        cabc = cycles(mul(perm, 'abc')); rest[(c['ab'], c['ac'], c['bc'], cabc)] += 1
        if shown < 3: shown += 1; print('   a skeleton where none of ab, ac, bc has a cycle of a length that 3 divides: a = %s, b = %s, c = %s' % (perm['a'], perm['b'], perm['c']))
print('kind I, %s hub cosets: %d skeletons; how many of the words ab, ac, bc have a cycle whose length 3 divides: %s (%.0f s)' % (HUBS_ARG, n, sorted(tally.items()), time.time() - t0))
print('where none has: %d skeletons, %d kinds of cycle lengths (ab; ac; bc; abc); the commonest: ' % (sum(rest.values()), len(rest)))
for key, v in rest.most_common(8): print('   %d skeletons: ab %s; ac %s; bc %s; abc %s' % (v, key[0], key[1], key[2], key[3]))
