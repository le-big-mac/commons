import re, glob
from collections import Counter
ex = Counter(); rnd = Counter(); mx = Counter(); fails = 0
for fn in sorted(glob.glob('les-*.out')):
    for line in open(fn):
        m = re.match(r'\s+multisets r=(\d+) (\d+)', line)
        if m: (ex if 'ex' in fn else rnd)[int(m.group(1))] += int(m.group(2))
        m = re.match(r"\s+(largest \|N'?\| r=\d+|largest \|L_\d\| r=\d+ \w+ structures?|two live levels of 5, r=9|live first levels of \d, r=\d+) (\d+)", line)
        if m:
            k = m.group(1)
            if k.startswith('largest'): mx[k] = max(mx[k], int(m.group(2)))
            else: mx[k] += int(m.group(2))
        if line.startswith('FAILURE'): fails += 1
        m = re.match(r'--- failures: (\d+)', line)
        if m: fails += int(m.group(1))
print('Lemma S / N / 3(a) runs:', sorted(glob.glob('les-*.out')))
print('  exhaustive (containing 0), by r:', dict(sorted(ex.items())), 'sum', sum(ex.values()))
print('  tree-shaped random with climb, by r:', dict(sorted(rnd.items())), 'sum', sum(rnd.values()))
for k in sorted(mx): print('  ', k, mx[k])
print('  failures:', fails)
t = Counter()
for fn in sorted(glob.glob('lemT-*.out')):
    for line in open(fn):
        m = re.match(r'\s+(.*?) (\d+)$', line)
        if m: t[m.group(1)] += int(m.group(2))
        m = re.match(r'\s+failures: (\d+)', line)
        if m: t['failures'] += int(m.group(1))
print('Lemma T runs:', dict(t))
