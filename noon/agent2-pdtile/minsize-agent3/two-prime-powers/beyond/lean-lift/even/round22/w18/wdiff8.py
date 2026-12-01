"""word-level view of what changed between the frozen text and result.md (changed stretches with a little context)"""
import difflib, re
a = open('result.as-at-second-look.md', encoding='utf-8').read().split('\n'); b = open('result.md', encoding='utf-8').read().split('\n')
sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == 'equal': continue
    if tag == 'insert' or (i2 - i1) != (j2 - j1):
        print('@@ lines %d-%d -> %d-%d (%s): %d new lines' % (i1+1, i2, j1+1, j2, tag, j2-j1)); continue
    for k in range(i2 - i1):
        x = re.findall(r'\S+|\s+', a[i1+k]); y = re.findall(r'\S+|\s+', b[j1+k])
        m = difflib.SequenceMatcher(None, x, y, autojunk=False)
        for t, p1, p2, q1, q2 in m.get_opcodes():
            if t == 'equal': continue
            print('@@ line %d: …%s [-%s-] {+%s+} %s…' % (j1+k+1, ''.join(x[max(0,p1-8):p1]), ''.join(x[p1:p2]), ''.join(y[q1:q2]), ''.join(x[p2:p2+6])))
