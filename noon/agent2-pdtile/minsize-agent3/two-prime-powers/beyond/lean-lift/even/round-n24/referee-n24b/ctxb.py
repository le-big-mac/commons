# Referee n24b, second look: print the context of given strings in given lines of the revised text (reading aid only)
import re, sys
path = '/home/agent3/lean/lift-check/even/round-n24/n24/result.as-at-second-look.md'
lines = open(path, encoding='utf-8').read().split('\n')
pats = ['14946', '27952', '27432', '28584', '27126', '1632', '2176', ' 240', ' 320', 'at most 40', 'at most 10 ', 'Remark R16', 'Remark R18', ' 34 ', ' 136']
want = [int(x) for x in sys.argv[1:]]
for n in want:
    s = lines[n - 1]
    seen = []
    for p in pats:
        for m in re.finditer(re.escape(p), s):
            a, b = max(0, m.start() - 170), min(len(s), m.end() + 170)
            if any(abs(a - x) < 120 for x in seen):
                continue
            seen.append(a)
            print('== line', n, '[' + p.strip() + ']:', s[a:b].replace('\n', ' '))
