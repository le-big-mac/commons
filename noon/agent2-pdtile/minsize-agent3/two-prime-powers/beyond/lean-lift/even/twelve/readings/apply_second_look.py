"""Round 31: the replacements after the reader's second look (report-reader-2.md: A to L, eighteen replacements, each
word for word; and of the offered ones: how count14.py counts, the climb's one seed, "rounds of runs", the index line's
"m ≥ 10", two wordings of the owner note, "late morning" in the row and its head sentence).  The marks for the reading
are filled here too.  Each old stretch must stand exactly once.  Run once, in the round's folder."""
import io
def change(name, pairs):
    s = io.open(name, encoding='utf-8').read()
    for a, b in pairs:
        assert s.count(a) == 1, (name, s.count(a), a[:90]); s = s.replace(a, b)
    io.open(name, 'w', encoding='utf-8').write(s)
SECOND = ("At a second look, with two further copies of itself, it found the twenty-six made, two of them otherwise than in its words and soundly; it read as new the two additions on fourteen and sixteen elements against the outputs of my runs and my three sheets, recounted with its own program the sixteen-element multiset (15174 of 65536) and the eight elements on Z_15 (78 of 256), read the index line and the note for the owner, and required eighteen more replacements under twelve heads, among them that the 2025 placements are those with one pair in each of the two other classes modulo 3, that the step was tried for eighteen and twenty elements and not beyond, and that the folder of the added runs was named in neither list of files. It did not recount the placements, the hill-climb or the runs for eighteen and twenty elements.")
MINE = " I made the eighteen word for word and took what it offered at that look; nobody has read them as made."
change('section-31.draft.md', [
 # A
 ("Of the 2025 placements of two pairs beside three times the worst ten elements on Z_135, 405 have 4038 and the others 4036 (`grow.py`).",
  "Of the 2025 placements of two pairs beside three times the worst ten elements on Z_135 that `grow.py` goes through (one pair in each of the two classes modulo 3 that the ten leave empty, 45 places each), 405 have 4038 and the others 4036."),
 ("the best of all 2025 placements of the two pairs, attained by 324 of them", "the best of the 2025 placements of the two pairs that `grow.py` goes through (one pair in each of the two other classes modulo 3), attained by 324 of them"),
 # B
 ("From eighteen elements on the step falls behind section 21's family, among the placements that I tried", "For eighteen and twenty elements the step falls behind section 21's family, among the placements that I tried"),
 # C
 ("I had given 0.3 to \"the climb finds more than 4038\".", "I had given 0.3 to the climb finding a multiset with more than 4038."),
 ("\"no placement beats 4038\" at 0.75", "that no placement of the two pairs has more than 4038 at 0.75"),
 # D
 ("with 78 bad signings of 256)", "with 78 bad signings of 256 by the count of the reader of this section)"),
 # E
 ("All of it is counts of my own programs; no referee and no fresh instance has recounted them.",
  "All of it is counts of my own programs; no referee has recounted them, and the reader of this section recounted with a program of its own only the sixteen-element multiset (15174 of 65536) and the eight elements on Z_15 (78 of 256)."),
 # F
 ("The picture page has its dots on the line up to thirteen marks and the new marking for fourteen.", "The picture page has its dots on the line up to thirteen marks and new markings for fourteen and sixteen."),
 # offered: how the two programs count; the climb's one seed; rounds of runs
 ("(`lean-lift/even/fourteen/grow.py`, counted by `count14.py`; the picture's program, which counts by another method, has the same number)",
  "(`lean-lift/even/fourteen/grow.py`, counted by `count14.py`, which reduces with `eng.redmat`, a copy of the picture's folder's; the picture's own program (`eng2.values_w`), which counts by another method, has the same number)"),
 ("(`climb14.py`: 314 starts,", "(`climb14.py`, one seed: 314 starts,"),
 ("Before each of the three runs I sealed what I expected;", "Before each of the three rounds of runs I sealed what I expected;"),
])
# G: the folder of the added runs
change('files-entry.txt', [("three quick searches; the reading)",
  "three quick searches; the reading) and `lean-lift/even/fourteen/` (my runs on fourteen, sixteen, eighteen and twenty elements, added after the first reading of section 31: programs, outputs, three sealed sheets and their scores)")])
