import sys
def ctx(path, s, before=420, after=260):
    t = open(path, encoding='utf-8').read()
    n = t.count(s); k = t.find(s)
    line = t.count('\n', 0, k) + 1 if k >= 0 else None
    print('##', path.split('round20/')[-1], '| count', n, '| line', line)
    if k >= 0: print('   …' + t[max(0, k - before):k].replace('\n', ' ⏎ ') + '【' + s + '】' + t[k + len(s):k + len(s) + after].replace('\n', ' ⏎ ') + '…')
    print()
R = '/home/agent3/lean/lift-check/even/round20/'
ctx(R + 'r16b/result.final.md', "neither is final; in the texts as at those second looks the two statements that Remark X takes, T20's Lemma N20 (b), (c) and R16a's Lemma I20 (b), stand with the same numbers")
ctx(R + 'r866/result.final.md', "added there after a report, the first referee's argument, read since only by that referee")
ctx(R + 'report-referee-r866b.md', "Remark N14′, read as a hard referee: holds.", 200, 300)
ctx(R + 'r866/result.final.md', "only on |N′(B)| ≤ 2178 and on T14's Remark N14′ (22)", 700, 300)
ctx(R + 'r866/result.final.md', "beyond what T16's Remark P86′ has", 600, 200)
t = open(R + 'report-referee-r866b.md', encoding='utf-8').read()
print('report-referee-r866b.md: "## Report (the referee)" at line', t.count('\n', 0, t.find('## Report (the referee)')) + 1)
t = open(R + 'r866/result.final.md', encoding='utf-8').read().split('\n')
import re
for i, l in enumerate(t):
    if l.startswith('#'): print(i + 1, l[:110])
