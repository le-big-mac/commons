# tb4q.py : searches in the revised text of T200 and at its sources
import re
E = '/home/agent3/lean/lift-check/even/'; B = E + 'below/'
def norm(s): return s.replace('**', '').replace('\\*', '*')
t_raw = open(B + 't200/result.as-at-second-look.md', encoding='utf-8').read()
t = norm(t_raw); flat = t.replace('\n', ' ')
src = {'R': B + 'r/result.final.md', 'sa': B + 'sa/result.final.md', 'T24': E + 'round24e/t24/result.final.md', 'T26': B + 't26/result.final.md',
       'J': B + 'j/result.final.md', 'ta': B + 'report-referee-t200-ta.md', 'plan-tail': B + 'plan-tail/plan-tail.md', 'as-returned': B + 't200/result.as-returned.md'}
S = {k: norm(open(v, encoding='utf-8').read()) for k, v in src.items()}
# (1) the stem "no value"
print('"no value" in the revised text:', [(m.start(), flat[max(0, m.start() - 90):m.start() + 60]) for m in re.finditer('no value', flat)])
print('"no b(r) and no os(r)" places:', len(re.findall(re.escape('no b(r) and no os(r)'), flat)))
# (2) NU list: T200's quotation against T24 and against T26's (4-I)
i = t.index('NU(r) = 0, 0, 2, 8, 26, 92'); j = t.index("T23's Lemma B23)", i) + len("T23's Lemma B23)")
nu = t[i:j]
print('NU quotation: %d characters; in T24: %s; in T26: %s' % (len(nu), nu in S['T24'], nu in S['T26']))
# (3) sa: counts of NP° and of <= NP°
sflat = S['sa'].replace('\n', ' ')
print('sa: places with "NP°":', len(re.findall('NP°', sflat)), '; with "≤ NP°":', len(re.findall('≤ NP°', sflat)), '; with "≤ NP*":', len(re.findall(re.escape('≤ NP*'), sflat)))
# (4) sa's sentences on a second program
for q in ['Its own program compared every column of my table at every even size from 10 to 200 and found no difference', 'No number of `np-star.tsv` was changed after the second looks.',
          'gave the numbers of the text as returned at every even m from 10 to 200', 'It formed the four rows of Theorem B again', 'the new numbers all hold by my own program',
          'From (J3): that N′(B) is closed under negating all signs.', 'I do NOT use its Theorem J or Theorem V of the combination text: no constant of K_same enters this text.',
          '[m ≥ 38]·0.0000287', 'the row NP°(m) rests on none of this', '(those numbers stay; mine are bounds)']:
    k = sflat.count(q)
    line = S['sa'].count('\n', 0, S['sa'].index(q)) + 1 if k else None
    print('   sa has %d time(s), first at line %s, in T200: %s | %s' % (k, line, q in flat, q[:90]))
# (5) R's (H) and its proof
for q in ['(H) Bad(A), N(A), N′(A) are closed under negating all signs, and negation has no fixed point.', '(H): the sum changes its sign; −ε ≠ ε.',
          'since |N(A)| and |N′(A)| are even ((H)), an odd NU(r) or NP(r) may also be lowered by one', 'N′(A) = N(A) \\ F_0(A)', 'N(A)** = the signings of A bad at some e | n prime to 3 (e = 1 included)'.replace('**', '')]:
    k = S['R'].count(q)
    print('   R has %d time(s), line %s | %s' % (k, (S['R'].count('\n', 0, S['R'].index(q)) + 1) if k else None, q[:100]))
# (6) quoted pieces of the added lines
diff = open(B + 't200/result.changes-after-referees.diff', encoding='utf-8').read().split('\n')
add = [norm(l[1:]) for l in diff if l.startswith('+') and not l.startswith('+++')]
seen = set(); nf = []; n = 0
for l in add:
    for q in re.findall(r'"([^"]{40,})"', l):
        if q in seen: continue
        seen.add(q); n += 1
        if not any(q in S[k] for k in S): nf.append(q)
print('quoted pieces of 40+ characters in the added lines:', n, '; not found in the eight sources:', len(nf))
for q in nf: print('   NOT FOUND:', q[:200])
