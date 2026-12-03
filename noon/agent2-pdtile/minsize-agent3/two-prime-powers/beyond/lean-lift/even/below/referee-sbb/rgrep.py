# Referee: phrases in the revised text, with their line and a little context (the lines are long)
import sys
T = open('../sb/result.as-at-second-look.md').read().split('\n')
for w in sys.argv[1:]:
    hits = []
    for i, l in enumerate(T, 1):
        s = 0
        while True:
            j = l.find(w, s)
            if j < 0:
                break
            hits.append((i, l[max(0, j - 100):j + len(w) + 120].replace('\n', ' ')))
            s = j + len(w)
    print('=== %r: %d occurrences' % (w, len(hits)))
    for i, c in hits[:14]:
        print('   line %d: …%s…' % (i, c))
