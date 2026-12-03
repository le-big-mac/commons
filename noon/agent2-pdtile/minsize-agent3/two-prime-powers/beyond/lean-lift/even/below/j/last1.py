# The last replacements in the parts of result.md, after the referees' second looks.
# Every old string is asserted to stand exactly once in its part; nothing is written unless all of them match.
import io, sys

R = {}

R['part0-head.md'] = [
 ("and the share 1.182175·c_h for an element of multiplicity h\n",
  "and the share below 1.182175·c_h for an element of multiplicity h\n"),
 ("for at most 3 other elements this is no gain: such a multiset has only the signings of sum 0 (Remark J7).",
  "for at most 3 other elements this is no gain: the only bad signings of such a multiset are those of sum 0 (Remark J7)."),
 ("read as returned by two referees, a part each (part 0, item 6); revised after their reports on the same day (part 8), and what the revision added has been read by nobody; not in Lean, read by no person.",
  "read as returned by two referees, a part each, and as revised by the same two at short second looks (part 0, item 6); revised after their reports and once more after their second looks, on the same day (part 8); what was changed after the second looks has been read by nobody; not in Lean, read by no person."),
 ("a bound, not the largest |N′| (at r ≤ 24 the bound is 2.23 to 2.51 times T24's numbers, which are smaller and stay).",
  "a bound, not the largest |N′| (for r = 10, …, 24 the number 0.0046355·2^r is 2.23 to 2.51 times T24's numbers, the even number 2.00 to 2.51 times; up to eight elements T24's number and the even number are both 0; T24's numbers stay)."),
 ("because T24's Rules halve NP and NU (the floor, 311083, is odd). Below 1/√m for an element of multiplicity h ≥ h₀(m), with h₀ = 23, 25, 27, 27, 29, 31, 33 for m = 26, …, 38 (Corollary J5), which says something only from 5 other elements on, that is for m = 32, …, 38 (Remark J7). And, given `quarter/two`'s Lemma 2, the same bound with the classes modulo the least common multiple of the fully live divisors prime to 3 (Remark R: the planner's remark, with the step of the plan's statement 5).",
  "because T24's Rules halve NP and NU (the floor, 311083, is odd; the even number is referee jb's; for the halves of NU at odd sizes see the marked line under (J3)). Given Theorem V (b): below 1/√m for an element of multiplicity h ≥ h₀(m), with h₀ = 23, 25, 27, 27, 29, 31, 33 for m = 26, …, 38 (Corollary J5), which says something only for 4 or 5 other elements, that is for m = 32, …, 38 (Remark J7, referee jb's). And, given Theorem V (a) and `quarter/two`'s Lemma 2, the bound of (J2) with the classes modulo the least common multiple of the fully live divisors prime to 3 (Remark R: the planner's remark, with the step of the plan's statement 5; its first footing is referee ja's)."),
 ("The constant of (J2) has at most about five per cent of room (Remark J6 (c): referee jb's decoration on Z_175).",
  "The constant of (J2) has at most about five per cent of room for large h (Remark J6 (c), a remark: referee jb's decoration on Z_175 read through the identity (iii), no count of signings; 0.9003 of the bound at 240 elements, 0.9376 at 1028, 0.9485 in the limit); at 26 to 38 elements the largest ratio met is 0.79."),
 ("6. **Who has read it.** The text as returned was read by two referees,",
  "6. **Who has read it.** *First looks.* The text as returned was read by two referees,"),
 ("What they required is wording, footing, credit, and one change of form in the numbers (the even number for the table); part 8 lists every change with what I did. **What this revision added has been read by nobody**: the even number with its line of proof, Remark J7, the second footing of Remark R, the additions to Remarks J6 and to Corollary J5 (iv), the account of the standing of Theorem V in part 5, test 5, and parts 0, 6, 7, 8 as they now stand. Three of the additions are arguments of the referees, read by nobody but their referee and me; each is marked where it stands.",
  "What they required is wording, footing, credit, one change of form in the numbers (the even number for the table) and the printed digits of λ; part 8 lists every change with what I did. That revision added: the even number with its line of proof, Remark J7, the first footing of Remark R (on the statement of `quarter/two`'s Lemma 2; referee ja's), the additions to Remarks J6 and to Corollary J5 (iv), the account of the standing of Theorem V in part 5, test 5, and parts 0, 6, 7, 8. The additions that are the referees' own are listed in part 6 (five of referee jb's, four of referee ja's); each is named as the referee's where it stands, and four statements carry the mark \"read by nobody but its referee and me\" (Corollary J5 (iv), the decoration in Remark J6 (c), Remark J7, the first footing of Remark R). *Second looks.* Both referees then took a second look at the revised text (`result.as-at-second-look.md`), each also reading as new what I had made of the other's findings. Referee ja (`../report-referee-ja-2.md`): \"The revised text stands in the mathematics and in every number I formed again.\" It finds all ten of its changes made, read Remark J7 as new line by line and found that its proof holds, formed the decoration on Z_175 again by a program of its own, and required eight changes, four of them in part 0. Referee jb (`../report-referee-jb-2.md`): \"The mathematics stands and no number of a statement is wrong.\" It finds its changes made, read the first footing of Remark R as new and found that it holds (with a count of its own), and required ten changes. Neither required a number or a bound of a numbered statement to change. Each second look was short (by the coordinator's files the reports came back 14 and 11 minutes after the referees were asked), and each report says at its end what was not read. Neither referee opened the coordinator's message to me; by the coordinator's word it held the three sentences of this text about that message against it itself, and they are right. **What I changed after the second looks (part 8, second list) has been read by nobody, and will be read by nobody unless a further look reads it**; the three lines that take up what the referees drew at their second looks are each marked \"read by nobody\" where they stand (under (J3), in Corollary J5 (iv), in Remark J7)."),
]

