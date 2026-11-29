"""Second and last step after the referee's report: change 22 (the short form (5) at the head), one phrase of the new
paragraph of change 19 corrected, the list of files completed, and the paragraph "Not done" at the end of section 11."""
a = open('result.md').read()


def rep(old, new):
    global a
    assert a.count(old) == 1, (a.count(old), old[:70])
    a = a.replace(old, new)


rep("my print of its first sixty lines also showed the four-line proof of its Lemma 1.",
    "my print of its first sixty lines also showed the proof of its Lemma 1 (one paragraph).")
old5 = "(5) A by-product from above (Corollary R2): every\ndecoration with this first layer has K_same < 1.18051, given the texts' bounds."
new5 = ("(5) A by-product from above (Corollary R2): every\ndecoration with this first layer has K_same < 1.18051, given the texts' bounds "
        "(Theorem K of `combination.md`, itself stated under \"If (O) and (T) hold\", and the first text's Theorem 2 (0)).")
rep(old5, new5)
rep("and `referee_changes.py`, which made every change listed in §11 and wrote §10 and §11.",
    "and `referee_changes.py`, which made the changes 1 to 21 of §11 and wrote §10 and §11 (`patch_changes.py` corrected three phrases of that script before it ran; "
    "`referee_changes2.py` made change 22, corrected one phrase of the new paragraph of change 19 and wrote \"Not done\"). "
    "`result.before-referee-changes.md` is my own copy of the text as it stood before the changes, identical to the text as returned.")
rep("Every change below was made by `referee_changes.py`;", "The changes 1 to 21 were made by `referee_changes.py`, change 22 by `referee_changes2.py`;")
a = a.rstrip() + "\n"
a += ("22. **\"In short\", (5)** (not required word for word by the report; made so that the short form at the head carries the condition that item 4 puts into Corollary R2's \"Given\"). "
      "Old: \"" + ' '.join(old5.split()) + "\" New: \"" + ' '.join(new5.split()) + "\"\n\n"
      "**Not done.** (a) \"Least sure\" 1 to 3 and \"What failed\" in §9 are left as written: they describe my own tests; what the referee's tests add is in §8. "
      "(b) In §7, \"What speaks against it\" (1), the words \"the proved upper bound for the shape is 1.2478\" are left as written, although that bound comes from the combination text, whose Theorem K is stated under \"If (O) and (T) hold\" (statement 5 now says so). "
      "(c) I did not run or open the referee's programs; what §8 says of them is by its report. "
      "(d) No member of the referee's variant (§10) was computed by an evaluator, and Theorem H's number is not changed. "
      "(e) Nothing else in the statements, constants or proofs was touched.\n")
open('result.md', 'w').write(a)
print('ok', len(a))
