import ast, sys, collections
for fn in sys.argv[1:]:
    rows = [ast.literal_eval(l) for l in open(fn) if l.startswith('{')]
    res = [l.strip() for l in open(fn) if l.startswith('RESULT')]
    print('==', fn, len(rows), 'multisets;', res)
    g = collections.defaultdict(list)
    for r in rows:
        l7 = tuple(r['list7'][0]) if r['list7'] and len(r['list7']) == 1 else 'not one group'
        key = (r['case'], 'XW>31848' if r['XW'] > 31848 else 'XW<=31848', l7 if r['case'] == 'alpha' else '-')
        g[key].append(r)
    for k in sorted(g, key=str):
        v = g[k]
        print('  ', k, 'n =', len(v), 'total', min(x['out'] for x in v), 'to', max(x['out'] for x in v), '| S', min(x['S'] for x in v), 'to', max(x['S'] for x in v),
              '| XW', min(x['XW'] for x in v), 'to', max(x['XW'] for x in v), '| Np', min(x['Np'] for x in v), 'to', max(x['Np'] for x in v))
    print('   failed assertions:', sum(1 for r in rows if r['FAIL']), '; largest total', max(r['out'] for r in rows), '; totals equal to 501954:', sum(1 for r in rows if r['out'] == 501954))
    if rows and 'split' in rows[0]['info']:
        sp = [r for r in rows if r['info']['split']]; ns = [r for r in rows if not r['info']['split']]
        print('   pairs split modulo 7:', len(sp), 'with XW values', sorted(set(r['XW'] for r in sp)), '; pairs whole modulo 7:', len(ns), 'with XW values', sorted(set(r['XW'] for r in ns)))
        print('   lists n_q of C:', collections.Counter(tuple(r['info']['nlist']) for r in rows))
    if rows and 'tree' in rows[0]['info']:
        print('   trees:', collections.Counter(str(r['info']['tree']) for r in rows))
        print('   largest XW by case:', {c: max(r['XW'] for r in rows if r['case'] == c) for c in set(r['case'] for r in rows)})
print('RESULT: summaries printed')