R['part1-setting.md'] = [
 ("(Of the words that the brief lists I use F_0, N′(B), NP, c_h, \"decoration\" and K_same. I do not use \"first split\", the Rules (R0) to (R6), E, S′, II, III, NU, O, os: no statement here is about the 3-split.)",
  "(Of the words that the brief lists I use F_0, N′(B), NP, c_h, \"decoration\" and K_same in the statements. Since the revision (J3) also quotes (R4), (R5), (R6) of T24's Statement 1 and uses its NU, its Z(r) and its (H), only where it says what the table should take, and Remark J7 uses (8.2) and (8.4) of T24's \"Given\". I do not use \"first split\", E, S′, II, III, O, os: no statement here is about the 3-split.)"),
 ("M(r) = C(r, ⌊r/2⌋), so c_r = M(r)/2^r. **NP(r)**, for even r:",
  "M(r) = C(r, ⌊r/2⌋), so c_r = M(r)/2^r. Z(r) = C(r, r/2) for even r; NU(r) is a number such that |N| ≤ NU(r) for every multiset of r elements; (H): \"sets of bad signings, and N(A), are closed under negating all signs\". **NP(r)**, for even r:"),
]

R['part2-statements.md'] = [
 ("It is a bound, not the largest |N′|; for m ≤ 24 T24's \"Given\" has smaller numbers, which stay.",
  "It is a bound, not the largest |N′|; for m ≤ 24 T24's \"Given\" has numbers that are no larger (0 against 0 up to eight elements, smaller from ten on), which stay."),
 ("(The even number and its reason are referee jb's change 1. The plan's statement 7 computes with 311084 at twenty-six, which is above both rows.)\n",
  "(The even number and its reason are referee jb's change 1. The plan's statement 7 computes with 311084 at twenty-six, which is above both rows.)\n\n  *A line for the table's author (referee ja's at its second look; looked up in T24 and checked by me; read by nobody).* The even number settles the halves of NP, and of NU at even sizes, only. T24's Rules halve NU at odd sizes as well: in (R5), \"2·(NU(a+1)/2)·(NU(c+1)/2)\", one of a + 1 and c + 1 is odd, because a + c + 1 is even; and (R6) has \"NU(x+z)/2\" with x even and z odd. Those numbers are not this text's: it has no bound for an odd number of elements. What the line of proof of part 3 gives for them: N(A) is closed under negating all signs for every number of elements and no signing is its own negative, so |N(A)| is even (for an odd number of elements F_0 is empty and N = N′); so with any number NU(r) that bounds |N| at an odd size, 2·⌊NU(r)/2⌋ bounds it too, and the table can take an even one. The twelve numbers NU(1), …, NU(23) of T24's \"Given\" are all even (`jlast.out`, part 1). *Given:* T24's (H), or the line of part 3. *It does not reach:* any bound for NU at an odd size.\n"),
 ("it is h₀(32) = 29, the six other thresholds of m = 26, …, 38 being the same.",
  "it is h₀(32) = 29, the six other thresholds of m = 26, …, 38 being the same. *(Referee jb's consequence at its second look; checked by me, `jlast.out`, part 3; read by nobody.)* With 1.186869 the corollary gives at m = 32 only h ≥ 29, that is at most 3 other elements, where by Remark J7 it says nothing. So at m = 32 all that Corollary J5 says beyond Remark J7 (the multisets with 4 or 5 other elements) rests on the number of Theorem V (b), and through it on role P2's text; at m = 34, 36, 38 the thresholds with 1.186869 are those of the table. *Given:* (ii), (iv), Remark J7, and that the combination text's Theorem V′ is its bound without role P2's text. *It does not reach:* whether those multisets of 32 elements are below 1/√m without P2's text; only that this corollary would not show it."),
 ("or, in their place, the fact on four numbers of absolute value 1 that part 3 proves in three lines. No Theorem V.*",
  "or, in their place, the fact on four numbers of absolute value 1 that part 3 proves in three lines; Lemma J1 (i), with which the proof begins; for \"below 1/√m\" the bound for c_h of part 3, which takes Wallis' limit. No Theorem V.*"),
 ("The remark is not new mathematics: it is (8.2) and (8.4) applied to the two or four elements that are left when signs cancel.",
  "The remark is not new mathematics: where |T| < r it is (8.2) and (8.4) applied to the two or four elements that are left when signs cancel (the second bullet of the proof); where |T| = r the proof uses that r numbers of absolute value 1 with a sum of absolute value r are equal (its first bullet). For |T| = r = 1 or 2 the two items would do as well (two or four elements are left); for T = ±3 beside three other elements they do not (six elements are left), and there the first bullet gives that all six are congruent modulo d and that the signs add up to 0. (That the two items do not cover this case is each referee's finding at its second look.) *(Referee ja's reading at its second look; checked by me by hand and by a scan of my own, `jlast.out`, part 2; read by nobody.)* The proof of part 3 uses of T only that it is an integer with T ≡ r (mod 2) and T = −Q_η(ζ). So it shows: for every decoration D of r ≤ 3 elements on an odd modulus and every signing η, the only integer value v ≡ r (mod 2) in V_η(D) is v_1(η); that is, K_same(D) = 1. With Lemma J1 (iv) this is Remark J7 for every class modulo every divisor M of n: if m is even and all but at most 3 elements of B lie in one class modulo M, then no signing of sum ≠ 0 is bad at a divisor of M; with M = L, N′(B) is empty. The scan: every multiset of 1, 2 and 3 elements of Z_L for 40 odd moduli L up to 175 (1966, 82371 and 3103171 multisets), every signing, every divisor: none has a value of the parity of r other than v_1 (asserted). *Given:* what Remark J7 is given. *It does not reach:* four elements (on Z_15, 225 of the 3060 multisets of four elements have such a value for some signing, 5, 5, 10, 10 among them), nor the values of the other parity (1, 2 on Z_3 with two plus signs has the value 1)."),
]

