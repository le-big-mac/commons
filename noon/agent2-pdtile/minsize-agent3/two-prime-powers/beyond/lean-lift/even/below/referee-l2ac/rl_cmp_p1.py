# the author's p1 output, size by size, against my own (largest row and largest (O6) number of each size, six places)
# usage: rl_cmp_p1.py AUTHOR.out MINE.json
import sys, json, ast
a = open(sys.argv[1], encoding='utf-8').read().split('\n')
d = json.load(open(sys.argv[2]))
ps = d['per_size']
n = 0
diff = []
for ln in a:
    if not ln or ln[0] == '#':
        continue
    f = ln.split('\t')
    m = int(f[0])
    mine = ps[str(m)]
    n += 1
    ok = (f[1] == mine[1] and tuple(ast.literal_eval(f[2])) == tuple(mine[2]) and f[3] == 'ok')
    if m % 2 == 1:
        ok = ok and (f[4] == mine[3] and tuple(ast.literal_eval(f[5])) == tuple(mine[4]) and f[6] == 'ok')
    if not ok:
        diff.append((m, f[:7], mine))
print(sys.argv[1].split('/')[-1], 'against', sys.argv[2], ': sizes compared', n, '; sizes that differ', len(diff), diff[:5])
summ = [ln for ln in a if ln.startswith('# SUMMARY')]
print(' ', summ)
print('  mine: first splits', d['count'], 'failures', d['nfails'])
mb = {(tuple(k)): (v, m, tuple(sp)) for k, v, m, sp in d['best']}
kindmap = {'E1': ('even', 'one'), 'E2': ('even', 'ee'), 'E3': ('even', 'oo'), 'E4': ('even', 'eee'), 'E5': ('even', 'ac1'),
           'E6': ('even', 'eoo'), 'O1': ('odd', 'one'), 'O2': ('odd', 'two'), 'O3': ('odd', 'ooo'), 'O4': ('odd', 'oee'),
           'O5': ('odd', 'ac1')}
nk = 0
dk = []
for ln in a:
    if ln.startswith('# LARGEST '):
        w = ln[len('# LARGEST '):].split(':')
        name = w[0].split()
        code, ho = name[0][:2], name[0][2]
        which = 'number' if (len(name) == 1 or name[1] == 'row') else 'O6'
        val = w[1].split()[0]
        row = tuple(ast.literal_eval(w[1].split(' at ')[1].split(' (bound')[0]))
        key = kindmap[code] + (ho, which)
        nk += 1
        if key not in mb or mb[key][0] != val or mb[key][2] != row:
            dk.append((ln, mb.get(key)))
print('  lines LARGEST compared', nk, '; that differ', len(dk), dk[:5])
