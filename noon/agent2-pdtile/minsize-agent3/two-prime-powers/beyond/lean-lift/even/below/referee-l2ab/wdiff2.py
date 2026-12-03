# wdiff2.py -- referee, second look: word-level differences between the text as returned and the revised text,
# line by line (the paragraphs are single lines); prints each changed span with a few words of context.
import difflib, sys
old = open('/home/agent3/lean/lift-check/even/below/l2a/result.as-returned.md').read().split('\n')
new = open('/home/agent3/lean/lift-check/even/below/l2a/result.as-at-second-look.md').read().split('\n')
sm = difflib.SequenceMatcher(None, old, new, autojunk=False)
CTX = 7
nadd = ndel = 0
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == 'equal':
        continue
    o = ' \n '.join(old[i1:i2]).split(' ')
    n = ' \n '.join(new[j1:j2]).split(' ')
    print('=' * 20, 'old lines %d-%d -> new lines %d-%d (%d -> %d words)' % (i1 + 1, i2, j1 + 1, j2, len(o), len(n)))
    wm = difflib.SequenceMatcher(None, o, n, autojunk=False)
    for t, a1, a2, b1, b2 in wm.get_opcodes():
        if t == 'equal':
            continue
        ndel += a2 - a1; nadd += b2 - b1
        pre = ' '.join(n[max(0, b1 - CTX):b1])
        post = ' '.join(n[b2:b2 + CTX])
        print('  … %s [-%s-] {+%s+} %s …' % (pre, ' '.join(o[a1:a2]), ' '.join(n[b1:b2]), post))
print('words deleted %d, words added %d' % (ndel, nadd))