R['part4-tests.md'] = [
 ("the pieces `part0-head.md` to `part7-sure.md` from which this text is put together",
  "the pieces `part0-head.md` to `part8-changes.md` from which this text is put together"),
 ("`checkrev.out` (the quotations of the revised text against their sources); the error files",
  "`checkrev.out` (the quotations of the revised text against their sources); for the last replacements after the second looks: `jlast.py`, `jlast.out`, `look2.out` (look-ups), `last1.py` (the replacements in the parts, each asserted to match once), `checklast.py`, `checklast.out`; the error files"),
 ("**The numbers of Corollary J5 and of Remark J6 (b)** are `jtable.out`,",
  "**After the second looks (read by nobody): `jlast.py`, `jlast.out`.** (1) T24's twelve NP(r) against 0.0046355·2^r and against the even number, r = 2, …, 24 (the quotients of part 0 item 3; 0 against 0 up to eight elements), and that T24's twelve NU(r) for odd r are even. (2) The scan for referee ja's reading of Remark J7, with the two contrasts. (3) The thresholds of Corollary J5 for m = 26, …, 38 with 1.186869. *Not done:* the scan beyond three elements and beyond the 40 moduli.\n\n**The numbers of Corollary J5 and of Remark J6 (b)** are `jtable.out`,"),
]

