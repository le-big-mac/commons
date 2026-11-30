import difflib, re, sys
D = '/home/agent3/pq2/rule-drafts/round-sec36/'
for name in ('checked.txt',):
    a = open(D + 'as-first-read/' + name, encoding='utf-8').read()
    b = open(D + name, encoding='utf-8').read()
    A = re.findall(r'\S+|\s+', a); B = re.findall(r'\S+|\s+', b)
    sm = difflib.SequenceMatcher(None, A, B, autojunk=False)
    print('=====', name)
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == 'equal': continue
        print('[%s] OLD: %s' % (tag, ''.join(A[i1:i2]).strip()))
        print('      NEW: %s' % ''.join(B[j1:j2]).strip())
        print('      (before: …%s)' % ''.join(B[max(0, j1 - 16):j1])[-90:])
