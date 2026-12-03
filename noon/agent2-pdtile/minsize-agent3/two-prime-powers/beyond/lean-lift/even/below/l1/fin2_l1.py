# fin2_l1.py : appends the second list (changes after the second looks) to part 10 of result.md, with the counts of
# numchk3_l1.out, and fills the time of putting together.
import re, time
s = open("result.md").read()
assert "### The second list: changes after the second looks" not in s and s.count("@@FINTIME@@") == 1
head = open("numchk3_l1.out").read().split("\n")[0]
m = re.match(r"numbers looked up: (\d+); not found \(A\) (\d+), \(B\) (\d+), \(C\) (\d+);", head)
assert m
lines = open("numchk3_l1.out").read().split("\n")
assert lines[1] == "found only with the reports (in A not found, in C found): ['900001', '1652802865', '0.19010911599666602645']"
missing = [l.split()[0] for l in lines[3:] if l.strip()]
expected = ["1.467", "54449", "0.2286", "0.8235", "0.8322", "0.8540", "0.8793", "0.9379", "1.0382", "1.8569", "2.3284", "890001", "0.00002",
            "0.000000884", "0.190188500", "0.190318203", "0.0000008841", "0.190109115996666026443364"]
assert missing == expected and m.group(4) == str(len(expected)), missing
now = time.gmtime()
s = s.replace("@@FINTIME@@", "%s UTC on %s" % (time.strftime("%H:%M", now), time.strftime("%Y-%m-%d", now)))
second = """
### The second list: changes after the second looks

The second reports are `../report-referee-l1a-2.md` and `../report-referee-l1b-2.md`; I read both whole before changing anything. Each offered wording was held against its source before it was taken; the numbers were formed again by `fin_l1.py`; the quotations of the second reports are looked up in them by `fin1_l1.py`. What is changed in this list has been read by nobody.

**Referee l1a, required.**
1. (Caution (2) before Statement 1: "and not at m + 1" is untrue for odd m.) **Made otherwise:** one wording, written from Statement 1 (e), and neither referee's. It has what both have (a check at an odd m serves every larger m; a check at an even m serves the larger even m, and the larger odd m where t is even). It does not take l1a's "the odd ones only for even t" as a rule: for odd t the check at an even m fails at m + 1, and of the odd sizes beyond m + 1 nothing is proved here. It does not take l1a's "Each of the plan's families is a row of one parity of m", which I did not look up in the plan beyond its line (P2). Part 0, item 1 is brought into line (offered).
2. (The bracket of Step 2: "is needed" says more than is shown.) **Made word for word.**
3. (Part 0, "What the proofs take from programs": three items.) **Made word for word**, with a clause on what Remark V (d) and (f) take.
4. (Part 7, item 8: 25 sizes, not 24.) **Made.**

**Referee l1a, offered.** Remark V, "every odd r ≥ 2397": **made**, as (d). Remark V, the five sizes from 897535 to 897541: **made**, as (e). The first sentence names the finer forms: **made**. Its remark that U(r)/M(r) is above 0.190110 from 201 to 897531 (of its "Mine and unread"): **made**, as (f), from 5 on, with what carries each stretch; where the referee has an argument for the last stretch, my program also ran the 56 sizes.

**Referee l1b, required.**
1. (Caution (2).) **Made once**, as l1a's 1; its "Keeping the parities apart … is safe" stands in the new wording.
2. (Step 3 and the head of part 4: 0.805629 and 3.792628·10^(−6) are cut off.) **Made, by the first of its two ways:** "< 0.805630" and "< 3.792629·10^(−6)", after forming both again (0.805629365…, 3.792628423…·10^(−6)). Step 3 now names the two bounds ρ and ā that the program forms, the far paragraph of part 4 has 3.792629·10^(−6), and T stays in the list at the head of part 4, which is true of it now. The first list above, which said that the two numbers could stay, is corrected where it says so.
3. (Part 10, the look-up: "the fourteen … still in the text and not in an output" is short by one.) **Made, in its words.**
4. (Part 8, second bullet: the old 0.190116459.) **Made.**

**Referee l1b, offered.** 1 ("through Statement 5 (d)" in the "Given" of Statement 6 belongs to the constant of (iii) alone): **made**; (vi) takes the weights themselves and Statement 5 (c), as its proof in Step 6 has it. 2 (part 0: "and (i) beyond"): **made**. 3 (Step 1: term by term): **made**, in Step 1, in the "Given" of Statement 6 and in part 5. 4 (part 7, item 6): **made**. 5 (part 8, last bullet; part 9): **made**, and the line of part 4 that points to them. 6 (its own sentence quoted in part 7, item 3): **made**.

**Sentences that still told the old state.** Referee l1a's list: part 7, item 6: made; part 8, second bullet: made; part 8, last bullet, part 9, first sentence, and part 4, "The numbers of this text against the outputs": made; part 0, item 1: made; part 4, (B3), "equality at (1, 1, 1)": made ("for instance"); part 7, item 3: no change, as the referee says. Referee l1b's list: the old 0.190116459: made; what Statement 7 rests on (part 7, item 6): made; the first look-up, unmarked, in parts 8 and 9: made; "*Not exercised:* the count formula above κ = 72 against a listing" (part 4): made ("by my programs", with what the referees listed, by their reports); the two old sentences that are each followed at once by their correction: no change, as the referee says. I searched the final text for "24 sizes", "0.190116459", "0.805629", "3.792628", "not at m + 1", "is needed", "within one parity", "each for itself", "three finer", "the fourteen" and "read by nobody" after the changes; the first eight stand only inside notes that tell what the text had as revised or what a program prints.

**The look-up of the final text** (`numchk3_l1.py`, `numchk3_l1.out`): @N@ numbers of parts 0 to 8; @A@ are not found in the outputs of this folder, R's line of the U(m) and the planner's `ulimit.out`; @C@ are not found when the referees' four reports are added. The @C@ are the seventeen of the first list and 0.0000008841 = 0.190110 − 0.1901091159 (by hand, in Remark V (f)). The three that only the reports have are 900001 (referee l1a's size, told in part 6), 1652802865 (referee l1b's count) and 0.19010911599666602645, which the reports have from this text.

**What I could not do.** Form again the referees' listings of the patterns to κ = 84 and κ = 100, or read their programs. Look up in the plan, beyond its line (P2) and the heads of its table of inequalities, how each of its families is checked: caution (2) says what Statement 1 gives and leaves the use to the text that takes it. The account of the first round cannot be changed.
"""
second = second.replace("@N@", m.group(1)).replace("@A@", m.group(2)).replace("@C@", m.group(4))
s = s.rstrip("\n") + "\n" + second
assert "@@" not in s and "@N@" not in s
open("result.md", "w").write(s)
print("second list appended; look-up", m.group(1), m.group(2), m.group(4), "; time", time.strftime("%H:%M", now))
