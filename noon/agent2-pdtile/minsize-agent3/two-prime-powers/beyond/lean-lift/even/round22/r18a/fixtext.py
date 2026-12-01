"""one-off: bring the "Given" block and part 5 up to date with Lemma NH (text edits only)"""
s = open('r1a.md').read()
old = """- From N22 (`round23/n22/result.final.md`): Lemma N22 (b), (c), (d) (8206; the nine other heavy numbers, the largest 7714; 7998 if B is not heavy; who has 8206); Lemma C22, its clause (7) ("If no full group of the first live level of 7 has a single element: at most 1458") with (5) (at most 4100 if B is not heavy), (11), (13), (17), (19) (330, 92, 8, 2)."""
new = """- From N22 (`round23/n22/result.final.md`): Lemma N22 (a) (at most 514 signings outside F_0 are bad at some e > 1 prime to 15), (b) (8206; the nine other heavy numbers, the largest 7714), (d), (e) (who has 8206; 11 divides the modulus then); Lemma C22: the inclusion N′(B) ⊂ N_5(B) ∪ N_7(B) ∪ N_11(B) ∪ N_13(B) ∪ N_17(B) ∪ N_19(B), of (5) "More than 4100 only if B is heavy" and the clause on two levels ("in every case that is not heavy |N_5(B) \\ F_0(B)| ≤ 3552"), (7) (3466), (11), (13), (17), (19) (330, 92, 8, 2)."""
assert s.count(old) == 1; s = s.replace(old, new)
old = """- From T18 (`round19/t18/result.final.md`): Fact E (an even number of at most twelve elements, bad at some e prime to 15: sum 0);"""
new = """- From T18 (`round19/t18/result.final.md`): Tool 1 (the signings bad at 5^i by the structure of level i; stated for any number of elements); Fact E (an even number of at most twelve elements, bad at some e prime to 15: sum 0);"""
assert s.count(old) == 1; s = s.replace(old, new)
old = """Fact Z14 (from the proof of R14a's Lemma W), and the clause (10,4,4) of Lemma Z18 (from the proof of R10's Lemma III)."""
new = """Fact Z14 (from the proof of R14a's Lemma W), and the clause (10,4,4) of Lemma Z18 (from the proof of R10's Lemma III). One step is a computation without signings: the enumeration of `tool1.py` in Lemma NH."""
assert s.count(old) == 1; s = s.replace(old, new)
open('r1a.md', 'w').write(s)
t = open('r5.md').read()
old = t[t.index("- **Theorem R22 (ii)**"):t.index("- **Remark R22″**")]
new = """- **Theorem R22 (ii)** (131498 under (6,4,4,4,4)): the brief's and the planner's expectation, proved here. (iii), (iv), (v) and Remark M: mine.
- **Lemma NH** (7498 outside the heavy lists): the statement is what the brief asks of the role U20 (b) ("a bound for |N′| of twenty-two elements that are not heavy, below the 7998 of N22 (c)"; the planner's arithmetic asked for "about 7564", mine needs 7690). The brief's model for it was T20's Remark R1 (by the first live level of 7); the road here is another, by the powers of 5: Tool 1's numbers of all structures of one level (`tool1.py`), N22's clause on two levels, and the step "a = i" of R16a's Lemma N20h for a full group of twenty elements with two elements outside. The 4614 of (a) is N22's count C12 ("the largest value I met for a multiset that is not heavy"), which (a) proves to be the largest for that structure. I did not see U20's text.
"""
t = t.replace(old, new)
t = t.replace("""- **Remark R22″**: the like of R16a's Remarks R20″ and R20‴; "a multiple of 93555" is the planner's guess (its part 3.3, "[guessed]"), proved here under (6,4,4,4,4).""",
              """- **Remark R22″**: the like of R16a's Remarks R20″ and R20‴; "a multiple of 93555" is the planner's guess (its part 3.3, "[guessed]"), proved here for this row.""")
t = t.replace("`float22.py` (the second counter), `chk22.py`, `fam22.py`, `z18.py`, `u20.py`, `tab18.py` are mine.", "`float22.py` (the second counter), `chk22.py`, `fam22.py`, `namedB.py`, `z18.py`, `named18.py`, `u20.py`, `v20named.py`, `nh22.py`, `tool1.py`, `tab18.py`, `sumtests.py` are mine.")
assert 'Hypothesis N' not in t
open('r5.md', 'w').write(t)
u = open('sumtests.py').read()
old = """                if k.endswith("'n')") or k.endswith(": n") or "'n'," in k:"""
new = """                if k.endswith("'n')") or k.endswith(": n") or "'n'," in k or 'L5 unions' in k:"""
assert u.count(old) == 1
open('sumtests.py', 'w').write(u.replace(old, new))
print('text fixed')
