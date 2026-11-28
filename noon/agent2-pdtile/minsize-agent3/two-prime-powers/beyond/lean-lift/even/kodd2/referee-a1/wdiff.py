# word-level diff of two files, line by line (lines are paragraphs); prints for each changed paragraph the changed
# word runs with a little context
import sys, difflib
a = open(sys.argv[1]).read().split('\n')
b = open(sys.argv[2]).read().split('\n')
sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == 'equal':
        continue
    print('=== %s old lines %d-%d, new lines %d-%d' % (tag, i1 + 1, i2, j1 + 1, j2))
    if tag == 'replace' and i2 - i1 == j2 - j1:
        for k in range(i2 - i1):
            wa, wb = a[i1 + k].split(' '), b[j1 + k].split(' ')
            s2 = difflib.SequenceMatcher(None, wa, wb, autojunk=False)
            print('  -- paragraph old %d / new %d (starts: %s)' % (i1 + k + 1, j1 + k + 1, ' '.join(wb[:8])))
            for t, x1, x2, y1, y2 in s2.get_opcodes():
                if t == 'equal':
                    continue
                print('     [%s] OLD: …%s «%s» | NEW: «%s»' % (t, ' '.join(wa[max(0, x1 - 6):x1]), ' '.join(wa[x1:x2]), ' '.join(wb[y1:y2])))
    else:
        for k in range(i1, i2):
            print('  OLD %d: %s' % (k + 1, a[k][:300]))
        for k in range(j1, j2):
            print('  NEW %d: %s' % (k + 1, b[k][:300] + (' …[%d chars]' % len(b[k]) if len(b[k]) > 300 else '')))
