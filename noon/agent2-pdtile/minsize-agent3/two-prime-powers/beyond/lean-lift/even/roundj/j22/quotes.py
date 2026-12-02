# Cuts every quotation of result.md out of its file (line breaks taken out; nothing typed), writes quotes.json,
# and holds each against the copy as at the second looks and the copy as returned of the same text (check (g)).
import re, json, hashlib, sys

EVEN = "/home/agent3/lean/lift-check/even/"
R = "round22/"
SHA = {"t22": "004015dd5aa0a16d", "r18a": "a5178109488b229c", "r18b": "ae1e488878c0dd68", "w18": "482b93d20139833f",
       "u20": "861a7317295ddfa4", "r1444": "a728a782bcd3914e", "r1264": "85160cc50891dff0", "r1084": "8600ad26551be77f",
       "r1066": "0b51080c5057909d", "r886": "06b50083f2741cdb"}
WORDS = {"t22": 31925, "r18a": 30535, "r18b": 31444, "w18": 28207, "u20": 33025, "r1444": 23287, "r1264": 23206,
         "r1084": 26462, "r1066": 21630, "r886": 25419}


def flat(s):
    return re.sub(r"\s+", " ", s)


texts, second, returned = {}, {}, {}
for r in SHA:
    raw = open(EVEN + R + r + "/result.final.md", "rb").read()
    h = hashlib.sha256(raw).hexdigest()
    assert h.startswith(SHA[r]), (r, h)
    assert len(raw.decode("utf-8").split()) == WORDS[r], (r, len(raw.decode("utf-8").split()))
    texts[r] = flat(raw.decode("utf-8"))
    second[r] = flat(open(EVEN + R + r + "/result.as-at-second-look.md", encoding="utf-8").read())
    returned[r] = flat(open(EVEN + R + r + "/result.as-returned.md", encoding="utf-8").read())
print("the ten final texts: sha256 held against the sixteen digits of the brief, and the brief's word counts: all ten agree")
texts["n22"] = flat(open(EVEN + "round23/n22/result.final.md", encoding="utf-8").read())
second["n22"] = flat(open(EVEN + "round23/n22/result.as-at-second-look.md", encoding="utf-8").read())
returned["n22"] = flat(open(EVEN + "round23/n22/result.as-returned.md", encoding="utf-8").read())
for nm, pth in [("t18", "round19/t18"), ("t20", "round20/t20"), ("n1", "nine/n1"), ("r10", "rows18/r10"),
                ("t14", "fifteen/t14"), ("r14a", "rows18/r14a"), ("r16a", "round20/r16a"), ("r8", "rows18/r8"), ("t21", "round21/t21")]:
    texts[nm] = flat(open(EVEN + pth + "/result.final.md", encoding="utf-8").read())
    second[nm] = flat(open(EVEN + pth + "/result.as-at-second-look.md", encoding="utf-8").read())
    returned[nm] = flat(open(EVEN + pth + "/result.as-returned.md", encoding="utf-8").read())
_note = open("/home/agent3/pq2/rule/beyond-up-sets.md", encoding="utf-8").read()
_a = _note.index("\n## 41. ")
texts["note41"] = flat(_note[_a:_note.index("\n## 42. ", _a)])
for nm, pth in [("rep_j22a", "roundj/report-referee-j22a.md"), ("rep_j22b", "roundj/report-referee-j22b.md"),
                ("rep_r18a3", "round22/report-referee-r18a3.md"), ("rep_r18a3_2", "round22/report-referee-r18a3-2.md"),
                ("rep_r18a1_2", "round22/report-referee-r18a1-2.md"), ("rep_t22b_2", "round22/report-referee-t22b-2.md"),
                ("rep_r1444a", "round22/report-referee-r1444a.md"), ("rep_t20a_2", "round20/report-referee-t20a-2.md"),
                ("rep_j22a_2", "roundj/report-referee-j22a-2.md"), ("rep_j22b_2", "roundj/report-referee-j22b-2.md")]:
    texts[nm] = flat(open(EVEN + pth, encoding="utf-8").read())
texts["brief"] = flat(open(EVEN + "roundj/brief-j-COMMON.md", encoding="utf-8").read())
texts["brief22"] = flat(open(EVEN + "round22/brief-twenty-two-COMMON.md", encoding="utf-8").read())

