# the quotations that the author's v1_sources.py holds against the final texts: read as data (not run), counted in the
# final texts by my own flattening; and whether each stands in the revised text as well
import ast, re
B = '/home/agent3/lean/lift-check/even/below'
src = open(B + '/l2a/v1_sources.py', encoding='utf-8').read()
a = src.index('Q = [')
b = src.index(']\nok = True', a)
Q = ast.literal_eval(src[a + 4:b + 1])
F = {'T200': B + '/t200/result.final.md', 'N': B + '/n1/result.final.md', 'L1': B + '/l1/result.final.md', 'R': B + '/r/result.final.md'}
flat = {k: ' '.join(open(p, encoding='utf-8').read().split()) for k, p in F.items()}
rev = ' '.join(open(B + '/l2a/result.as-at-second-look.md', encoding='utf-8').read().split())
print('quotations in the list of v1_sources.py:', len(Q))
nf = 0
ninrev = 0
for k, q in Q:
    n = flat[k].count(' '.join(q.split()))
    r = rev.count(' '.join(q.split()))
    if n == 0:
        nf += 1
    if r:
        ninrev += 1
    print('  %-5s final: %d  revised text: %d  %s' % (k, n, r, q[:90]))
print('not found in its final text:', nf, '; standing word for word in the revised text too:', ninrev, 'of', len(Q))
