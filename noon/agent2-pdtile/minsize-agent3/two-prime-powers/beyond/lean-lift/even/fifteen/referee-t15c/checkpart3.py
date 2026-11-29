"""Recompute, from the author's outputs, the numbers of part 3 that concern Lemma S, and compare them with the text."""
import json, re, glob
T = '/home/agent3/lean/lift-check/even/fifteen/t15/'
runs = ['run-eq-11.out', 'run-h7-23.out', 'run-main-12.out', 'run-other-21.out', 'run-sq-41.out', 'run-tree-22.out', 'run-unif-34.out', 'run-y-13.out']
tot = {}; n = 0; fails = 0; other = 0
for r in runs:
    d = json.loads(open(T + r).read()); n += d['multisets']; fails += d['failures']
    mo = d.get('max_count_other_split'); other = max(other, mo if isinstance(mo, int) else 0)
    for s, (c, mx) in d['by_split'].items():
        e = tot.setdefault(s, [0, 0]); e[0] += c; e[1] = max(e[1], mx)
txt = open(T + 'result.md', encoding='utf-8').read()
seg = txt[txt.index('| 3-split | multisets | largest count of bad signings met | the row allows |'):txt.index('Splits not met in any run')]
theirs = {}
for line in seg.split('\n'):
    mm = re.match(r'\| (\([0-9,]+\)) \| (\d+) \| (\d+) \| (\d+) \|', line)
    if mm: theirs[mm.group(1)] = (int(mm.group(2)), int(mm.group(3)), int(mm.group(4)))
from rows26 import ROWS
diff = 0
for s, (c, mx) in sorted(tot.items()):
    key = tuple(int(t) for t in s.strip('()').split(',') if t); allowed = ROWS[key][3] if key in ROWS else 4654
    ok = theirs.get(s) == (c, mx, allowed); diff += (not ok)
    if not ok: print('DIFFERENT', s, (c, mx, allowed), theirs.get(s))
print('eight runs: multisets', n, 'failures', fails, 'splits met', len(tot), 'rows of the text', len(theirs), 'rows that differ', diff, 'largest for another split', other)
d = json.loads(open(T + 'run-rows-52.out').read())
seg = txt[txt.index('| 3-split | multisets | largest \\|N\\| met (allowed)'):txt.index('**Fourteen elements, Lemma C14 directly**')]
t2 = {}
for line in seg.split('\n'):
    mm = re.match(r'\| (\([0-9,]+\)) \| (\d+) \| (\d+) \((\d+)\) \| (\d+) \((\d+)\) \| (\d+) \((\d+)\) \|', line)
    if mm: t2[mm.group(1)] = [int(mm.group(i)) for i in (2, 3, 5, 7, 4, 6, 8)]
d2 = sum(1 for s, v in d['rows'].items() if t2.get(s) != v)
print('run-rows-52: multisets', d['multisets'], 'by family', d['by_family'], 'failures', d['failures'], 'rows', len(d['rows']), 'rows of the text', len(t2), 'rows that differ', d2)
print('columns allowed in run-rows-52 against my rows: differ in', sum(1 for s, v in d['rows'].items() if tuple(v[4:]) != ROWS[tuple(int(t) for t in s.strip('()').split(',') if t)][:3]))
