# word-level differences between the text as returned and the text as it stands, hunk by hunk (line hunks of plain diff)
import difflib, sys, re
a = open('/home/agent3/lean/lift-check/even/kwall/w3/result.as-returned.md').read().split('\n')
b = open('/home/agent3/lean/lift-check/even/kwall/w3/result.md').read().split('\n')
sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
n = 0
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == 'equal': continue
    n += 1
    print("=== place %d: %s old lines %d-%d, new lines %d-%d" % (n, tag, i1+1, i2, j1+1, j2))
    old = ' \n '.join(a[i1:i2]).split(' '); new = ' \n '.join(b[j1:j2]).split(' ')
    if j2 - j1 > 12 and i2 - i1 <= 1:
        print("   (a block of %d new lines; first words: %s)" % (j2 - j1, ' '.join(new[:25]))); 
        if i2 - i1 == 0: continue
    w = difflib.SequenceMatcher(None, old, new, autojunk=False)
    for t, x1, x2, y1, y2 in w.get_opcodes():
        if t == 'equal': continue
        ctx0 = ' '.join(old[max(0, x1-6):x1]); 
        print("   [%s] ...%s  OLD{%s}  NEW{%s}" % (t, ctx0, ' '.join(old[x1:x2]), ' '.join(new[y1:y2])))
print("places:", n)
