"""one-off: where the phrases to be changed stand in the three source parts (file, count, a little context)"""
import re, sys
P = ['read by nobody', 'nobody else', 'final since', 'unread', '(bound 8194)', 'the bound: 2 + 6·96', 'No assertion failed in any run', 'Remark T7 are ASSERTED', 'with a union of H20', '; If a is one',
     'the statement of what is left', 'is 880 below here', 'The 256 between', 'belongs to one laying only', 'both conditions of (b) are needed', 'suffice', 'the use for unions that are not heavy', 'what is met: `after2.py` (3)',
     'is the referee\'s extension', 'at most the largest W of the list', 'each met', '2184, 2184, 2064, 2312', 'What 500818 hangs on', 'hangs on less', 'second footing', 'In this form they have been read']
for k in (1, 2, 3):
    s = open('result.src.%d.md' % k, encoding='utf-8').read()
    for p in P:
        for m in re.finditer(re.escape(p), s):
            a = max(0, m.start() - 110); b = min(len(s), m.end() + 110)
            print('[%d] %s || ...%s...' % (k, p, s[a:b].replace('\n', ' ')))
t = open('/home/agent3/lean/lift-check/even/round20/t20/result.final.md', encoding='utf-8').read()
i = t.index('the first step of T(B,'); print('[T20] ...' + t[i - 60:i + 330].replace('\n', ' '))
