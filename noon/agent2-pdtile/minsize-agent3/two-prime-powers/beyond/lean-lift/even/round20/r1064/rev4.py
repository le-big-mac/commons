def rep(f, old, new):
    s = open(f).read(); assert s.count(old) == 1, (f, old[:70], s.count(old)); open(f, 'w').write(s.replace(old, new))
rep('ins-Cprime-statement.md', "(given Lemma N20's 2178, as returned)", "(given Lemma N20's 2178)")
s = open('part4b.md').read().rstrip('\n') + "\n- **After the reports:** the two reports on this text: read whole, before any change; the referees' folders and programs not opened. Q3's Remark 6.1: statement and proof read (for Statement U10′). Of the text on (8,6,6) as returned its Fact 3 and its Lemma L6, of the other text on (12,4,4) as returned its Lemma W16 and its Lemma H44 (statements); of the second report on the table text its E2, of the third its 5.1: all for the credits of part 5; none of them is used as Given.\n"
open('part4b.md', 'w').write(s)
s = open('part5b.md').read().rstrip('\n') + "\n- **The statements 11 to 19** (added after the reports) are the two referees', as each says at its head. Mine in them: the writing-out; in Statement U10′ the sentence that the two possible least divisors do not both occur; the test of Remark E4 on eighteen elements; the table of Theorem R1064′ with its rows for Lemma B⁺. Remark R1, which the column 2048 takes, is the first referee's of the table text.\n"
open('part5b.md', 'w').write(s)
rep('part3c.tpl', "W⁺(A): 512 in this run; over all my runs 536 of 588.", "W⁺(A): 512 in this run; over all my runs 536 of 588. Two more runs with the assertion W⁺(A) ≤ 588 for every multiset: n7-36: @N736LINE@ heavy-37: @H37LINE@")
print('rev4: changes made')