# key: (text, start anchor, end anchor)   -- the quotation runs from the start anchor to the end of the end anchor
Q = {
 # ---- T22
 "t22_thm": ("t22", "**12. Theorem A22 (the table).**", "the second with the lemma named in the last column):"),
 "t22_so": ("t22", "So **every multiset of twenty-two elements on every odd modulus has at most 705432 + 145740", "(15,7), (14,6,2), (12,8,2), (10,10,2)."),
 "t22_printed": ("t22", "The printed rows take β(18) and β(20) as the brief gives them: given only what Remark B names", "read 63874 and 79282 for 62110 and 77074."),
 "t22_ties": ("t22", "the largest closed row is (16,4,2) with 131166, so **a multiset with more than 836598", "has one of the six open first splits.**"),
 "t22_givenb": ("t22", "The values β(2), …, β(17) as the brief states them;", "**β(21) enters nowhere**)."),
 "t22_remB": ("t22", "**14. Remark B (what the table needs of β(18), β(19), β(20), β(21)).**", "none of the texts on single rows at eighteen and twenty."),
 "t22_remBst": ("t22", "And the standing of the two numbers that the remark takes, in the referee's words:", "(20,2) reads 79322).)"),
 "t22_stand": ("t22", "**No referee has read the text as it stands after the last replacements, and what was changed then", "has been read by no referee as made.**"),
 "t22_1642": ("t22", "(iii) **The row (16,4,2), by hand** (Lemma R1642):", "and on N22's 8206."),
 "t22_propB": ("t22", "Proposition B′ (fifteen: |N| ≤ 1202;", "its change 4)"),
 "t22_added": ("t22", "these two stand in T20 under \"ADDED AFTER THE REPORTS: the second referee's\"", "its change 4)"),
 "t22_proved": ("t22", "*What is proved, as returned* (and found to hold by the three referees, each in its part; GIVEN", "T20's Rules are stated and proved again here for twenty-two):"),
 # ---- R18a
 "r18a_thm": ("r18a", "**12. Theorem R22 (the row (18,2,2) is closed, with the exact number).**", "Statement 23 has the cases again as they stand, with their margins.)"),
 "r18a_z18": ("r18a", "**8. Lemma Z18 (the class of eighteen: Z(C) by the 3-split).**", "Fact Z14.*"),
 "r18a_z18sums": ("r18a", "- (6,6,6): |Z(C)| ≤ 7184 + 1248 + |S′(C) ∩ Z(C)| ≤ **8528**", "for two classes the column III alone)."),
 "r18a_rests": ("r18a", "*What the theorem rests on beyond numbered statements that several referees have read*", "\"No referee has read the text as it stands after the last replacements.\""),
 "r18a_stand": ("r18a", "**No referee has read the text as it stands after these last replacements, and what I changed then", "by no referee as made.**"),
 "r18a_proofs": ("r18a", "What I take from PROOFS and not from statements is written out as a statement of my own with its proof:", "the enumeration of `tool1.py` in Lemma NH."),
 "r18a_r22pp": ("r18a", "**13. Remark R22″ (who can have 131498; necessary conditions; written last, less checked).**", "(the planner's guess, its part 3.3)."),
 "r18a_r22ppp_head": ("r18a", "**22. Remark R22‴ (836930 without pairs; more necessary conditions; by the modulus).", "the counts of part 3.*"),
 "r18a_r22ppp_3": ("r18a", "- (3) *By the modulus.*", "(Given the theorem; the number of bad signings is even.)"),
 "r18a_alpha": ("r18a", "| (ii), case (α) | 131498, attained | 0 |", "one look each |"),
 "r18a_MS": ("r18a", "- *S and N′(B):* (iii) allows |S| ≤ 2156.", "(iv) needs Lemma NH with at most 7692 in the place of 7498."),
 "r18a_Mevery": ("r18a", "- *Every case, the record's included,* needs T18's second numbers", "the cases other than (α) need the 96 of its Lemma E666 (1)."),
 "r18a_M864": ("r18a", "For (10,4,4), (iii) needs the 1368", "in case (α) 8402 and 8400)."),
 "r18a_M1422": ("r18a", "- *(14,2,2):* case (α) needs Fact Z14", "(iii) and (iv) need both (30)."),
 "r18a_i22p": ("r18a", "Remark I22′ by the second and the third, who drew it, and by no referee as new.", "and by no referee as new."),
 "r18a_first": ("r18a", "**This is the full statement for the row, with a proof on paper GIVEN the earlier texts and with tests.", "(Theorem R22).**"),
 # ---- R1444
 "r1444_thm": ("r1444", "**7. Theorem R1444 (the row (14,4,4) is closed).**", "48 below 836930**."),
 "r1444_so": ("r1444", "So **no multiset with first split (14,4,4) has more than 836930 bad signings, or reaches 836930.**", "or reaches 836930.**"),
 "r1444_road": ("r1444", "- **at most 131450** (836882 bad signings, 48 below 836930): Theorem R1444 (i), as returned:", "where |N′(B)| can be 8206)."),
 "r1444_z14": ("r1444", "**1. Statement Z14 (what the PROOF of R14a's Lemma W shows about a class of fourteen by itself).**", "T12's Lemma N12.*"),
 "r1444_c18": ("r1444", "**3. Statement C18⁺ (what the PROOF of T18's Lemma C18 gives at the prime 7, by structure).**", "l the first live level).*"),
 "r1444_622": ("r1444", "for fourteen elements the sum of the two columns of T14's table is as large as", "would not close the row."),
 "r1444_none": ("r1444", "Theorem R1444 (i) above needs none of them.", "needs none of them."),
 "r1444_stand": ("r1444", "**No referee has read the text as it stands after these last replacements, and what is changed now", "by no referee as made.**"),
 "r1444_crude": ("r1444", "So the largest number comes from N22's crude (c), not from a structure that is known to occur;", "against 10082."),
 # ---- R1264
 "r1264_thm": ("r1264", "**5. Theorem R1264 (the row (12,6,4) is closed).**", "|S′| ≤ 3022, |N′(B)| ≤ 8206."),
 "r1264_t12": ("r1264", "**Theorem A, its table with the sentence of its statement", "for II \\ F_0 and III \\ F_0\"**"),
 "r1264_form0": ("r1264", "| 0 (needs least) | 3536 |", "(statement 13) |"),
 "r1264_stand": ("r1264", "No referee has read the text as it stands after these last replacements, and what I changed now", "by no referee as made."),
 "r1264_s8": ("r1264", "for (6,1,1) the source has \"|O| + M ≤ 8\", of which M ≤ 8 is what I take", "is what I take"),
 "r1264_a22given": ("r1264", "**3. Lemma A22 (the column III outside F_0 and N′).**", "b(2), …, b(11).*"),
 "r1264_b22given": ("r1264", "**4. Lemma B22 (S′ for every multiset of the row).**", "Lemma N18.*"),
 # ---- R1084
 "r1084_thm": ("r1084", "**5. Theorem R1084 (the row (10,8,4) of twenty-two elements is closed).**", "|S′| ≤ 4196, |N′(B)| ≤ 8206."),
 "r1084_v1": ("r1084", "- (V1) *taking of T12's Lemma N12 only", "still closed."),
 "r1084_n12": ("r1084", "(After the second referee's report, its change 4: of that form, \"|N_7| ≤ 6\" is the clause", "otherwise |N′| ≤ 6.)"),
 "r1084_stand": ("r1084", "What I changed now has been read by no referee as made, and no referee has read the text as it stands now.**", "as it stands now.**"),
 # ---- R1066
 "r1066_thm": ("r1066", "**6. Theorem R1066 (the row (10,6,6) is closed, given N22's Lemma N22 and T16's Remark N16′).**", "110 fewer than 131498 (836930);"),
 "r1066_plus_i": ("r1066", "- (i) **103230 + 17104 + 11086 = 131420** (836852 in all; 78 to spare), **without T16's Remark N16′ and without (U10)**.", "N22's Lemma N22 (8206, (b), (c), (d)).*"),
 "r1066_note": ("r1066", "**It is not the form that needs least** (the first referee's second look; read by nobody else;", "and their numbers are below 131420.)"),
 "r1066_n16": ("r1066", "**And its Remark N16′: |N′(A)| ≤ 96 if N_5(A) = ∅** (added to T16 after its reports by its first referee,", "Theorem R1066⁺, added after the reports, has the row without the remark."),
 "r1066_stand": ("r1066", "**No referee has read the text as it stands after these last replacements, and what was changed at them", "by no referee as made.**"),
 "r1066_s1066given": ("r1066", "**5. Lemma S1066 (S′ in the row (10,6,6)).**", "Lemma N22 (b), (c).*"),
 "r1066_iii": ("r1066", "So **without Remark N16′ the row is closed for every heavy B but (6,4,4,4,4)**", "has |N′| ≤ 7788.**"),
 # ---- R886
 "r886_thm": ("r886", "**6. Theorem R886 (the row (8,8,6) is closed).**", "Theorem R886⁺, added after the reports.)"),
 "r886_both": ("r886", "The row still closes without either one of the two remarks:", "(Remark V⁺, Remark M: added after the reports)."),
 "r886_remarks": ("r886", "The two remarks are referees' statements in their texts:", "and their counts recompute.\""),
 "r886_stand": ("r886", "**No referee has read the text as it stands after these last replacements, and what is changed now", "by no referee as made.**"),
 "r886_s886given": ("r886", "**5. Lemma S886 (the set S′ in the row (8,8,6)).**", "(Lemma N14).*"),
 "r886_given0": ("r886", "It is given: the Rules (R0) and (R4) of T20", "|N′(B)| ≤ 8206."),
 # ---- N22 (the earlier text that all seven take)
 "n22_lemma": ("n22", "**Lemma N22 (twenty-two elements; divisors prime to 3).**", "ν′(22) = 8206.**"),
 "n22_read": ("n22", "**Readings so far:** one referee, a fresh instance with two copies of itself,", "not the main proofs again."),
 # ---- the brief's box (the coordinator's)
 "box": ("brief", "> **Twenty-two elements (roles T22, R18a, R1444, R1066, R1084, R1264, R886).**", "Given the earlier texts that the seven name."),
 "t22_first": ("t22", "The first read the Rules and the table (Lemma R1642, Remark C, Theorem A22, Corollary B22, Remarks B and O); in its words:", "no wrong number in it.\""),
 "t22_readings23": ("t22", "The second read Lemmas L193, L175, S7, L157; in its words:", "\"No number of a statement changes.\""),
 "t22_credB": ("t22", "- **Remark B** (line added after the first referee's report, its change 1, in its words):", "are the first referee's (its change 3)."),
 "t22_corB": ("t22", "A multiset with more than 836930 bad signings, if there is one, has one of the six open 3-splits;", "each has a role of its own in this round."),
 "t22_split": ("t22", "the 3-split of A on Z_n (the sizes of its classes", "the 3-split is (r) and j_A = ∞)"),
 "t22_r4p": ("t22", "And (R4′), which was added to T20 after its reports, lowers the column \"II other\" in five rows", "(127758 and 128870)."),
 "r18b_title": ("r18b", "# The first split (18,2,2) of twenty-two elements, from the structure of 5:", "(role R18b;"),
 "w18_title": ("w18", "# The class of eighteen outside N′:", "(role W18;"),
 "u20_title": ("u20", "# Twenty elements: the minimal divisors of a signing", "(role U20)"),
 "r18a_w18": ("r18a", "(The role W18 of this round proves a statement of this kind at the same time; I did not see it.", "I did not see it."),
 "r18a_readings": ("r18a", "The first read the class of eighteen and the frame (Proposition 1, Lemma W22, Fact Z14, Lemma Z18); in its words:", "and the quoted statements.\""),
 "r1444_readings": ("r1444", "The first read the column III (Statement Z14, Lemma III14, what is \"met\"); in its words:", "and no test failed.\""),
 "r1264_readings": ("r1264", "The first read the column III (Fact 5, Fact II12, Lemma A22, Remark P); in its words:", "four wordings say slightly more than is there.\""),
 "r1084_readings": ("r1084", "The first (the column III: Fact W8, Lemma A108, Remark W, Lemma III1084, Remark E), in its words:", "\"I found no gap in my part.\""),
 "r1066_readings": ("r1066", "The first (the column III: Lemmas L622, L10, F, III1066, Remark F′):", "and of case (C).\""),
 "r886_readings": ("r886", "The first (the column III: Lemma III886, Remark L):", "and no wrong number.\""),
 "n1_split": ("n1", "- *The 3-split.* If B meets more than one class modulo 3^a", "If B lies in one class modulo 3^a the 3-split is (m)."),
 "t20_words": ("t20", "Words as T18 uses them (its part 1, \"Setting and words\"):", "the classes of B modulo 3^(j_0);"),
 "t18_9278": ("t18", "re:\\*\\*[^*|]{0,200}has at most 48620 \\+ 9278 = 57898 bad signings of 262144\\.\\*\\*", ""),
 "t20_35538": ("t20", "With these **the table now stands at 40 rows closed and 4 open:", "carried by the row (16,2,2)**"),
 "note_nostate": ("note41", "No one of the ten texts states the value.", "states the value."),
 "note_values": ("note41", "T22's table: \"Given: the Rules; N22's Lemma N22; Lemmas L193, L175, L157, P146, P128, P1010\", with the values β(2), …, β(20)", "which the statement names one by one."),
 "note_line": ("note41", "That the seven statements together give the value is one line:", "I checked by program."),
 "note_full": ("note41", "I have not drawn up the full list of what the value is given, statement by statement,", "the texts' own lists are the record."),
 "note_reader1": ("note41", "It did not read the proofs, recounted nothing,", "reading only the clock page's short account whole."),
 "note_reader2": ("note41", "It did not referee the proofs of the ten texts,", "have been read by nobody."),
 "note_found": ("note41", "On the one line it found:", "is given a statement of another text of the round."),
 "note_given_end": ("note41", "Of the three other statements of the table (R1444's Theorem R1444 (i), R1084's and R1264's theorems) I make no such claim either way.", "either way."),
 "box1": ("brief", "Every multiset of twenty-two elements on every odd modulus has at most 836930 bad signings of 4194304,", "of 4194304,"),
 "box2": ("brief", "and the eleven pairs at [19483, 38207, 44540, 60401, 65930, 67814, 70931, 73805, 82098, 91979, 93047] on Z_93555", "(section 38's count):"),
 "box3": ("brief", "**β(22) = 836930/4194304 = 418465/2097152.**", "418465/2097152.**"),
 "box4": ("brief", "In the first split (18, 2, 2) the number 836930 occurs only by multisets that are one full group (6,4,4,4,4)", "are the two classes of two),"),
 "box5": ("brief", "and only on a modulus that 93555 divides (its Remark R22″,", "and its third referee read it;"),
 "box6": ("brief", "by that referee's Remark R22‴ the row has at most 836928 on every other modulus);", "on every other modulus);"),
 "box7": ("brief", "every multiset with another first split has at most 836882.", "836882."),
 "box8": ("brief", "Given the earlier texts that the seven name.", "seven name."),
 "brief_claim": ("brief", "For eighteen, twenty and twenty-two elements the value β(m) is, until now, stated by no text of a fresh author:", "of my working note."),
 "note_count": ("note41", "counted again with programs of its own, exactly, in integers: 836930 for the record on Z_93555;", "on Z_93555;"),
 "r18a_two": ("r18a", "the record is counted by two programs that share no code, and so is the record without pairs.", "without pairs."),
 "r18a_noprog": ("r18a", "| Remark R22″, Remark M | - | no program", "no program"),
 "r18a_59": ("r18a", "(This step is the third referee's 5.9, taken after the reports;", "Remark E20′ and Fact E20⁺.)"),
 "t22_counted": ("t22", "in the record the four pieces are 87516, 2048, 33728, 8206 (counted again in part 3)", "(counted again in part 3)"),
 "r1444_statedZ": ("r1444", "Let X be a multiset of fourteen elements on an odd modulus that lies in one class modulo 3^j. Then **|Z_j(X)| ≤ 580, and |Z_j(X)| ≤ 570 unless the 3-split of X is (10,2,2)**", "(10,2,2)**"),
 "r18a_statedZ": ("r18a", "A multiset D of fourteen elements has |Z(D)| ≤ 580 (at most 570 unless its 3-split is (10,2,2)).", "(10,2,2))."),
 "r1066_fact": ("r1066", "of its proof this sentence: for two classes both parts are bad at e", "bad at e"),
 "b_t22": ("t22", "For every multiset B of twenty-two elements on an odd modulus the number of bad signings outside F_0(B) is at most the number of the column \"row\", by the 3-split", "by the 3-split"),
 "b_r18a": ("r18a", "Let B be a multiset of twenty-two elements on an odd modulus whose 3-split is (18,2,2).", "(18,2,2)."),
 "t20_words_short": ("t20", "the 3-split, the split level j_0 and the classes of B modulo 3^(j_0)", "modulo 3^(j_0)"),
 "brief22_count_short": ("brief22", "the count is asserted by a program of N22's author", "was made again tonight by the planner"),
 "t22_credB_short": ("t22", "Remark B: that β(20) and β(18) are not needed for the closed rows, with 79282 and 63874, is the planner's (its 2.1).", "(its 2.1)."),
 "note_values_short": ("note41", "from the texts of sections 17 and 30 to 37", "30 to 37"),
 "note_notdone": ("note41", "A list of the multisets with 836930 (necessary conditions only).", "(necessary conditions only)."),
 "r10_o10": ("r10", "**3. Statement O10⁺ (what T14's row (10,2,2) takes from the proof of N1's Theorem 5).**", "(a proof, not a statement)."),
 "r18a_notopen": ("r18a", "*Given: the second referee's report, its section 3; I did not open that text.*", "that text.*"),
 "note_sitting": ("note41", "Ten texts, each the work of one fresh instance in one sitting of 51 to 90 full minutes from launch to return,", "launch to return,"),
 "brief22_bad": ("brief22", "The signing is *bad* if Σ_b ε_b ζ^b = 0 for some n-th root of unity ζ (ζ = 1 included:", "primitive d-th roots."),
 "brief_bad": ("brief", "A signing is *bad* if Σ_b ε_b ζ^b = 0 for some n-th root of unity ζ (ζ = 1 included), *bad at d* if the sum vanishes at the primitive d-th roots.", "primitive d-th roots."),
 "note_search": ("note41", "It tried to break the value by a search of a kind that the round had not made", "that is not as the box says."),
 "t20_corB20": ("t20", "**Corollary B20.** *Given: Theorem A20 and the brief's count;", "**β(20) ≤ 220294/1048576 with the statements added after the reports.**"),
 "t20_A20given": ("t20", "**Theorem A20 (the table).** *Given: the Rules;", "for r = 1, …, 18 (β(2), …, β(18))"),
 "t20_b18": ("t20", "**β(18) = 14401/65536 as the brief gives it** (from four texts and one line of the brief's author;", "in the row (18,2) only)."),
 "t20_rem18": ("t20", "**Remark 18 (β(18) is not needed; what the two lemmas give at eighteen). ADDED AFTER THE REPORTS:", "T18 is final and is not changed by this)."),
 "t20_rulesalone": ("t20", "(By the Rules alone, with Lemma N20: 35 closed; open: (8,6,6): 40012,", "(12,4,4): 34872.)"),
 "t18_A18given": ("t18", "**Theorem A18 (the table).** *Given: the Rules;", "T15's Proposition B′, T17's Lemma B17);"),
 "t18_L153": ("t18", "**Lemma L153 (the row (15,3)). ADDED AFTER THE REPORTS: the third referee's (its change 1 (a));", "an independent reading;"),
 "t18_P106": ("t18", "Lemma P106 (a class of ten and a class of six bad at one divisor). ADDED AFTER THE REPORTS: the third referee's (its change 1 (b));", "an independent reading;"),
 "t18_P88": ("t18", "Lemma P88 (two classes of eight bad at one divisor). ADDED AFTER THE REPORTS: the third referee's (its change 1 (c));", "an independent reading;"),
 "r1444_w7": ("r1444", "**Lemma W7** is T20's Remark R1 two sizes down (part 5),", "and the row would stand at 131714, open."),
 "r1444_w7given": ("r1444", "**4. Lemma W7 (many signings at 7 leave none at 5).** *Given:", "T18's Lemma A13.*"),
 "r1444_hw22": ("r1444", "(T18's proof prints the list", "forms it again and asserts it.)"),
 "r1444_iv": ("r1444", "- (iv) (how much of N22 (c) is needed; a hypothesis that another role may supply) **Hypothesis U(X):**", "has |N′| ≤ X."),
 "r1444_z14b": ("r1444", "(The \"Given\" was changed after the first referee's report, its changes 1 and 2, the clause on T14's proof in its words;", "and not the fact on two elements.)"),
 "t14_n12p": ("t14", "**Statement N12⁺ (what the row (10,2,2) takes from the proof of T12's Lemma N12). WRITTEN OUT AS A STATEMENT AFTER THE SECOND REFEREE'S REPORT", "inside the proof of the row (10,2,2)."),
 "r14a_10p": ("r14a", "**Statement 10⁺ (ten elements, II and III outside F_0, by the rows of N1's proof of Theorem 5).** *Given:", "its change 4**"),
 "r1264_x": ("r1264", "T12's 128 rests on T12's Lemma X", "I read none of the three."),
 "r1264_3215": ("r1264", "The row stays closed as long as the number of pairs of Lemma A22 is at most 3152", "at most 3215 with Lemma B22 (3)."),
 "r1264_r4": ("r1264", "So the row is closed by Lemma A22 on top of statements of final texts and of T20's proof of its (R4),", "(12,6,4)"),
 "r1264_closed": ("r1264", "a row is closed at 131498", "closed at 131498"),
 "r1066_false": ("r1066", "One clause was false as worded (Lemma L622 (2):", "and that is Lemma III1066⁺)."),
 "r1066_allforms": ("r1066", "All forms are also given N22's Lemma N22,", "T20's Rules (R0), (R4)."),
 "r1066_14": ("r1066", "**Given U20's Statement 8 as returned**, Theorem R1066 (iii) reads:", "with a union that is not large;"),
 "r1066_ff": ("r1066", "by the list of all 28290 triples of vectors (`ff66.py`): FF ≤ 1800", "FF ≤ 1800"),
 "r1066_fact4": ("r1066", "Used: Fact 3, Fact K (i), (iii), Fact II10 with two sentences of its proof.", "of its proof."),
 "r1066_beta": ("r1066", "the numbers of bad signings 2, 2, 6, 8, 22, 28, 78, 96 of 2, …, 9 elements", "9 elements"),
 "r886_u16": ("r886", "**4. Statement U16 (sixteen elements).** *Given:", "as returned it named only (a) to (e), the remark, (F1) and the program.)"),
 "r1084_beta": ("r1084", "the numbers β(2), …, β(9) as T20's proof of Lemma P108 lists them", "lists them"),
 "r1264_beta": ("r1264", "β(2), …, β(11) as the numbers b(r) above", "b(r) above"),
 "r18a_p6": ("r18a", "**Remark R22″**: written last; no program asserts it.", "asserts it."),
 "r18a_other": ("r18a", "| (ii), the other cases | 130988 (as returned 130990) | 510 | the same without Lemma L5", "Remark I22′ (1154) |"),
 "r18a_iiirow": ("r18a", "| (iii), the nine other heavy lists | 131390 | 108 |", "(7714) |"),
 "r18a_fallback": ("r18a", "If Lemma NH falls, what stands for multisets that are not heavy is:", "and at most 131804 in every case."),
 "r18a_h22given": ("r18a", "**10. Lemma H22 (the trade under (6,4,4,4,4)).** *Given:", "Proposition 1 (second sentence).*"),
 "r18a_z14given": ("r18a", "**7. Fact Z14 (what the proof of R14a's Lemma W shows).** *Given:", "Lemma N12.*"),
 "r18a_l5given": ("r18a", "**9. Lemma L5 (no level of 5 for a part of B that misses a class of four).** *Given:", "Fact E, Fact E14, Fact E16.*"),
 "r18a_tool1": ("r18a", "the enumeration of `tool1.py` (a computation without signings: the proof reduces (a) to it;", "reduces (a) to it;"),
 "r18a_refcount": ("r18a", "(the referee's multiset, by its two counters; by my two programs: part 3)", "part 3)"),
 "r16a_e20": ("r16a", "Remarks E20′, V18′, U20, X (the first's; by the third: \"**Remark E20′: holds.**\"", "holds.**\""),
 "r16a_head": ("r16a", "Read as new by a referee other than the one who drew it:", "drew it:"),
 "rep_r18a3_r22": ("rep_r18a3", "| R22″ | conditions read off every multiset with 836930 met (`r22cond.py`, `nbr.py`, `nbr22.py`) | none against |", "none against |"),
 "rep_r18a3_lim": ("rep_r18a3", "Remark R22″ beyond the multisets with 836930 that my runs met, all near the record or of its family.", "of its family."),
 "rep_r18a3_2": ("rep_r18a3_2", "The proof of Remark R22″ now takes my 5.9 and no longer uses Remark E20′; the changed step is right as written.", "as written."),
 "rep_r18a1_2": ("rep_r18a1_2", "The statement of Remark R22″ reads as before; only its \"Given\" changed.", "changed."),
 "rep_r18a1_2b": ("rep_r18a1_2", "The rewritten proof of Remark R22″.", "Remark R22″."),
 "rep_r18a1_2c": ("rep_r18a1_2", "The record modulo 8505 has 836928 by my count.", "by my count."),
 "rep_r18a3_8505": ("rep_r18a3", "The record reduced modulo 8505 has 836928 (my count).", "(my count)."),
 "r8_p86": ("r8", "Lemma E864 (1) and (4), Theorem R8, Remark R8′ (a) to (c) and T16's Remark P86′ (208) all hold.", "all hold."),
 "n22_counts": ("n22", "the coordinator's two multisets, counted by my counter (836928 on Z_8505, 836930 on Z_93555: asserted)", "asserted)"),
 "brief22_8505": ("brief22", "my searches of 30 November among multisets of pairs gave 836928 on Z_8505", "on Z_8505"),
 "r18b_u": ("r18b", "(H) follows by arithmetic GIVEN two statements of the text on twenty elements of this round (U20's Statements 4 and 8,", "(U20's Statements 4 and 8,"),
 "r18b_6": ("r18b", "(6) On a modulus prime to 11 a multiset of the row that is one full group (6,4,4,4,4) at a level of 5 has |N′(B)| ≤ 8204", "836928 in all;"),
 "j22a_verdict": ("rep_j22a", "**The joining holds in my part as a GIVEN statement, with changes.**", "with changes.**"),
 "j22a_found": ("rep_j22a", "I found no row without a statement, no hypothesis that a block leaves out, no wrong number in a quoted statement and no wrong sum.", "no wrong sum."),
 "j22b_count": ("rep_j22b", "My count of the box's multiset gives 836930 bad signings, 705432 of sum 0 (all bad) and 131498 outside, with first split (18,2,2) at level 1 of 3.", "at level 1 of 3."),
 "j22b_nonum": ("rep_j22b", "No number of Theorem J22 changes.", "changes."),
 "rep_t22b_1464": ("rep_t22b_2", "NU(15) to 1464", "1464"),
 "rep_r1444a_581": ("rep_r1444a", "131498 − 100100 − 10470 = 20928 = 36·581 + 12", "36·581 + 12"),
 "t22_remBbr": ("t22", "(Changed after the first referee's report, its change 3: as returned this read \"of the values from eighteen elements on\",", "eighteen elements on\","),
 "t22_bprime": ("t22", "of the eight numbers named in this sentence, each raised alone, a closed row opens when O(16) rises above 2374,", "O(20) above 61646 ((20,2))."),
 "note_n22ref": ("note41", "Section 38's Lemma N22 (the 8206) had one referee, in two looks.", "in two looks."),
 "n22_e7": ("n22", "on a modulus prime to 7, |A(B)| ≤ 2 and every multiset has |N′(B)| ≤ 7692 + 2 = 7694", "= 7694"),
 "t20_rem18_tail": ("t20", "Theorem A20 with 20734 in place of 20146 in that row, and Corollary B20, need neither.", "need neither."),
 "rep_r18a3_att": ("rep_r18a3", "\"attained\" holds by two counters of my own", "of my own"),
 "t20a2_holds": ("rep_t20a_2", "**Holds with two replacements** (R3, R4).", "(R3, R4)."),
 "t20a2_21722": ("rep_t20a_2", "The 9278 stands with T18's Lemmas L153 (a), P106, P88; without them T18 has 9772, which would do as well (2·9772 + 2178 = 21722).", "= 21722)."),
 "t20a2_r3": ("rep_t20a_2", "**R3. REQUIRED** (Remark 18, wider than what follows).", "what follows)."),
 "t20a2_r4": ("rep_t20a_2", "**R4. REQUIRED** (Remark 18, what it rests on).", "rests on)."),
 "t20_rem18_last": ("t20", "And with 752 and 928 in place of 816 and 976, T18's rows (8,8,2) and (10,6,2) would read 8594 and 8860", "T18 is final and is not changed by this)."),
 "t21_given": ("t21", "**β(18) = 14401/65536, that is 57604 signings, as the brief gives it", "So nothing here rests on β(18).**"),
 "t21_s21given": ("t21", "**Lemma S21 (the other first splits; T19's Lemma S19 with the numbers for twenty-one).** *Given:", "Lemma G (i), (iii).*"),
 "t21_b21given": ("t21", "**Lemma B21 (twenty-one elements at divisors prime to 3; crude).** *Given:", "not among the numbers for few elements).*"),
 "t22_t21": ("t22", "From T21: Lemma B21 (twenty-one: |N| ≤ 62838), which enters only the closed row (20,1,1).", "(20,1,1)."),
 "r18b_given_ii": ("r18b", "in (ii), through Lemma W22 and Lemma H22 (a), T18's Lemmas L153 (a), P106, P88 and T16's Lemma P86", "T16's Lemma P86"),
 "r18b_given_n22": ("r18b", "N22's Lemma N22 (a), (b), and for one sentence of (iv) the last line of its Lemma C22", "Lemma C22"),
 "r18b_ii": ("r18b", "- (ii) ***(The structure (6,4,4,4,4): proved, no hypothesis.)*** If B is one full group (6,4,4,4,4) at a level of 5:", "have 836930.**"),
 "r16a_readsince": ("r16a", "**Read since at the second looks: each statement by the referee who drew it, and each but Corollary R20-T also, as new, by another referee;", "by another referee;"),
 "j22a2_five": ("rep_j22a_2", "Five small changes are required, none of which touches a number or the joining.", "the joining."),
 "j22a2_so": ("rep_j22a_2", "**The author's addition is so.**", "is so.**"),
 "j22b2_holds": ("rep_j22b_2", "The joining still holds and no number of Theorem J22 changes; what I require is again about what is told.", "is told."),
 "brief22_given": ("brief22", "It is final and GIVEN to every role, as it stands there.", "as it stands there."),
 "brief22_1820": ("brief22", "- **Eighteen elements** (`round19/t18/result.final.md`, \"T18\", with three texts on single first splits", "GIVEN those texts together."),
 "brief22_count": ("brief22", "From below, a count and no theorem: the eleven pairs on Z_93555", "`round22/plan/pieces22.py`)."),
}

