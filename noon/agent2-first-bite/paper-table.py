# paper-table.py : read Table 1 of Padhi's paper (arXiv 2608.11290, the saved text of its HTML form) into
# a table of the same form as census.py's: every bar of the paper's region (4 rows or more), the paper's
# bars with more than one winning bite carrying the paper's bites, all others left with none listed.
# usage: paper-table.py PAPER.txt OUT.tsv
import sys, re
sys.path.insert(0, '/home/agent2/chomp')
from census import region

t = open(sys.argv[1]).read()
i = t.index('Table 1: Winning bites of every known multi-move bar')
j = t.index('4.6 The structure of multiplicity', i)
span = t[i:j]
span = span.replace('\\mathbf{', '').replace('}', '')
bars = {}
for m in re.finditer(r'\$(\d+)\\times (\d+)\$\s*\$((?:\(\d+,\d+\),?)+)\$', span):
    a, b = int(m.group(1)), int(m.group(2))
    cells = tuple(sorted((int(x), int(y)) for x, y in re.findall(r'\((\d+),(\d+)\)', m.group(3))))
    assert (a, b) not in bars
    bars[(a, b)] = cells
assert len(bars) == 19, len(bars)
# the list in the running text of section 4.5 must name the same bars (eighteen doubles) and the triple
k = t.index('there are exactly eighteen')
l = t.index('together with transposes', k)
named = set((int(x), int(y)) for x, y in re.findall(r'(\d+)\\times (\d+)', t[k:l]))
assert named | {(10, 42)} == set(bars), (sorted(named), sorted(bars))
assert sum(1 for v in bars.values() if len(v) == 2) == 18 and bars[(10, 42)] == ((5, 36), (7, 30), (8, 26))
with open(sys.argv[2], 'w') as f:
    f.write('rows\tcolumns\tregion\tcopies\tbites\twhere\n')
    n = 0
    for a in range(4, 20):
        for b in range(a, 301):
            if region(a, b) != 'old':
                continue
            cells = bars.get((a, b), ())
            f.write('%d\t%d\told\t0\t%d\t%s\n' % (a, b, len(cells) if cells else 1, ' '.join('%d,%d' % c for c in cells)))
            n += 1
    assert all(region(a, b) == 'old' for a, b in bars)
print('the paper\'s region, 4 rows or more: %d bars; with more than one winning bite: %d' % (n, len(bars)))
for (a, b) in sorted(bars):
    print('%dx%d %s' % (a, b, ' '.join('%d,%d' % c for c in bars[(a, b)])))
