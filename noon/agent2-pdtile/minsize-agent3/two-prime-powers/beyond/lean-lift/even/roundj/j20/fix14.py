# last replacements, after the two second looks: edits of result.tmpl.md (second batch: parts 3 to 7)
p = 'result.tmpl.md'
s = open(p, encoding='utf-8').read()
def rep(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:90])
    s = s.replace(old, new)

# ---- part 3: the values that the row texts take
rep("R1064 has «R1064|β(2), …, β(9) as numbers of bad signings (2, 2, 6, 8, 22, 28, 78, 96)» in its \"Given\" and β(4) in Fact K and in its Theorem R1244;",
    "R1064 has «R1064|β(2), …, β(9) as numbers of bad signings (2, 2, 6, 8, 22, 28, 78, 96)» in its \"Given\" (these eight numbers are Z(r) + O(r) of T20's \"Given\" for r = 2, …, 9: referee j20b's comparison at its second look, unread by its word; formed again, `rows44.out`; read by nobody) and β(4) in Fact K and in its Theorem R1244;")

# ---- part 3: point 3
rep("is referee j20b's (offered; formed again: `sums20.out` (j3)); nobody else has read it.",
    "is referee j20b's (offered; formed again: `sums20.out` (j3)). By their reports referee j20b formed the 219160 again at its first look and referee j20a at its second.")

# ---- part 3: Remark J2
a = s.index("**Remark J2 (lower thresholds).")
b = s.index("**Remark J3 (the modulus).")
new_j2 = ("**Remark J2 (lower thresholds). Referee j20b's sums (its first report, section 4); formed again by `sums20.py` ((j2), (j4), (j5)) and, by its second report, by referee j20a; the lines in brackets were drawn at the second looks, each its drawer's own and unread by its word, and are READ BY NOBODY.** *Given: all that Theorem J20 is given, and what each line names.* (a) Given also T20's Remarks R1 and R2 (its first referee's, added after its reports, read as new by its second referee): by the parenthesis of Corollary R20-T's standing paragraph its table then reads 34168 for (12,2,2,2,2) and 34234 for every other multiset, so a multiset of the row (16,2,2) that is not one full group (4,4,4,4,4) at a level of 5 has at most 34376. [Remark R1 alone is enough for this line: without Remark R2 the line for (12,2,2,2,2) stays 34170, and the largest is 34376 either way: referee j20b's at its second look; formed again, `sums20.out` (k4).] (b) Given also, beside (a), item (iii) of R866's Theorem R866⁺ (34300) and road U of R1064 (34398): every multiset that has another first split, or is not one full group (4,4,4,4,4), has at most 34398; so more than 219154 bad signings need the first split (16,2,2) and the structure (4,4,4,4,4). [Without (a) the row itself has 34404 outside (4,4,4,4,4) and the threshold stays 219160: referee j20a's sum at its second look; formed again, (k2).] (c) Given also, beside (a) and (b), road U + N of R1064 (34332: Lemma A⁺ and T14's Remark N14′, with Lemma C and the 2076 as on the other roads): the same with 34386, the number of the row (14,4,2) of T20's table; so more than 219142 is enough. [With item (ii) of Theorem R866⁺ in the place of item (iii) it is 219158: referee j20a's sum at its second look; formed again, (k3).] Below 219142 the table's own closed rows stand in the way.\n\n")
s = s[:a] + new_j2 + s[b:]

# ---- part 3: Remark J3, its head and two additions; Remark J4 after it
rep("**Remark J3 (the modulus). Referee j20b's line (its report, section 4), with one step that I add; READ BY NOBODY.**",
    "**Remark J3 (the modulus). Referee j20b's line (its first report, section 4), with one step that I add; by its second report referee j20a formed it again and read the step at its sources («J20a2|Remark J3: holds, and the author's step with T18's Lemma K6 is right at the sources.»); what is added to it after the second looks: READ BY NOBODY.**")
