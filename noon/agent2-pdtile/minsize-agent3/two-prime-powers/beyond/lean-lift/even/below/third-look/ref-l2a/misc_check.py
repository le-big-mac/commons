# Further look-ups for the third look at text a: the end text's quotation, as returned against final, old-state stems,
# the list of added numbers, places in R, T200, L1.
import re, collections
B = '/home/agent3/lean/lift-check/even/below/'
def rd(p): return open(p, encoding='utf-8').read()
def norm(s):
    s = s.replace('\\*', '\x00').replace('*', '').replace('\x00', '\\*')
    return re.sub(r'\s+', ' ', s)
fin = rd(B + 'l2a/result.final.md'); sl = rd(B + 'l2a/result.as-at-second-look.md'); ret = rd(B + 'l2a/result.as-returned.md')
E = rd(B + 'e/result.final.md')
fl = fin.split('\n')
# (a) the end text's quotation of text a's theorem
i0 = next(i for i, l in enumerate(fl) if l.startswith('**Theorem L (the wide form).**'))
i1 = next(i for i, l in enumerate(fl) if l.startswith('**(c) So'))
th = [l for l in fl[i0:i1 + 1] if l.strip()]
nE = norm(E)
print('(a) text a\'s theorem: %d lines from its head to clause (c); each found in the end text (bold marks and line breaks out): %s' % (len(th), [norm(l) in nE for l in th]))
joined = norm(' '.join(th)); print('    the lines joined found as one string in the end text:', joined in nE)
head = [s for s in re.split(r'(?<=\.)\s+', fl[2]) if s.startswith('Three referees have read')][0]
print('    head sentence "Three referees have read …" found in the end text:', norm(head) in nE, '| length', len(head))
oldGT = [l for l in sl.split('\n') if l.startswith('- *(G-T)')][0]
print('    (G-T) as at the second looks found in the end text:', norm(oldGT) in nE)
for stem in ['d6ed8f8c', 'result.as-at-second-look', 'below eighteen', '0.698820', '0.393958', '0.394088', '0.032450', 'l2a/result.final.md']:
    print('    end text, places of %r: %d' % (stem, nE.count(norm(stem))))
# (b) as returned against final: theorem clauses, numbers of part 3
def part(text, a, b):
    L = text.split('\n'); on = False; out = []
    for l in L:
        if re.match(a, l): on = True
        elif on and re.match(b, l): break
        if on: out.append(l)
    return out
def clauses(t): return [l for l in t.split('\n') if re.match(r'^\*\*\((a|b|c)\) ', l)] + [l for l in t.split('\n') if l.startswith('Let n be odd, r > 200')]
print('(b) clauses (a), (b), (c) and the line before them: returned == second look == final:', clauses(ret) == clauses(sl) == clauses(fin), '| lines', len(clauses(fin)))
numre = re.compile(r'\d+\.\d+|\d+/\d+|\d+')
for name, a, b in (('part 3 whole (3.1 to 3.6)', r'^## 3\. ', r'^## 4\. '), ('3.3', r'^### 3\.3', r'^### 3\.4'), ('3.4', r'^### 3\.4', r'^### 3\.5'), ('3.5', r'^### 3\.5', r'^### 3\.6'), ('3.6', r'^### 3\.6', r'^## 4\. '), ('3.1', r'^### 3\.1', r'^### 3\.2'), ('3.2', r'^### 3\.2', r'^### 3\.3')):
    cr = collections.Counter(numre.findall('\n'.join(part(ret, a, b)))); cf = collections.Counter(numre.findall('\n'.join(part(fin, a, b))))
    gone = {k: (cr[k], cf[k]) for k in cr if cr[k] > cf[k]}; new = {k: (cr[k], cf[k]) for k in cf if cf[k] > cr[k]}
    print('    %s: numbers as returned %d, final %d; fewer in final: %s; more in final: %s' % (name, sum(cr.values()), sum(cf.values()), gone, new))
# (c) T200's (4): the lists
T = {v: rd(B + 't200/result.' + v + '.md') for v in ('as-returned', 'final')}
for s in ['NP(r) = 0, 0, 0, 0, 2, 8, 34, 136, 544, 2178, 8206, 30928 for r = 2, 4, …, 24', 'NU(r) = 0, 0, 2, 8, 26, 92, 330, 1202, 4448, 16668, 62838, 240278 for r = 1, 3, …, 23', 'os(r) = 0, 2, 8, 30, 124, 626, 4384 for r = 3, 5, …, 15', 'taken here for r = 25, 27, …, 199', 'the first seventeen of its list']:
    print('(c) T200 as returned %d, final %d: %s' % (norm(T['as-returned']).count(norm(s)), norm(T['final']).count(norm(s)), s))
