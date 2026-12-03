# fin1_l1.py : the last replacements of result.md after the referees' second looks (new file; changes result.md only).
# Every replacement must match exactly once; all failures are listed before anything is written.
# Quotations of the second reports are looked up in those files by this program.
import re, os, time
s = open("result.md").read()
assert s == open("result.as-at-second-look.md").read(), "result.md is not the copy as at the second looks"
B = "/home/agent3/lean/lift-check/even/below/"
flat = lambda p: re.sub(r"\s+", " ", open(p).read())
a2, b2 = flat(B + "report-referee-l1a-2.md"), flat(B + "report-referee-l1b-2.md")
QA = "All my changes are made and (ii′) stands as I found it, proved whole."
QB = "The revision stands in my part: every number it added or changed came out of my own program as the text has it."
QB2 = "That covers every odd r ≥ 201, with equality only at 201."
QB3 = "Four small changes are required, none in a numbered statement."
for q, t in ((QA, a2), (QB, b2), (QB2, b2), (QB3, b2), ("the fault is mine", a2), ("The author was right not to take my clause", b2),
             ("so with a fixed K that bound does not serve for all r; the bound of this step, which does not depend on r, does.", a2),
             ("for Statement 6 (ii′) the exact U(r) at the odd r from 201 to 249; for Statement 7 (d) U(r) at 5 to 23; for Remark V (a) U(r) up to 10001.", a2),
             ("is in no output either and is found only in referee l1b's report, which has it from this text, as is 1652802865, that referee's count.", b2),
             ("That last step is an argument, not a run.", a2), ("The diff file itself", a2), ("The frozen text line by line: I read the diff whole and searched the text for strings.", b2)):
    assert q in t, q
t_fin = time.strftime("%H:%M", time.gmtime(os.path.getmtime("fin_l1.out")))
now = time.gmtime()
reps = []
def R_(a, b):
    reps.append((a, b))

# ---- title, first sentence
R_("revised after two referees' reports, 2026-12-03)\n\n**This text proves", "final: revised after two referees' reports and after their second looks, 2026-12-03)\n\n**This text proves")
R_("where 0.85 may be 0.8197 and may not be 0.8196, and in three finer ones (Statement 6)",
   "where 0.85 may be 0.8197 and may not be 0.8196, and in two finer forms, W + C(r0)/r and 0.1901091160 + 0.79342/r + 6.59/r², with a lower bound and the limits (Statement 6)")
R_("What is added at this revision is marked where it stands, is listed in part 10, and has been read by nobody.**",
   "What was added at that revision is marked where it stands and is listed in part 10. At short second looks both referees found their changes made and required eight changes, none of them a number or a bound of a numbered statement; those are made, and what is changed after the second looks is marked where it stands, is listed in part 10 (the second list), and has been read by nobody.**")
# ---- part 0
R_("and every changed sentence. *The weights and U(r) no longer rest on my programs alone:*",
   "and every changed sentence. (So it stood at the second looks; the next paragraph tells what those looks read.) *The weights and U(r) no longer rest on my programs alone:*")
R_("I have read the two reports whole; I have not opened the referees' programs or outputs.\n\n**Where the plan's sketch is wrong**",
   "I have read the two reports whole; I have not opened the referees' programs or outputs.\n\n"
   "*Second looks, and the last replacements.* Both referees took a second look at the text as revised (frozen for them as `result.as-at-second-look.md`), each also reading as new what was made of the other's findings. Referee l1a, in its words: \"" + QA + "\" It finds its changes made, the proof of the binomial series and the integration by parts right as written, and Statement 6 (ii′) what it found in each clause, with its proof whole; it read Remark V and the rule for equality in (B3) as new and found them right; and it required four changes, two of which correct sentences that I built from its own first report. Referee l1b, in its words: \"" + QB + "\" It read the proof of (ii′) as new (\"" + QB2 + "\"), says that I was right not to take its clause on 0.822, and required four changes: \"" + QB3 + "\" Neither required a number or a bound of a numbered statement to change. Each second look was short (by the coordinator's files the reports came back 9 and 12 minutes after the referees were asked), and each report says at its end what was not read (among it: my new programs, by both; the diff file itself and part 10 beyond its two last paragraphs, by referee l1a; the text line by line, by referee l1b, which read the diff whole and searched the text). The second reports are `../report-referee-l1a-2.md` and `../report-referee-l1b-2.md`; the differences since those looks are `result.changes-after-second-looks.diff`. All eight required changes are made (part 10, the second list). The one untrue clause that both found, each alone, stood in the paragraph before Statement 1: caution (2) said that a check at one m does not serve m + 1; by Statement 1 (e) it does whenever m is odd or t is even. **What I changed after the second looks has been read by nobody: the sentences of the second list; Remark V (d), (e), (f); the \"Given\" of Statement 6, where \"through Statement 5 (d)\" now stands with the constant of (iii) alone and the one classical fact that Step 1 takes is named; and two numbers of Step 3, which are rounded up now.**\n\n"
   "**Where the plan's sketch is wrong**")