R['part5-used.md'] = [
 ("By its Status, s = 0.009271 is one of \"the four values that P3's text does not have\". So the number 0.182174603146 of (b) is not in P3's text: it is the output of two table programs run by the combination's author at this one value of s; by the text's §6 its referee's copy recomputed the lines with a program of its own (\"Numbers that differ: none.\"; \"The program, the five lines and the comparison are its copy's and are carried on that copy's report\").",
  "By its Status and the table of its §4, s = 0.009271 is one of \"the four values that P3's text does not have\" (the Status has these words; the table has five lines, 0.009271 the last, and under it \"The first line is P3's Theorem 6 as it states it\"). So the number 0.182174603146 of (b) is not in P3's text (searched after the second looks, `look2.out`: P3's final text has no \"0.182174603146\", \"0.1821746\" or \"0.009271\"; referee ja's second report says the same): it is the output of two table programs run by the combination's author at s = 0.009271; by the text's §6 its referee's copy recomputed the lines with a program of its own (\"Numbers that differ: none.\"; \"The program, the five lines and the comparison are its copy's and are carried on that copy's report\"), in which, by the same lines of that §6, parts are \"Taken, not rewritten: from last night's programs (W3's `layer.py`, my `combine_all.py`) ξ, X_n^B, U_2, U_1*, W1's table for 10 to 30 elements, Φ, the 121 rows above 240 and h*; from P3's `parts.out` the four constants.\"; and \"the referee itself worked out the rows (2, 2), (6, 10), (6, 6) and (2, 10) by hand at s = 0.009271\"."),
 ("are made, and it has not read them as made. Not in Lean; read by no person.\" Of that referee's limits,",
  "are made, and it has not read them as made. Not in Lean; read by no person.\" After that, by its §6, two dated corrections were made \"After the reading of section 29\", of which it says: \"This text's referee has not seen them.\" Of that referee's limits,"),
]

