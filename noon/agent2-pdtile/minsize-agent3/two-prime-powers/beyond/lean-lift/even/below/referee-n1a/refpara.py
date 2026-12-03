# refpara.py -- referee n1a: are the paragraphs that the text takes of sa and sb the same in the copies
# "as at second look" (which the author read) and in the final texts?  Prints the differing words.
import difflib, sys
BASE = '/home/agent3/lean/lift-check/even/below/'
want = {
 'sa': ['**Lemma A1 ', '**Lemma A2 ', '- (ii) n_d(B) = ', '**Lemma A3 ', '- (i) ε is bad at d iff', '- (ii) n_d(B) ≤ #', '- (iii) If m is even', '**Lemma A4 ', '  **NSB(p, a):**', 'So for even m it does not depend',
        '**Proposition A7 ', '- (0) k ≥ G', '- (b) (two primes', '- **T_J(d\\*, m)**', '**Theorem A ', '**Proof of Lemma A1.', '**Proof of Lemma A3.', '**Proof of Lemma A4.', '(0) *The count of cells*', '(b) Let ρ = ', '*Prime powers and two primes', '*Without Lemma J (ii)'],
 'sb': ['**Lemma 1 ', '- (i) Every signing of N′(B)', '  A_d(B) = Σ over η', '**Lemma 2 ', '  ω(d*, k) = ', '**Lemma 3 ', '- (a) k − 1 + P', '- (c) A_d(B) ≤', '- (d) A_d(B) ≤', '**Theorem 5 ', '- (iii) For every even m ≥ M₀',
        '(iii) *Two bounds for c.*', '*The product lemma, `root/one`', '(c), (d) Take H_d', 'a product of R = ', '**Proof of Theorem 5.**', '*Mine, for this text.*'],
}
for t in ('sa', 'sb'):
    A = open(BASE + t + '/result.as-at-second-look.md').read().split('\n')
    B = open(BASE + t + '/result.final.md').read().split('\n')
    for key in want[t]:
        a = [x for x in A if x.startswith(key)]
        b = [x for x in B if x.startswith(key)]
        if len(a) != 1 or len(b) != 1:
            print('%s  %-40s found %d time(s) at second look, %d in the final text' % (t, key[:40], len(a), len(b)))
            continue
        if a[0] == b[0]:
            print('%s  %-40s the same (%d words)' % (t, key[:40], len(a[0].split())))
        else:
            wa, wb = a[0].split(), b[0].split()
            sm = difflib.SequenceMatcher(None, wa, wb, autojunk=False)
            print('%s  %-40s DIFFERS:' % (t, key[:40]))
            for tag, i1, i2, j1, j2 in sm.get_opcodes():
                if tag != 'equal':
                    print('      %s: [%s] -> [%s]' % (tag, ' '.join(wa[i1:i2])[:700], ' '.join(wb[j1:j2])[:700]))
