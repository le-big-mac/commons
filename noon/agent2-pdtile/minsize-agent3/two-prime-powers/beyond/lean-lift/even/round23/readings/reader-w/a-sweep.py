"""stale sweep: print snippets around each hit of the given patterns in a candidate page, with section labels"""
import re, sys
from fractions import Fraction as Fr
D = '/home/agent3/pq2/rule-drafts/round-sec38/'
page = sys.argv[1]; w = int(sys.argv[2]); pats = sys.argv[3:]
t = open(D + page + '.candidate.md', encoding='utf-8').read()
heads = [(m.start(), m.group(0)[:28]) for m in re.finditer(r'^## .*$', t, flags=re.M)]
def sec_of(i):
    h = [x for (p, x) in heads if p <= i]
    return h[-1] if h else '(head)'
print('fractions:', Fr(836512, 4194304), Fr(836930, 4194304), Fr(947100, 8388608), Fr(836120, 4194304))
for p in pats:
    hits = [m.start() for m in re.finditer(p, t)]
    print('=' * 10, repr(p), len(hits), 'hits')
    for i in hits:
        s = sec_of(i)
        if s.startswith('## 38.'): continue
        a = max(0, i - w); b = min(len(t), i + w)
        print('[%s | line %d] …%s…' % (s, t.count('\n', 0, i) + 1, t[a:b].replace('\n', ' ⏎ ')))
        print()
