"""Role R888, last replacements after the two second looks: parts 4 to 8 of the text (through the wrapper, with no job running)."""
D = '/home/agent3/lean/lift-check/even/round24e/r888/'
s = open(D + 'part4.md').read()
def rep(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:90]); s = s.replace(old, new)
# ---- part 4
rep("| Statement C; the last sentence of Lemma III888 |", "| Statement C; the sentence on the row in Lemma III888 |")
rep("Not opened: the other roles' folders; any referee's folder; any file whose name begins with `expect` or `score`; `round22/mine/`; the four texts of round24d.", "Not opened: the other roles' folders; any referee's folder other than those of my own two referees (opened for the revision: the row above; as at the second looks this line still said \"any referee's folder\"); any file whose name begins with `expect` or `score`; `round22/mine/`; the four texts of round24d.")
rep("and the names of the files; I ran none of their programs |", "and the names of the files; I ran none of their programs |\n| the two second reports | `round24e/report-referee-r888a-2.md`, `report-referee-r888b-2.md` | the last replacements | both whole; nothing of the referees' folders at that sitting |\n| N24's part 6, the \"Given\" of its Lemma E24 and of its Lemma N24, the lines of its (b) | N24 (`round-n24/n24/result.final.md`) | which of N24's propositions 27616 and 26984 rest on (referee r888a's change 2 of its second report) | read in place at the last replacements: \"1536 and 2048 since the reports, by Proposition T24; as returned 1632 and 2176\"; \"t″ = 192 does not add: Proposition P24 (iii)\", \"t″ = 256 does not add: Proposition P24 (iii)\", with \"at the second looks 27808\" and \"27240\"; Lemma E24 is given \"Proposition T24 for fourteen and sixteen\"; part 6: \"27616 and 26984 rest on it\" of P24 (iii), \"the numbers 28552 and 27096 rest on them\" of P24 (i), (ii) |\n| Statement U16 (iii) | R886 (`round22/r886/result.final.md`) | the credit of 80 and 102 (referee r888b's change 2 of its second report) | read in place again at the last replacements and quoted; it was in what I read of R886 at the first sitting, and I had not named it |")
# ---- part 5
rep("in Remark X (X2) the formula S5 with its table by list, as returned.", "in Remark X (X2) the evaluation of the table by list for this row.")
rep("(its own arguments, written out and checked by me, read by nobody else): Statement O1 (the row without the 96); Statement U (i′), (v) and Lemma S888 (g)'s 9600;", "(its own arguments, written out and checked by me; read at the second looks as written by itself, which is not an independent reading, and as new by referee r888b, which did not read (M4)): Statement O1 (the row without the 96); Statement U (i′), (v) (the two numbers 102 and 80 with their sums are R886's Statement U16 (iii) for a union without a live level of 5; referee r888a's step is that they hold for every union that is neither large nor fives, by Lemma N16 (b): credit after the second looks, referee r888b's change 2 of its second report, in its words) and Lemma S888 (g)'s 9600;")
rep("(its own arguments, checked by me, read by nobody else): Remark X (X2) in its new form", "(its own arguments, checked by me; read at the second looks as new by referee r888a, and by itself, which is not an independent reading): Remark X (X2) in its new form")
rep("Remark V (V6) (496050, from the referee's O1 and O2);", "Remark V (V6) (496050, from the referee's O1 and O2; read as new by both referees at their second looks; referee r888b's offer of 495906 beside it is that referee's and unread);")
rep("- **Mine, as far as I found**", "- **Both referees', each alone, at their second looks** (a remark, no number of a statement): in case (O1c) of Statement O1 only six heavy lists occur, none with a class of twelve or more.\n- **Mine, as far as I found**")
# ---- part 6
rep("**After the reports.** Each referee found no gap and no wrong number in its part (part 0). What is added now has been read by nobody; of it a referee should attack, in this order:", "**After the reports and the second looks.** Each referee found no gap and no wrong number in its part at its first look. At the second looks everything that was added after the reports was read. Referee r888a: \"Everything added holds and every sum comes out as the text has it; no bound changes.\" Referee r888b: \"All four points hold, and Statement O1 holds as written: I tried to break it at its sources, over all ways and on counted multisets, and could not.\" Each read the other's arguments and mine as new, and its own as I wrote them out, which is not an independent reading; (M4) was read by referee r888a only (part 0). **What is changed at the last replacements has been read by nobody.** The order in which the text asked a referee to attack what was added, as at the second looks:")
rep("By Statement O1 (referee r888a's, unread) the row closes without the 96 at 501576; if that statement stands, the row hangs on T16's Lemma N16 as it stands and not on the remark.", "By Statement O1 (referee r888a's; read as new by referee r888b at its second look: \"Statement O1 holds as written\") the row closes without the 96 at 501576; with that statement the row hangs on T16's Lemma N16 as it stands and not on the remark.")
# ---- part 8
rep("## 8. Changes after the two reports, by report and number (what is made here has been read by nobody as made)", "## 8. Changes after the two reports, by report and number (read by both referees at their second looks: each found its own changes made as asked), and the last replacements after the second looks")
rep("**Not made:** nothing that was asked. **Not done beyond what was asked:** the second-look reading of what is added;", "**Not made:** nothing that was asked. **Not done beyond what was asked** (as at the second looks): the second-look reading of what is added (since made: part 0);")
s += r'''

### The last replacements, after the two second looks (what is made here has been read by nobody as made)

**Referee r888a, second report.**
- 1 (part 0 (viii) was false as worded: the two numbers of Remark L's clause without their exponents): made word for word.
- 2 (27616 and 26984 rest on N24's Proposition T24 as well as on P24 (iii)): made. N24's own sentences looked up in place (part 4). "given N24's Propositions T24 and P24 (iii)" now stands in (V3), (V4), (X2) (its "Given" and its conclusion), in part 0 (three places), in (V1) and in the proof of Remark X; part 1's "Given" says which number rests on which proposition and, as the report offers, who read each. The report's arithmetic (27712 and 27808 for (14,4,2,2,2); 27112 and 27240, 486794 + R and 486922 + R for (16,2,2,2,2)) is recomputed from N24's summands and quoted as the referee's.
- 3 (the hypothesis of Statement U (v)): made word for word; Lemma S888 (g) and Remark V (V6) name the 70 of either source too; part 0 (vi) has "given the 70 of either source" and, for 496050, "and N24 (b), (c)".
- 4 (the title): made in the report's words for what Statement O1 is given; its "read as written by that referee only" is brought up to date from the facts of the two second looks (the other referee has since read the statement as new).
- 5 (who has read what): made, from the facts of the two second looks, in the title, in part 0, in the heads of the added statements, in parts 5 and 6 and in the heading of this part.
- S1 to S6 (sentences that still told the old state): each made (S1 with referee r888b's "M3, M3b"; S4 names the first sentences of Lemma N16; S6: the head of Statement 3 says which clauses are R886's).
- Its remark that only six heavy lists occur in (O1c), and its two numbers with 24870: taken as sentences under Statement O1 (the six lists recounted by `o1lists.py`; the two numbers recomputed). No number of a statement comes from them.

**Referee r888b, second report.**
- 1 (one output older than its program): made otherwise: I ran the variant with 118 of `s888g.py` again, then `o1.py`, and assembled; every line of the output as returned is unchanged and one line is new; part 3's head says what the state was at the second looks.
- 2 (the credit of 80 and 102): made in the report's words, in the note under Statement U, in its proof and in part 5; R886's Statement U16 (iii) looked up in place and quoted.
- 3 (part 5, the last bullet): made word for word.
- 4 (part 0, the basis of the last sentence on what the closure hangs on): made word for word (the parenthesis). The report's own arithmetic for N24 (c) is not taken into the text.
- 5 (part 3, head: "during the run of (4′)"): made word for word.
- 6 (smaller): made: "M3, M3b" for "M3, D0"; the count of the built multisets (all, as returned, added); "without N24's two propositions" for 490458 in Remark X; the kind "twoclass" varies the prime 7 only.
- Its offers: the six lists: taken as a sentence under Statement O1, as both referees' remark. That Remark V (V6) can read 495906: named beside (V6) as that referee's and unread; 496050 stays. That Lemma S888 (g) is nearly met class by class in its multiset: not taken (nothing in the text rests on it).
- Its section 4 (sentences that still told the old state): each made; "read by nobody" of the added statements is replaced by the facts of the two second looks.

**Not made:** nothing that was asked. **Changed in the mathematics:** nothing; no bound of a numbered statement changes.
'''
open(D + 'part4.md', 'w').write(s)
print('last2: done')
