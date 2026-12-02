"""one-off edit of part0_new.md and part8.md at the last replacements (after the referees' second looks)"""
s = open('part0_new.md').read()
def rep(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:80])
    s = s.replace(old, new)
rep("**(This part was rewritten after two referees' reports. The text that the referees read is `result.as-returned.md`; the differences are in `result.changes-after-referees.diff`; part 8 lists every numbered change and every offer of the two reports with what I did.)**",
    "**(This part was rewritten after two referees' reports and brought up to date after their second looks. The text that the referees read first is `result.as-returned.md`, the text of their second looks `result.as-at-second-look.md`; the differences are in `result.changes-after-referees.diff` and `result.changes-after-second-looks.diff`; part 8 lists every numbered change and every offer of the four reports with what I did.)**")
a = s.index("**What I added or changed after the reports has been read by nobody:**"); b = s.index("**What this text is.**")
HOLD = "\"Statement 7 (b″), the words \"k < i\", the congruences modulo m, the clause on 32302 and Statement 3⁰ each hold as written.\""
s = s[:a] + ("**Second looks**, each at the text as revised after the first reports. Referee z20ba: \"all four points hold; no gap found, no number differs.\" Of its own F1 to F4 as I wrote them out: \"each is what I offered; F1, F3, F4 hold as written; F2 needs one clause (change 1)\" (the arguments are its own: not an independent reading). It read as new my Statement 7 (b″) (\"holds as written; its \"Given\" is short (change 2)\") and referee z20bb's arguments as I wrote them out (Statement 7 (b′), the three cells, the paragraph after Statement 6, Statement 11 (vii) to (ix): \"hold as written\"), with counts of its own. Referee z20bb: \"All four points hold in substance and no number changes.\" \"My six changes are made as asked, and Statement 7 (b′) is what I argued.\" (its own argument: not an independent reading). It read as new, as written here: " + HOLD + ", with counts of its own. So, of what was added after the first reports: Statement 7 (b″) has been read by both referees; Statement 7 (b′), the paragraph after Statement 6 and Statement 11 (vii) to (ix) by referee z20ba, whose arguments they are not; \"k < i\", the congruences modulo m, the clause on 32302 and Statement 3⁰ by referee z20bb, whose arguments they are not; for the paragraph \"What the two numbers rest on\" after Statement 10 and the additions to Remark 12 there are only the general verdicts above. **What I changed at the last replacements, after the second looks (part 8, its second list), has been read by nobody.** The clauses that the referees drew are their own arguments, written out and checked line by line by me and asserted by programs of mine (part 3); for Statement 7 (b′) and (b″) the assertions of my program cannot fail on its moduli once its (B1) holds, and it asserts the conclusion of (b″) only: there the referees' own programs assert the clauses, on moduli with 11 and 13 and with i = 2 (their counts, part 3).\n\n") + s[b:]
rep("No number of Z1, Z2, Z3 changed after the reports; three cells of the table of Statement 10 became smaller.", "No number of Z1, Z2, Z3 changed after the reports; three cells of the table of Statement 10 became smaller after the first reports, and no number changed at the last replacements.")
rep("whether the numbers 48, 30, 48, 8 of Statement 7 for the kind E are attained;", "whether 48, 30, 48 are attained; 8 is (referee z20ba's count; referee z20bb has a second class with 8; I recounted both);")
open('part0_new.md', 'w').write(s)

s = open('part8.md').read()
rep("**Referee z20ba, offers (its own arguments; each written out with its proof, checked line by line, asserted by a program; read by nobody).**",
    "**Referee z20ba, offers (its own arguments; each written out with its proof, checked line by line, asserted by a program; read since at the second looks: part 0).**")
rep("asserted as (B10) and the new (B4) of `t_z23.py`. The first line of (b) stands as returned (true, not sharp).",
    "asserted as (B10) and the new (B4) of `t_z23.py` (on its moduli these cannot fail once (B1) holds: part 3; the referees' programs assert the clause on other moduli). The first line of (b) stands as returned (true, not sharp).")
