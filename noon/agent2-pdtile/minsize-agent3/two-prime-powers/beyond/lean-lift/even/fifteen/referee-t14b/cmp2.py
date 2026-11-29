r"""Referee, second look: the lines of my part in the text as returned against the revised text: identical or not;
for those that differ, every stretch that was taken out and every stretch that was put in (by words)."""
import difflib, re
D = '/home/agent3/lean/lift-check/even/fifteen/t14/'
old = open(D + 'result.as-returned.md', encoding='utf-8').read().split('\n')
new = open(D + 'result.md', encoding='utf-8').read().split('\n')
heads = ['**Fact Q', '**Proof of Fact Q', '**Theorem A14.', '| (10,2,2)', '(For two classes the number', 'So every multiset of fourteen', '**Theorem B14', '**Corollary D', '**Proof of Theorem A14.',
         '- **(10,2,2)**', '  *II.*', '  *III.*', '  Together:', 'These are the 24 partitions', '**Proof of Theorem B14', '**Proof of Corollary D',
         '**The named multisets', 'So the multiset on Z_945', '**Two pieces of the row (10,2,2)', '**Further searches for more than 4046', '**The search for a multiset above 4038',
         '2. **The row (10,2,2), the 8', '3. **The row (10,2,2), the 152', '9. **Corollary D**', '- **Not done:**', '- **Mine,**', '- **The brief', '**What the tests cannot show']
def find(lines, h):
    c = [l for l in lines if l.startswith(h)]
    return c
for h in heads:
    a = find(old, h); b = find(new, h)
    if len(a) != 1 or len(b) != 1: print('%-40s as returned %d line(s), revised %d line(s)' % (h, len(a), len(b))); 
    if not a or not b: continue
    a, b = a[0], b[0]
    if a == b: print('%-40s IDENTICAL' % h); continue
    wa = re.findall(r'\S+\s*', a); wb = re.findall(r'\S+\s*', b)
    sm = difflib.SequenceMatcher(None, wa, wb, autojunk=False)
    print('%-40s CHANGED:' % h)
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == 'equal': continue
        o = ''.join(wa[i1:i2]); n = ''.join(wb[j1:j2])
        print('      OUT [%s]' % (o[:300] + ('…' if len(o) > 300 else '')))
        print('      IN  [%s]' % (n[:420] + ('…(%d characters)' % len(n) if len(n) > 420 else '')))
# the blocks of printed output of my part
for h in ['[97, 97, 127, 127, 298, 298, 469, 469, 481, 481, 500, 500, 870, 870] on Z_945: bad signings', '[97, 97, 127, 127, 298, 298, 469, 469, 481, 481, 500, 500, 870, 870] on Z_945: 4046 bad',
          '   by the least divisor at which bad: 3: 420, 5: 32, 7: 2', 'objective IIx seed 61', 'objective IIx seed 63', 'objective IIIx seed 62', '   3-split (10, 2, 2) at level 1; beyond F_0: 614']:
    a = [l for l in old if l.startswith(h)]; b = [l for l in new if l.startswith(h)]
    print('%-60s as returned %d, revised %d, %s' % (h[:60], len(a), len(b), 'same first line' if a and b and a[0] == b[0] else 'DIFFERENT'))
