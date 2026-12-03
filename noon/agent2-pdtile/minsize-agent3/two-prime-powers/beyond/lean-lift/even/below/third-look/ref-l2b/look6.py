import re
B = '/home/agent3/lean/lift-check/even/below/'
raw = open(B + 'l2b/result.final.md', encoding='utf-8').read()
lines = raw.split('\n')
sec = 'head'
for l in lines:
    if l.startswith('## ') or l.startswith('### '):
        sec = l.strip()[:40]
    for q in ['read by nobody but', 'three largest ratios', 'three constants of the table', 'unread', 'not checked by me', 'that I did not check', 'each alone']:
        for m in re.finditer(re.escape(q), l):
            print('[%s] %r: …%s…' % (sec, q, l[max(0, m.start() - 170):m.end() + 130]))