R_("(Statement 1 (e)); an induction may use the fall only within one parity of m.",
   "(Statement 1 (e)); so a bound checked at an odd m serves every larger m, and one checked at an even m serves the larger even m, and the larger odd m where t is even. (Changed after the second looks, referee l1a, offered: as revised \"an induction may use the fall only within one parity of m\", which was more cautious than (e).)")
R_("and by the exact U(r) at the odd r from 201 to 249 it may be 0.8197 and may not be 0.8196 (Statement 6 (ii′); added after the reports).",
   "and by the exact U(r) at the odd r from 201 to 249 and (i) beyond it may be 0.8197 and may not be 0.8196 (Statement 6 (ii′); added after the reports).")
R_("for Statement 7 the exact U(r), 25 ≤ r ≤ 199. **The planner's two constants need",
   "for Statement 7 the exact U(r), 25 ≤ r ≤ 199; for Statement 6 (ii′) the exact U(r) at the odd r from 201 to 249; for Statement 7 (d) U(r) at 5 to 23; for Remark V (a) U(r) up to 10001 (these three added after the second looks, referee l1a's change 3, in its words; Remark V (d) takes the same U(r) as (a), and (f) the U(r) at 5 to 199). **The planner's two constants need")
R_("and put together again at 00:46 UTC on 2026-12-03.",
   "and put together again at 00:46 UTC on 2026-12-03. The last replacements after the second looks: from " + t_fin + " UTC on " + time.strftime("%Y-%m-%d", time.gmtime(os.path.getmtime("fin_l1.out"))) + " (the stamp of `fin_l1.out`), put together at @@FINTIME@@.")
# ---- caution (2)
R_("(2) The fall of Statement 1 (d) is from m to m + 2. From m to m + 1 it fails exactly for m even and t odd (Statement 1 (e)). So a term a·R(m, t) that is checked at one m is bounded by that check at m + 2, m + 4, …, and not at m + 1: where the plan has its families \"checked by program at 601 and 602\" (its proof plan, (P2)), the check at 601 serves the odd m and the check at 602 the even m, each for itself. (3)",
   "(2) The fall of Statement 1 (d) is from m to m + 2, for every t. From m to m + 1, Statement 1 (e) says all that is proved: R(m+1, t) ≤ R(m, t) if m is odd or t is even, and R(m+1, t) > R(m, t) if m is even and t is odd. So a term a·R(m, t) with a ≥ 0 that is checked at an odd m is bounded by that check at every larger m (at an odd n > m by (d), repeated; at an even n > m by (d) up to n − 1 and then by (e) from n − 1, which is odd). A term checked at an even m is bounded by that check at every larger even m, and at the larger odd m if t is even; if t is odd it is not bounded by it at m + 1, and for the odd sizes beyond m + 1 nothing is proved here. Where the plan has its families \"checked by program at 601 and 602\" (its proof plan, (P2)): the check at 601 serves every larger m, odd and even; the check at 602 serves the larger even m, and the larger odd m where t is even (for odd t it fails at 603); and keeping the parities apart, each family with the check at the first size of its own parity, is safe. (Changed after the second looks, the first change of both referees, each alone: as revised the sentence had \"and not at m + 1\" and \"the check at 601 serves the odd m and the check at 602 the even m, each for itself\", which is untrue for odd m; by referee l1a's second report the clause goes back to its first report. The wording is mine, from Statement 1 (e); `fin_l1.out`, item 3, has the sizes 601 to 604. Read by nobody.) (3)")
