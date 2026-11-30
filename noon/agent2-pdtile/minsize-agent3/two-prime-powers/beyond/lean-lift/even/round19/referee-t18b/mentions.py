# Second look: every stretch of the revised text that names the second referee or its report, with its line number.
import re
txt = open('/home/agent3/lean/lift-check/even/round19/t18/result.as-at-second-look.md', encoding='utf-8').read().split('\n')
k = 0
for ln, line in enumerate(txt, 1):
    for m in re.finditer(r"second referee|second report|report-referee-t18b", line):
        k += 1
        a, b = max(0, m.start() - 230), min(len(line), m.end() + 330)
        print(k, 'line', ln, ':', line[a:b].replace('\n', ' '))
        print()
