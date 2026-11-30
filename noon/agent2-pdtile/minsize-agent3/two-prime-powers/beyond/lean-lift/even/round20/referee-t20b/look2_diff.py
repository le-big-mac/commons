# second look: what changed in the lines of my part between the text as returned and the text at the second look
import difflib, re, sys
A = open('../t20/result.as-returned.md').read().split('\n')
B = open('../t20/result.as-at-second-look.md').read().split('\n')
heads = ['**Lemma L173', '**Lemma L155', '**Lemma P108', '**Lemma P126', '**Lemma P866', '**Proof of Lemma L173', '**Proof of Lemma L155',
         '**Proof of Lemma P108', '**Proof of Lemma P126', '**Proof of Lemma P866', '**Proof of Theorem A20', '**Theorem A20', '**Corollary B20',
         '**Proof of Corollary B20', '**Rules for the rows', '**Proof of the Rules']
def find(L, h):
    r = [x for x in L if x.startswith(h)]
    assert len(r) == 1, (h, len(r))
    return r[0]
for h in heads:
    a, b = find(A, h), find(B, h)
    if a == b:
        print('IDENTICAL:', h)
        continue
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    print('CHANGED:', h)
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag != 'equal':
            print('   %s: OLD [%s] -> NEW [%s]' % (tag, a[max(0, i1 - 40):i2 + 20] if tag != 'insert' else a[max(0, i1 - 40):i1], b[j1:j2][:900]))
# table rows
ra = [x for x in A if x.startswith('| (') and x.count('|') >= 8]
rb = [x for x in B if x.startswith('| (') and x.count('|') >= 8]
ta = {x.split('|')[1].strip(): x for x in ra[:44]}
tb = {x.split('|')[1].strip(): x for x in rb[:44]}
print('table rows as returned %d, now %d' % (len(ta), len(tb)))
for k in ta:
    if ta[k] != tb.get(k):
        print('ROW CHANGED:\n   ', ta[k], '\n   ', tb.get(k))
