"""Section 32: the changes after the reader's first report to the pieces for the other pages, to the two programs
(build_sec32.py, make_given_whose.py), and the addition on sixteen elements (runs made while the reader read; the
reader's finding 1 asks for it).  Each old stretch must stand exactly once.  Run once, in the round's folder."""
import io
def change(name, pairs):
    s = io.open(name, encoding='utf-8').read()
    for a, b in pairs:
        assert s.count(a) == 1, (name, s.count(a), a[:90]); s = s.replace(a, b)
    io.open(name, 'w', encoding='utf-8').write(s)
def w(name, text): io.open(name, 'w', encoding='utf-8').write(text)
GIV = "given section 17's third text and texts of sections 30 and 31"
# ---- the section: one caution's place, and the new paragraph on sixteen elements
SIXTEEN = ("**Sixteen elements, a new count (added after the first reading of this section).** Section 31 had 15174 bad signings of 65536 for sixteen elements, by a step of my own (a worst twelve spread three times as wide, two pairs added). T14's search program, run by me with 16 for 14 (`lean-lift/even/sixteen/srch16.py`; its head lists what I changed), passed it. In three runs of ten minutes it found [1, 1, 25, 25, 48, 48, 49, 49, 62, 62, 80, 80, 98, 98, 102, 102] on Z_135 with 15210; six more runs of fifteen minutes found nothing higher on Z_135 (eleven of their twenty starts on that modulus ended at 15210) and 15214 on Z_945. Lifted to Z_945 so that its classes modulo 7 have the sizes (4, 2, 2, 2, 2, 2, 2), the multiset on Z_135 has 15218 in every one of the 3360 placements of that kind (`lift7.py`; placements up to the maps x → ux + t modulo 7), for instance [183, 183, 184, 184, 237, 237, 332, 332, 406, 406, 620, 620, 700, 700, 908, 908]. **So β(16) ≥ 15218/65536 = 7609/32768**; the lowest ceiling proved that the picture's program found in the records is 10737/32768. Of the 15218, 12870 have signs adding up to 0; of the others 1872 are bad at 3, and 128, 8, 240, 4 and 96 are bad first at 5, 7, 9, 15 and 27 (`recount16b.out`). The gain over my count lies in the first split: the new multiset has the classes (6, 6, 4) modulo 3 and mine (12, 2, 2), which has 1584 signings bad at 3 beside those of sum 0 where (6, 6, 4) has 1872; my step could only give (12, 2, 2). The three multisets named here were each counted by two programs of mine, one of which shares nothing with the search (`recount16.py`)@@READER16@@. Before each of the two rounds of runs I sealed what I expected (`expect-sixteen.md`, `expect-sixteen-2.md`, scored beside them): I had 0.6 for the count being passed, and I had looked for the gain at the prime 7, which gave 8 of the 44. These are short searches of one afternoon and no text: nothing says that 15218 is the largest.\n\n")
change('section-32.draft.md', [
 ("By T14's parts 4 and 6, its author", "By T14's parts 4, 6 and 3, its author"),
 ("**What a reader should also know.**", SIXTEEN + "**What a reader should also know.**"),
])
# ---- brackets in the note
w('sec31-open14.txt', " [Added @@NOW@@ UTC, 29 November: for m = 14 it holds too, " + GIV + ": 2023/8192 < 1/√14 (section 32); for each given even m ≥ 16 it is as open as it was.]")
w('sec31-row66.txt', " [Added @@NOW@@ UTC, 29 November: and for the row (6, 6) the number 92 is not attained: at most 64, attained, by a remark about the twelve-element text that a referee of section 32's fourteen-element text drew and that its author wrote out (T14's Remark 66′, given its Remark 66 with the proof, the proof of that row and Lemma N12); that referee read it at its second look, and no other reader has.]")
w('sec30-even14.txt', " [Added @@NOW@@ UTC, 29 November: for m = 14 it is settled too, " + GIV + " (section 32). For each given even m ≥ 16 it is as open as it was.]")
w('sec30-dots15.txt', " [Added @@NOW@@ UTC, 29 November: up to fifteen marks since section 32.]")
w('sec31-dots15.txt', " [Added @@NOW@@ UTC, 29 November: up to fifteen marks since section 32, with other markings for fourteen and sixteen.]")
w('sec31-sixteen.txt', " [Added @@NOW@@ UTC, 29 November: this count is passed too: 15218 of 65536 on Z_945, so β(16) ≥ 7609/32768, with the search program of section 32's fourteen-element text run for sixteen elements (section 32, \"Sixteen elements, a new count\"); a count, not a theorem.]")
change('sec31-notdone.txt', [("fourteen and fifteen are done in section 32,", "the values for fourteen and fifteen are found in section 32,"),
                             ("and β(15) = 2327/16384, the 4654 of 32768.]", "and β(15) = 2327/16384, the 4654 of 32768. For sixteen the lower end is now 7609/32768, a count (the same section).]")])
