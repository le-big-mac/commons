"""cubic/beyond/three-word.py HUBS MAXLEN : IS THERE ONE WORD in the steps a, b, c that has, in EVERY skeleton of kind I with HUBS hub
cosets, a cycle whose length is a multiple of 3?  (An exploration after the sheet expectations-16.md: it proves nothing, it
says where a proof might be.)  All reduced words up to MAXLEN (no letter twice running) that begin with a and whose second
letter is b (the steps may be renamed in a skeleton's list only together with the classes, so this is a cut of the list of
words, not a symmetry used); for each word the number of skeletons in which NO cycle has a length divisible by 3."""
import collections, itertools, sys, time
B = '/home/agent2/cayley-census/cubic/beyond/'; HUBS_ARG = sys.argv[1]; MAXLEN = int(sys.argv[2])
src = open(B + 'data-search.py', encoding='utf-8').read(); mark = 't0 = time.time(); tally = {}; example = {}'; assert src.count(mark) == 1
_argv = sys.argv; sys.argv = ['data-search.py', HUBS_ARG]; exec(compile(src[:src.index(mark)], 'data-search.py (its definitions)', 'exec')); sys.argv = _argv
def words(n):
    out = []
    def rec(w):
        if len(w) >= 2: out.append(w)
        if len(w) == n: return
        for s in 'abc':
            if s != w[-1]: rec(w + s)
    rec('a'); return [w for w in out if w[:2] == 'ab']
W = words(MAXLEN)
def no3(p):
    seen = [False] * k
    for i in range(k):
        if not seen[i]:
            n = 0; j = i
            while not seen[j]: seen[j] = True; j = p[j]; n += 1
            if n % 3 == 0: return False
    return True
t0 = time.time(); miss = collections.Counter(); n = 0
for S, INVS, perm in skeletons('I'):
    n += 1; cache = {'': list(range(k))}
    for w in W:
        q = perm[w[-1]]; p = [q[x] for x in cache[w[:-1]]] if w[:-1] in cache else None
        if p is None:
            p = list(range(k))
            for s in w: q = perm[s]; p = [q[x] for x in p]
        cache[w] = p
        if no3(p): miss[w] += 1
print('kind I, %s hub cosets: %d skeletons, %d words up to length %d (%.0f s)' % (HUBS_ARG, n, len(W), MAXLEN, time.time() - t0))
best = sorted(W, key=lambda w: (miss[w], len(w), w))[:12]
print('the words with the fewest skeletons in which no cycle has a length that 3 divides: %s' % [(w, miss[w]) for w in best])
print('words that have such a cycle in EVERY skeleton: %s' % ([w for w in W if miss[w] == 0] or 'NONE'))
