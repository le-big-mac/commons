# Second look: (1) every Old of my replacements stands exactly once in the frozen text; (2) quotations that my New
# strings take from other files stand there; (3) the counts of structures in the author's line on Remark A'.
import tab
txt = open('../k21/result.as-at-second-look.md', encoding='utf-8').read()
OLD = {
 'R1': "my Theorem 1 has been read by one referee, one look, who found no gap; O21's Theorem O has been read by nobody, and rests by its own account on quoted statements of earlier texts. So this second road to the value is as good as its unread half and no better.",
 'R2': "(three referees, one part each, one look, no gap found), whose first three cases",
 'R3': "which by the coordinator's message has been read by three referees, one part each, one look so far, none of whom found a gap in its part, and which its author is revising now; and O21 (every multiset outside the setting M; `round21/o21/result.as-returned.md`), which has one referee at work and has been read by nobody yet.",
 'R4': "against T21 (the full statement; by the coordinator's message read by three referees, one part each, one look, no gap found, and under revision) **no conflict**",
 'R5': "With O21's Theorem O (at most 245760 outside the setting M; read by nobody yet) my Theorem 1 gives **β(21) = 248462/2097152 = 124231/1048576, GIVEN that theorem**, a second road beside T21's, as good as its unread half;",
 'O1': "which I do not have (my proof gives 247556 there): **compatible**.",
 'O2': "Remark A′ has it for up to five single elements: **compatible**.",
 'O3': "asserted by a program of mine (part 3); read by nobody else.**",
 'O4': "Of the third, in the referee's words,",
 'O5': "has been read by nobody**: credits,",
}
for k, o in OLD.items():
    print(k, 'stands', txt.count(o), 'time(s) in the frozen text')
    assert txt.count(o) == 1, k
Q = [
 ('../report-referee-o21.md', 'Holds; the cases exclude one another and leave nothing out; every sum is right.'),
 ('../report-referee-o21.md', 'say what the 245760 needs'),
 ('../report-referee-o21.md', 'I found no gap, no wrong number and no counterexample: all ten statements hold.'),
 ('../report-referee-o21.md', 'Every multiset of twenty-one elements on an odd modulus is in the range of exactly one of the two texts.'),
 ('../report-referee-t21a-2.md', 'with 1014 and 278 my largest count is 247554'),
 ('../report-referee-t21a-2.md', 'both are right'),
 ('../report-referee-t21a-2.md', 'each is met'),
 ('../report-referee-t21b.md', 'With 278 at 13 the count is at most 247554 (S_5 inside S_7), which is also met.'),
 ('../t21/result.as-at-second-look.md', 'exactly 247556, Proposition Z″'),
 ('../t21/result.as-at-second-look.md', '248456 − j·(j + 1)'),
 ('../t21/result.as-at-second-look.md', '|Z_11 ∪ Z_13| ≤ 1284'),
 ('../t21/result.as-at-second-look.md', 'in which S_5 and S_7 share one element'),
 ('../../round19/t19/result.final.md', "Lemma K: (K1), (K2) are N2's Lemma 5 for A; (K3) with (K4) is Lemma P of section 25's first text at the value 0 (S_p ⊂ A) and the lower-levels step of its Theorem 1 (b) (A misses S_p). Added here: the form for the sub-multisets of one B, with the clause that an A which cuts S_p has no signing bad at p^(i_p)·d′."),
 ('../../round19/t19/result.final.md', "N2's Lemma 5 applies to an A that meets S_p (for an A that misses S_p, (K2) says nothing and (K1) is (F2) alone); and \"the lower-levels step\" is stated there for exponents up to j_p, below the level of the single elements: for an A that misses S_p at the exponent i_p it is the ARGUMENT of that step that applies (all elements of A lie in one class modulo p^(i_p), so the value at p^(i_p)·d′ is the value at d′), not its statement."),
]
for f, q in Q:
    n = open(f, encoding='utf-8').read().count(q)
    print(n, '::', f.split('/')[-1], '::', q[:80])
    assert n >= 1, (f, q)
# the same two stretches of T19 in the frozen text
for f, q in Q[-2:]:
    print('in the frozen text:', txt.count(q))
    assert txt.count(q) == 1
st = tab.structures(11)
byk = {}
for k, T, U in st:
    if 1 not in U:
        byk[k] = byk.get(k, 0) + 1
print('structures of 11:', len(st), '; with at most five single elements:', sum(1 for s in st if s[0] <= 5),
      '; without an outside class of one element, by the number of single elements 1..11:', [byk.get(k, 0) for k in range(1, 12)],
      '; of them with at most five:', sum(byk.get(k, 0) for k in range(1, 6)))
assert len(st) == 481 and sum(1 for s in st if s[0] <= 5) == 38
assert [byk.get(k, 0) for k in range(1, 12)] == [1, 1, 3, 5, 10, 16, 27, 35, 41, 30, 12]
# the least number of elements in the T-pieces when every parity is right (Remark A'): by enumeration over the sizes
print('second.py: every assertion held')
