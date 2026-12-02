"""Referee r20hb, second look: (1) the quotations of Statements 10, 11, 12 and of the changed "Given" lines against the
texts they are said to come from (verbatim, after dropping the marks * of bold and italics and folding white space);
(2) the table of Statement 11 and the four rows of the marked addition under Statement 5, by my own arithmetic from
the statements, against the tables that stand in the revised text; (3) the single numbers that the new sentences name.
usage: chk2.py"""
import re
from math import comb, prod
E = '/home/agent3/lean/lift-check/even/'
TEXT = E + 'round24d/r20h/result.as-at-second-look.md'
SRC = {'R20a': E + 'round24d/r20a/result.final.md', 'Z20b': E + 'round24d/z20b/result.final.md', 'Z20': E + 'round24b/z20/result.final.md',
       'U22': E + 'round24b/u22/result.final.md', 'r20ha': E + 'round24d/report-referee-r20ha.md', 'R18a': E + 'round22/r18a/result.final.md',
       'R20a-returned': E + 'round24d/r20a/result.as-returned.md', 'Z20b-returned': E + 'round24d/z20b/result.as-returned.md'}
def norm(s): return re.sub(r'\s+', ' ', s.replace('*', '')).strip()
src = {k: norm(open(v, encoding='utf-8').read()) for k, v in SRC.items()}
text = norm(open(TEXT, encoding='utf-8').read())
Q = [
 ('R20a', 'Lemma T, Lemma G (i), (8.4), (F1)'),
 ('R20a', 'Proposition 1, Lemma T, Fact Q'),
 ('R20a', 'I assumed the text wrong and could not break statements 1 to 5.'),
 ('R20a', 'read by nobody'),
 ('R20a', 'Bad(B) \\ F_0(B) ⊂ T ∪ S ∪ W ∪ N′(B), and |T| = 2·C(20,11) = 335920'),
 ('R20a', 'For ε ∈ S′: σ(P) = σ(P′) = τ ≠ σ(C); η(ε) ∈ N′(A) and η′(ε) ∈ N′(A′); and each of them is bad at every e ∈ D_0(ε)'),
 ('R20a', 'D_0(ε) = the set of the e prime to 3 such that ε is bad at 3^(j_0)·e'),
 ('R20a', 'ε ↦ η(ε) is at most two-to-one on S; two signings of S with the same η have τ = 0; and if two signings of S have the same η, then η ∈ Exc(A). Likewise with A′ and η′.'),
 ('R20a', 'B is a multiset of twenty-four elements of Z_n whose 3-split is (20,2,2)'),
 ('R20a', 'Proposition 1, Lemmas I24, V22, SP, W⁺, X7; Z20\'s Theorem 6 (a) and Theorem 7; N24\'s Lemma N24 (b); in (iii), for a class C with the 3-split (16,2,2), and so in (vi): the numbered hypothesis (Z1) or, in its place, Lemma Y20; for "attained" the count of part 3'),
 ('R20a', 'I assumed the text wrong and did not break a numbered statement of my part.'),
 ('R20a', 'the brief\'s multiset on Z_467775: 501954 = 335920 + 127392 + 7714 + 30928'),
 ('R20a', 'one full group (6,6,4,4,4) at a level of 5 has at most 501954 bad signings outside "sum 0" in this row, that is at most 3206110 bad signings of 16777216, and this is attained'),
 ('R20a', '501954 occurs only in case (α) with X_W = 31848.'),
 ('R20a', 'P ∪ P′ is one of the classes of four'),
 ('R20a', 'This is given (Z1) or Lemma Y20, and they enter through (iii) alone'),
 ('Z20b', 'W18\'s Lemma 1; Z20\'s Lemma 2; Statement 3⁰; Statement 2; for the last sentence Z20\'s Theorem 7'),
 ('Z20b', 'W18\'s Lemma 1; Z20\'s Theorem 7 (E, III, the 36 other 3-splits) and Lemma 2; Statements 4 to 8; for the clause on 7: N24\'s Fact P24'),
 ('Z20b', 'What the two numbers rest on'),
 ('Z20b', 'Everything rests on Z20\'s bounds for |Z_III(C)| by row'),
 ('Z20b', 'The 31778 of Statement 9 does not need Statement 2'),
 ('Z20b', 'I found no gap in my part.'),
 ('Z20b', 'I found no gap in a proof of my part and no wrong number.'),
 ('Z20b', 'For every multiset C of twenty elements with the 3-split (16,2,2)'),
 ('Z20b', 'B lies in one class modulo 5^(i−1); one class D of B modulo 5^i has at most ten elements, and every other class of B modulo 5^i has at most four'),
 ('Z20b', 'so in particular whenever the largest class of B has at most eight elements: the hypothesis of Z2'),
 ('Z20b', 'Assume (H10) and let C ⊂ B have twenty elements and meet at most four of the five classes. Then |Z(C)| ≤ 31792'),
 ('Z20b', 'If no class of C modulo 5^i has exactly three elements, in particular if B is one full group (10,4,4,4,2) at level i and C misses a class of four, then |Z(C)| ≤ 31778'),
 ('Z20', '|Z(C)| > 32346 only for the 3-split (16,2,2)'),
 ('Z20', 'this needs none of the remarks named above but R16a\'s Remark W20′ (ii)'),
 ('Z20', 'R16a\'s Remark W20′ (ii) is a referee\'s remark there'),
 ('r20ha', 'Statements 1, 2, 3 (a) to (e) and 9 hold'),
 ('U22', 'Let A be heavy at level i and let η ∉ F_0(A) be bad at 5^i·e″ for some e″ > 1 prime to 15 and not bad at 5^i. Then the list is (12,4,2,2,2),'),
 ('U22', '(at most 8 signings); or the list is (14,2,2,2,2) (at most 8·8 = 64 signings).'),
 ('U22', 'has twelve equal signs t on the class of twelve, −t on the three classes of two and sum −2t on the class of four'),
 ('U22', 'If η is bad at no power of 5 and e ∈ M(η) is divisible by 5, then e is the only member of M(η) divisible by 5, and one of:'),
 ('U22', '(b1) 5^i ∥ e'),
 ('U22', 'and M(η) = {e}'),
 ('U22', 'M(η) ⊂ {5^k, g(η)}'),
 ('U22', 'among the divisors prime to 15 at which η is bad one, g(η), divides all the others'),
 ('U22', 'the second referee\'s theorem there, added after U20\'s reports, read as new by U20\'s first referee at a short second look and by the second, whose argument it is, with two of the author\'s notes on it replaced afterwards and read by no referee as made'),
 ('U22', 'A not heavy: |N′(A)| + |Exc(A)| ≤ 4614 + 560 = 5174 (crude)'),
 ('U22', 'the 7128 of (3) is N22\'s number "given R14a\'s Fact E16"'),
 ('R18a', '7450 for 7498'),
]
print('== (1) quotations')
bad = 0
for where, q in Q:
    qn = norm(q)
    in_text = qn in text; in_src = qn in src[where]
    extra = ''
    if where in ('R20a', 'Z20b'): extra = '; in the text as returned: %s' % (qn in src[where + '-returned'])
    if not (in_text and in_src): bad += 1
    print('%s | stands in the revised text: %s | verbatim in %s: %s%s | %s' % ('ok ' if in_text and in_src else 'NOT', in_text, where, in_src, extra, q[:90]))
