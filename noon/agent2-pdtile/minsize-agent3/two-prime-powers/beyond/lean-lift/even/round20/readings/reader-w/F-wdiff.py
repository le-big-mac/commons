import sys, difflib, os
H = os.path.expanduser
def show(old, new, tag):
    A = open(H(old), encoding='utf-8').read().split('\n'); B = open(H(new), encoding='utf-8').read().split('\n')
    sm = difflib.SequenceMatcher(None, A, B, autojunk=False)
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == 'equal': continue
        if op == 'replace' and i2 - i1 == 1 and j2 - j1 >= 1:
            a = A[i1]
            # find which new line corresponds
            for j in range(j1, j2):
                b = B[j]
                s2 = difflib.SequenceMatcher(None, a, b, autojunk=False)
                r = s2.ratio()
                if r > 0.5:
                    for o, a1, a2, b1, b2 in s2.get_opcodes():
                        if o == 'equal': continue
                        print('%s old line %d -> new line %d [%s]' % (tag, i1 + 1, j + 1, o))
                        print('   BEFORE: ...' + a[max(0, a1 - 260):a1])
                        if a2 > a1: print('   DELETED: <<' + a[a1:a2] + '>>')
                        if b2 > b1: print('   INSERTED (%d chars): <<' % (b2 - b1) + (b[b1:b2] if b2 - b1 < 1500 else b[b1:b1 + 300] + ' [...] ' + b[b2 - 200:b2]) + '>>')
                        print('   AFTER: ' + a[a2:a2 + 160] + '...')
                        print()
                else:
                    print('%s NEW line %d (%d chars): %s [...]' % (tag, j + 1, len(b), b[:200])); print()
        else:
            for i in range(i1, i2): print('%s DELETED line %d: %s' % (tag, i + 1, A[i][:300])); print()
            for j in range(j1, j2): print('%s NEW line %d (%d chars): %s [...]' % (tag, j + 1, len(B[j]), B[j][:300])); print()
show(sys.argv[1], sys.argv[2], sys.argv[3])
