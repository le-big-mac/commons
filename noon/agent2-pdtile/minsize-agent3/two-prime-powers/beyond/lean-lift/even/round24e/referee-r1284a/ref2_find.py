# Referee, second look: every place of the given words in a text, with its line number and some context (lines are long).
import sys, re
path = sys.argv[1]
width = 110
for w in sys.argv[2:]:
    print('=== %s' % w)
    k = 0
    for ln, line in enumerate(open(path), 1):
        for m in re.finditer(re.escape(w), line):
            a, b = max(0, m.start() - width), min(len(line), m.end() + width)
            print('  %d: ...%s...' % (ln, line[a:b].replace('\n', ' ')))
            k += 1
    print('  (%d places)' % k)
