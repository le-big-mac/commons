# the last replacements, after the referees' second looks
miss = []
def rep(fn, old, new, cnt=1):
    s = open(fn).read()
    if s.count(old) != cnt: miss.append((fn, old[:70], s.count(old))); return
    open(fn, 'w').write(s.replace(old, new))
P0, P1, P2, P3 = 'part0.md', 'part1.md', 'part2.md', 'part3.tmpl.md'
# ---------------- part 0
rep(P0, "Revised after two referees' reports; what was changed and added then has been read by nobody.**", "Revised after two referees' reports and, in a few places, after their second looks; what was changed last has been read by nobody.**")
rep(P0, "Exc(A) under all ten heavy lists (it is NOT empty under lists with a class of two,", "Exc(A) under all ten heavy lists (the tenth by Statement 7; it is NOT empty under lists with a class of two,")
rep(P0, "revised by the same instance after the reports of two referees (part 8 lists every change; what was added is marked \"after the reports\" where it stands). The text as returned is `result.as-returned.md`, the differences are in `result.changes-after-referees.diff`; this text was put together at @@NOW@@ (by command).",
    "revised by the same instance after the reports of two referees and again after their second looks (part 8 lists every change; what was added after the reports is marked \"after the reports\" where it stands). The text as returned is `result.as-returned.md`; the text as the referees read it at their second looks is `result.as-at-second-look.md` (put together at @@SECOND@@, by command then); the differences are in `result.changes-after-referees.diff` and `result.changes-after-second-looks.diff`; the last replacements were made at @@NOW@@ (by command).")
old_r = open(P0).read()
a = old_r.index("**Readings.**"); b = old_r.index("**What is proved**")
new_readings = ("**Readings.** Two referees, fresh instances, each briefed to assume that the text is wrong, have read the text, two looks each. **First look**, at the text as returned, a part each. Referee u22a (Statements 1 and 2, Tool Y, Statement 3 (I) to (III), Statement 4 (1), Statement 5): \"I assumed the text wrong and did not break a theorem of my part.\" Referee u22b (Statement 3 (IV), (V), (V′), (VI), Fact T″, Statement 4 (2) to (4), part 3): \"I was briefed to assume the text wrong, and in my part I found no gap and no wrong number.\" Their reports are `round24b/report-referee-u22a.md` and `round24b/report-referee-u22b.md`. What they found: one clause was wider than its proof and false as worded on a modulus divisible by 3 (Statement 3 (III) (a): \"prime to 3\" now stands in it); one line in the proof of the number 8 of Statement 2 (C) was wrong, and the number stands; part 0 said more of my program than the program did; credits, \"Given\" lines and wording. Their required changes are made (part 8 has each). "
    "**Second look**, at the text as revised after the reports (`result.as-at-second-look.md`), each referee also reading the other's own argument as I wrote it out; the second reports are `round24b/report-referee-u22a-2.md` and `round24b/report-referee-u22b-2.md`. **So Statements 6 and 7, added after the reports, have now had one reading by a referee each.** Statement 7 (referee u22b's argument) was read as new by referee u22a, as written here, line by line with its five fillings, and counted against with its own counter: \"Statement 7 holds as it stands: I found no failing step, and no count of mine went against it, so 7128 stands.\" Statement 6 (a), (b), (c), (e), (f) (referee u22a's arguments) were read as new by referee u22b: \"Each clause holds on paper line by line and against counts.\"; the three sums of Statement 6 (d) were read by referee u22a. Referee u22b also looked for clauses that are too wide on a modulus divisible by 3: \"No clause of my part or of Statement 7 is wider than its proof on a modulus divisible by 3; two descriptions in part 3 are.\" Each referee read its own argument as I wrote it out as well, which is not an independent reading: referee u22a, of Statement 6: \"(a), (b), (c), (e), (f) are what I offered, and each proof holds as written.\"; referee u22b, of Statement 7: \"It is what I offered; all five fillings are right; the proof holds as written but for one sentence that is wrong and not used.\" (that sentence is now replaced, in the referee's words). My own part in Statements 6 and 7 is the writing out, a check of each line, and my program, by which they are asserted as far as part 3 says (not Statement 6 (a), not the sentences on S, not the structures and signs of Statement 7 (b)). The required changes of the two second reports are made (part 8, its second list). **What I changed after the second looks has been read by nobody.**\n\n")
open(P0, 'w').write(old_r[:a] + new_readings + old_r[b:])
rep(P0, "- *After the reports (Statement 6, referee u22a's):* if P is a class of two of A modulo 5^i, η is one-to-one on S (given (H));",
    "- *After the reports (Statement 6, referee u22a's):* under the five lists (6,6,4,4,2), (8,4,4,4,2), (6,6,6,2,2), (8,6,4,2,2), (8,8,2,2,2): if P is a class of two of A modulo 5^i, η is one-to-one on S (given (H));")
