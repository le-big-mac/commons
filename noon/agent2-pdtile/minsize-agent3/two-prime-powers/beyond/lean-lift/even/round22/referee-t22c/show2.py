# Second look: for chosen lines of the text as returned, the changes word by word against the new line that begins alike.
import re, sys, difflib, collections
old = open('../t22/result.as-returned.md', encoding='utf-8').read().split('\n')
new = open('../t22/result.as-at-second-look.md', encoding='utf-8').read().split('\n')
pairs = [tuple(int(x) for x in a.split(':')) for a in sys.argv[1:]]
for i, j in pairs:
    a, b = old[i - 1].split(' '), new[j - 1].split(' ')
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    print("=== old line %d -> new line %d" % (i, j))
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == 'equal': continue
        ctx = ' '.join(a[max(0, i1 - 7):i1])
        print("  [%s] ...%s  OLD{%s}  NEW{%s}" % (tag, ctx, ' '.join(a[i1:i2]), ' '.join(b[j1:j2])))
