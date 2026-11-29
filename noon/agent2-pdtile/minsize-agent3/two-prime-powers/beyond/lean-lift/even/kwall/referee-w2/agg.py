# adds up the outputs run-*.out of t_run.py (a decoration met in two runs is counted in both)
import ast, glob, re, sys
from collections import Counter
tot = {}
runs = sorted(glob.glob('run-*.out'))
ndec = 0
nval = Counter()
fails = 0
for f in runs:
    for line in open(f):
        if line.startswith('mode '):
            ndec += int(line.split('different decorations')[1])
        elif line.startswith('validation:'):
            nval.update(ast.literal_eval(line.split('validation:')[1].strip()))
        elif line.startswith('FAILURES:'):
            fails += int(line.split(':')[1])
        elif line.startswith("('"):
            i = line.index(') {')
            key = ast.literal_eval(line[:i + 1])
            dct = ast.literal_eval(line[i + 2:].strip())
            c = tot.setdefault(key, Counter())
            for k, v in dct.items():
                if 'max' in k:
                    c[k] = max(c[k], v)
                else:
                    c[k] += v
print('runs:', len(runs), runs)
print('different decorations (per run, added):', ndec, ' failures:', fails)
print('compared with the count over all signings:', dict(nval))
allc = Counter()
byd = {}
for key in sorted(tot, key=str):
    c = tot[key]
    for k, v in c.items():
        if 'max' in k:
            allc[k] = max(allc[k], v)
            byd.setdefault(key[1], Counter())[k] = max(byd.setdefault(key[1], Counter())[k], v)
        else:
            allc[k] += v
            byd.setdefault(key[1], Counter())[k] += v
    print(key, ': pairs', c['pairs'], '| more than 16 elements', c['r>16'], '| E>0', c['E>0'], '| E0>0', c['E0>0'], '| E1>0', c['E1>0'],
          '| both', c['both>0'], '| case N', c['case N'], '(E>0:', c['case N, E>0'], ') | case C', c['case C'], '(E1>0:', c['case C, E1>0'], ')')
print()
for d in sorted(byd):
    c = byd[d]
    print('d = %d:' % d, {k: c[k] for k in sorted(c)})
print()
print('ALL:', {k: allc[k] for k in sorted(allc)})