rep(P0, "- *What referee u22a's (b) and (c) add, if they stand (Statement 6 (c), (e); read by nobody but the referee and me):*", "- *What referee u22a's (b) and (c) add (Statement 6 (c), (e); read as new by referee u22b at its second look):*")
rep(P0, "Under (6,4,4,4,4): |S| > 7692 + 350 only if η is one-to-one (Statement 6 (f)).", "Under (6,4,4,4,4), given (H): |S| > 7692 + 350 only if η is one-to-one (Statement 6 (f)).")
rep(P0, "(it holds under the ten heavy lists);", "(it holds under the ten heavy lists, the tenth given Statement 7);")
rep(P0, "Statement 3 (VI) (named lines, no assertion); Statement 6 (a); Statement 5 and the sentences on S",
    "Statement 3 (VI) (named lines, no assertion); Statement 6 (a); Statement 7 (a) for multisets without the list (14,2,2,2,2); in Statement 3 (V′) and Statement 7 (e), that the signings of Exc(A) lie in (Pure_i(A) \\ F_0) ∪ T(A, i) (only \"inside A(A)\" is asserted); Statement 5 and the sentences on S")
# ---------------- part 1
rep(P1, "of the proofs below only Statement 3 (V) uses it, once.)", "of the proofs below Statement 3 (V) and, after the reports, Statement 7 (a) use it.)")
rep(P1, "by its report its own arguments, read by nobody; the three sums in (d) are referee u22b's remark). Written out and checked line by line by me; asserted by my program as far as part 3 says. Read by nobody as it stands here.**",
    "by its first report its own arguments; the three sums in (d) are referee u22b's remark). Written out and checked line by line by me; asserted by my program as far as part 3 says. Read since, at the second looks: (a), (b), (c), (e), (f) as new by referee u22b (\"Each clause holds on paper line by line and against counts.\") and by referee u22a, whose arguments they are (\"(a), (b), (c), (e), (f) are what I offered, and each proof holds as written.\": not an independent reading); the three sums of (d) by referee u22a. (At the second looks this head ended \"Read by nobody as it stands here.\") The five lists named in (c) and the completed \"Given\" were put in after those looks and have been read by no referee as made.**")
rep(P1, "*Given: Statements 2, 3 (I), (III), 4 (1) with their proofs; (F2); Lemma A22 (its last clause); for the second sentences of (c) and (f) the hypothesis (H) of Statement 5.*",
    "*Given: Statements 2, 3 (I), (III), 4 (1) with their proofs; (F2); for (a) also (F1) and (★2); Lemma A22 (its last clause); for the three sums of (d): Statement 3 (IV), (V) and Statement 4 (2), (3) with their proofs; for the second sentences of (c) and (f) the hypothesis (H) of Statement 5.*")
rep(P1, "- (c) *The class of two.* Under each of the five lists with a class of two, every signing of Exc(A) has equal signs on every class of two of A modulo 5^i. So, in the frame of Statement 5 and given (H): **if P is a class of two of A modulo 5^i",
    "- (c) *The class of two.* Under each of the five lists with a class of two and no class of ten or more, that is (6,6,4,4,2), (8,4,4,4,2), (6,6,6,2,2), (8,6,4,2,2), (8,8,2,2,2), every signing of Exc(A) has equal signs on every class of two of A modulo 5^i. So, in the frame of Statement 5 and given (H): **under these five lists, if P is a class of two of A modulo 5^i")
rep(P1, "Asserted by my program on families of my own (part 3). Read by nobody as it stands here.**",
    "Asserted by my program on families of my own (part 3). Read since, at the second looks: as new by referee u22a, line by line with its five fillings, and counted against with its own counter (\"Statement 7 holds as it stands: I found no failing step, and no count of mine went against it, so 7128 stands.\"); and by referee u22b, whose argument it is (\"It is what I offered; all five fillings are right; the proof holds as written but for one sentence that is wrong and not used.\": not an independent reading; that sentence, in the proof of (c), is replaced in the referee's words). (At the second looks this head ended \"Read by nobody as it stands here.\") Lemma G (i) was added to the \"Given\" after those looks.**")
rep(P1, "(F1) in both directions, (F2), (F3), (Z), (D7), (O⁺), (★1), (★2), (R), (8.4), Fact E, Fact E16, Lemma S22 (ii), Lemma F22, (A13).*",
    "(F1) in both directions, (F2), (F3), Lemma G (i), (Z), (D7), (O⁺), (★1), (★2), (R), (8.4), Fact E, Fact E16, Lemma S22 (ii), Lemma F22, (A13).*")