rep("(\"(6): O = ∅\" in its statement, looked up); so both part, at two different levels above that of the sixteen. I read the statement of Remark W20‴ and no proof.",
    "(\"(6): O = ∅\" in its statement, looked up; the clause stood in T18's copy as returned too: `given20.out`); so both part, at two different levels above that of the sixteen. I read the statement of Remark W20‴ and, since the second looks, one sentence of its proof, which takes the levels from T16's Statement 66⁺: «R16a|56 needs j_1 < j_1′, O and O′ non-empty, and the 3-split (2,2,2) for K»; the statement of T16 itself I did not open. R16a lists under what it could not do: «R16a|A test of Remark W20‴ beyond the brief's multiset and the family of the record».")
rep("I searched no report for them.\n\nR16b has the like of Remark R20″",
    "I searched no report for them.\n\n**Remark J4 (219190 on every odd multiple of 2835). Referee j20b's (its second report, section 6, \"Mine and unread\"); the argument written out and two counts made by me; READ BY NOBODY.** *Given: for the first two sentences the definition of \"bad\" alone, and for \"219190 occurs\" a count; for the last sentence Theorem J20 with all that it is given and Remark J3 with all that it is given.* For a multiset B of Z_n and k ≥ 1, the multiset k·B of Z_(kn) has the same bad signings as B: for a (kn)-th root of unity z, Σ ε_b z^(kb) = Σ ε_b (z^k)^b, and z ↦ z^k maps the (kn)-th roots of unity ONTO the n-th roots of unity; so a signing is bad for k·B exactly if it is bad for B. For odd k the modulus kn is odd; so the multiset of the box, with 219190 on Z_2835, gives one with 219190 on Z_(2835k) for every odd k: 219190 occurs on every odd multiple of 2835. Given also Remark J3 (the modulus of a multiset with 219190 is a multiple of 2835), the odd moduli on which 219190 occurs are exactly the odd multiples of 2835. *Counted* (`mult20.py`, asserted): for the box's multiset and k = 13 (on Z_36855, 40 divisors) and k = 3 (on Z_8505, where the first split (16,2,2) stands one level of 3 higher), the bad signings of k·B are, signing by signing, those of B on Z_2835, 219190 of them. By its report referee j20b counted k = 11 (219190 on Z_31185). *What it does not reach:* which multisets on these moduli have 219190 (k·B is one on each; whether there are others, on Z_2835 or on a multiple, that are not of this kind no text of the seven says in a place that I read, and I did not search), and how many there are. Its last sentence is as firm as Remark J3, which leans on three remarks of R16a, one of them given a referee's remark of T18 that only that referee read there.\n\nR16b has the like of Remark R20″")
rep("and it is one full group (4,4,4,2,2,2,2) at its first live level of 7. The conditions are necessary.",
    "and it is one full group (4,4,4,2,2,2,2) at its first live level of 7; given also Remark J3, with R16a's Remark W20‴ and T18's Lemma K6, 2835 divides its modulus; and by Remark J4 the number does occur on every odd multiple of 2835. The conditions are necessary.")

# ---- part 4: the table
rep("Of its number for the kind 11, which changed from 22 to 20 after a report, R16a:",
    "Of Fact E20 (ii)'s number for the kind 11, which changed from 22 to 20 after a report ((O⁺c) itself was written with 20; R16a: «R16a|A number of a numbered statement changed: Fact E20 (ii), \"at most 20 with largest prime 11\" for \"at most 22\".»), R16a:")
rep("By Remark J1, referee j20b's and read by nobody, the step itself is one sum from two statements as returned |",
    "That the two texts as returned close the row was said before this text (the coordinator's second brief of round20; R16a's third referee at its first look; R16a as returned has the reduction, and the corollary's proof has the sum); by the shorter road of Remark J1, referee j20b's, it is one sum from two statements that stood as returned |")

