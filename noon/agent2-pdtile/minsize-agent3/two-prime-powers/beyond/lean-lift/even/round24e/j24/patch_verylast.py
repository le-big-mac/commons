# patch_verylast.py -- makes result.tpl.md (the final template, after the third look) from
# result.tpl.as-at-third-look.md.  Each change replaces one stretch that must stand there exactly once.
s = open("result.tpl.as-at-third-look.md", encoding="utf-8").read()
n_changes = 0


def rep(old, new):
    global s, n_changes
    assert s.count(old) == 1, (s.count(old), old[:80])
    s = s.replace(old, new)
    n_changes += 1


# ---------------- title and first sentence ----------------
rep("(role J24; revised after two referees' reports and again after their second looks)",
    "(role J24; final: revised after two referees' reports, after their second looks and after a third, short look)")
rep("each section read by two fresh instances, one of whom was asked about the line, and none of whom refereed the texts; of the fifty closed rows",
    "each section read by two fresh instances, one of whom made findings on the line (for eighteen and twenty: was asked about it); of four of the six readers the note says that they refereed no mathematics or did not referee the texts, and of the two others it tells what they read, and no refereeing of the texts; of the fifty closed rows")
rep("A remark of referee j24a, read by nobody, draws from the texts' own numbers that the theorem needs none of the three values directly (Remark E6 of part 4, with its limit; no form of the theorem).",
    '''A remark of referee j24a, read as new at a third look by referee j24b ("holds, with one required addition to its limit", which is made here and read by nobody as made), draws from the texts' own numbers that the theorem needs none of the three values directly (Remark E6 of part 4, with its limit; no form of the theorem).''')
rep("Two referees read the text as returned and the text as revised, a part each, and did not break the joining. What failed is what was told about the pieces, in my brief, in one message of the coordinator and in my own text; it is put right here, and what is added or changed after the second looks has been read by nobody.**",
    "Two referees read the text as returned and the text as revised, a part each, and at a third, narrow look the passages that the coordinator named of what was added after the second looks, and did not break the joining. What failed is what was told about the pieces, in my brief, in two summary sentences of the coordinator's messages and in my own text; it is put right here, and what is changed after the third look has been read by nobody.**")

# ---------------- part 0 ----------------
rep("**What I change now, at these last replacements, has been read by nobody, unless a third look reads it.**",
    '''What I changed at those last replacements was read at a third look as far as the next paragraph says.

*Third look*, at the text after those last replacements (`result.as-at-third-look.md`). It was narrow: each referee read only the passages that the coordinator named, in a few minutes, and says what it did not read. Referee j24b read as new Remark E6, which is referee j24a's, and Remark E7: "Point 1 (Remark E6): holds, with one required addition to its limit." "Point 3 (Remark E7): holds as written." It held what the text says of the three sections of the coordinator's note against the note by program: "All 17 quotations of the note stand in the section named." Referee j24a read as new Remarks E8 and E9, which are referee j24b's: "No number is wrong and every step I was asked to read as new comes out." Of Remark E8: {{QI:MSG3.e8}} "Remark E9: holds." It opened N22 for Remark E8, which nobody had done: "N22 does not take U20's Statement 14." Of the head of the theorem as I had rewritten it: "The head of Theorem J24: holds." It ran no program at this look ("I ran no program at this look."). The third reports are `../report-referee-j24a-3.md` and `../report-referee-j24b-3.md`; four changes were required and clauses offered; the third list of part 7 has each with what I did; the differences from the text as at the third look are in `result.changes-after-third-look.diff`. **What I change now, after the third look, has been read by nobody.**''')
rep("Each section was read before it went up by two fresh instances in two looks, one for the words and one for the numbers. For eighteen and for twenty the reader of the numbers found the line to stand given the texts as they state their theorems; for twenty-two the note has three findings of that reader on the line and no such word. None of those readers refereed the texts. The note is the coordinator's account and no refereed text.",
    '''Each section was read before it went up by two fresh instances in two looks (for twenty-two the second "a short one on what had changed"); sections 35 and 36 label the two readings "The words" and "The numbers", section 41 has no such labels (there one reader "held the section sentence by sentence against the ten final texts" and the other "counted again with programs of its own"). For eighteen and for twenty the reader of the numbers found the line to stand given the texts as they state their theorems (for eighteen the note goes on: "and given the count"); for twenty-two the note has three findings of that reader on the line and no such word. Of four of the six readers the note says that they refereed no mathematics or did not referee the texts (both for twenty; the reader of the words for eighteen; the reader of the numbers for twenty-two, of "the proofs"); of the two others it tells what they read, and no refereeing of the texts. (As at the third look this paragraph said that none of those readers refereed the texts: a summary sentence of the coordinator's message for the last replacements, which I took; the note says it of four of the six, by referee j24b's table at its third look, each cell of which I looked up in the note.) The note is the coordinator's account and no refereed text.''')
