# Cuts statements, clauses, constants and "Given" lines out of both copies of T26 and compares them.
import re, difflib, hashlib, sys
from collections import Counter
D = '/home/agent3/lean/lift-check/even/below/t26/'
old = open(D + 'result.as-at-second-look.md', encoding='utf-8').read()
new = open(D + 'result.final.md', encoding='utf-8').read()
print('sha256 final', hashlib.sha256(new.encode('utf-8')).hexdigest())
print('sha256 second-look copy', hashlib.sha256(old.encode('utf-8')).hexdigest())

def part(text, a, b):
    i = text.index(a); j = text.index(b, i)
    return text[i:j]

def paras(t):
    return [p for p in t.split('\n') if p.strip()]

def sentences(p):
    # split at ". " / "; " / ": " keeping pieces
    return [s for s in re.split(r'(?<=[.;:])\s+', p) if s.strip()]

def cmp_block(name, o, n):
    po, pn = paras(o), paras(n)
    sm = difflib.SequenceMatcher(None, po, pn, autojunk=False)
    nchg = 0
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == 'equal':
            continue
        nchg += 1
        so = [s for p in po[i1:i2] for s in sentences(p)]
        sn = [s for p in pn[j1:j2] for s in sentences(p)]
        sm2 = difflib.SequenceMatcher(None, so, sn, autojunk=False)
        for t2, a1, a2, b1, b2 in sm2.get_opcodes():
            if t2 == 'equal':
                continue
            print('  [%s] %s' % (name, t2))
            for s in so[a1:a2]:
                print('     - ' + s)
            for s in sn[b1:b2]:
                print('     + ' + s)
    print('BLOCK %-28s paragraphs old %d new %d, changed groups %d' % (name, len(po), len(pn), nchg))

lo, ln = old.split('\n'), new.split('\n')
print('\n== title ==')
cmp_block('title', lo[0], ln[0])
print('\n== head (first sentence paragraph) ==')
cmp_block('head', lo[2], ln[2])
print('\n== part 0, items 1 and 2 with their tables ==')
cmp_block('part0 items 1-2', part(old, '1. **The theorem, in two statements.**', '3. **Tests before anything'), part(new, '1. **The theorem, in two statements.**', '3. **Tests before anything'))
print('\n== part 1 (setting and words: definitions) ==')
cmp_block('part 1', part(old, '## 1. Setting', '## 2. Theorem'), part(new, '## 1. Setting', '## 2. Theorem'))
print('\n== part 2 (the theorem, two statements, Given) ==')
cmp_block('part 2', part(old, '## 2. Theorem', '## 3. The proof'), part(new, '## 2. Theorem', '## 3. The proof'))
print('\n== part 3 (the proof) ==')
cmp_block('part 3', part(old, '## 3. The proof', '## 4. The tests'), part(new, '## 3. The proof', '## 4. The tests'))

# every "Given" line anywhere (the text's own and the quoted ones): pieces from "Given" to the end of its paragraph
def givens(t):
    out = []
    for p in paras(t):
        for m in re.finditer(r'\*Given[^*]*?:', p):
            out.append(p[m.start():])
    return out
go, gn = givens(old), givens(new)
print('\n== "Given" lines (pieces from "*Given" to the end of the paragraph) ==')
print('old', len(go), 'new', len(gn))
co, cn = Counter(go), Counter(gn)
for g in cn - co:
    print('  + only in final:', g[:300].replace('\n', ' '), '…' if len(g) > 300 else '')
for g in co - cn:
    print('  - only in second-look copy:', g[:300].replace('\n', ' '), '…' if len(g) > 300 else '')

# numbers (digit strings of 3+ digits and decimals) in title, head, part 0 items 1-2, part 2
def nums(t):
    return Counter(re.findall(r'\d+\.\d+|\d{3,}', t))
for name, o, n in [('title', lo[0], ln[0]), ('head', lo[2], ln[2]),
                   ('part0 items 1-2', part(old, '1. **The theorem, in two statements.**', '3. **Tests before anything'), part(new, '1. **The theorem, in two statements.**', '3. **Tests before anything')),
                   ('part 2', part(old, '## 2. Theorem', '## 3. The proof'), part(new, '## 2. Theorem', '## 3. The proof')),
                   ('part 3', part(old, '## 3. The proof', '## 4. The tests'), part(new, '## 3. The proof', '## 4. The tests')),
                   ('whole text', old, new)]:
    a, b = nums(o), nums(n)
    print('NUMBERS %-18s old %d (distinct %d) new %d (distinct %d); distinct only in final: %s; distinct only in old: %s' % (
        name, sum(a.values()), len(a), sum(b.values()), len(b), sorted(set(b) - set(a)), sorted(set(a) - set(b))))
# numbered statements in bold: heads beginning with "**Theorem", "**Remark", "**(a)**" etc.
def heads(t):
    return re.findall(r'\*\*(?:Theorem|Remark|Statement|Lemma)[^*]{0,200}\*\*', t)
ho, hn = Counter(heads(old)), Counter(heads(new))
print('\n== bold heads (Theorem/Remark/Statement/Lemma): old %d new %d ==' % (sum(ho.values()), sum(hn.values())))
for h in hn - ho: print('  + ', h)
for h in ho - hn: print('  - ', h)
