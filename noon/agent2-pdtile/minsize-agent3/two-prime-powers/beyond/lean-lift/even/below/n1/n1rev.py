# n1rev.py -- the paragraphs that result.md takes from sa and sb: the copies as at their second looks against the final texts,
# and the quotations for the revision, cut by program from the final texts.  Reads only.
import difflib, re
def lines(f):
    return open(f, encoding='utf-8').read().split('\n')
def find(ls, marker, nth=0):
    hits = [i for i, l in enumerate(ls) if l.lstrip().startswith(marker)]
    return hits[nth] if len(hits) > nth else None
PAIRS = {
 'sa': ('../sa/result.as-at-second-look.md', '../sa/result.final.md', [
    '**Lemma A1 ', '**Lemma A2 ', '- (ii) n_d(B) = ', '**Lemma A3 ', '- (i) ε is bad at d iff every cell', '- (ii) n_d(B) ≤ #', '- (iii) If m is even', '**Lemma A4 ', '**NSB(p, a):**',
    '**Proposition A7 ', '- (0) k ≥ G', '- (b) (two primes', '**Theorem A ', '**Proof of Lemma A1', '**Proof of Lemma A3', '**Proof of Lemma A4', '**Proof of Proposition A7', '(0) *The count of cells*',
    '(b) Let ρ', '**Proof of Theorem A', '*Prime powers and two primes']),
 'sb': ('../sb/result.as-at-second-look.md', '../sb/result.final.md', [
    '**Lemma 1 ', '- (ii) For every divisor d > 1', '**Lemma 2 ', '**Lemma 3 ', '- (a) k − 1 + P', '**Theorem 5 ', '- (iii) For every even m ≥ M₀', '**Proof of Lemma 2', '*The product lemma',
    '(iii) *Two bounds for c.*', '**Proof of Theorem 5', '(i) For d with pattern in'])}
for key, (f1, f2, marks) in PAIRS.items():
    a, b = lines(f1), lines(f2)
    print('==== %s: %s (%d lines) against %s (%d lines)' % (key, f1, len(a), f2, len(b)))
    for mk in marks:
        i, j = find(a, mk), find(b, mk)
        if i is None or j is None:
            print('   %-38s NOT FOUND (second look: %s, final: %s)' % (mk, i, j)); continue
        if a[i] == b[j]:
            print('   %-38s the same (line %d / %d; %d characters)' % (mk, i + 1, j + 1, len(a[i])))
        else:
            sm = difflib.SequenceMatcher(None, a[i], b[j], autojunk=False)
            print('   %-38s DIFFERS (line %d / %d)' % (mk, i + 1, j + 1))
            for tag, i1, i2, j1, j2 in sm.get_opcodes():
                if tag != 'equal':
                    print('        %s: second look [%s] -> final [%s]' % (tag, a[i][max(0, i1 - 40):i2 + 40].replace(a[i][i1:i2], '<<' + a[i][i1:i2] + '>>', 1) if i2 > i1 else '', b[j][max(0, j1 - 60):j2 + 60]))
sa, sb = lines('../sa/result.final.md'), lines('../sb/result.final.md')
print('==== quotations from the final texts')
def show(ls, pat, width=260, maxn=3, name=''):
    n = 0
    for i, l in enumerate(ls):
        for m_ in re.finditer(pat, l):
            print('  [%s line %d] …%s…' % (name, i + 1, l[max(0, m_.start() - width):m_.end() + width]))
            n += 1
            if n >= maxn:
                return
show(sb, r'u\(d\\?\*; M₀\) is the largest', 420, 1, 'sb')
show(sb, r'between 0\.00027816946', 40, 3, 'sb')
show(sb, r'between 0\.00000251319', 40, 3, 'sb')
show(sb, r'between 0\.00011821265', 40, 3, 'sb')
show(sb, r'0\.000118212650', 120, 4, 'sb')
show(sb, r'decreases in m', 200, 2, 'sb')
show(sa, r'as well', 330, 2, 'sa')
show(sa, r'- \(b\) \(two primes', 0, 1, 'sa')
i = find(sb, '**Lemma 2 ')
print('  [sb line %d] %s' % (i + 1, sb[i][:1100]))
i = find(sb, '**Proof of Lemma 2')
print('  [sb line %d] %s' % (i + 1, sb[i][:900]))
print('  sa final first line:', sa[0][:300])
print('  sb final first line:', sb[0][:300])
import subprocess