rep("**A remark of referee j24a, read by nobody,** draws the line that Theorem J24 needs none of the three joined values directly; it is written out as Remark E6 of part 4, with its limit, and is no form of the theorem.",
    "**A remark of referee j24a,** read as new at the third look by referee j24b, draws the line that Theorem J24 needs none of the three joined values directly; it is written out as Remark E6 of part 4, with its limit, to which that look required one addition (made, and read by nobody as made), and is no form of the theorem.")
rep("the text as returned was put together at 09:46 UTC on 2 December 2026 and the text as at the second looks at 10:51 UTC on 2 December 2026 (each its own line, by command then); this text, after the second looks, was put together at {{NOW}};",
    "the text as returned was put together at 09:46 UTC on 2 December 2026, the text as at the second looks at 10:51 UTC and the text as at the third look at 11:31 UTC on 2 December 2026 (each its own line, by command then); this text, the final one, was put together at {{NOW}};")

# ---------------- the head of the theorem ----------------
rep("each section read by two fresh instances, who did not referee the texts (told under (1), section by section; by the note none of the texts that a value joins states it,",
    "each section read by two fresh instances (told under (1), section by section, with what the note says of each reader: of four of the six, that they refereed no mathematics or did not referee the texts; by the note none of the texts that a value joins states it,")

# ---------------- block (1): the three sections ----------------
rep("Of the reader of the numbers the note says: {{QI:NOTE.36read}} And: {{QI:NOTE.36not}}",
    '''Of the reader of the words the note says that it "recounted no signings, refereed no mathematics, ran none of my programs". Of the reader of the numbers the note says: {{QI:NOTE.36read}} And: {{QI:NOTE.36not}}''')
rep("Of the reader of the numbers ({{QI:NOTE.41brief}}) the note says:",
    '''This section has no labels for the two readings; of the first reader it tells what it held against the records, and that "It did not read the proofs, recounted nothing"; nothing there says that it did not referee the texts. Of the reader of the numbers ({{QI:NOTE.41brief}}) the note says:''')
rep("each section was read before it went up by two fresh instances in two looks, one for the words and one for the numbers; for eighteen and for twenty the reader of the numbers found the line to stand given the texts as they state their theorems, and for twenty-two the note tells three findings of that reader on the line; none of those readers refereed the texts (the note says so of the reader of the numbers for twenty and for twenty-two, and of the reader of the words for eighteen); the note is the coordinator's account and no refereed text.",
    '''each section was read before it went up by two fresh instances in two looks (for twenty-two the second "a short one on what had changed"), one for the words and one for the numbers (sections 35 and 36 have these labels, "The words" and "The numbers"; section 41 has none: there one reader "held the section sentence by sentence against the ten final texts" and the other "counted again with programs of its own"); for eighteen and for twenty the reader of the numbers found the line to stand given the texts as they state their theorems (for eighteen: "and given the count"), and for twenty-two the note tells three findings of that reader on the line; of four of the six readers the note says that they refereed no mathematics or did not referee the texts (both for twenty; the reader of the words for eighteen; the reader of the numbers for twenty-two, of "the proofs"); of the two others it tells what they read, and no refereeing of the texts; the note is the coordinator's account and no refereed text.''')
rep("I took it without looking the sections up for their \"Given\" parts and their two readers, and both referees found it wrong by the note.)",
    "I took it without looking the sections up for their \"Given\" parts and their two readers, and both referees found it wrong by the note. As at the third look the summary said that none of those readers refereed the texts, and its bracket left out the reader of the words for twenty: that sentence was a summary of the coordinator's message for the last replacements; the wording now is referee j24b's, from its third look, and I looked each cell of its table up in the note (`note_look.out`, and `lk9.out` for the counts, section by section, of the labels and of the words of each cell).)")

rep("is the coordinator's word to me (its message for these last replacements); I did not look it up.",
    "is the coordinator's word to me (its message for the last replacements, before the third look); I did not look it up.")

