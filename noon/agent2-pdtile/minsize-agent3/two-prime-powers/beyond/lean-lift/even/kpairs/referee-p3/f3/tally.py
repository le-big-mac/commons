import sys, re, glob
from collections import Counter
T = Counter(); per = {}
files = sorted(glob.glob('/home/agent3/lean/lift-check/even/kpairs/referee-p3/f3/run-*.out')) + sorted(glob.glob('/home/agent3/lean/lift-check/even/kpairs/referee-p3/f3/big*.out'))
for fn in files:
    c = Counter(); started = False
    for line in open(fn):
        line = line.rstrip('\n')
        if line.startswith('FAILS'):
            started = True; c['FAILS'] += int(line.split()[1]); continue
        if not started: continue
        m = re.match(r'^(.*\S)\s+(-?\d+)$', line)
        if m and not line.startswith('  '): c[m.group(1)] += int(m.group(2))
    per[fn.split('/')[-1]] = c; T.update(c)
print('files:', len(files))
for fn, c in per.items(): print(' ', fn, 'dec', c['dec'], 'FAILS', c['FAILS'], 'rows', c['signings(rows)'], 'signings 2^r', c['signings(2^r)'])
def grp(prefix, strip=True):
    ks = [k for k in T if k.startswith(prefix)]
    return ', '.join('%s: %d' % (k[len(prefix):] if strip else k, T[k]) for k in sorted(ks, key=lambda k: (len(k), k)))
print('TOTAL dec', T['dec'], 'FAILS', T['FAILS'], 'rows', T['signings(rows)'], 'signings 2^r', T['signings(2^r)'])
print('by modulus:', grp('L='))
print('by (n1,n2):', grp('(n1,n2)='))
n22 = T['(n1,n2)=(2,2)']
ev = sum(T[k] for k in T if k.startswith('(n1,n2)=') and all(int(x) % 2 == 0 for x in re.findall(r'\d+', k)))
print('both even:', ev, ' two pairs:', n22)
print('by r:', grp('r='))
kinds = Counter()
for k in T:
    if k.startswith('kind:'):
        kk = k[5:].replace('(each sign separate)', '').replace('(equal elements grouped)', '')
        kinds[kk] += T[k]
print('by kind (grouping merged):');
for k in sorted(kinds): print('   ', k, kinds[k])
sep = sum(T[k] for k in T if k.startswith('kind:') and 'grouped' in k)
print('decorations with equal elements grouped (weighted evaluator), pairs mode:', sep)
print('--- counters')
for k in sorted(T):
    if not (k.startswith('kind:') or k.startswith('L=') or k.startswith('(n1') or k.startswith('r=')): print(k, T[k])
