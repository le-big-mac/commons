D = '/home/agent3/lean/lift-check/even/below/'
new = open(D + 'l1/result.as-at-second-look.md', encoding='utf-8').read().split('\n')
acc = open(D + 'report-l1-after-referees.md', encoding='utf-8').read().split('\n')
a = acc.index('## The new title, first sentence and part 0') + 1
al = [l for l in acc[a:] if l.strip()]
b = new.index('## 1. Setting and words')
nl = [l for l in new[:b] if l.strip()]
print('title, first sentence and part 0: the account\'s copy %d lines, the text\'s %d lines; equal line for line: %s' % (len(al), len(nl), al == nl))