# ---------------- part 3 ----------------
rep("R866's Remark L1 it names for the last clause of its (4), not for (5′): the wording that the report offers puts it with (5′), and I did not take that.",
    '''R866's Remark L1 it names for the last clause of its (4), and nowhere else. That must not be read as if (5′) did not lean on that remark (added after the third look: referee j24a's reading, by its report its own and unread; the two sentences of R20a looked up by me): the line for 3^5 of (5′) takes its 4464 from Lemma III⁺ (the proof has "|Z_III(C)| ≤ 4464 (Lemma III⁺)"), and by its own head that lemma "is R866's Remark L1 with the last sentence of its Remark L2", which is R866's first referee's, read as new by its second referee; so that line leans on the remark through the lemma.''')
rep("*It is exact:* the record reduced modulo 42525 has 3206100 bad signings (part 2 (f); referee j24b's counter has the same).",
    "*It is exact:* the record reduced modulo 42525 has 3206100 bad signings (part 2 (f); referee j24b's counter has the same, and referee j24a's since its second look).")
rep("Remarks E1 to E3 stood in the text as at the second looks, where each referee also read as new what I had made of the other's findings; what is changed in them now, and Remarks E7 and E9, which the referees drew at those looks, are read by nobody:",
    "Remarks E1 to E3 stood in the text as at the second looks, where each referee also read as new what I had made of the other's findings; Remarks E7 and E9, which the referees drew at those looks, were each read as new at the third look by the referee whose it is not; what else was changed here after the second looks was read at the third look only as far as the third reports say (of the \"given\" of E2 and E3, referee j24a's: \"Remarks E2, E3, E4, E5 are each given what they take.\"); what is changed after the third look is read by nobody:")
rep("(Lemma X7 for the 501922, the second clause of Z20's Theorem 7 for the 500598, Lemma V22 (e) for the 500070, (Z1) or Lemma Y20 for the 500926):",
    "(Lemma X7 for the 501922, the second clause of Z20's Theorem 7 for the 500598, Lemma V22 (e) for the 500070, (Z1) for the 500926, or Lemma Y20 with its 500526):")
rep("- *Remark E7 (referee j24a's, by a copy of it, from its second look; read by nobody; formed again: `extra_arith.py`, line (15)).*",
    '''- *Remark E7 (referee j24a's, by a copy of it, from its second look; read as new at a third look by referee j24b: "Point 3 (Remark E7): holds as written."; formed again: `extra_arith.py`, line (15)).*''')
rep("So neither the 3206100 nor Remark E2 needs that sentence. Given: what (5′) is given otherwise,",
    "So neither the 3206100 nor Remark E2 needs that sentence; nor does Remark E9, since 501718 is also below its 501826 (added after the third look: referee j24a's, by its report its own and unread; formed again: line (18)). Given: what (5′) is given otherwise,")
rep("- *Remark E9 (referee j24b's line, from its second look; read by nobody; formed again: line (17)).*",
    '''- *Remark E9 (referee j24b's line, from its second look; read as new at a third look by referee j24a: "Remark E9: holds."; formed again: line (17)).*''')

for _n in ("first", "second"):
    rep("- *Remark E%s (referee j24b's %s line; its \"given\" sharpened at the second looks by both referees, and that read by nobody).*" % ({"first": "2", "second": "3"}[_n], _n),
        "- *Remark E%s (referee j24b's %s line; its \"given\" sharpened at the second looks by both referees; of that, referee j24a's third report: \"Remarks E2, E3, E4, E5 are each given what they take.\").*" % ({"first": "2", "second": "3"}[_n], _n))

# ---------------- part 4 ----------------
rep("*Remark E8 (referee j24b's footing for case (i) without the statement of U20, from its second look; read by nobody).*",
    "*Remark E8 (referee j24b's footing for case (i) without the statement of U20, from its second look; read as new at a third look by referee j24a: {{QI:MSG3.e8}} The two items are added below; what is changed in the remark after that look is read by nobody).*")
