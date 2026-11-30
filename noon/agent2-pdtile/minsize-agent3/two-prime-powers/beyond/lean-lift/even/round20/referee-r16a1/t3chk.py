# Third look: the quotes of Corollary R20-T's "Given" against the table text (final and as returned); the arithmetic of its table; the count that the proof lacks.
from math import comb
R = '/home/agent3/lean/lift-check/even/round20/'
txt = open(R + 'r16a/result.after-last-replacements.md').read()
lines = txt.split('\n')
cor = [l for l in lines if l.startswith('**Corollary R20-T')]; assert len(cor) == 1; cor = cor[0]
def between(s, a, b):
    i = s.index(a); j = s.index(b, i) + len(b); return s[i:j]
q1 = between(cor, '"(b) if', 'heavy lists of sizes, then')[1:]
q2 = between(cor, 'is at most 2050 + 128 = 2178', 'for (12,2,2,2,2).')
q2 = cor[cor.index(q2) - len('|N′(B)| '):cor.index(q2)] + q2
q3 = between(cor, '(c) otherwise', '(Lemma C20; crude)')
q4 = between(cor, '("More than 1024 only if', 'with sizes"')[2:-1]
for nm in ('t20/result.final.md', 't20/result.as-returned.md'):
    t = open(R + nm).read().replace('**', '')
    print(nm, ': the four quoted stretches stand (bold marks aside) this many times:', [t.count(q) for q in (q1, q2, q3, q4)])
print('q1 =', q1); print('q2 =', q2); print('q3 =', q3); print('q4 =', q4)
# the table
base = 22880 + 4 * (2208 + 18) + 544; print('Theorem R20 (i): 22880 + 4*(2208 + 18) + 544 =', base)
assert base == 32328
ii = 22880 + 8832 + 544 + 2178; print('Theorem R20 (ii): 22880 + 8832 + 544 + 2178 =', ii, '; with sum 0:', ii + comb(20, 10), 'of', 2**20)
rows = [('(6,4,4,4,2)', 2048, 34376), ('(6,6,4,2,2)', 1928, 34256), ('(8,4,4,2,2)', 1920, 34248), ('(8,6,2,2,2)', 1808, 34136), ('(10,4,2,2,2)', 1904, 34232), ('(12,2,2,2,2)', 1842, 34170), ('other', 2076, 34404),
        ('(12,2,2,2,2) with Remark R2', 1840, 34168), ('other with Remark R1', 1906, 34234)]
for nm, npr, want in rows:
    assert base + npr == want; print('  ', nm, ':', base, '+', npr, '=', base + npr, '(asserted equal to the text\'s', want, ')', '; below 34434:', base + npr < 34434)
assert ii == 34434 and all(base + npr < 34434 for _, npr, _ in rows)
print('Hypothesis H: 2106 - 2076 =', 2106 - 2076, '; 34434 - 32328 =', 34434 - 32328)
# what the proof lacks: the signings with five equal sums +-2 under each of the seven lists (each is outside F_0 and bad at 5^i, level i live: in N_5 \ F_0)
for s in ((4, 4, 4, 4, 4), (6, 4, 4, 4, 2), (6, 6, 4, 2, 2), (8, 4, 4, 2, 2), (8, 6, 2, 2, 2), (10, 4, 2, 2, 2), (12, 2, 2, 2, 2)):
    v = 2
    for r in s: v *= comb(r, (r + 2) // 2)
    print('  five equal sums +-2 under', s, ':', v, '; more than 1024:', v > 1024)
# the Old stretches of my replacements
for o in ['and a signing with five equal sums ±2 is outside F_0 and bad at 5^i; so i is', 'Theorem R20 (i) with T20\'s (b): 32328 + 1904 = 34232']:
    print('Old stands', txt.count(o), 'time(s):', o)
# the items (b), (c) and the clause of C20 (5) whole, final against as returned
import difflib
fin = open(R + 't20/result.final.md').read().split('\n'); ret = open(R + 't20/result.as-returned.md').read().split('\n')
for head in ('- (b) if |N_5(B)', '- (c) otherwise', '- (5) |N_5(B)'):
    a = [l for l in ret if l.startswith(head)]; b = [l for l in fin if l.startswith(head)]
    assert len(a) == 1 and len(b) == 1, (head, len(a), len(b))
    aw, bw = a[0].split(' '), b[0].split(' ')
    ops = [(tag, ' '.join(aw[i1:i2])[:200], ' '.join(bw[j1:j2])[:260]) for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, aw, bw, autojunk=False).get_opcodes() if tag != 'equal']
    print('item', head, ': differences final against as returned:', ops if ops else 'none')
