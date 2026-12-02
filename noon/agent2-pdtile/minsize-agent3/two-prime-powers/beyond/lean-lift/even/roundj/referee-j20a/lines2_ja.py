# Referee j20a, second look: which lines of the revised J20 text are new or changed against the text as returned.
import difflib, re
D = '/home/agent3/lean/lift-check/even/roundj/j20/'
a = open(D + 'result.as-returned.md', encoding='utf-8').read().split('\n')
b = open(D + 'result.as-at-second-look.md', encoding='utf-8').read().split('\n')
sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
tot_new = 0
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == 'equal':
        continue
    for j in range(j1, j2):
        w = len(b[j].split())
        tot_new += w
        # how much of the line is new: compare with the best old line of the hunk
        best = 0.0
        for i in range(i1, i2):
            r = difflib.SequenceMatcher(None, a[i].split(), b[j].split(), autojunk=False).ratio()
            best = max(best, r)
        print('%s new line %d (%d words; likeness to an old line of the hunk %.2f): %s' % (tag, j + 1, w, best, b[j][:90]))
    if tag == 'delete':
        for i in range(i1, i2):
            print('delete old line %d: %s' % (i + 1, a[i][:90]))
print('words in new or changed lines:', tot_new)
