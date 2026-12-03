# rev2_l1.py : appends part 10 (the changes after the two referees' reports) to result.md, with the counts of the
# look-up numchk2_l1.out; asserts that table (g) of the text is the table of rev_l1.out row by row; renews the time.
import re, time
s = open("result.md").read()
assert "## 10. Changes after the two referees' reports" not in s
# table (g): every row of rev_l1.out, item 5, must stand in the text (with the text's spacing)
rows = [l.strip() for l in open("rev_l1.out").read().split("\n") if l.strip().startswith("| ") and l.strip().endswith(" |")]
assert len(rows) == 9
for r in rows:
    assert s.count(r) == 1, r
head = open("numchk2_l1.out").read().split("\n")[0]
m = re.match(r"numbers looked up: (\d+); not found: (\d+)", head)
missing = [l.split()[0] for l in open("numchk2_l1.out").read().split("\n")[1:] if l.strip()]
expected = ["1.467", "54449", "0.2286", "0.8235", "0.8322", "0.8540", "0.8793", "0.9379", "1.0382", "1.8569", "2.3284", "890001", "0.00002",
            "0.000000884", "0.190188500", "0.190318203", "0.190109115996666026443364"]
assert missing == expected, missing
now = time.gmtime()
old = re.search(r"and put together again at (\d\d:\d\d) UTC on (\d{4}-\d\d-\d\d)\.", s)
assert old and s.count(old.group(0)) == 1
s = s.replace(old.group(0), "and put together again at %s UTC on %s." % (time.strftime("%H:%M", now), time.strftime("%Y-%m-%d", now)))
part10 = """
## 10. Changes after the two referees' reports

The reports are `../report-referee-l1a.md` and `../report-referee-l1b.md`; I read both whole before changing anything. Every number that a referee offered was formed again by `rev_l1.py` before it was taken; every quotation of a report and of R's text is looked up in its file by `rev1_l1.py`. "Made" means made as asked. Where two reports ask for the same thing it is made once.

**Referee l1a, required.**
1. (Part 0 (iv)/(v): "no constant below 0.7934 can stand in place of 0.85 for all large r" is untrue of ū(r).) **Made**, in part 0 (v) and in Statement 6 (v), with the referee's wording in substance after looking it up: 0.190110 − W = 8.84·10^(−7) > 0 by Statement 5 (d); the sizes are in Remark V. My account of the first round (the message that came with the text as returned) repeats the false clause; it is not a file of this folder and stands as sent.
2. (The "Given" of Statement 6: (iii) takes the weights beyond 100.) **Made**, with the referee's wording, in the "Given", in part 0 (two places), in Step 5 and in part 7, item 3; the number 124 formed again (`rev_l1.out`, item 2).
3. (The binomial series is named, not proved.) **Made**: proved in Step 1 by the referee's two lines, each checked ((n+1)·g(n+1) = (n + 1/2)·g(n); (1 − x)·f′ = f/2; the derivative of f·(1 − x)^(1/2) is 0); part 5 corrected.

**Referee l1a, offered.**
4. (Statement 7 (d) names its bound; its "Given" lacks U(13), …, U(23).) **Made**, both.
5. (Equality in Statement 5 (c) also at t = 5.) **Made**, in the proof, in part 0, in part 4 and in part 7; with the equalities 0 = 0 at t ≤ 2, which my program lists and neither report names.
6. (Write the one integration by parts.) **Made**, in the proof of Statement 2 (a).
7. (The least constant 0.8196334… in the planner's form.) **Made**: Statement 6 (ii′), proved in Step 4 by the referee's argument (the exact U(r) on 201 to 249, and (i) with r0 = 251 beyond).

**Referee l1b, required.**
1. (The same clause of part 0 (v).) **Made once**, as l1a's 1. Of its offered wording I took the substance and not the clause "so 0.822 cannot go below 0.8197": 0.822 stands in (ii) as it was and the least constant is stated beside it as (ii′). Its sizes 2397, 2743, 897533, 897543 are Remark V, each formed again.
2. ("< 2.28·10^(−35)" is untrue.) **Made**: "< 2.29·10^(−35)". Formed as T is, my program has 2.283982·10^(−35) where the referee has 2.283757·10^(−35) (my rational bounds for 2^(1/3) and π are coarser); by plain summation both have 2.283436·10^(−35).
3. (The "Given" of Statement 6.) **Made once**, as l1a's 2, **in l1a's wording and not in l1b's** "(for (iii) and (vi): k ≤ 400)": of (iii) only the constant 0.1901091160 takes the weights beyond 100, and the text now says what the weights up to 100 give (0.1901091167082, so 0.1901091168 in (iii)). The referee's remark that the second bound of Statement 7 (a) beyond 199 follows with k ≤ 100 alone is so (0.1901091168 < 0.190110) and is not stated apart.
4. ("0.840931" should be 0.840932.) **Made**; and the number beside it, 0.190116459, which was to the nearest in the same way, is 0.190116460 now (found by me).

**Referee l1b, offered.**
- (Statement 7 (d).) **Made**, in substance in its wording.
- (Table (g): four cells of "lower (iv)" rounded up; the header should say how each column is rounded.) **Made**: the four cells, the header, a sentence under the table, and the paragraph "How the numbers are rounded" at the head of part 4.
- (Statement 5 (c) at t = 5.) **Made**, as l1a's 5.
- ((B3): 780 ordered triples with equality in (c), "all with a class of size 1"; the same count for the finer form of (b), "all with a class of size 2".) **Made otherwise**: the two counts formed again and told in part 4 with the rule "exactly those with min(y, z) = 1" (or 2) and its reason, which are mine and read by nobody. The referee's "all with a class of size 1" is true and says less: the class of size 1 is y or z; a triple with x = 1 and y, z ≥ 3 has no equality.
- (Part 7, item 3.) **Made**, in its words, which the program looks up in the report.

**What is missing among what the statements rest on.**
- l1a: *the binomial series and the reduction formula for ∫sinⁿ are named, not proved*: both proved now (Step 1; the proof of Statement 2 (a)).
- l1a: *(iii) rests on weights beyond 100*: in the "Given" of Statement 6.
- l1a: *the weights from 73 to 400 and the exact U(r) rested on one author's programs; they now stand by a second count and by the referee's own U(r)*: said in part 0 and in part 7, item 3, as told by the two reports, with their counts in their words; I did not open the referees' programs or outputs.
- l1a: *that U(r) bounds |N(B)| is R's Statement 3*: R's Statement 3 is quoted in part 5, cut from R's text by program (its "Given", its first words, its last clause), and the paragraph before Statement 1 says it where a user of Statement 6 meets it.
- l1b: *Statement 6 (iii), the weights beyond 100*: as above.
- l1b: *Statement 6 (i) in use takes an upper bound for W; with k ≤ 100 it is 0.1901091167082*: a sentence in Statement 6 (i); the number formed again.
- l1b: *Statement 7 (a), (b) at 103 ≤ r ≤ 199 take the count formula's program beyond any listing; they hold from the listing to κ ≤ 100 and Statement 5 (c) alone*: told in part 4, item "Added after the reports", 11, and formed again there with the formula's weights (no failure; allowance at most 6.314·10^(−9); least room 3.976·10^(−7) at 151). **Not made:** the "Given" of Statement 7 still names the exact U(r) from 25 to 199, because that is what my proof takes; the lighter footing is the referee's remark, and its listing to κ = 100 I could not form again (1652802865 patterns; my listing goes to 72).
- l1b: *nothing else found*: nothing to do.

**The coordinator's points.**
- *The least constant, beside 0.822, with (ii) word for word as it stands*: Statement 6 (ii′); (ii) is unchanged.
- *What the weights up to 100 alone give*: 0.1901091167082 and (iii) with 0.1901091168, in the "Given" lines, part 0 and Step 5.
- *Every other number that the programs print to the nearest and the text uses as a bound*: I went through the bounds of the text against the formats in which my programs print them (not through every line of every output). Found and changed: 0.190116459 (now 0.190116460); "at most 0.95238" (now 20/21 = 0.95238…), "at most 0.3423" and "at most 0.996881" (now told as values to the nearest). Looked at and left, because the printed number is on the right side or is formed with its rounding in the program: the table of C(r0) (rounded up by the program), 0.823464 and 0.190109575 (`rev_l1.out`, item 4: 0.82346361 and 0.190109574953, rounded up), 6.586168 (6.58616794), 7.115·10^(−10) (7.1148·10^(−10), rounded up), 3.792628·10^(−6) and 7.371756·10^(−7) (above referee l1a's 3.7925017·10^(−6) and 7.3715096·10^(−7)), 0.805629 (my program prints its own coarser bound for the ratio, 0.8056294 by l1a's report, cut off; the ratio itself is 0.805616 by l1b's report, so the sentence of Step 3 is true of it), 2.3·10^(−35), 5.7·10^(−40), the six C′ of Statement 7 (c) (rounded up at the fourth place in the text). Every other number of part 4 is a value to the nearest, and the head of part 4 says so.
- *For the text that takes the lemma*: the paragraph before Statement 1.
- *Of the referees' own*: Remark V (l1b's sizes), the bracket at the end of Step 2 (l1a's two remarks), part 4, item "Added after the reports" (l1b's remark on Statement 7), part 6 (whose is what). l1a's second count of the weights, its listing to κ = 84 and l1b's listing to κ = 100 are told by their reports and not formed again.

**The look-up again.** `numchk2_l1.py` (to `numchk2_l1.out`; it also reads `rev_l1.out` and the two reports) looked up @@N@@ numbers of parts 0 to 8 of the revised text; @@M@@ were not found: the fourteen of the first look-up that are still in the text and not in an output (the six C′ and 0.8235, 0.2286, rounded; 2.3284, 1.467 and 54449, by hand; 0.190318203 and 0.190188500, from the table `u_l1-10001.tsv`; 0.190109115996666026443364, a last digit raised), and three new ones: 890001 (the size from which `rev_l1.py` steps upward; it is in the program, not in its output), 0.00002 = 0.79342 − 0.7934 and 0.000000884 = 0.190110 − 0.1901091160 (by hand, in Remark V).

**What I could not do.** Form again referee l1b's listing of the patterns with κ ≤ 100 and referee l1a's to κ = 84 and its second count; read the referees' programs. The account of the first round cannot be changed. What is added at this revision has been read by nobody.
"""
part10 = part10.replace("@@N@@", m.group(1)).replace("@@M@@", m.group(2))
assert len(expected) == 17 and m.group(2) == "17"
s = s.rstrip("\n") + "\n" + part10
assert "@@" not in s
open("result.md", "w").write(s)
print("part 10 appended; look-up counts", m.group(1), m.group(2), "; table (g): 9 rows of rev_l1.out stand in the text; time", time.strftime("%H:%M", now))
