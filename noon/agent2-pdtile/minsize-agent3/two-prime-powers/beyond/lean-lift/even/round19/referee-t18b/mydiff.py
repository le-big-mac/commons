# Second look: what changed in the lines of my part (statements and proofs), by words.
import difflib, re, sys
old = open('/home/agent3/lean/lift-check/even/round19/t18/result.as-returned.md', encoding='utf-8').read().split('\n')
new = open('/home/agent3/lean/lift-check/even/round19/t18/result.as-at-second-look.md', encoding='utf-8').read().split('\n')
heads = ['**Lemma K6 ', '**Lemma 666 ', '**Lemma E666 ', '- (1) |S′|', '- If at some level i of 5', '- (7) So, with Lemma N18', '**Theorem M ', '**Remark M ',
         '**Proof of Lemma K6.', '**Proof of Lemma 666.', '- j_1 < j_2 < j_3, K_1 and K_2 exact', '- j_1 < j_2 < j_3, K_1 of 3-split (3,3)', '- j_1 < j_2 < j_3, K_1 exact, K_2',
         '- j_1 = j_2:', '- j_1 < j_2 = j_3:', 'So at most 1248 in every case.', '**Proof of Lemma E666.', '(1) For a given c', '*Two facts for (2) to (6).*', '(2) s = (4,4,4,4,2)',
         '(3) s = (6,4,4,2,2)', '(4) s = (6,6,2,2,2)', '(5) s = (8,4,2,2,2)', '(6) s = (10,2,2,2,2)', '(7) *More than 256:*', '**Proof of Theorem M.', '**Proof of Remark M.']
same = 0
for h in heads:
    o = [l for l in old if l.startswith(h)]
    n = [l for l in new if l.startswith(h)]
    assert len(o) == 1 and len(n) == 1, (h, len(o), len(n))
    if o[0] == n[0]:
        same += 1
        continue
    ow, nw = o[0].split(' '), n[0].split(' ')
    sm = difflib.SequenceMatcher(None, ow, nw, autojunk=False)
    print('CHANGED:', h)
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag != 'equal':
            print('   ', tag, '| OLD:', ' '.join(ow[i1:i2])[:700], '| NEW:', ' '.join(nw[j1:j2])[:1500])
print('lines of my part looked up:', len(heads), '; unchanged:', same)