print('quotations checked: %d; not found verbatim (in the revised text or at the source): %d' % (len(Q), bad))

print('== (2) the tables')
REC = 501954; TT = 2 * comb(20, 11)
def C(r, w):
    if r < 0 or (r + w) % 2 or abs(w) > r: return 0
    return comb(r, (r + w) // 2)
def pfive(s): return sum(prod(C(t, w) for t in s) for w in range(-24, 25) if w != 0)
def Qf(s, a): return sum(prod(C(s[t], w) for t in range(5) if t != a) * C(s[a] - 4, w + tau) for w in range(-24, 25) if w != 0 for tau in (2, -2))
U22 = {(6,4,4,4,4): 8206, (6,6,4,4,2): 7714, (8,4,4,4,2): 7682, (6,6,6,2,2): 7264, (8,6,4,2,2): 7234,
       (8,8,2,2,2): 6786, (10,4,4,2,2): 7522, (10,6,2,2,2): 7134, (12,4,2,2,2): 7242, (14,2,2,2,2): 7128}
TPP = {(12,4,2,2,2): 8, (14,2,2,2,2): 64}
N24 = {(8,4,4,4,4): 30784, (10,4,4,4,2): 29800, (6,6,6,4,2): 29056, (8,6,4,4,2): 28936, (12,4,4,2,2): 28552, (10,6,4,2,2): 28216,
       (14,4,2,2,2): 27616, (8,6,6,2,2): 27256, (8,8,4,2,2): 27144, (12,6,2,2,2): 27096, (16,2,2,2,2): 26984, (10,8,2,2,2): 26696}
def sa(s, a):
    t = list(s); t[a] -= 2; return tuple(sorted(t, reverse=True))
def placements(s, xprime):
    out = []
    for size in sorted(set(s), reverse=True):
        if size >= 6: a = s.index(size); A = sa(s, a); out.append(('π2', Qf(s, a) + U22[A] - pfive(A)))
    if 4 in s:
        A = sa(s, s.index(4)); S = U22[A]
        if xprime: S = pfive(A) + TPP.get(A, 0) + 514; assert S <= U22[A]
        out.append(('π1', S))
    out.append(('π3', 514)); out.append(('π4', 5174))
    return out
def joined(s, xprime, zall, z2, z3):
    best = None
    for pl, S in placements(s, xprime):
        z = zall
        if pl == 'π1' and s == (8,4,4,4,4): z = z2
        if pl == 'π1' and s == (10,4,4,4,2): z = z3
        tot = TT + 4 * z + S + N24[s]
        if best is None or tot > best[0]: best = (tot, pl)
    return best
lines = open(TEXT, encoding='utf-8').read().split('\n')
def tup(x): return tuple(int(v) for v in re.search(r'\(([0-9,]+)\)', x).group(1).split(','))
rows11 = [[c.strip() for c in l.strip().strip('|').split('|')] for l in lines[238:251] if l.startswith('| (')]
assert len(rows11) == 12, len(rows11)
nd = 0
for c in rows11:
    s = tup(c[0]); m0 = joined(s, False, 32346, 31778, 31792); m1 = joined(s, True, 32346, 31778, 31778)
    t0 = (int(c[1]), c[2][1:3]); t1 = (int(c[3]), c[4][1:3]); below = int(c[5])
    ok = m0 == t0 and m1 == t1 and REC - m1[0] == below
    nd += not ok
    print('%s %s: first column mine %s text %s; last column mine %s text %s; below 501954: by the last column %d, by the first %d, text %d' % ('ok ' if ok else 'DIFFERS', s, m0, t0, m1, t1, REC - m1[0], REC - m0[0], below))
print('Statement 11, the table: rows %d, rows that differ %d; the largest of the first column %d, of the last %d' % (len(rows11), nd, max(joined(s, False, 32346, 31778, 31792)[0] for s in N24), max(joined(s, True, 32346, 31778, 31778)[0] for s in N24)))
rowsX = [[c.strip() for c in l.strip().strip('|').split('|')] for l in lines[199:203] if l.startswith('| (')]
assert len(rowsX) == 4
for c in rowsX:
    s = tup(c[0]); A = sa(s, s.index(4)); S0 = U22[A]; S1 = pfive(A) + TPP.get(A, 0) + 514
    may = (REC - TT - S1 - N24[s]) // 4; t7 = TT + 4 * 32872 + S1 + N24[s]; t1 = TT + 4 * 32428 + S1 + N24[s]
    tz = TT + 4 * 32178 + S1 + N24[s] if s == (10,4,4,4,2) else None
    closes = 'Theorem 7' if t7 <= REC else 'Z1 with Theorem 7' if t1 <= REC else 'Z3'
    spare = REC - (t1 if closes != 'Z3' else tz)
    mine = ['%d, %d = %d + %d + 514' % (S0, S1, pfive(A), TPP.get(A, 0)), str(may), str(t7), str(t1), str(tz) if tz else '-', closes, str(spare)]
    print('%s %s: mine %s | text %s' % ('ok ' if mine == c[1:] else 'DIFFERS', s, mine, c[1:]))
    nd += mine != c[1:]

print('== (3) single numbers')
chk = [
 ('501624 = 335920 + 4·32346 + 7264 + 29056', TT + 4 * 32346 + 7264 + 29056, 501624), ('330 below', REC - 501624, 330),
 ('374386 + 4·31778', 374386 + 4 * 31778, 501498), ('373242 + 4·31792', 373242 + 4 * 31792, 500410), ('with 31778', 373242 + 4 * 31778, 500354),
 ('with Statement 10 (c) too', TT + 4 * 31778 + 7234 + 29800, 500066), ('(6,6,6,4,2) (π1) with 32626', TT + 4 * 32626 + 7264 + 29056, 502744),
 ('7234', pfive((10,4,4,2,2)) + 514, 7234), ('6814', pfive((10,6,2,2,2)) + 514, 6814), ('6858', pfive((12,4,2,2,2)) + 8 + 514, 6858), ('6584', pfive((14,2,2,2,2)) + 64 + 514, 6584),
 ('(π1) of (10,4,4,4,2) with X′ given Z3 of the map', TT + 4 * 32178 + 7234 + 29800, 501666), ('(14,4,2,2,2) (π1) at 32872', TT + 4 * 32872 + 6584 + 27616, 501608),
 ('7704', 6006 + 544 + 80 + 514 + 560, 7704), ('rho 1698', 7704 - 6006, 1698), ('500952', TT + 4 * 32428 + 7704 + 27616, 500952), ('498928', TT + 4 * 32872 + Qf((16,2,2,2,2), 0) + 1698 + 26984, 498928),
 ('the step falls: 7236', 7234 + 2, 7236), ('6816', 6814 + 2, 6816), ('6860', 6858 + 2, 6860), ('6592', 6584 + 8, 6592),
 ('493054 < 501624 < 501954', int(TT + 4 * 32872 + 8206 + 17440 < 501624 < REC), 1), ('3206110', REC + comb(24, 12), 3206110),
 ('R20a (iii) 500598', TT + 4 * 32346 + 4366 + 30928, 500598), ('R20a (iii) (16,2,2) 500526', TT + 4 * 32328 + 4366 + 30928, 500526),
 ('Z20b 32328', 22880 + 544 + 8904, 32328),
]
for what, mine, theirs in chk:
    print('%s %s: %s (text %s)' % ('ok ' if mine == theirs else 'DIFFERS', what, mine, theirs)); nd += mine != theirs
need = [s for s in N24 if any(TT + 4 * 32872 + S + N24[s] > REC for pl, S in placements(s, True) if not (pl == 'π1' and s in ((8,4,4,4,4), (10,4,4,4,2))))]
print('lists that need Z1 with X′: %d: %s' % (len(need), need))
thr = [REC - TT - 4 * 32428 - n for n in (30928, 30784, 29800, 29056, 28936, 28552)]
print('the six thresholds of (π4): %s (text 5394, 5538, 6522, 7266, 7386, 7770)' % thr); nd += thr != [5394, 5538, 6522, 7266, 7386, 7770]
print('DIFFERENCES IN ALL: %d' % nd)
