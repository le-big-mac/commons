import ast, sys, collections
rows = [ast.literal_eval(l) for l in open(sys.argv[1]) if l.startswith('{')]
c = collections.Counter()
for r in rows:
    m = r['info']['m11pairs']
    uneq = (m[0] != m[1]) or (m[2] != m[3])
    c[('pairs split modulo 7' if r['info']['split'] else 'pairs whole modulo 7', 'a pair unequal at 11' if uneq else 'pairs equal', 'XW = %d' % r['XW'])] += 1
for k in sorted(c): print(k, c[k])
w = [r for r in rows if not r['info']['split'] and ((r['info']['m11pairs'][0] != r['info']['m11pairs'][1]) or (r['info']['m11pairs'][2] != r['info']['m11pairs'][3]))]
print('whole modulo 7 with an unequal pair:', len(w), '; largest total', max(r['out'] for r in w) if w else None, '; largest S', max(r['S'] for r in w) if w else None)
print('all:', len(rows), 'largest total', max(r['out'] for r in rows), 'failed', sum(1 for r in rows if r['FAIL']))
print('RESULT: summary printed')
