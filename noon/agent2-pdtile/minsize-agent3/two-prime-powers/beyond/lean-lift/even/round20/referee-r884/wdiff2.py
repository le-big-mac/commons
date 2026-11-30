# word-level differences between the text as returned and the text at the second look, paragraph by paragraph
import difflib, sys
a = open('/home/agent3/lean/lift-check/even/round20/r884/result.as-returned.md').read().split('\n')
b = open('/home/agent3/lean/lift-check/even/round20/r884/result.as-at-second-look.md').read().split('\n')
lo = int(sys.argv[1]); hi = int(sys.argv[2])     # range of lines of the NEW text to show
sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == 'equal': continue
    if j2 < lo or j1 > hi: continue
    if tag == 'replace' and (i2 - i1) == (j2 - j1):
        for k in range(i2 - i1):
            wa = a[i1 + k].split(' '); wb = b[j1 + k].split(' ')
            s2 = difflib.SequenceMatcher(None, wa, wb, autojunk=False)
            print('=== new line', j1 + k + 1, '(old line', i1 + k + 1, ') starts:', ' '.join(wb[:8]))
            for t, x1, x2, y1, y2 in s2.get_opcodes():
                if t == 'equal': continue
                print('   [%s] ...%s  {-%s-}  {+%s+}  %s...' % (t, ' '.join(wa[max(0, x1 - 6):x1]), ' '.join(wa[x1:x2]), ' '.join(wb[y1:y2]), ' '.join(wa[x2:x2 + 4])))
    else:
        print('=== %s: old lines %d-%d, new lines %d-%d' % (tag, i1 + 1, i2, j1 + 1, j2))
        for k in range(i1, i2): print('   OLD %d: %s' % (k + 1, a[k][:300] + (' ...[%d chars]' % len(a[k]) if len(a[k]) > 300 else '')))
        for k in range(j1, j2): print('   NEW %d: %s' % (k + 1, b[k][:200] + (' ...[%d chars]' % len(b[k]) if len(b[k]) > 200 else '')))
