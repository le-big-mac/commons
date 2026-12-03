# Second look, point 5: clauses of the first sentence against their sources.
import re, hashlib
B = '/home/agent3/lean/lift-check/even/below/'
rd = lambda p: open(B + p).read()
# (1) T200 (I circ): the statement lines (a), (b), (c) as returned against final
def stmt(txt):
    lines = txt.split('\n')
    s = [i for i, l in enumerate(lines) if l.startswith('**Theorem T200 (I°)')]
    assert len(s) == 1
    out = []
    for l in lines[s[0] + 1:]:
        if l.startswith('- *(3°)') or not l.strip():
            continue
        out.append(l)
        if l.startswith('**(c)**'):
            break
    return out
a = stmt(rd('t200/result.as-returned.md')); b = stmt(rd('t200/result.final.md'))
print('T200 (I°): statement lines after the "Given", up to (c): %d as returned, %d final; equal word for word: %s' % (len(a), len(b), a == b))
for i, (x, y) in enumerate(zip(a, b)):
    if x != y: print('   line %d differs; begins: %s | %s' % (i, x[:60], y[:60]))
# also (I*) (b) last sentence and the recursion line "below 18"
fo = re.sub(r'\s+', ' ', rd('t200/result.as-returned.md')); fn = re.sub(r'\s+', ' ', rd('t200/result.final.md'))
for s in ('And every multiset of fifteen (seventeen) elements has at most 3538 (13072) bad signings with a sum other than ±3.',
          '*below 18:* b(s), NP(s), NU(s) of T24\'s "Given"; os(s) of T24\'s "Given" for s ≤ 13; os(15) = 3538 and os(17) = 13072 by (O6) with Remark O7 at fifteen and seventeen',
          '**(c)** The recursion is that of (I\\*) (c), word for word, with NP°.',
          'stands with both'):
    print('   in T200 as returned %d, final %d: %s' % (fo.count(s), fn.count(s), s[:90]))
i = fn.find('the step (ii′) of the proof, stands with both')
print('   T200 final, around "stands with both":', fn[max(0, i - 330):i + 60])
# (2) the number files: hashes named in T200 final and as returned
for f in ('t200/numbers-200-circ.tsv', 't200/numbers-200-star.tsv'):
    h = hashlib.sha256(open(B + f, 'rb').read()).hexdigest()
    print('   %s %s: named in T200 as returned %d, final %d' % (f, h[:16], fo.count(h), fn.count(h)))
# (3) L1: the "Given" of Statement 6, and N's definition of N'
l1 = re.sub(r'\s+', ' ', rd('l1/result.final.md')); n1 = re.sub(r'\s+', ' ', rd('n1/result.final.md'))
i = l1.find('**Statement 6 (Lemma Uo).** *Given:')
print('L1 Statement 6 "Given" begins:', l1[i:i + 260])
print('   "term by term" in L1 final: %d; in the revised text: %d' % (l1.count('term by term'), re.sub(r'\s+', ' ', rd('l2b/result.as-at-second-look.md')).count('term by term')))
for s in ('the signings whose signs do not add up to 0 and that are bad at some divisor e > 1 of n prime to 3',):
    print('   in N final %d: %s' % (n1.count(s), s))
for st in ('**Statement 1 (B1).** *Given: nothing but the definitions.*', '**Statement 2 (B2).** *Given: nothing but the definitions', '**Statement 3 (B3).** *Given: nothing but the definitions', '**Statement 4 (B4).** *Given: Statement 2 (b).*'):
    print('   in L1 final %d: %s' % (l1.count(st), st))
print('RESULT t200cmp_c done')