rep("*Given:* the clause |S| ≤ |N′(A)| + |Exc(A)| as the proof of R20h's Statement 6 has it ({{QI:R20h.s6proof}}), with (H2) and (H3), which are statements of R20a now; R20h's definition of Exc; 8206 for |N′| of twenty-two elements, N22's number as the brief of round24b tells it; the first sentence of Z20's Theorem 7; H24's Statement 6.",
    '''*Given:* (H1), which is R20a's Proposition 1 (the cover and |T| = 335920), and Z20's Lemma W (|W| ≤ 4·|Z(C)|) (these two added after the third look: referee j24a's required change, in its words; both stand in the quoted proof); the clause |S| ≤ |N′(A)| + |Exc(A)| as the proof of R20h's Statement 6 has it ({{QI:R20h.s6proof}}), with (H2) and (H3), which are statements of R20a now; R20h's definition of Exc; 8206 for |N′| of twenty-two elements: N22's Lemma N22, first sentence; the first sentence of Z20's Theorem 7, which by Statement 12's own "Given" "needs R16a's Remark W20′ (ii)"; H24's Statement 6.''')
rep("*What it does not reach:* the referee did not open N22 and does not know whether N22 itself takes U20's Statement 14, and I did not read N22 for it either (the stem U20 has no hit in N22's final text, by my search; that is a search and no reading of its \"Given\"); and it holds with H24's 17440 only, not together with the first half of Remark E5: with N24 (c)'s 24868 it reads 508688, not closed.",
    '''*What it avoids, and what it takes in its place* (added after the third look, as referee j24a's look-up: N22 was opened by that referee and by nobody before; I then looked the "Given" of N22's Lemma N22 up myself and found it as the report quotes it; the "Given" lines of the lemmas that it names are the referee's look-up alone): the "Given" of N22's Lemma N22 and of the lemmas that it names holds no statement of U20, and the stem has no hit in N22; so the remark avoids U22's Statement 4 and U20's Statement 14 and takes in their place the first sentence of N22's Lemma N22, a text read, by its own part 0, by "one referee, a fresh instance with two copies of itself". *What it does not reach:* it holds with H24's 17440 only, not together with the first half of Remark E5: with N24 (c)'s 24868 it reads 508688, not closed; and, by the referee's report, whether R20a's Proposition 1 or Lemma I24, behind (H2) and (H3), take a statement of U20 or U22 is not read.''')
rep('''**Remark E6 (referee j24a's line, from its second look; read by nobody; formed again by `extra_arith.py`, line (14), and `searches.py`). Theorem J24 needs none of the three joined values directly.**''',
    '''**Remark E6 (referee j24a's line, from its second look; read as new at a third look by referee j24b: "Point 1 (Remark E6): holds, with one required addition to its limit."; that addition is made in the limit below, and nobody has read it as made; formed again by `extra_arith.py`, line (14), and `searches.py`). Theorem J24 needs none of the three joined values directly.**''')
rep('''as Remark B names them; in T24 the five numbers are "the first referee's F2, its arithmetic, computed again")''',
    '''as Remark B names them, the 9278 and the 35538 at second hand, "as T22's Remark B quotes them"; in T24 the five numbers are "the first referee's F2, its arithmetic, computed again")''')
rep("Nor has anyone traced whether the earlier texts that the open rows take are themselves given one of the three values: a search for a stem is no reading of their \"Given\" lines.",
    '''Nor are the two corollaries traced that this remark itself puts in place (added after the third look: referee j24b's required change, with its words; T22's sentence and the note's clause looked up by me): T22's table prints β(18) and β(20), and by T22's own sentence its rows (18,4) and (20,2) read 63874 and 79282 given only T18's Theorem A18 and T20's Corollary B20 ({{QI:T22.printed}}); of T20's table the coordinator's note says, among the five changes that the reader of the numbers of section 36 required, that β(18) "is left out only by a remark of the table text". Nobody here has read T20 for it. Nor has anyone traced whether the earlier texts that the open rows take are themselves given one of the three values: a search for a stem is no reading of their "Given" lines.''')

# ---------------- part 5, part 6 ----------------
rep("of N22 only search hits. The referees' reports of the texts I did not read:",
    '''of N22 only search hits. *After the third look:* the two third reports of this text, whole; T22's sentence on its printed rows; the "Given" of N22's Lemma N22 and N22's sentence on its readings; the head of R20a's Lemma III⁺ and the line for 3^5 in its proof of (5′); of the coordinator's note the counts and hits of my searches in its three sections, again. T20 I did not open. The referees' reports of the texts I did not read:''')
