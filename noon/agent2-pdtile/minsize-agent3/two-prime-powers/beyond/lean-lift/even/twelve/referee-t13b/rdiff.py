"""Second look: every change between the text as returned and the text now, by line (a line is a paragraph), at the level of words."""
import difflib, sys, re
d = '/home/agent3/lean/lift-check/even/twelve/t13/'
a = open(d + 'result.as-returned.md').read().split('\n'); b = open(d + sys.argv[1]).read().split('\n')
sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
out = open(sys.argv[2], 'w')
nch = 0
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == 'equal': continue
    out.write('\n######## %s  old lines %d-%d  ->  new lines %d-%d\n' % (tag, i1 + 1, i2, j1 + 1, j2))
    if tag == 'replace' and i2 - i1 == j2 - j1:
        for k in range(i2 - i1):
            x = re.split(r'(\s+)', a[i1 + k]); y = re.split(r'(\s+)', b[j1 + k])
            s2 = difflib.SequenceMatcher(None, x, y, autojunk=False)
            out.write('--- old line %d / new line %d: %s\n' % (i1 + k + 1, j1 + k + 1, a[i1 + k][:60]))
            for t, p1, p2, q1, q2 in s2.get_opcodes():
                if t == 'equal': continue
                nch += 1
                ctx = ''.join(x[max(0, p1 - 12):p1])
                out.write('  [%s] after "...%s"\n     OLD: %s\n     NEW: %s\n' % (t, ctx[-70:], ''.join(x[p1:p2]), ''.join(y[q1:q2])))
    else:
        for k in range(i1, i2): out.write('  OLD line %d: %s\n' % (k + 1, a[k][:3000]))
        for k in range(j1, j2): out.write('  NEW line %d: %s\n' % (k + 1, b[k][:200]))
out.close()
print('lines old', len(a), 'new', len(b), '; word-level changes inside replaced lines:', nch)
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag != 'equal': print(tag, 'old', i1 + 1, i2, 'new', j1 + 1, j2)
