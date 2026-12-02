# Referee: word-level differences between the text as returned and the text at the second look, paragraph by paragraph.
import difflib, sys, re
d = '/home/agent3/lean/lift-check/even/round24e/t24/'
A = open(d + 'result.as-returned.md', encoding='utf-8').read().split('\n')
B = open(d + 'result.as-at-second-look.md', encoding='utf-8').read().split('\n')
sm = difflib.SequenceMatcher(None, A, B, autojunk=False)
mode = sys.argv[1]
skipfrom = int(sys.argv[2]) if len(sys.argv) > 2 else 10 ** 9
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == 'equal':
        continue
    if mode == 'lines':
        print(tag, 'old lines %d-%d' % (i1 + 1, i2), '-> new lines %d-%d' % (j1 + 1, j2))
        continue
    if tag == 'replace' and i2 - i1 == j2 - j1:
        for k in range(i2 - i1):
            a = re.findall(r'\S+', A[i1 + k]); b = re.findall(r'\S+', B[j1 + k])
            if j1 + k + 1 >= skipfrom:
                continue
            s2 = difflib.SequenceMatcher(None, a, b, autojunk=False)
            for t, a1, a2, b1, b2 in s2.get_opcodes():
                if t == 'equal':
                    continue
                print('[new line %d] ...%s {-%s-} {+%s+} %s...' % (j1 + k + 1, ' '.join(a[max(0, a1 - 6):a1]), ' '.join(a[a1:a2]), ' '.join(b[b1:b2]), ' '.join(a[a2:a2 + 5])))
    else:
        print(tag, 'old lines %d-%d' % (i1 + 1, i2), '-> new lines %d-%d (not paired)' % (j1 + 1, j2))
