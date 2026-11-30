# prints the contexts of the phrases about readings in result.md (no counting of signings; run through the cap script)
import re
s = open('result.md').read()
for pat in ('read by nobody', 'unread', 'need a reader', 'nobody else'):
    for m in re.finditer(pat, s, flags=re.I):
        a, b = max(0, m.start() - 150), min(len(s), m.end() + 110)
        line = s.count('\n', 0, m.start()) + 1
        print('%s | line %d | %s' % (pat, line, s[a:b].replace('\n', ' ⏎ ')))