# ---------------- part 2
rep(P2, "A class of two that lies inside one class modulo 13^c can be turned; one that is parted by two classes other than Y cannot (their sums would change).",
    "A class of two that Y does not part has at most two orders. (Replaced after the second looks, referee u22b's change 2, in its words: as written this place said that a class of two parted by two classes other than Y cannot be turned, which is wrong in general, two such classes parted by the same two classes can be turned together, and which the bound does not use.)")
# ---------------- part 3
rep(P3, "(c) ASSERTED as: under the lists with a class of two every signing of Exc", "(c) ASSERTED as: under the six lists every signing of Exc")
rep(P3, "a signing that is bad at some d with a higher power of 5 than 5^i and at no power of 5 has |sum| 2 (class of ten), 2 or 12 (class of twelve).",
    "a signing that is bad at some d prime to 3 with a higher power of 5 than 5^i and at no power of 5 has |sum| 2 (class of ten), 2 or 12 (class of twelve).")
rep(P3, "the signings bad at some 5^i·e″ and not at 5^i number 0, at most 8 under (12,4,2,2,2), at most 64 under (14,2,2,2,2).",
    "the signings bad at some 5^i·e″, e″ prime to 15, and not at 5^i number 0, at most 8 under (12,4,2,2,2), at most 64 under (14,2,2,2,2).")
