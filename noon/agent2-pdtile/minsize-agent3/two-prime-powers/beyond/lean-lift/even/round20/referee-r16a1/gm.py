import re, sys
F = '/home/agent3/lean/lift-check/even/round20/r16a/result.as-at-second-look.md'
pat = re.compile(r"first referee|first report|the first's|The first read|referee-r16a1|uw\.py|first's")
for i, l in enumerate(open(F).read().split('\n'), 1):
    if 37 <= i < 212 or i >= 470: continue
    for m in pat.finditer(l):
        s = max(0, m.start() - 230); e = min(len(l), m.end() + 300)
        print(i, ':', l[s:e].replace('\n', ' '))
        print()
