"""My first-look runs against the rows of Remark S' (the second table)."""
import json, glob
from rows26 import ROWS
new = {}
for s, (N, II, III, tot, kind) in ROWS.items():
    II2 = 0 if len(s) == 2 else (2790 if s == (11, 3, 1) else II); new[s] = 1202 + II2 + III
runs = sorted(glob.glob('run-big-*.out') + glob.glob('run-small-1[0-9].out') + glob.glob('run-ext-*.out')); n = 0; over = []; mx = {}
for r in runs:
    d = json.load(open(r)); n += d['multisets']
    for k, v in d['rows'].items():
        s = tuple(int(t) for t in k.strip('()').split(',') if t.strip()); mx[s] = max(mx.get(s, 0), v['total'])
        if v['N'] > 1202: over.append((r, k, 'N', v['N']))
for s, v in mx.items():
    if v > new[s]: over.append((s, v, new[s]))
print('runs', len(runs), 'multisets', n, 'rows', len(mx), '| rows whose largest count met exceeds the row of the second table, or N above 1202:', over)
print('rows met at the number of the second table:', sorted(s for s, v in mx.items() if v == new[s]), '| largest for another split:', max(mx.values()))
