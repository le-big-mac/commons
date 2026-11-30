import re, sys
L = open('../note.candidate.md', encoding='utf-8').read().split('\n')
sec = '-'
for i, l in enumerate(L, 1):
    m = re.match(r'## (\d+)\.', l)
    if m: sec = m.group(1)
    if l.startswith('## Files'): sec = 'Files'
    if sec == '36': continue
    for m in re.finditer(r'\[Added @@NOW@@ UTC, 30 November: ([^\]]{0,60})', l):
        a = max(0, m.start() - 150)
        print('line %d, section %s: …%s || %s…' % (i, sec, l[a:m.start()].replace('\n', ' '), m.group(1)))