rep(P3, "a signing bad at some 5^i·e″ and not at 5^i has ONE minimal divisor", "a signing bad at some 5^i·e″, e″ prime to 15, and not at 5^i has ONE minimal divisor")
rep(P3, "I held it against a second count of my own on nine of the named multisets, below", "I held it against a second count of my own on twelve of the named multisets, below")
rep(P3, "NOT asserted: the lemma (a) for other A; the structures and the signs of (b1) to (b3).", "NOT asserted: the lemma (a) for other A; in (e), that the signings of Exc lie in (Pure_i \\ F_0) ∪ T(A, i); the structures and the signs of (b1) to (b3).")
# ---------------- part 5
rep('part5.md', "and found no such fact; I did not search the other texts.", "and found no such fact; I did not search the other texts. (As returned. The fact is not new: the bullet after the reports below, (a).)")
s5 = open('part5.md').read()
i = s5.index("- **Statement 4**: U20's Statement 4 one size up; the identity"); j = s5.index("\n", i)
assert "(As returned." not in s5[i:j]
s5 = s5[:j] + " (As returned. The overlap of the two sets had been said before: the bullet after the reports below, (b).)" + s5[j:]
open('part5.md', 'w').write(s5)
rep('part5.md', "with its count on Z_2275: that is the kind", "with its count on Z_2275, \"|N′| = 4108 with |A(B)| = 12 and four signings in both sets\" (these words stand in `round22/report-referee-u20b-2.md`, not in U20's text): that is the kind")
# ---------------- part 4, 6
open('part4.md', 'a').write("- **After the second looks**: both second reports whole; nothing of the referees' folders; the line of `round22/report-referee-u20b-2.md` that has the words \"four signings in both sets\".\n")
rep('part6.md', "(the list (14,2,2,2,2); referee u22b's argument, written out by me in the time after the reports and read by nobody else)", "(the list (14,2,2,2,2); referee u22b's argument, written out by me in the time after the reports; read since, as new, by referee u22a at its second look: part 0)")
rep('part6.md', "2. **Statement 6**: (c) and (f) lean on (H)", "2. **Statement 6** (read since, as new, by referee u22b at its second look: part 0): (c) and (f) lean on (H)")
# ---------------- part 7
rep('part7.md', "`exc22.py` is the fourth (`exc22.v4.py` is a copy of it).", "`exc22.v4.py` is the fourth (`exc22.v4b.py` is a second copy of it); `exc22.py` is the fifth, made after the reports.")
open('part7.md', 'a').write("- **Offers of the second looks, NOT taken as statements** (the referees' own arguments, by their second reports read by nobody; not checked by me; nothing in this text rests on them). *Referee u22b's:* (1) \"Statement 6 (a) can say more\": no signing of twenty-two elements is bad at 13^c·7^l·11^a with its three levels live (the like of U20's Statement 11 (a)); its argument: in the branch that Statement 6 (a) leaves, no derived multiset has level a of 11 live, so every class modulo 11^a of every derived multiset has at least two elements; the single elements of 13 lie in one class modulo 11^a and the at most thirteen other elements fill at most six more; seven classes are not eleven, so a is not live. It would take the third number out of the clause q = 13 of Statement 2 (P). (2) \"4 for 6\" in Statement 6 (f): the unlike element of a signing with one unlike sign is never alone in its class modulo 7^l, so it lies among the sixteen when the kind 17 is present, and then no pair P gets more than 4. It would give at most 4 signings of Exc(A) with opposite signs on a given P under (6,4,4,4,4); 4 is the most met. *Referee u22a's two remarks* (its \"my own arguments here\"): (3) under the lists with a class of ten or more the signings of Exc(A) of the second and third kinds have opposite signs on the classes of two (Step 1 of (IV) (b); Statement 7 (b3)), so the proof of Statement 6 (c) does not reach those lists; whether η fails to be one-to-one there when P is a class of two is not known (by referee u22b's second report it was one-to-one in its twenty-six cases on twenty-four elements outside the five lists). (4) In the count of Statement 7 (c) the case (3,1) cannot reach 4: the unlike element of Y must sit in one class of three or of two at 7, so at most 3, and the 4 comes from the case (2,0) only; not needed for the bound.\n")
# ---------------- part 8
rep('part8.md', "## 8. Changes after the two referees' reports (read by nobody as made)", "## 8. Changes after the two referees' reports, and the last replacements after their second looks (the last read by nobody as made)")
rep('part8.md', "the words \"four signings in both sets\" I did not find in the file that I searched, and they are not quoted;", "the words \"four signings in both sets\" stand in `round22/report-referee-u20b-2.md`, where referee u22a pointed me at its second look, and are now quoted in part 5;")
rep('part8.md', "in part 6 the item on (V) is shortened.", "in part 6 the item on (V) now says what the program asserted when the text was returned and what it asserts since.")
open('part8.md', 'a').write('''
**After the second looks: every numbered change of the two second reports, with what I did (read by nobody as made).** Nothing in the mathematics is changed but one sentence of a proof that was wrong and not used; no number of a numbered statement changed.

*Referee u22a's second report.*
- Change 1 (part 0: "η is one-to-one on S when P is a class of two" had lost the condition of Statement 6 (c)): made word for word: the five lists are named in the bullet of part 0 and in Statement 6 (c); part 3 says "under the six lists", which is what the program does.
- Change 2 (Tool Y's parenthesis): made word for word.
- Change 3 (part 0, "The tests": two exceptions): made, once for this and for referee u22b's change 6.
- Change 4 ("Given" lines): made: Lemma G (i) in Statement 7; in Statement 6, for the three sums of (d), Statement 3 (IV), (V) and Statement 4 (2), (3) with their proofs, and for (a) (F1) and (★2) (referee u22b's change 7 with it).
- Change 5 (reading aid, "given (H)"): made.
- Change 6 (part 5): made: the two bullets as returned point to the bullet after the reports; the words "four signings in both sets" are quoted with the file in which they stand.
- Change 7 (part 0, "Readings"): made.

*Referee u22b's second report.*
- Change 1: as referee u22a's change 1, in referee u22a's words, which name the lists.
- Change 2 (proof of Statement 7 (c), one sentence wrong and not used): made word for word.
- Change 3 (part 7, the versions of the program): made word for word.
- Change 4 (part 0, "Readings": what my program asserts of Statements 6 and 7): made word for word.
- Change 5 (part 0, "the tenth given Statement 7"): made.
- Change 6: as referee u22a's change 3.
- Change 7: as referee u22a's change 4.
- Change 8 (part 3, two descriptions false with 3 in the modulus): made: "d prime to 3" in the line on (V); "e″ prime to 15" in the line on Fact T″, and in the one other place of part 3 with the same words. Fact T″'s own statement has "e″ > 1 prime to 15", and Statement 3 (V) speaks of powers of 5 and of members of M(η), which are prime to 3 by definition: both carry the restriction.
- Change 9 (small): made: "twelve of the named multisets"; the sentence of this part on part 6; "given (H)" as in referee u22a's change 5.
- Offered, not required: "Statement 6 (a) can say more" and "4 for 6 in Statement 6 (f)": NOT taken as statements; listed in part 7 with referee u22a's two remarks. The title: taken ("the tenth by Statement 7").

*The account of the readings* is brought up to date in part 0, in the heads of Statements 6 and 7, in part 6 (two brackets) and in the head of this part.
''')
# ---------------- assemble: the time of the text as at the second looks, read from the frozen file
rep('assemble.py', "now = datetime.datetime.now(datetime.timezone.utc).strftime('%H:%M UTC')",
    "now = datetime.datetime.now(datetime.timezone.utc).strftime('%H:%M UTC on %-d %B %Y')\nsecond = re.search(r'this text was put together at ([0-9:]+ UTC)', open('result.as-at-second-look.md').read()).group(1)")
rep('assemble.py', ".replace('@@NOW@@', now).replace('@@FIRST@@', first)", ".replace('@@NOW@@', now).replace('@@FIRST@@', first).replace('@@SECOND@@', second)")
print('MISSES:', miss)
