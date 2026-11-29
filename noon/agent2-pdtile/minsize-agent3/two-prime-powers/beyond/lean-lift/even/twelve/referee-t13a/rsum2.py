import ast, glob, collections
tot = collections.Counter(); mxs = collections.Counter(); fails = 0
for f in sorted(glob.glob('run2-*.out')):
    for l in open(f):
        if l.startswith('stat:'):
            for k, v in ast.literal_eval(l[5:].strip()).items(): tot[k] += v
        if l.startswith('largest:'):
            for k, v in ast.literal_eval(l[8:].strip()).items(): mxs[k] = max(mxs[k], v)
        if l.startswith('totals'):
            d = ast.literal_eval(l[l.index('): ') + 3:].strip())
            for k, v in d.items():
                if k.startswith('P3 (c) count'): tot[k] += v
        if l.startswith('FAILURES:'): fails += sum(ast.literal_eval(l[9:].strip()).values())
print('runs:', len(glob.glob('run2-*.out')), 'failures:', fails)
for k in ['multisets', 'main', 'P3 (a) cases', 'P3 (b) cases', 'P3 (c) cases', 'P3 (c) cases with (vi)', 'P3 (c): |N_11| = 4', 'P3: ((1..1);2) at 11',
          'Cor 4: first kind', 'Cor 4: second kind', 'exactly 1258', 'exactly 1260', '13 live', '11 with (3,1..1)']: print(k, ':', tot[k])
print({k: v for k, v in sorted(tot.items()) if k.startswith('P3 (c) count')})
print('largest (a):', mxs['P3 (a) largest'], ' largest (b):', mxs['P3 (b) largest'], ' largest other split:', mxs['total other split'])