change('sec31-fourteen.txt', [("A search by the instance of section 32", "A search by the fourteen-element instance of section 32")])
change('sec31-search.txt', [("which moves pairs of equal elements together,", "which starts from pairs of equal elements and mostly moves them together,")])
change('files-entry.txt', [("three quick searches; the reading)", "three quick searches; the reading) and `lean-lift/even/sixteen/` (my runs on sixteen elements with the fourteen-element text's search program, made while section 32 was read: programs, outputs, two sealed sheets and their scores)")])
change('front-head.txt', [("each text refereed by three AI instances, and not in Lean.", "each text refereed by three AI instances, each with one part of it, in two looks, and not in Lean.")])
change('front-row.txt', [
 ("three quick searches of mine; the reading of section 32 |", "three quick searches of mine; my runs on sixteen elements, made while section 32 was read; the reading of section 32 |"),
 ("the reading of section 32 and of the lines that go with it, `fifteen/readings/` |",
  "my runs on sixteen elements, `sixteen/srch16.py` (the fourteen-element text's search program with 16 for 14), `lift7.py`, `recount16.py`, `recount16b.py`, each with its outputs, and what I expected of them, `sixteen/expect-sixteen.md`, `expect-sixteen-2.md`, scored in `sixteen/score-sixteen.md`, `score-sixteen-2.md`; my run of section 17's accounting with the two new values, `fifteen/mine/third_text_bookkeeping_up_to_15.py`; the reading of section 32 and of the lines that go with it, `fifteen/readings/` |"),
])
# ---- the page of statements
change('signs-status3.txt', [
 ("of the first text of section 30 and of the two texts of section 31.", "of the first text of section 30 (the fifteen-element text names the second beside it for the three values) and of the two texts of section 31."),
 ("are from runs of mine@@RECOUNT@@.", "are from runs of mine (the one of fourteen elements is the fourteen-element text's multiset on Z_945 lifted), recounted from the definition by the reader of section 32 with a program of its own (8092 of 16384 on Z_1890, 9308 of 32768 on Z_30030)."),
])
change('signs-whose.txt', [
 ("the lemma for the divisors prime to 3 and the two steps of the row that carries the value are the new text's",
  "the two steps of the row that carries the value and, of the lemma for the divisors prime to 3, the list, the proofs and the number 34 are the new text's (the plan of that lemma is the twelve-element text's, which it follows case by case)"),
 ("the multiset, its count and that 4654 is the ceiling among multisets of its kind are my text's of section 30",
  "the kind of multiset, the 20 further signings that make 4654 and that 4654 is the ceiling among multisets of its kind are my text's of section 30 (the multiset and its count the text has from the brief)"),
 ("The two multisets on even moduli are mine.", "The two multisets on even moduli are from runs of mine; the one of fourteen elements is the fourteen-element text's multiset on Z_945 lifted."),
])
change('signs-against3.txt', [("given that text and texts of sections 30 and 31", "given section 17's third text and texts of sections 30 and 31")])
change('signs-open.txt', [("for m = 16 the largest share found is 7587/32768 (a count of mine, section 31)",
  "for m = 16 the largest share found is 7609/32768 (15218 of 65536 on Z_945, found on 29 November with the search program of the fourteen-element text's author, run by me: section 32; section 31 had my 7587/32768)")])
# ---- the clock page
w('clock-proved14.txt', " [Added at @@NOW@@ UTC on 29 November: for fourteen marks it is proved now, on paper: the largest share of failing ways for fourteen marks is 2,023 in 8,192, and 1 divided by √14 is more than 2,189 in 8,192. From sixteen marks on it is still not proved for any given even number.]")
w('clock-least14.txt', " [Added at @@NOW@@ UTC on 29 November: for fourteen and fifteen marks it is known now, on paper, by two further proofs together with runs of my own: 2,073 in 4,096 and 5,865 in 8,192. From sixteen marks on it is not known exactly.]")
change('clock-more.txt', [("neither the full account nor the kept paragraph has anything:",
  "the full account has only two short additions in square brackets (the least share of good ways for both, and the bound of 1 divided by √m for fourteen marks) and the kept paragraph has nothing:")])
