# look3.py -- J's text: where the evenness of |N'(B)| is stated and proved (read only).
import re
t = open('/home/agent3/lean/lift-check/even/below/j/result.final.md', encoding='utf-8').read().replace('\n', ' ')
for st in ['closed under negat', 'negating all signs', '|N′(B)| is even', 'is even', '**(J3)', '(J3)**', '- **(J3)', '(J3) ']:
    hits = [m.start() for m in re.finditer(re.escape(st), t)]
    print('=== stem %r: %d places' % (st, len(hits)))
    for h in hits[:3]:
        print('   ...' + t[max(0, h - 350): h + 450] + '...')
        print()
