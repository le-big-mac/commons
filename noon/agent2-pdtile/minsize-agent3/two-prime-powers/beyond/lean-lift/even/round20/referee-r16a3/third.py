# third.py -- second look: every place of the revised text (outside part 8 and the places already read) that names the third referee
import re
lines = open('/home/agent3/lean/lift-check/even/round20/r16a/result.as-at-second-look.md').read().split('\n')
for n in (48, 169, 171, 297, 300, 303, 306, 354, 356, 360, 362, 364, 366, 399, 401, 403, 405, 407):
    l = lines[n - 1]
    for m in re.finditer(r'third|Corollary R20-T|Remark H20′|Remark R20‴|Remark W20″', l):
        a, b = max(0, m.start() - 230), min(len(l), m.end() + 330)
        print("line %d: …%s…" % (n, l[a:b])); break