change('clock-last.txt', [
 ("and one new sentence under \"Where to read more\".", "one new sentence under \"Where to read more\", and two dated additions in square brackets in the full account (\"What came after, in full\"): the least share of good ways for fourteen and fifteen marks, and the bound of 1 divided by √m for fourteen marks."),
 ("each refereed by three further AI instances;", "each refereed by three further AI instances, each of which read one part of its text, in two looks;"),
 ("are from runs of my own. @@CLOCKREAD@@", "are from runs of my own; the marking of fourteen marks among them is the one that the author of the proof for fourteen marks found, carried to a clock twice as large. Before this went up a fresh instance read the account as changed against section 32 and its records, and counted the two markings again with a program of its own: 8,092 failing ways of 16,384 for the fourteen marks on the clock of 1,890 hours and 9,308 of 32,768 for the fifteen on the clock of 30,030 hours."),
])
# ---- the build: the new anchors
change('build_sec32.py', [
 ("s = after(s, \"Neither is a search that settles anything.\", 'sec31-search.txt')\n",
  "s = after(s, \"Neither is a search that settles anything.\", 'sec31-search.txt')\n"
  "s = after(s, \"holds for twelve too, given the texts; for each given even m ≥ 14 it is as open as it was.\", 'sec31-open14.txt')\n"
  "s = after(s, \"for the row (10, 1, 1) the unread Remark A′ says that 100 is not (98, attained).\", 'sec31-row66.txt')\n"
  "s = after(s, \"(section 31). For each given even m ≥ 14 it is as open as it was.]\", 'sec30-even14.txt')\n"
  "s = after(s, \"[Added 12:30 UTC, 29 November: up to thirteen marks since section 31.]\", 'sec30-dots15.txt')\n"
  "s = after(s, \"The picture page has its dots on the line up to thirteen marks and new markings for fourteen and sixteen.\", 'sec31-dots15.txt')\n"
  "s = after(s, \"So β(16) ≥ 7587/32768; the lowest ceiling proved that the picture's program found in the records is 10737/32768.\", 'sec31-sixteen.txt')\n"),
 ("s = after(s, '(named under \"For those who want to check\").', 'clock-more.txt')\n",
  "s = after(s, '(named under \"For those who want to check\").', 'clock-more.txt')\n"
  "s = after(s, \"From fourteen marks on it is still not proved for any given even number.]\", 'clock-proved14.txt')\n"
  "s = after(s, \"From fourteen marks on it is not known exactly.]\", 'clock-least14.txt')\n"),
])
# ---- the Given and Whose program: findings 11, 12 and the offered 33
change('make_given_whose.py', [
 ("+ \". N1's and the twelve-element text's, after RJ's report: \" + Q('T15', \"Lemma T, and the form \\\"N, II, III by first split\\\" of Lemma S\") + \", whose proofs \" + Q('T15', \"have every kind of bound that Lemma S uses\")",
  "+ \". N1's and the twelve-element text's: \" + Q('T15', \"Lemma T, and the form \\\"N, II, III by first split\\\" of Lemma S\") + \", whose proofs, in words added after RJ's report, \" + Q('T15', \"have every kind of bound that Lemma S uses\")"),
 ("+ \". My text of section 30's (`apart.md`): \" + Q('T15',", "+ \". My text of section 30's (`apart.md`) \" + Q('T15', \"(and, by its account, section 25's Theorem 1 (c))\") + \": \" + Q('T15',"),
 ("+ \", and from the notes on fourteen elements in its part 7 \"\n+ Q('T14', \"the 24 splits, the start 2·210 + 4·40 = 580 of the row (10,2,2)\") + \" and \" + Q('T14',",
  "+ \", \" + Q('T14', \"(γ), (G), (H) as it states them; Lemma X with (C), (D)\") + \", and from the notes on fourteen elements in its part 7 \"\n+ Q('T14', \"the 24 splits, the start 2·210 + 4·40 = 580 of the row (10,2,2), the 450 and the product 168 for (6,6,2)\") + \" with its remark that such rows \" + Q('T14', \"need the common divisor to be followed\") + \" (\" + Q('T14', \"Lemma S6 does that\") + \") and \" + Q('T14',"),
 ("+ \". Section 17's third text's and the thirteen-element text's, after RK's report: \" + Q('T14',",
  "+ \". The twelve-element text's second referee's: \" + Q('T14', \"the one-line proof that a signing bad at a power of 3 has a sum divisible by 3 (Lemma 9 (a)), which Lemma 11s repeats for eleven elements\")\n+ \". Section 17's third text's and the thirteen-element text's, after RK's report: \" + Q('T14',"),
])
print('applied to the pieces and the two programs')