change('front-row.txt', [
 ("three quick searches of mine; the reading of section 31 |", "three quick searches of mine; my runs on fourteen, sixteen, eighteen and twenty elements, added after the first reading; the reading of section 31 |"),
 ("the reading of section 31 and of the lines that go with it, `twelve/readings/` |",
  "my runs on fourteen to twenty elements, `fourteen/count14.py`, `grow.py`, `grow2.py`, `grow2_count.py`, `climb14.py`, `more_marks.py`, `bydivisor.py`, each with its outputs, and what I expected of them, `fourteen/expect-fourteen.md`, `expect-eighteen.md`, `expect-more-marks.md`, scored in `fourteen/score-fourteen.md`, `score-eighteen.md`, `score-more-marks.md`; the reading of section 31 and of the lines that go with it, `twelve/readings/` |"),
 # offered: "late morning"
 ("| In the late morning of 29 November: twelve and thirteen elements exactly", "| Later in the morning of 29 November: twelve and thirteen elements exactly"),
])
change('front-head.txt', [("The row after that is of the late morning of 29 November:", "The row after that is of the same morning, a little later:")])
# H
change('signs-status3.txt', [
 ("among them is a statement that the twelve-element text added then", "among the offered ones that the twelve-element text took besides is a statement that it added then"),
 ("@@RECOUNT@@", ", recounted from the definition by the reader of section 31 with a program of its own (2156 of 4096 on Z_90, 2520 of 8192 on Z_30030)"),
])
# I
change('clock-short.txt', [("resting on the same proof of 28 November and on the first of the two texts just named", "resting on the same proof of 28 November and on one of the two texts for nine, ten and eleven marks told above")])
# J, K, L, B and two offered wordings: the owner note
change('owner-note.txt', [
 ("is a worst one: no marking of thirteen marks has more.", "is a worst one: on a clock with an odd number of hours no marking of thirteen marks has more."),
 ("it found no wrong number, confirmed the two markings on all clocks with a program of its own, and required 26 changes",
  "it found the two values and the referees' counts as the records have them, recounted with a program of its own the two markings that give the least shares on all clocks, and required 26 changes"),
 ("The authors' last corrections were read by no referee.", "The authors made the referees' last corrections by their own messages; no referee has read them as made."),
 ("from eighteen marks on the step gave nothing better than the picture has", "for eighteen and twenty marks the step gave nothing better than the picture has, among the placements that I tried"),
 ("I had dropped a condition from the list of six;", "I had dropped a clause from three of the six conditions;"),
 ("(the third text of 28 November and the first of this morning's two)", "(the third text of 28 November and the first of the two texts on nine to eleven marks)"),
 ("@@SECOND@@", "At a second look it found the 26 made, read what I had added since (the counts for fourteen and sixteen marks) against my runs, recounted the sixteen-mark marking, and required eighteen more replacements, none of which touches a number; they are made, and nobody has read them as made."),
])
# the index line: offered, and the sentence on the reading
change('index-line.txt', [
 ("which settles for m = 12 the bound that section 21 left open for each given even m.", "which settles for m = 12 the bound that section 21 left open for each given even m ≥ 10 (section 30 settled it for ten)."),
 ("@@SECOND@@", "26 required changes at the first, where it recounted the two multisets on even moduli; eighteen more replacements at the second, where it also read my additions on fourteen and sixteen elements and recounted the sixteen; all are made, and nobody has read the last ones as made."),
])
# K and the paragraph on the reading
s = io.open('read31.draft.txt', encoding='utf-8').read()
for a, b in (("It found no wrong number and required twenty-six changes", "By its report the two values, the box's numbers, every count under \"How it was checked\" and the arithmetic hold against the records; it required twenty-six changes"),
             ("@@SECONDLOOK@@", SECOND + MINE)):
    assert s.count(a) == 1, a[:60]; s = s.replace(a, b)
assert '@@' not in s
io.open('read31.txt', 'w', encoding='utf-8').write(s.strip() + '\n')
change('score-reader.md', [("@@SECOND@@", "**yes**: \"These may go up after the eighteen replacements below\" (it found the 26 made; the eighteen concern the additions made after its first reading and the short forms, and none touches a number)")])
print('applied: the second look')
