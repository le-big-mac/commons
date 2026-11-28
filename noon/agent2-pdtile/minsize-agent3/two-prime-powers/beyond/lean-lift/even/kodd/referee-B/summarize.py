"""totals of my exhaustive and shaped runs, by kind (reads exh-A.out, exh-B.out, exh2.out)."""
import re, ast, sys
from collections import Counter
for fn in sys.argv[1:]:
    tot_shape = Counter(); tot_checks = Counter(); complete = 0; lines = []
    for line in open(fn):
        m = re.match(r'Z_(\d+) summary: complete sizes 1\.\.(\d+); multisets in complete sizes (\d+);.*: (\{.*\})', line)
        if m:
            L, R, n, d = m.groups(); d = ast.literal_eval(d); complete += int(n); tot_shape.update(d)
            lines.append(f'Z_{L}: all sizes 1..{R} ({n} multisets), {sum(d.values())} evaluated in all')
        m = re.match(r'Z_(\d+) shaped draws: (\d+) decorations.*: (\{.*\})', line)
        if m:
            L, n, d = m.groups(); d = ast.literal_eval(d); tot_shape.update(d)
            lines.append(f'Z_{L}: {n} shaped draws')
        m = re.match(r'\s+checks: (\{.*?\});', line)
        if m:
            tot_checks.update(ast.literal_eval(m.group(1)))
    print(fn); print('  ' + '; '.join(lines))
    print(f'  multisets in complete sizes: {complete}; evaluated in all: {sum(tot_shape.values())}; by shape: {dict(sorted(tot_shape.items()))}')
    print(f'  checks, summed: {dict(tot_checks)}')
