import re
B = '/home/agent3/lean/lift-check/even/below/'
for r in ['r', 'j', 't26', 'sa', 'sb', 'l1', 't200', 'l2a', 'l2b', 'e']:
    t = re.sub(r'\s+', ' ', open(B + r + '/result.final.md', encoding='utf-8').read())
    print(r, {s: t.count(s) for s in ('Remark N10', 'N10', 'Remark N6', 'Remark N9', 'Theorem N (c)', 'Theorem N (b)', 'Theorem N (a)', 'Proposition N5', 'n1/')})