# ---- Statement 6, "Given"
R_("the integers w_k for k ≤ 100 (for the constant 0.1901091160 of (iii) and for (vi): k ≤ 400, through Statement 5 (d); the least K that gives that constant with Statement 5 (c) is 124)",
   "the integers w_k for k ≤ 100 (for the constant 0.1901091160 of (iii): k ≤ 400, through Statement 5 (d); for (vi): k ≤ 400, the weights themselves, with Statement 5 (c); the least K that gives the constant of (iii) with Statement 5 (c) is 124)")
R_("The binomial series that Steps 1, 2 and 5 use is proved in Step 1.)*",
   "The binomial series that Steps 1, 2 and 5 use is proved in Step 1, given one classical fact that is taken and not proved: a power series may be differentiated term by term inside its interval of convergence. Reworded after the second looks, referee l1b, offered: as revised \"through Statement 5 (d)\" stood with (iii) and (vi) together, and the classical fact was not named; read by nobody.)*")
# ---- Remark V
R_("its upper end is below 0.190110 at 897533 and its lower end above 0.190110 at 897531. ∎\n",
   "its upper end is below 0.190110 at 897533 and its lower end above 0.190110 at 897531. ∎ (At the second looks referee l1a read (a), (b), (c) as new and found them right.)\n\n"
   "*Remark V, three lines added after the second looks: referee l1a's, by its second report its own and unread; each formed again by `fin_l1.py` (`fin_l1.out`, item 2); read by nobody.*\n"
   "- (d) *Given: (a), (b).* **U(r)/M(r) ≤ 0.190110 + 0.7934/r for every odd r ≥ 2397**, and not at 2395: at the 3803 odd r from 2397 to 10001 by (a), from 2743 on by (b). *It does not reach:* the odd r below 2395, which were not looked at for this bound.\n"
   "- (e) *Given: Statement 6 (iii), (vi), with the weights up to 400.* **U(r)/M(r) < 0.190110 for every odd r ≥ 897533**: at 897533, 897535, 897537, 897539, 897541 the upper end of the window of (vi) is below 0.190110 (by program, in fractions), and from 897543 on (b) has it.\n"
   "- (f) *Given: Statement 6 (iv), with the weights up to 100; Statement 6 (vi), with the weights up to 400; Statement 1 (d); U(r) for the odd r from 5 to 199, by program.* **U(r)/M(r) > 0.190110 for every odd r from 5 to 897531.** What carries it: at the 98 odd r from 5 to 199, the exact U(r), in integers; from 201 to 897419, Statement 6 (iv), because 0.1901091159 + 0.79341/(r+2) is above 0.190110 exactly if 0.79341/(r+2) > 0.0000008841, which holds at r = 897419 and not at 897421, and the left side falls with r; at the 56 odd r from 897421 to 897531, the lower end u_400(r) of the window of (vi), which my program finds above 0.190110 at each of them (at 897531 by 0.573·10^(−12), cut off). The referee has this last stretch by an argument and says so (\"That last step is an argument, not a run.\"): u_400(r) does not rise from r to r + 2, because no R(r, 2k−2) does (Statement 1 (d)), and u_400(897531) > 0.190110; the argument is right, and my run finds u_400 falling from each of the 56 sizes to the next. So, with (e): U(r)/M(r) − 0.190110 is positive at every odd r from 5 to 897531 and negative at every odd r from 897533 on. *It does not reach:* anything about how U(r)/M(r) moves between the sizes; (f) is a statement of signs.\n")
# ---- proofs
R_("f(x) := Σ_(n ≥ 0) g(n)·xⁿ converges for |x| < 1, because 0 < g(n) ≤ 1.",
   "f(x) := Σ_(n ≥ 0) g(n)·xⁿ converges for |x| < 1, because 0 < g(n) ≤ 1 (and a power series may be differentiated term by term inside |x| < 1: taken as classical; said since the second looks, where both referees name it).")
