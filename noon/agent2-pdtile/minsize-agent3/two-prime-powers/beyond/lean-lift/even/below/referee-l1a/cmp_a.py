# cmp_a.py (referee): are the statements in the author's report the statements of the text, line for line?
t = open('/home/agent3/lean/lift-check/even/below/l1/result.as-returned.md', encoding='utf-8').read().split('\n')
r = open('/home/agent3/lean/lift-check/even/below/report-l1.md', encoding='utf-8').read().split('\n')
t2 = open('/home/agent3/lean/lift-check/even/below/l1/result.md', encoding='utf-8').read().split('\n')
print('result.md equals result.as-returned.md:', t == t2)
a = t.index('## 2. The statements') + 1
b = t.index('## 3. The proofs')
ts = [l for l in t[a:b] if l.strip()]
a = r.index('## The statements as proved, word for word') + 1
b = next(i for i, l in enumerate(r) if l.startswith('Words of my own in these'))
rs = [l for l in r[a:b] if l.strip()]
print('lines of statements: text %d, report %d; equal line for line: %s' % (len(ts), len(rs), ts == rs))
for i, (x, y) in enumerate(zip(ts, rs)):
    if x != y:
        print('differs at statement line', i); print(' text  :', x[:200]); print(' report:', y[:200])
# where the sentence about 0.7934 stands
for name, L in (('text', t), ('report', r)):
    for i, l in enumerate(L, 1):
        if 'below 0.7934' in l:
            j = l.index('below 0.7934')
            print('%s line %d: …%s…' % (name, i, l[max(0, j - 150):j + 80]))