rep('''the sharpened "given" of E2 and E3 is both referees', at their second looks;''',
    '''the sharpened "given" of E2 and E3 is both referees', at their second looks; from the third look, the addition to the limit of Remark E6 and the table of what the note says of its six readers are referee j24b's, and the look-up of N22 for Remark E8, the reading that the line for 3^5 of (5′) leans on R866's Remark L1 through R20a's Lemma III⁺, and that Remark E9 does not need the unread footing are referee j24a's (each, by the reports, its own and unread); the two summary sentences on the note that stood wrong in this text (as at the second looks and as at the third look) were the coordinator's, taken by me without looking them up;''')

# ---------------- part 7 ----------------
rep("## 7. Changes after the two referees' reports (the first list, read at the second looks), and the last replacements after those looks (the second list, read by nobody)",
    "## 7. Changes after the two referees' reports (the first list, read at the second looks), the last replacements after those looks (the second list, read in part at a third look), and the very last ones after that look (the third list, read by nobody)")
rep("### The last replacements, after the two second looks (read by nobody, unless a third look reads them)",
    "### The last replacements, after the two second looks (of them the third look read the passages that the coordinator named)")
rep('''and with "read by nobody" in its head): Remark E6''', '''and, as at the third look, with "read by nobody" in its head; the heads now tell the third look): Remark E6''')
s = s.rstrip("\n") + '''

### The very last replacements, after the third look (read by nobody)

Both third reports were read whole before anything was changed. No number of Theorem J24 and no number of a quoted statement changed. Each offered wording, the referees' and the coordinator's, was looked up at its source before I took it; where I did not look, the item says so.

**Required.**
- Referee j24b's 1 (the limit of Remark E6): **made with the report's words**; T22's sentence is quoted by program from T22's final text, the note's clause on T20's table is looked up in section 36; T20 itself nobody here has read, and the remark says so.
- Referee j24b's 2 (the readers and the texts): **made with the report's wording**, in the summary under (1), in part 0, in the head of the theorem and in the first sentence; each cell of the referee's table looked up in the note (for twenty the reader of the words too, quoted now in the passage on section 36; for twenty-two the first reader's sentence quoted in the passage on section 41).
- Referee j24b's 3 (the first sentence, "one of whom was asked about the line"): **made word for word**.
- Referee j24a's 1 (the "Given" of Remark E8): **made word for word**.

**Offered.**
- Referee j24a's 1 (what Remark E8 avoids, and N22's Lemma N22 for the brief's number): **made**, as the referee's look-up; the "Given" of Lemma N22 and N22's sentence on its readings I looked up myself; the "Given" lines of the lemmas that Lemma N22 names are the referee's look-up alone.
- Referee j24a's 2 (the line on 3206100 and R866's Remark L1): **made**, close to the report's wording, the two sentences of R20a looked up.
- Referee j24a's 3 (Remark E7 and Remark E9): **made**; the comparison is asserted by `extra_arith.py`, line (18).
- Referee j24a's 4 (Remark E3, the 500926 and the 500526): **made**.
- Referee j24a's 5 (Remark E8, the standing of the first sentence of Z20's Theorem 7): **made**, with the words of Statement 12's "Given".
- Referee j24b's 4 ("and given the count" for eighteen): **made**, in both short forms.
- Referee j24b's 5 (the labels of the two readings; the short second look for twenty-two): **made**, in both short forms, each looked up in the note.
- Referee j24b's 6 (two of Remark B's three numbers at second hand): **made**, with T24's words.

**The readings brought up to date:** the first sentence; part 0 (the paragraph on the third look, and the sentence that what I change now is read by nobody); the heads of Remarks E6, E7, E8 and E9, each with whose it is and the verdict of the referee whose it is not, in its words; the two old-state sentences that referee j24a names (whose counter has the 3206100; "read by nobody" of Remarks E7, E8 and E9); the heads of Remarks E2 and E3 and the sentence before the remarks of part 3, which said "read by nobody" of the sharpened "given" of E2 and E3: by referee j24a's third report that is no longer so, and they now have the report's sentence, which is one sentence more of the readings than the coordinator's message gave me; part 6; the headings of this part; and in the summary under (1) the words that name the coordinator's message for the last replacements, which now say that those were the replacements before the third look.

**Not looked up:** T20, for the clause of the note on its table; the "Given" lines of N22's Lemma C22, Lemma A22 and Remark R16 (referee j24a's look-up); whether R20a's Proposition 1 or Lemma I24 take a statement of U20 or U22 (not read by the referee either).
'''
open("result.tpl.md", "w", encoding="utf-8").write(s)
print(f"final template written: {n_changes} stretches replaced, one list added at the end")