R_("because 1/c_r > √(πr/2) by Statement 2 (b): so for all r a bound of the kind of this step is needed.)",
   "because 1/c_r > √(πr/2) by Statement 2 (b): so with a fixed K that bound does not serve for all r; the bound of this step, which does not depend on r, does. The last sentence is reworded after the second looks, referee l1a's change 2, in its words: as revised \"so for all r a bound of the kind of this step is needed\", which said more than is shown; a K that grows with r would be another way.)")
R_("≤ 2^(−1/3)·(101/100)·√(203/201) < 0.805629, and a_101 = 2^(1 − 101/3)·200·√(201π) < 7.371756·10^(−7); so T < a_101/(1 − 0.805629) < 3.792628·10^(−6) < 4·10^(−6) (`w_l1.out`, item 4, in fractions with 2^(1/3) > 1.2599 and π < 3.1415926536; by hand:",
   "≤ 2^(−1/3)·(101/100)·√(203/201) < ρ := (1/1.2599)·(101/100)·√(203/201) < 0.805630, and a_101 = 2^(1 − 101/3)·200·√(201π) < ā := 2^(−32)·1.2599^(−2)·200·√(201·3.1415926536) < 7.371756·10^(−7); so T < ā/(1 − ρ) < 3.792629·10^(−6) < 4·10^(−6) (`w_l1.out`, item 4, forms ρ, ā and ā/(1 − ρ) in fractions, with 2^(1/3) > 1.2599 and π < 3.1415926536; it prints ρ cut off, 0.805629, and the quotient to the nearest, 3.792628e-06. As revised this step had \"< 0.805629\" and \"< 3.792628·10^(−6)\": true, but not shown by those fractions, which give ρ = 0.805629365… and ā/(1 − ρ) = 3.792628423…·10^(−6): referee l1b's change 2 at its second look; `fin_l1.out`, item 1, forms both again, rounded up. From the rounded numbers alone: 7.371756·10^(−7)/(1 − 0.805630) < 3.79265·10^(−6). By hand:")
# ---- tests
R_("3.783452·10^(−6), against the text's bound 3.792628·10^(−6);", "3.783452·10^(−6), against the text's bound 3.792629·10^(−6);")
R_("*Not exercised:* the count formula above κ = 72 against a listing (next item); w_k for k > 400.",
   "*Not exercised by my programs:* the count formula above κ = 72 against a listing (next item; by their reports referee l1a listed the patterns up to κ = 84 and referee l1b up to κ = 100); w_k for k > 400.")
R_("(c) for 4200 triples of odd sizes: 0 violations, equality at (1, 1, 1); the sum over |s| ≥ 3: 0 violations.",
   "(c) for 4200 triples of odd sizes: 0 violations, equality for instance at (1, 1, 1); the sum over |s| ≥ 3: 0 violations.")
R_("the rule and its reason are mine and read by nobody):*", "the rule and its reason are mine; at the second looks referee l1a read them as new and found them right):*")
R_("(`numchk_l1.py`, `numchk_l1.out`): see parts 8 and 9.", "(`numchk_l1.py`, `numchk_l1.out`): see parts 8 and 9 for the text as returned, and part 10 for the revised texts.")
R_("**The small patterns** (`list_l1.py`, `list_l1.out`):",
   "**Added after the second looks** (`fin_l1.py`, `fin_l1.out`; fractions and integers; read by nobody). 1. *Step 3 with the fractions that it cites:* ā = 7.371755926…·10^(−7), ρ = 0.805629365…, ā/(1 − ρ) = 3.792628423…·10^(−6) (each cut off here); rounded up they are the 7.371756·10^(−7), 0.805630 and 3.792629·10^(−6) of Step 3; with 2^(−1/3) < 0.7937006 the ratio itself is below 0.805616. 2. *Remark V (d), (e), (f):* the 3803 sizes of (d), and 2395 against it; the windows of (vi) at the six odd r from 897533 to 897543, each with its upper end below 0.190110; the lower bound (iv) above 0.190110 at 897419 and not at 897421; the lower end of the window above 0.190110 at each of the 56 odd r from 897421 to 897531, and falling from each to the next; the exact U(r)/M(r) above 0.190110 at each of the 98 odd r from 5 to 199. 3. *One step, at the plan's sizes:* R(m+1, t) > R(m, t) for none of the t at m = 601 and at m = 603, and at m = 602 for the 301 odd t and for no other; among m = 601, 602, 603 and m < n ≤ 604, R(n, t) ≤ R(m, t) whenever m is odd, or n is even, or t is even. *Not exercised:* any odd r between 20001 and 897421 by a run (there (f) rests on Statement 6 (iv), and (e) from 897543 on rests on (iii)); the odd sizes beyond m + 1 for an even m and odd t.\n\n"
   "**The small patterns** (`list_l1.py`, `list_l1.out`):")
