# totals of the referee's runs, read from the output files (never typed)
import re, glob, sys
from collections import Counter
tot = Counter()
per = {}
for f in sorted(glob.glob('out_*.txt')):
    if 'crashed' in f:
        continue
    head = None
    for line in open(f):
        if line.startswith('=='):
            head = line.strip()
        m = re.match(r'^  (.*?)\s+(\d+)$', line.rstrip('\n'))
        if m and not line.startswith('  max'):
            k = m.group(1).strip()
            k2 = re.sub(r'\(p=\d+, M=\d+\)', '', k).strip()
            tot[k2] += int(m.group(2))
            per.setdefault(f, {})[k] = int(m.group(2))
    print(f, '|', head, '| failures:', per.get(f, {}).get('failures:', '?'))
print()
for k in sorted(tot):
    print('%-110s %d' % (k, tot[k]))