# ---- part 4: under the table, (10,6,4)
rep("*(10,6,4):* with R14a's Fact E16 and the 2076 both dropped the row stays closed, on road U + N: 34332, «R1064|without Lemma C and without the 2076 of Lemma N20 (c)», and Fact E16 is taken «R1064|for Lemma C (b2) only»; that road takes Lemma A⁺ and T14's Remark N14′ instead.",
    "*(10,6,4):* with R14a's Fact E16 and the 2076 both dropped the row stays closed, with no room, on road U + N: R1064 has «R1064|(26640 + 4944 + 672 + 2178 = 34434), without Lemma C and without the 2076 of Lemma N20 (c)», and Fact E16 is taken «R1064|for Lemma C (b2) only»; that road takes Lemma A⁺ and T14's Remark N14′ instead. The 34332 of R1064's table of roads is the same road WITH Lemma C and the 2076: 26640 + 4944 + 672 + 2076 (formed again, `sums20.out` (k1); that it needs both is referee j20b's at its second look, unread by its word: without Lemma C the structure (4,4,4,4,4) would read 672 + 2178). (As at the second looks this line gave the 34332 as the sum with both dropped, and so did the table of forms of part 1, already in the text as returned; both referees found it, each alone, and referee j20a says that the number came into this line from its own first report.)")

# ---- part 4: the list, the rooms of the 2178
rep("in (10,6,4) on road 0 the 2178 has room 130 (34434 − 26640 − 4968 − 518 = 2308: referee j20a's sum, unread by its word; formed again, `sums20.out` (j7)).",
    "in (10,6,4) on road 0 the 2178 has room 130 (34434 − 26640 − 4968 − 518 = 2308: referee j20a's sum, unread by its word; formed again, `sums20.out` (j7)), and on road U + N without Lemma C and the 2076 it has none.")

# ---- part 4: the sentences that carry the statements
a = s.index("- *The sentence that carries the statement or its number*")
b = s.index("- *Blocks set in this text and not whole in the copy as at the second looks*")
s = s[:a] + ("- *The sentence that carries the statement or its number* (`stmts20.py`, `stmts20.out`: 25 sentences; the first 19 are of the statements taken and of the forms named in the text as returned, among them the sentence of Corollary R20-T from \"Then Hypothesis H holds\" to \"for every other multiset of the row\", the two bold sentences of T20's Remark H and the sentence of Remark 18 with 20734; the last 6 are of the forms named since the first reports: R1244's Theorem R⁺ and Remark N16″, item (ii) of Theorem R866⁺, R866's Remark S1, R1064's sentence on road U + N and the statement of R16a's Remark W20‴). Of the 25, 24 stand in the copies as at the second looks of their texts; the one that does not is the sentence of R866's Remark S1 (\"(i) reads … 34406\"), which is newer than those looks. 15 stand in the copies as returned; the 10 others are of statements and forms added after the reports (Corollary R20-T, the two of Remark H, Theorem R866⁺ (i) and (ii), T20's Theorem R884, Remark 18, Remark N16″, Remark S1, Remark W20‴).\n") + s[b:]

# ---- part 5
rep("- Which multisets have 219190, and on which moduli (the texts give necessary conditions only; I counted two multisets, both on Z_2835).",
    "- Which multisets have 219190, and how many: the texts give necessary conditions only. On which moduli: given Remarks J3 and J4 with all that they are given, exactly the odd multiples of 2835; both remarks are referees' of this text, and Remark J4 has been read by nobody. I counted two multisets on Z_2835 and two multiples of one of them.")
rep("Of R16a: parts 0 and 4, of part 1 the setting, the \"Given\", Theorem R20, Hypothesis H, Corollary R20′, Remarks R20″, R20‴ and Corollary R20-T; the other statements by their heads only.",
    "Of R16a: parts 0 and 4; of part 1 the setting, the \"Given\", Theorem R20, Hypothesis H, Corollary R20′, Remarks R20″, R20‴ and Corollary R20-T, and, since the first reports, the small fact (O⁺c), Fact E20, Lemma N20h, the \"Given\" of Lemma W20 and Remark W20‴; the other statements by their heads only; by search, the first items of part 6, the \"Given\" of Remark B, one sentence of the proof of Remark W20‴, one of the proof of Corollary R20-T and two of part 8; of its copy as returned, the sentences that `given20.py` holds.")
rep("by search, one sentence of the first report of R866's second referee,",
    "by search, two sentences of the first report of R866's second referee,")