# ---- part 5
R_("as returned it was named in Step 1 and this line called it proved, which it was not: l1a's change 3).",
   "as returned it was named in Step 1 and this line called it proved, which it was not: l1a's change 3). *Taken as classical and not proved here:* that a power series may be differentiated term by term inside its interval of convergence, which the proof of the series uses (said since the second looks).")
R_("(the quotations are looked up in the reports by `rev1_l1.py` and `rev5_l1.py`).",
   "(the quotations are looked up in the reports by `rev1_l1.py` and `rev5_l1.py`). The two second reports (`../report-referee-l1a-2.md`, `../report-referee-l1b-2.md`) I read whole before the last replacements (their quotations are looked up by `fin1_l1.py`); of the referees' folders I again opened no file.")
# ---- part 6
R_("- **What I searched** (`grep_l1.py`, `grep_l1.out`:",
   "- **The referees' at their second looks (each by its second report its own and unread; formed again here where a program of mine can do it):** that a check at an odd m serves every larger m (both referees, each alone; of its first wording referee l1a says \"the fault is mine\"); the rewording of the bracket of Step 2, the count of 25 sizes, the three items for \"What the proofs take from programs\", and the three lines (d), (e), (f) of Remark V, the last with its argument (l1a); the numbers 0.805629365 and 3.792628423·10^(−6) of Step 3 and the 0.805616 beside them, the fifteenth number of the look-up, the remark that \"through Statement 5 (d)\" belongs to the constant of (iii) alone, and the bracket \"(of the numbers of this item)\" to its own sentence in part 7 (l1b). **Mine after the second looks, read by nobody:** the wording of caution (2) from Statement 1 (e), with its clause on the odd sizes beyond m + 1; in Remark V (f) the run over the 56 sizes beside the referee's argument, and the sizes 5 to 199.\n"
   "- **What I searched** (`grep_l1.py`, `grep_l1.out`:")
# ---- part 7
R_("take a count beyond it.\" I have read the reports, not those programs.",
   "take a count beyond it.\" (That is said of the numbers of this item, as that referee adds at its second look: Statement 6 (vi), Statement 7 (c), Remark V and the exact U(r) beyond r = 101 take a count beyond the listing too.) I have read the reports, not those programs.")
R_("R's text up to 39, the planner's exact column at 25, 51, 101).",
   "R's text up to 39, the planner's exact column at 25, 51, 101). *Since the reports:* by their reports the two referees formed U(r) at every odd r from 5 to 10001 by programs of their own, equal to mine; and (a), (b) at 103 ≤ r ≤ 199 are formed a second way, without U(r), in part 4, item \"Added after the reports\", 11. (Added after the second looks: both referees.)")
R_("8. **What is added at the revision** and read by nobody: Statement 6 (ii′) (its proof is two lines, on the exact U(r) at 24 sizes and on C(251));",
   "8. **What was added at the first revision** (as at the second looks this item was headed \"read by nobody\"; part 0 tells what those looks read): Statement 6 (ii′) (its proof is two lines, on the exact U(r) at 25 sizes, 201 and the 24 from 203 to 249, and on C(251); \"24 sizes\" as revised: referee l1a's change 4);")
