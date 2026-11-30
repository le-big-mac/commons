# pdiff.py -- second look: the paragraphs of my part, as returned against as at the second look, word by word.
import difflib, re, sys
D = '/home/agent3/lean/lift-check/even/round20/r866/'
old = open(D + 'result.as-returned.md', encoding='utf-8').read().split('\n')
new = open(D + 'result.as-at-second-look.md', encoding='utf-8').read().split('\n')
heads = ['**Fact 3 ', '**Lemma L6 ', '**Lemma L8 ', '**Lemma III866 ', 'Lemma T is used in the form', '**Proof of Fact 3.', '**Proof of Lemma L6.', '**Proof of Lemma L8.',
         '- (4,2,2), classes', '- (6,2), classes', '- (5,3), classes', '- (6,1,1) and (4,3,1).', '- (3,3,2), classes', 'In every case each signing',
         '**Proof of Lemma III866.', '  F := ', '*Step 1.*', '- a_C < a_1 < a_2:', '- a_1 < a_C < a_2:', '- a_C < a_1 = a_2:', '(`maxiii.py` forms']
for h in heads:
    o = [l for l in old if l.startswith(h)]
    n = [l for l in new if l.startswith(h)]
    assert len(o) == 1 and len(n) == 1, (h, len(o), len(n))
    if o[0] == n[0]:
        print('SAME     ', h)
        continue
    a, b = o[0].split(' '), n[0].split(' ')
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    print('CHANGED  ', h)
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag != 'equal':
            print('     %-7s old: [%s]' % (tag, ' '.join(a[i1:i2])[:400]))
            print('             new: [%s]' % ' '.join(b[j1:j2])[:700])