out = {}
report = []
for key, (src, a, b) in Q.items():
    t = texts[src]
    if a.startswith("re:"):
        ms = list(re.finditer(a[3:], t))
        assert len(ms) >= 1, (key, "regex not found")
        q = ms[0].group(0).strip()
        times = len(ms)
    else:
        times = t.count(a)
        assert times >= 1, (key, "start anchor not found")
        i = t.index(a)
        j = t.index(b, i)
        q = t[i:j + len(b)]
    if times != 1:
        print("   (the start of %s stands %d times in its file; the first place is taken)" % (key, times))
    assert len(q) < 9000, (key, len(q))
    out[key] = dict(src=src, text=q)
    if src in second:
        whole2 = q in second[src]
        whole1 = q in returned[src]
        # the pieces (clauses of twelve characters or more) that the copy as at the second looks does not have
        pieces = [p.strip() for p in re.split(r"(?<=[.;:])\s+|\s+\(|\)\s*", q) if len(p.strip()) >= 12]
        miss2 = [p for p in pieces if p not in second[src]]
        miss1 = [p for p in pieces if p not in returned[src]]
        out[key].update(whole_second=whole2, whole_returned=whole1, pieces=len(pieces), missing_second=miss2, missing_returned=len(miss1))
        report.append((key, src, len(q.split()), whole2, whole1, len(pieces), miss2, len(miss1)))
json.dump(out, open("quotes.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("%d quotations cut" % len(out))
print()
print("(g) each quotation against the copy as at the second looks and the copy as returned of its text")
print("    (whole = the quotation stands there word for word; pieces = its clauses of twelve characters or more)")
nw = 0
for key, src, w, w2, w1, np_, miss2, m1 in report:
    print("  %-18s %-6s %4d words | whole as at the second looks: %-5s | whole as returned: %-5s | pieces %3d, not in the second-look copy %2d, not in the copy as returned %2d"
          % (key, src, w, w2, w1, np_, len(miss2), m1))
    if not w2:
        nw += 1
        for p in miss2:
            print("        NEWER than the second looks: “%s”" % (p[:330] + ("…" if len(p) > 330 else "")))
print()
print("quotations of texts with a second-look copy: %d; not whole in the copy as at the second looks: %d" % (len(report), nw))
print("quotes.py: done")
