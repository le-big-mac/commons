# pdiff2.py -- second look: the other statements as returned: what was removed or replaced (old side only), and the numbers.
import difflib, re
D = '/home/agent3/lean/lift-check/even/round20/r866/'
old = open(D + 'result.as-returned.md', encoding='utf-8').read().split('\n')
new = open(D + 'result.as-at-second-look.md', encoding='utf-8').read().split('\n')
heads = ['**Fact X14 ', '**Lemma S866 (', '- (a) S′', '- (b) If neither', '- (c) If both', '- (d) If B', '**Theorem R866 (', '**Corollary ',
         '**Proof of Fact X14.', '**Proof of Lemma S866.', '*(b).*', '*(c).*', '*(d).*', '**Proof of Theorem R866.', '**Proof of the Corollary.']
num = re.compile(r'\d+')
for h in heads:
    o = [l for l in old if l.startswith(h)]
    n = [l for l in new if l.startswith(h)]
    assert len(o) == 1 and len(n) == 1, (h, len(o), len(n))
    if o[0] == n[0]:
        print('SAME     ', h)
        continue
    a, b = o[0].split(' '), n[0].split(' ')
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    gone = [' '.join(a[i1:i2]) for tag, i1, i2, j1, j2 in sm.get_opcodes() if tag in ('replace', 'delete')]
    lost = [x for g in gone for x in num.findall(g)]
    print('CHANGED  ', h, '| old words removed or replaced:', [g[:90] for g in gone], '| numbers among them:', lost)