R_("the rule for equality in (B3).\n", "the rule for equality in (B3).\n9. **What is changed after the second looks** and read by nobody: the wording of caution (2) before Statement 1; Remark V (f), where the stretch from 897421 to 897531 stands by a run of mine and by the referee's argument; the two numbers of Step 3.\n")
# ---- part 8
R_("with the coarse tail of Statement 5 (c) (0.190116459); I listed up to 72.",
   "with the coarse tail of Statement 5 (c) (0.190116460, rounded up; as revised this bullet still had 0.190116459: referee l1b's change 4 at its second look); I listed up to 72.")
R_("- **The numbers of this text** were looked up by `numchk_l1.py`",
   "- **Faults found at the second looks (added after them).** (1) Caution (2) before Statement 1 had \"and not at m + 1\", untrue for odd m: I took the clause from a sentence of referee l1a's first report and did not hold it against my own Statement 1 (e), against the rule of the first revision; both referees found it, each alone. (2) \"Is needed\" in the bracket of Step 2, taken the same way, said more than is shown (l1a). (3) \"24 sizes\" for 25 (l1a). (4) Two numbers of Step 3, 0.805629 and 3.792628·10^(−6), were cut off where the head of part 4 says that such numbers are rounded up, and part 10 said of them that they could stay (l1b). (5) \"The fourteen\" of the look-up in part 10 was short by one (l1b). (6) The old 0.190116459 stood on in this part, and five places told the old state of the look-up and of what Statement 7 rests on (both).\n"
   "- **The numbers of this text** were looked up by `numchk_l1.py`")
R_("lists those that it did not find, with the reason for each in part 9.", "lists those that it did not find, with the reason for each in part 9. (That is the look-up of the text as returned; the look-ups of the revised texts are in part 10.)")
# ---- part 9
R_("no file that was here when the text was returned is changed but `result.md`.",
   "no file that was here when the text was returned is changed but `result.md`. After the second looks: `fin_l1.py` (the numbers of the last replacements), `fin1_l1.py`, `fin2_l1.py` (the changes of this text), `numchk3_l1.py` (the look-up of the final text, with and without the referees' reports).")
R_("`numchk_l1.py` looked up 227 numbers of parts 0 to 8", "Of the text as returned (the look-ups of the revised texts are in part 10): `numchk_l1.py` looked up 227 numbers of parts 0 to 8")
# ---- part 10
R_("the fourteen of the first look-up that are still in the text and not in an output (the six C′ and 0.8235, 0.2286, rounded; 2.3284, 1.467 and 54449, by hand; 0.190318203 and 0.190188500, from the table `u_l1-10001.tsv`; 0.190109115996666026443364, a last digit raised), and three new ones:",
   "fourteen of the first look-up that are still in the text and not in an output (the six C′ and 0.8235, 0.2286, rounded; 2.3284, 1.467 and 54449, by hand; 0.190318203 and 0.190188500, from the table `u_l1-10001.tsv`; 0.190109115996666026443364, a last digit raised); the fifteenth of the first look-up, 0.19010911599666602645, is in no output either and is found only in referee l1b's report, which has it from this text, as is 1652802865, that referee's count (changed after the second looks, referee l1b's change 3, in its words: as revised \"the fourteen … that are still in the text and not in an output\", short by one); and three new ones:")
R_("so the sentence of Step 3 is true of it), 2.3·10^(−35)",
   "so the sentence of Step 3 is true of it; **that was wrong to leave**, as referee l1b found at its second look: 0.805629 and 3.792628·10^(−6) were cut off from the bounds that Step 3 cites, and are 0.805630 and 3.792629·10^(−6) now), 2.3·10^(−35)")

bad = [(a[:70], s.count(a)) for a, b in reps if s.count(a) != 1]
if bad:
    for x in bad:
        print("NO SINGLE MATCH:", x)
    raise SystemExit(1)
for a, b in reps:
    assert s.count(a) == 1, a[:60]
    s = s.replace(a, b)
open("result.md", "w").write(s)
print("replaced", len(reps), "; quotations of the second reports looked up")