rep("T14's Lemma 11s and Remark N14′, R10's Statement O10⁺; R14a, R8 and Q3 not opened.",
    "T14's Lemma 11s and Remark N14′, R10's Statement O10⁺ with its bracket; since the first reports also one sentence of the statement of T12's Theorem A, the head of T16's Statement N14⁺, the \"Given\" of T16's Lemma S8, one clause of T18's Lemma K6 in its final text and in its copy as returned, and the title of Q3; R14a and R8 not opened, and of Q3 nothing but its title.")
rep("The two referees' reports on this text: both whole, from the heading named;",
    "The two referees' four reports on this text: all whole, from the heading named;")

# ---- part 6
rep("- **The two referees' of this text** (each unread, by its report's word, and formed again or looked up here): Remark J1 (the record row by one sum from two statements as returned), the sums of Remark J2 and the line of Remark J3 are referee j20b's, as is the sum 34460; the room 130 of the 2178 on road 0 of (10,6,4), the sum 25242 for (15,3,2) and the row (17,2,1) under NP(18) are referee j20a's; and every finding listed in part 7. In Remark J3 the step by T18's Lemma K6 is mine.",
    "- **The two referees' of this text** (each formed again or looked up here). *At their first looks:* the shorter road of Remark J1, through the last item of Lemma N20 (that the two texts as returned close the row is, before it, the coordinator's second brief's and R16a's third referee's, and R16a as returned has the reduction), the sums of Remark J2 and the line of Remark J3 are referee j20b's, as is the sum 34460; the room 130 of the 2178 on road 0 of (10,6,4), the sum 25242 for (15,3,2) and the row (17,2,1) under NP(18) are referee j20a's. *At their second looks* (each unread by its report's word): Remark J4, that Remark R1 alone gives the first line of Remark J2, the comparison of R1064's numbers for two to nine elements with T20's, and that the 34332 of road U + N needs both Lemma C and the 2076 are referee j20b's; the sums 219160 and 219158 in Remark J2, the reading that Remark J1 needs no step between wordings, and the finding on the 34332 that corrects its own first report are referee j20a's. And every finding listed in part 7. In Remark J3 the step by T18's Lemma K6 is mine; in Remark J4 the argument as written out and the counts for k = 13 and k = 3 are mine.")

# ---- part 7
rep("## 7. Changes after the two referees' reports (read by nobody)",
    "## 7. Changes after the two referees' reports (the first list, read at the second looks as far as part 0 says), and the last replacements after those looks (the second list, read by nobody)")
rep("the counts of my programs' own material: 56 cut blocks for 48, 66 equalities for 58, 35 blocks set for 33.",
    "the counts of my programs' own material: 56 cut blocks for 50, 66 equalities for 58, 35 blocks set for 33. (As at the second looks: \"for 48\"; the text as returned has 50: referee j20b's R5.)")
