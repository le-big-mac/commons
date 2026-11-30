import difflib, sys
for n in sys.argv[1:]:
    a = open('../as-first-read/' + n, encoding='utf-8').read().split(' ')
    b = open('../' + n, encoding='utf-8').read().split(' ')
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    print('=====', n)
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == 'equal': continue
        print('[%s] -: %s\n      +: %s\n      (before: …%s)' % (tag, ' '.join(a[i1:i2]), ' '.join(b[j1:j2]), ' '.join(b[max(0, j1 - 8):j1])))
