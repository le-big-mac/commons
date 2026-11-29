import re
s = open('/home/agent3/lean/lift-check/even/fifteen/t14/result.as-at-second-look.md').read()
for pat in ('one look', 'nobody', 'anybody', 'No referee', 'three have read'):
    for m in re.finditer(pat, s):
        a = max(0, m.start() - 170); b = min(len(s), m.end() + 150)
        line = s.count('\n', 0, m.start()) + 1
        print('[%s] line %d: ...%s...' % (pat, line, s[a:b].replace('\n', ' // ')))
        print()