for s in ['No number of the text as returned has changed, and no clause of (a), (b), (c) of either statement', 'No number of a numbered statement has changed']:
    t = norm(T['final']); i = t.find(norm(s))
    while i >= 0:
        print('(f) T200 final: …%s[[%s]]%s…' % (t[max(0, i - 330):i], norm(s), t[i + len(norm(s)):i + len(norm(s)) + 160])); i = t.find(norm(s), i + 1)
# (d) L1's paragraph of cautions, second look and final
for v in ('as-at-second-look', 'final'):
    t = rd(B + 'l1/result.' + v + '.md')
    l = [x for x in t.split('\n') if x.startswith('**For a text that takes Statements 1, 2 and 6**')][0]
    print('(d) L1 %s, the paragraph of cautions (%d characters):\n    %s' % (v, len(l), l[:2600]))
t = norm(rd(B + 'l1/result.final.md'))
for s in ['for all integers m ≥ 1 and 0 ≤ t ≤ m − 1', 'integers m ≥ 1 and 0 ≤ t ≤ m − 1', '0 ≤ t ≤ m − 1']:
    print('(e) L1 final, places of %r: %d' % (s, t.count(norm(s))))
i = t.find('(d)'); 
st1 = [x for x in rd(B + 'l1/result.final.md').split('\n') if x.startswith('**Statement 1 (B1).**')]
print('(e) L1 Statement 1 head line:', st1[0][:500] if st1 else None)
# (g) numbers new in the final against the list of part 10
nre = re.compile(r'\d+\.\d{4,}|\d+/\d+|\b\d{3,}\b|2\^\(?[−-]?\d+\)?')
old = set(nre.findall(sl)); new = collections.Counter(nre.findall(fin))
lst = [l for l in fl if l.startswith('**Every number that changed at the last replacements.**')][0]
inlist = set(nre.findall(lst))
added = sorted(k for k in new if k not in old)
print('(g) numbers (four places or more, fractions, integers of three digits or more, powers of two) in the final and not in the copy as at the second looks: %d' % len(added))
print('    in the list of part 10:', [k for k in added if k in inlist])
print('    NOT in the list of part 10:', [k for k in added if k not in inlist])
for k in added:
    if k not in inlist:
        j = fin.find(k); print('       %s: …%s…' % (k, norm(fin[max(0, j - 90):j + 60])))
# (h) R: Remark O7 in Statement 2
R = rd(B + 'r/result.final.md').split('\n')
k = next(i for i, l in enumerate(R) if l.startswith('**Statement 2 '))
k2 = next(i for i, l in enumerate(R) if l.startswith('**Remark O7 '))
for i in range(k, k2):
    if R[i].strip(): print('(h) R line %d (%s…): places of "Remark O7": %d' % (i + 1, R[i][:28], R[i].count('Remark O7')))
# (i), (j) stems of the old state in the final
nf = norm(fin)
for s in ['No referee has read this revision', 'has been read by nobody', 'have been read by nobody', 'read by nobody but its referee and me', 'below eighteen', 'the head with (1)', 'only my grid was formed', 'FALLS with m', 'one test a sentence', "The referee's sentence", 'caution of its referee', 'its new wording has been read by nobody', '(exact 0.393958)', 'ends at 10.02', 'above at 0.032450', 'the least constant of that form is 0.698820', 'So what I take stands in the final texts word for word', 'no number of the proof', 'no number of parts 3.3', 'rises to it', 'of this text up in the outputs', '0.236243', 'None of the lines that differ', 'added at the revision; read by nobody']:
    c = nf.count(norm(s)); print('(j) final, places of %r: %d' % (s, c))
    if s in ('No referee has read this revision', 'has been read by nobody', 'have been read by nobody', 'no number of the proof', 'rises to it', '0.236243'):
        i = nf.find(norm(s))
        while i >= 0:
            print('       …%s[[%s]]%s…' % (nf[max(0, i - 200):i], norm(s), nf[i + len(norm(s)):i + len(norm(s)) + 80])); i = nf.find(norm(s), i + 1)
print('(j) second-look copy, places of 0.236243:', norm(sl).count('0.236243'))