s = s.rstrip("\n") + """

### The last replacements, after the two second looks (read by nobody)

Every numbered change of the two second reports, with what I did; each thing was looked up at its source before a wording was taken (`look3.py`, `given20.py`, `sums20.py`, `rows44.py`, `stmts20.py`, `mult20.py`). Where the two reports ask for the same thing it is made once. No number of Theorem J20 changed.

**Referee j20a, second report** (`../report-referee-j20a-2.md`).

1. *The 34332 of (10,6,4) stands with the wrong form.* Made, in words of my own after putting R1064's table row and its next sentence side by side and forming both sums: the table of forms of part 1 and the line under the table of part 4. The same as referee j20b's R1.
2. *The credit of Remark J1, and "what closes it stood as returned".* Made, after looking up the brief's sentence, the referee's sentence in R16a's part 0, the two sentences of R16a's copy as returned and the sum in the proof of the corollary: Remark J1's head, its "Given" and its last sentences, point (1) of the first sentence, item (2) of part 0, the cell of part 4 and part 6. (b): the line on what stands beneath Theorem R20 (ii) is in the first sentence and in the remark. The same as referee j20b's R2.
3. *Remark J2 (b), (c) lack a "given".* Made word for word ("Given also, beside (a), …"; "Given also, beside (a) and (b), …"); the referee's two sums are formed again and stand as marked lines.
4. *"Which all five take".* Made, in words joined from the two reports after looking the corollary's "Given" up. The same as referee j20b's R3.
5. *Row (O⁺c): which number changed.* Made as asked, with R16a's sentence quoted.
6. *Part 0, "Equality": T18's Lemma K6.* Made as asked.
- *Offered:* that Remark J1's "Given" no longer names the first sentence of Lemma N20: taken; that "(6): O = ∅" stood in T18's Lemma K6 as returned: taken (looked up); the sentence of the proof of Remark W20‴: taken; that the 2178 has no room on road U + N without Lemma C and the 2076: taken.
- *Sentences that still told the old state:* the table of forms (change 1); "What follows, and no more" (the modulus is added, by Remarks J3 and J4); the 19 sentences of part 4 (25 now, by program, with the forms named since); "What I did not read" (made).

**Referee j20b, second report** (`../report-referee-j20b-2.md`).

- R1: the same as referee j20a's 1; made once.
- R2: the same as referee j20a's 2; made once; the first sentence is not in the referee's offered words but in mine, after the look-ups.
- R3: the same as referee j20a's 4; made once.
- R4 (*where the 34404 stands*): made word for word.
- R5 (*"for 48"*): made ("for 50").
- *Offered:* O1 (Remark R1 alone): taken, a marked line of Remark J2 (a), formed again; O2: taken (as j20a's first offer); O3 (R884 on item (a)): taken, one clause, looked up; O4 ("both multisets"): taken; O5 (R16a's word on Remark W20‴): taken, quoted in Remark J3; O6 ("nobody else has read it"): taken.
- *Sentences that still told the old state:* the table of forms (R1); "What I did not read" (made); "What is not proved", on which multisets and moduli (made, with Remarks J3 and J4); part 3, point 3 (O6); part 7, "for 48" (R5); part 0, item (5), the two standings of the 146 (made).

**What the referees drew at the second looks** (each its own and unread by its report's word; each checked by a program of this folder; read by nobody): referee j20b's that 219190 occurs on every odd multiple of 2835: **Remark J4** (part 3), with an argument written out and counts for k = 13 and k = 3; its O1: a marked line of Remark J2 (a); its comparison of R1064's numbers with T20's: a marked line of part 3; its finding that the 34332 needs both Lemma C and the 2076: in the line under the table of part 4; referee j20a's two sums: marked lines of Remark J2 (b), (c); its reading that Remark J1 needs no step between wordings: in the "Given" of Remark J1, with both definitions quoted.

**Numbers that changed at the last replacements** (none in Theorem J20): the 34332 of road U + N is now told as the road's number with Lemma C and the 2076, and 34434 as the sum without them; "for 50" where part 7 had "for 48"; the sentences of `stmts20.py`: 25 for 19, of which 24 and 15 stand in the copies as at the second looks and as returned (it was 19 and 13). New numbers, each a text's, a report's or a sum or count formed by a program: 219158; 36855 and 8505 as moduli of Remark J4, and 31185 from referee j20b's report.

**What I could not do or did not do at the last replacements:** a search for multisets with 219190 that are not multiples of one on Z_2835; T16's Statement 66⁺ itself, on which the proof of Remark W20‴ leans; and what the first list names.
"""
open(p, 'w', encoding='utf-8').write(s + "\n")

# the assembler: four more sources
p = 'assemble20.py'
t = open(p, encoding='utf-8').read()
old = '''       "T20SEC": EV + "round20/t20/result.as-at-second-look.md", "T12": EV + "twelve/t12/result.final.md"}'''
new = '''       "T20SEC": EV + "round20/t20/result.as-at-second-look.md", "T12": EV + "twelve/t12/result.final.md",
       "J20a2": EV + "roundj/report-referee-j20a-2.md", "J20b2": EV + "roundj/report-referee-j20b-2.md",
       "R16aRET": EV + "round20/r16a/result.as-returned.md", "ASSEC": EV + "roundj/j20/result.as-at-second-look.md"}'''
assert t.count(old) == 1
open(p, 'w', encoding='utf-8').write(t.replace(old, new))
print("batch 14 ok")
