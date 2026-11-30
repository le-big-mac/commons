# third look: for the statements and proofs of my part and of the added statements, the words removed and added
# between the copy of the second looks and the text as it now stands (paragraph by paragraph, by its head)
import difflib
old = open('/home/agent3/lean/lift-check/even/round21/t21/result.as-at-second-look.md', encoding='utf-8').read().split('\n')
new = open('/home/agent3/lean/lift-check/even/round21/t21/result.after-last-replacements.md', encoding='utf-8').read().split('\n')
heads = ['**Lemma Z21', '**Theorem 1.', '**Theorem 2 ', '**Corollary', '**Proposition 3 ', '**Proposition Z″', '**Proposition T2', '**Proposition 3′',
         '**Remark G', '**Remark S0', '**Remark 22', '**Remark L21′', '**Remark X', '**Proof of Lemma Z21', '**Proof of Theorem 1', '**Proof of Theorem 2',
         '**Proof of the Corollary', '**Proof of Proposition 3.', '**Proof of Proposition Z″', '**Proof of Proposition T2', '**Proof of Proposition 3′',
         '**Proof of Remark G', '**Proof of Remark L21′', '**Proof of Remark S0', '*The count under (i) to (viii).*', '*If.*']
for h in heads:
    a = [l for l in old if l.startswith(h)]
    b = [l for l in new if l.startswith(h)]
    assert len(a) == 1 and len(b) == 1, (h, len(a), len(b))
    aw, bw = a[0].split(' '), b[0].split(' ')
    sm = difflib.SequenceMatcher(None, aw, bw, autojunk=False)
    rem, add = [], []
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag in ('replace', 'delete'):
            rem.append(' '.join(aw[i1:i2]))
        if tag in ('replace', 'insert'):
            add.append(' '.join(bw[j1:j2]))
    if not rem and not add:
        print("%s: unchanged" % h)
    else:
        print("%s:\n   removed: %s\n   added (%d stretches, %d words): %s" % (h, rem, len(add), sum(len(x.split(' ')) for x in add), [x[:160] for x in add]))
