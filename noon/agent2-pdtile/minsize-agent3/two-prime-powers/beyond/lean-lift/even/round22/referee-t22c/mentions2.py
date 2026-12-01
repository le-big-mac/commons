# Second look: every mention of the third referee (and "the third's") in the revised text, with its context.
import re
t = open('../t22/result.as-at-second-look.md', encoding='utf-8').read()
seen = 0
for m in re.finditer(r"third referee|the third's|The third read|\(third,", t):
    a, b = max(0, m.start() - 130), min(len(t), m.end() + 210)
    line = t.count('\n', 0, m.start()) + 1
    print("L%d: ...%s..." % (line, t[a:b].replace('\n', ' ')))
    seen += 1
print(seen, "mentions")
