# Referee j20a, second look: Remark J1 at the sources.
import re
EV = '/home/agent3/lean/lift-check/even/'
def norm(s): return re.sub(r'\s+', ' ', s).strip()
def load(r, kind): return norm(open(EV + 'round20/%s/result.%s.md' % (r, kind), encoding='utf-8').read())
pieces = {
 'r16a': [
  '**Theorem R20 (the row (16,2,2)).** *Given: Proposition 1, Lemmas I20, W20, H20, N20h; for "attained" the count of part 3.* Let B be a multiset of twenty elements on an odd modulus whose 3-split is (16,2,2). Then Bad(B) \\ F_0(B) ⊂ T ∪ S ∪ W ∪ N′(B) with |T| = 22880, |S| ≤ 544, |W| ≤ 4·(2208 + s_C), s_C ≤ 18, and:',
  '- (i) **always: at most 22880 + 8832 + 4·s_C + |S| + |N′(B)| ≤ 32328 + |N′(B)| bad signings outside F_0(B)**;',
  '- (ii) **if B is one full group (4,4,4,4,4) at a level of 5: at most 34434 outside F_0(B), that is at most 219190 bad signings of 1048576, and this is attained** (the brief\'s multiset: 22880 + 8832 + 544 + 2178);',
 ],
 't20': [
  'For every multiset B of twenty elements **|N′(B)| ≤ 2178 = 2050 + 128**, and 2178 is attained',
  '- So |N′(B)| > 2076 only if B is one full group (4,4,4,4,4) at a level of 5; and **|N′(B)| = 2178 exactly if B is one full group (4,4,4,4,4) at a level of 5 and one full group (4,4,4,2,2,2,2) at a level of 7** (then 2050 signings are bad at the power of 5 and 128 others at the power of 7).',
 ],
}
for r, L in pieces.items():
    for kind in ('final', 'as-at-second-look', 'as-returned'):
        t = load(r, kind)
        for q in L:
            c = t.count(norm(q))
            assert c == 1, (r, kind, c, q[:60])
print('ASSERTED: the head of Theorem R20 with its two items (i), (ii), the first sentence of Lemma N20 and its last item stand once each in the final text, in the copy as at the second looks and in the copy AS RETURNED of their text (3 pieces of R16a, 2 of T20)')
assert 22880 + 8832 + 4 * 18 + 544 == 32328 and 32328 + 2076 == 34404 and 34404 <= 34434 and 22880 + 8832 + 544 + 2178 == 34434
print('ASSERTED: 22880 + 8832 + 4*18 + 544 = 32328; 32328 + 2076 = 34404 <= 34434; 22880 + 8832 + 544 + 2178 = 34434')
# where the words are defined, and whether the road stands already in a text
def ctx(t, q, w=330, maxn=8):
    out = []
    for m in re.finditer(re.escape(q), t):
        out.append('...%s[[%s]]%s...' % (t[max(0, m.start() - w):m.start()], q, t[m.end():m.end() + w]))
    return out
for r in ('r16a', 'r16b', 't20'):
    t = load(r, 'final')
    for q in ('34404', '32328 + 2076', '> 2076 only', '2076 unless', 'last item', 'last bullet', 'sentence after (c)', 'without Hypothesis H'):
        hits = ctx(t, q, 260)
        print('\n### %s: "%s": %d place(s)' % (r, q, len(hits)))
        for h in hits[:5]:
            print('   ' + h)
t = load('r16a', 'final'); tr = load('r16a', 'as-returned')
for q in ('one full group', ):
    hits = ctx(t, q, 300)
    print('\n### r16a final: first places of "%s" (%d in all):' % (q, len(hits)))
    for h in hits[:3]:
        print('   ' + h)
m = re.search(r'\*\*Setting and words\.\*\*.*?(?=\*\*Given\*\*)', t)
mr = re.search(r'\*\*Setting and words\.\*\*.*?(?=\*\*Given\*\*)', tr)
print('\nR16a "Setting and words": same in the final text and in the copy as returned:', m.group(0) == mr.group(0), '; lengths', len(m.group(0)), len(mr.group(0)))
k = m.group(0).find('full group')
print('   in it: ...%s...' % m.group(0)[max(0, k - 500):k + 500])