R['part6-whose.md'] = [
 ("is the planner's (\"my remark, not checked by anyone\"), **and so is the step that proves it**: the plan's statement 5 has",
  "is the planner's (\"my remark, not checked by anyone\"), **and the step that proves it stands in the plan as well**, in its statement 5, written there for the odd sizes; the step itself is from the proof of `quarter/two`'s Lemma 2, as the plan says: the plan's statement 5 has"),
 ("  - That Remark J7 is (8.2) and (8.4) of N1's Lemma 8, as T24 quotes them, is what the coordinator's message pointed to",
  "  - *at their second looks, each read by nobody as I took it:* referee ja's: the line on the halves of NU at odd sizes in (R5) and (R6) (under (J3)); the reading of Remark J7 as a statement on decorations, with its scan (in Remark J7); the quotients 2.00 to 2.51 of the even number and that it is T24's 0 up to eight elements (part 0 item 3, (J3)). Referee jb's: the consequence at m = 32 (Corollary J5 (iv)); the comparison of my `jdeco.py` with its program (part 7, item 3). Each referee alone: that (8.2) and (8.4) do not cover the case T = ±3 beside three other elements (the last sentences of Remark J7).\n  - That Remark J7 rests on (8.2) and (8.4) of N1's Lemma 8, as T24 quotes them, is what the coordinator's message pointed to"),
 ("The plan: \"every multiset with an element of multiplicity at least 0.89·m is below 1/√m (23 of 26, 35 of 40, 89 of 100, 889 of 1000)\".",
  "The plan: \"every multiset with an element of multiplicity at least 0.89·m is below 1/√m (23 of 26, 35 of 40, 89 of 100, 889 of 1000: `small1.out`)\"."),
]

R['part7-sure.md'] = [
 ("the number of (b) is the output of two table programs at one value of s;",
  "the number of (b) is the output of two table programs at s = 0.009271;"),
 ("The decoration on Z_175: computed by two programs that share nothing (the referee's and mine), not counted signing by signing;",
  "The decoration on Z_175: computed by two programs with different arithmetic and different listing of the tuples (the referee's and mine); mine was written after I had opened the referee's and takes from it the list of the elements and the form of the ratios (referee jb's comparison at its second look; it is so); by referee ja's second report a program of its own gives the same value and the same 23 counts of values; not counted signing by signing;"),
 ("Nothing for odd m beyond the identity.",
  "Nothing for odd m beyond the identity, the example of Remark J6 (a) and the two examples of test 5 (the eleven elements on Z_55; 0, 0, 0, 5, 10 on Z_15)."),
 ("(`checkrev.out`: how many, and that all are found).",
  "(`checkrev.out`: how many, and that all are found); after the second looks `checklast.py` does the same for the text as it now stands, the second reports' verdicts among the strings, and counts where the mark \"read by nobody but its referee and me\" stands and what part 6 lists (`checklast.out`)."),
 ("(5) At the revision: `jtally.py` ran in the background while I wrote; no other program ran beside it.",
  "(5) At the revision: `jtally.py` ran in the background while I wrote; no other program ran beside it. (6) At the first revision I took three clauses from the referees' first reports without holding them against my own text and numbers (\"only from 5 other elements on\"; the quotients 2.23 to 2.51 said of r ≤ 24 and of the even number; \"it is (8.2) and (8.4)\" for every case of Remark J7), wrote \"the second footing\" in part 0 where the first was meant, counted \"three\" additions of the referees where part 6 lists nine, left the parenthesis of part 1 in its old state, and called two programs \"share nothing\" where mine took the list of the elements from the referee's; the referees found all of these at their second looks."),
]

R['part8-changes.md'] = [
 ("**Nothing of what follows has been read by anyone as made.**",
  "Nothing of the first list was read by anyone as made when it was written; both referees have since read it at their second looks. **The second list, at the end of this part, has been read by nobody.**"),
 ("that the number of (b) is the output of programs at one value of s;",
  "that the number of (b) is the output of programs at s = 0.009271;"),
 ("applied to what is left when signs cancel; proved in part 3 also without them;",
  "applied to what is left when signs cancel, except in the case T = ±3 beside three other elements, which the first bullet of the proof does (corrected after the second looks); proved in part 3 also without them;"),
]

texts = {}
fail = 0
for p, lst in R.items():
    t = io.open(p, encoding='utf-8').read()
    for a, b in lst:
        if t.count(a) != 1:
            fail += 1
            print('NO SINGLE MATCH (%d) in %s: %s' % (t.count(a), p, a[:70]))
        else:
            t = t.replace(a, b)
    texts[p] = t
if fail:
    print('nothing written; failures:', fail)
    sys.exit(1)
for p, t in texts.items():
    io.open(p, 'w', encoding='utf-8').write(t)
    print(p, len(R[p]))
