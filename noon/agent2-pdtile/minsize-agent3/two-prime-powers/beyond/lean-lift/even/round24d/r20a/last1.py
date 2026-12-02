"""last replacements after the second looks: part1.md (statements)"""
s = open('part1.md', encoding='utf-8').read()
bad = []
def rep(a, b):
    global s
    if s.count(a) != 1:
        bad.append((s.count(a), a[:70])); return
    s = s.replace(a, b)
AA2 = 'read since, at the second looks: as new and as written here by referee r20ab, whose argument it is not ("hold as written"), and by referee r20aa, whose argument it is ("2. My offers: hold."), which is not an independent reading)'
AB2 = 'read since, at the second looks: as new and as written here by referee r20aa, whose argument it is not, and by referee r20ab, whose argument it is ("the five offers are written out as offered with proofs that hold"), which is not an independent reading'
# Given: R866
rep("for Lemma III⁺ and Remark R24″ (4) to (6) only: Lemma III866 with its proof; Lemmas L6, L8.", "for Lemma III⁺ and Remark R24″ (4) to (6) and (5′) only: Lemma III866 with its proof; Lemmas L6, L8.")
rep("(484 for (10,2,2,2,2); at most 456 otherwise)", "(484 for (10,2,2,2,2); at most 456 when at most 256 signings outside F_0 are bad at powers of 5)")
# Lemma V22 (e)
rep("asserted by `v22.py` and `frame24.py`, part 3; read by nobody as it stands here).**", "asserted by `v22.py` and `frame24.py`, part 3; " + AA2 + ".**")
# Lemma SP (iii)
rep("(its offer (a); its argument, read by nobody else; checked by me; asserted by `frame24.py`, part 3; read by nobody as it stands here).**", "(its offer (a); its argument; checked by me; asserted by `frame24.py`, part 3, where the assertion had nothing to act on: part 3 says so; " + AA2 + ".**")
# Lemma S14, six lists
rep("asserted by `frame24.py`, part 3; the last sentence keeps (6,6,4,4,2)**", "asserted by `frame24.py`, part 3; the last sentence keeps (6,6,4,4,2); read since as new by referee r20aa at its second look: \"the six lists … hold\"**")
# Lemma X7 (b+)
rep("(its offer (d); its argument, read by nobody else; checked by me; asserted by `frame24.py`, part 3; read by nobody as it stands here).** (b) is not sharp. If B is one full group",
    "(its offer (d); its argument; checked by me; asserted by `frame24.py`, part 3, in the narrower form that part 3 names; " + AB2 + ": \"7458 and 501578 hold under its hypothesis, and 'attained' is right\"; its first sentence said more than is proved and is replaced now, in referee r20aa's words, and as replaced it is read by nobody; as it stood: \"(b) is not sharp.\").** Under a further hypothesis (b) can be lowered. If B is one full group")
# Theorem R24 (iii): the footing
rep("which names T20's 850 for the first and T18's Lemma P88 (4896 for 4512) for the second; I did not open T20)", "which names T20's 850 for the first and T18's Lemma P88 (4896 for 4512) for the second; I did not open T20; referee r20ab opened it at its second look, and the look-up is the referee's: \"the row (8,6,6) of its Theorem A20 has 850 in the column 'II other' without the mark §\"; read as new by referee r20aa: \"holds as far as Z20's table goes\")")
# Theorem R24 (iv)
rep("= **498850** (no hypothesis);", "= **498850** (no numbered hypothesis of another role; given Lemma SP (i); as it stood until the second looks: \"(no hypothesis)\");")
# (vii)
rep("**ADDED AFTER THE REPORTS: a count, referee r20ab's (its offer (a)).**", "**ADDED AFTER THE REPORTS: a count, referee r20ab's (its offer (a)); recounted by referee r20aa at its second look: \"holds\".**")
# statement 12: R866's Remark L2 has the number 4160 too
rep("I looked both up in place now; I had not seen them when I wrote the statement.)", "I looked both up in place now; I had not seen them when I wrote the statement. A credit added at the last replacements, at referee r20aa's second look: R866's Remark L2 also has the number 4160, for another statement than my two clauses: \"The triples of Lemma III866 number at most **3200** if |V| ≤ 1 and at most **4160** if |V| = 2 (both attained)\", V being the set of the exponents that are levels of signings of O of the three classes; looked up in place.)")
# statement 13
rep("R18a's Remark R22″ one size up; written last, less checked).**", "R18a's Remark R22″ one size up; written last; read at the two looks as part 0 says).**")
rep("Z20's Theorem 6 (a) (the row (8,6,6)), (c), Propositions 3, 4, 5⁺, Lemma A (the last two for (7)); W18's Lemma 1; R866's Remark L1 for the last clause of (4).*", "Z20's Theorem 6 (a) (the row (8,6,6)), (c), Propositions 4, 5⁺; for (7) also Proposition 3, which is given Lemma A, and (F2); Lemma P7 (b) for the sum 27232 + 4464 + 72 + 2 of (5′); Theorem R24 (iii) with the standing of the second clause of Z20's Theorem 7, for the line 25 ∤ n of (5′); W18's Lemma 1; R866's Remark L1 for the last clause of (4).*")
rep("(its offer (b); its table, read by nobody else; each line checked by me against what it names; asserted by `frame24.py`, part 3; read by nobody as it stands here).**", "(its offer (b); its table; each line checked by me against what it names; asserted by `frame24.py`, part 3; " + AB2 + ": \"the four numbers hold, but the line 25 ∤ n needs a footing that is not named\"; that footing is named now, in the last sentence of this clause, which is referee r20aa's and as added is read by nobody).**")
rep("(the record reduced: 335920 + 127392 + 7712 + 30920; the referee's count, recounted by my counter);", "(the record reduced: 335920 + 127392 + 7712 + 30920; the referee's count, recounted by my counter). The line 25 ∤ n is given also the second clause of Z20's Theorem 7, with the standing Z20 names: in case (β) with a class of 3-split (8,6,6) the cruder 32626 gives 501718;")
rep("checked line by line by me; asserted by `frame24.py` where 501954 occurs; read by nobody as it stands here), in its words:**", "checked line by line by me; asserted by `frame24.py` where 501954 occurs; read since, at the second looks: as new by referee r20aa, whose argument it is not (\"Remark R24″ (7): holds as written\"), and by referee r20ab, whose copy's argument it is (not an independent reading)), in its words:**")
rep("The structural clauses (2) to (6) do not suffice without (7) (a count:", "The structural clauses (2) to (6) without \"X = Z(C)\" do not suffice without (7) (a count:")
open('part1.md', 'w', encoding='utf-8').write(s)
print('RESULT: part1.md: replacements that did not apply: %s' % bad)
