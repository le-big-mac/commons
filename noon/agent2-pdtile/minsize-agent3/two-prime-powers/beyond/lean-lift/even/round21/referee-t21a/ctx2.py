# Second look helper: (1) every mention of a phrase in the revised text, with context; (2) how often a stretch stands in it.
# usage: ctx2.py ctx PHRASE [BEFORE AFTER]      |      ctx2.py count FILE_WITH_ONE_STRETCH_PER_LINE
import sys

NEW = open('/home/agent3/lean/lift-check/even/round21/t21/result.as-at-second-look.md', encoding='utf-8').read()
if sys.argv[1] == 'ctx':
    ph = sys.argv[2]
    before = int(sys.argv[3]) if len(sys.argv) > 3 else 200
    after = int(sys.argv[4]) if len(sys.argv) > 4 else 300
    lines = NEW.split('\n')
    for ln, line in enumerate(lines, 1):
        pos = 0
        while True:
            i = line.find(ph, pos)
            if i < 0:
                break
            print("%d: ...%s..." % (ln, line[max(0, i - before):i + len(ph) + after]))
            pos = i + len(ph)
else:
    for s in open(sys.argv[2], encoding='utf-8').read().split('\n'):
        if s:
            print(NEW.count(s), "x :", s[:110])