rep("does not occur; asserted as (B11).", "does not occur; asserted as (B11), which asserts the conclusion only and on those moduli cannot fail either (part 3).")
rep("the one file of the referees' folders that I opened.", "the one file of the referees' folders that I opened. (At the last replacements: its second report writes them out, and they are recounted.)")
s += '''
### The last replacements, after the referees' second looks (read by nobody)

The text of the second looks is `result.as-at-second-look.md`; `result.changes-after-second-looks.diff` has every difference. No number of a numbered statement changed. Every numbered change of the two second reports, with what I did:

**Referee z20ba, second report.**
1. *The clause on 32302, why Lemma N18 (b) applies.* Made word for word (proof of Statement 3), after looking the lemma's hypothesis up in T18 and checking the four numbers 512, 480, 450, 448. Referee z20bb's change 3 names the same place: made once, in referee z20ba's words.
2. *Statement 7's "Given" for (b″), and part 3 on (B11).* Made: the "Given" has "for (b″): Statement 4 (i) and (ii) as revised, Statement 5" (once, with referee z20bb's change 6, from both wordings); part 3 has the referee's sentence word for word.
3. *N1's Lemma T in the head "Given".* Made (looked up in `nine/n1/result.final.md`).
4. *Sentences that still told the old state.* Made, each one: the proof of Statement 8 ("by Statement 3⁰"); part 4 on Z20, on T18 and on W18; part 6 items 1 and 4; part 0, part 3 and part 6 item 7 on "48, 30, 48, 8".
5. *The 8 of the row (10,6,4) is attained.* Made: recounted by my counter (`recount8.py`), the referee's class and referee z20bb's; said at Statement 7, in part 0 (in the referee's words), in part 3 and in part 6 item 7, with whose each count is.
6. *Statement 3, the connective.* Made word for word ("With 32328 and the sentence of Z20's Theorem 7 …").
7. *The case of T16's head.* Made (capitals, as at the source).

**Referee z20bb, second report.**
1. *(B10), (B11) and the new (B4) could not fail in my runs.* Made word for word in part 3; the heads of (b′) and (b″), part 0 and the first list of this part now say it where they say "asserted". The docstring of `t_z23.py` says it too.
2. *Statement 11, last sentence.* Made word for word.
3. *The hypothesis of Lemma N18 (b).* The same place as referee z20ba's change 1: made once, there.
4. *Sentences that still told the old state.* Made, each one (those of referee z20ba's list, and): the "Given" line of `enum3.py` ("(b) and (b′)"); the proof of (b′) ("The first line of (b) has 32, 32, 32 …; it stands, true and not sharp"); Statement 3's "So, with …"; part 7 on Z20's Proposition 5⁺ ("may carry over …; not checked"); the docstring of `t_z23.py` ("Statements 5 to 10"; (B4) with 32, 48, 30, 48, 0, 8, 0, 2), after which its five runs were made again. I searched the text for each old phrase.
5. *Its two further multisets.* Made: recounted (`recount8.py`) and written into the paragraph after Statement 6.
6. *Small.* Made: the "Given" for (b″); part 5 says whose (b″) is; part 0 names the paragraph "What the two numbers rest on"; Statement 4 (F1) reads "for k > i"; "8 was not reached" is gone.

**The leads** (the coordinator's point: nothing of them is a statement of mine): referee z20ba's like of Z20's Proposition N under (H10) and its reason for the multisets (vii), (viii) stand in part 7, in its words, marked as its own argument, read by nobody.

**Sentences outside these changes that I altered at the last replacements:** the title (", and their second looks"); the account of the readings in part 0 and in the heads of Statement 3⁰, of the clause on 32302, of the added clauses of Statement 4, of the paragraph after Statement 6, of Statement 7 (b′) and (b″); in part 3 the paragraph on `recount8.py` with its lines; in part 4 the bullet "Looked up at the last replacements"; in part 5 the sentences on whose (b″), the two classes with 8 and the two further classes are; in part 6 the head of item 8; in part 7 the sentence on the two further multisets, the note on this sitting's process and the list of files; in this part four places of the first list (the head of the offers, the two sentences on (B10) and (B11), the sentence on the two further multisets). `recount8.py` is new; `t_z23.py` changed in its docstring only.
'''
open('part8.md', 'w').write(s)
print('part0_new.md and part8.md edited')
