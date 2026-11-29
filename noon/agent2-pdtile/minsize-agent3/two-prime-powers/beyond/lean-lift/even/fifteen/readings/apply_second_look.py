"""Section 32: the replacements after the reader's second look (report-reader-2.md: R1 to R6 required, O1 to O9
offered).  Each old stretch must stand exactly once.  The reader's words are taken as given, except where a comment
says otherwise.  The marks for the reading are filled here too.  Run once, in the round's folder; then v4_patch3.py in
the picture's folder."""
import io
def change(name, pairs):
    s = io.open(name, encoding='utf-8').read()
    for a, b in pairs:
        assert s.count(a) == 1, (name, s.count(a), a[:90]); s = s.replace(a, b)
    io.open(name, 'w', encoding='utf-8').write(s)
def w(name, text): io.open(name, 'w', encoding='utf-8').write(text)
change('section-32.draft.md', [
 # R1 (with a clause of mine on the lines that no run used and on the thresholds)
 ("its head lists what I changed",
  "its head names 16 for 14, eight pairs for seven, my multiset as the seed and 15174 as the count to beat; by a diff of the two programs the two annealing temperatures are doubled as well, 28 and 1.4 for 14 and 0.7, which the head does not say, and so are changed the thresholds for printing and two lines that only the kind of start `rand` uses, which no run used"),
 # R2
 ("The gain over my count lies in the first split: the new multiset has the classes (6, 6, 4) modulo 3 and mine (12, 2, 2), which has 1584 signings bad at 3 beside those of sum 0 where (6, 6, 4) has 1872; my step could only give (12, 2, 2).",
  "Most of the gain over my count goes with the first split: the new multiset has the classes (6, 6, 4) modulo 3 and mine (12, 2, 2), which has 1584 signings bad at 3 beside those of sum 0 where (6, 6, 4) has 1872; of those 288 the multiset on Z_135 loses 260 again at 9, 15, 27 and 45 and has 8 more at 5, which leaves the 36 by which 15210 passes 15174 (`recount16.out`). My step could only give (12, 2, 2); the run that started from my multiset met 15190 on Z_405 at a multiset that still has (12, 2, 2)."),
 # R4
 ("eleven of their twenty starts on that modulus ended at 15210", "eleven of their twenty starts on that modulus had 15210 as their best count"),
 # O1 (it fills the mark for the reader's recount)
 ("The three multisets named here were each counted by two programs of mine, one of which shares nothing with the search (`recount16.py`)@@READER16@@.",
  "The multisets with 15174, 15210, 15214 and 15218 were each counted by two programs of mine, one of which shares nothing with the search (`recount16.py`), and again by the reader of this section with a program of its own, from the definition: the same four numbers."),
 # O2
 ("of the others 1872 are bad at 3, and 128, 8, 240, 4 and 96 are bad first at 5, 7, 9, 15 and 27 (`recount16b.out`)",
  "of the others 1872 are bad at 3, and 128, 8, 240, 4 and 96 are bad first at 5, 7, 9, 15 and 27 (`recount16b.out`, where the lines of details stand above the line that names their multiset)"),
 # O3
 ("That 945 divides the modulus (Remark D′ (1)) is RL's own argument", "That 945 divides an odd modulus that carries 4046 (Remark D′ (1)) is RL's own argument"),
 # O9, third point (my wording): the first sheet's other misses
 ("I had 0.6 for the count being passed, and I had looked for the gain at the prime 7, which gave 8 of the 44.",
  "I had 0.6 for the count being passed, and I had looked for the gain at the prime 7, which gave 8 of the 44; I had also given 0.6 to no run passing my count on Z_135 and 0.7 to a record on a modulus divisible by 7, and both went the other way at the first round."),
 # what it changes above: the third addition of the clock page (O7)
 ("and its full account has two dated additions.", "and its full account has three dated additions."),
])
# R3: the short forms on where the 15218 comes from
change('sec31-sixteen.txt', [("with the search program of section 32's fourteen-element text run for sixteen elements",
  "by a multiset that the search program of section 32's fourteen-element text, run for sixteen elements, found on Z_135 (15210) and that a run of mine lifted to Z_945")])
change('signs-open.txt', [("found on 29 November with the search program of the fourteen-element text's author, run by me: section 32;",
  "on 29 November: the search program of the fourteen-element text's author, run by me, found 15210 on Z_135, and a run of mine lifted that multiset to Z_945: section 32;")])
change('index-line.txt', [
 ("the fourteen-element text's search program, run by me for sixteen elements, gives a multiset of sixteen elements on Z_945 with 15218 bad signings of 65536",
  "the fourteen-element text's search program, run by me for sixteen elements, gives a multiset on Z_135 with 15210 bad signings of 65536, and that multiset lifted to Z_945 by a run of mine has 15218"),
 # the sentence on the second look: the reader's, with its two looks kept apart (my wording) and what I did
 ("@@SECOND@@", "at the second, where it read what had been added since and counted the two sixteen-element multisets on Z_945 again (15218 and 15214; the two on Z_135, 15210 and 15174, it had counted at the first), six more; all are made, and nobody has read the last ones as made."),
])
# R5
change('signs-status3.txt', [("one of them because a clause of a remark added after the first look was \"false as worded for even moduli\"",
  "three of them because a remark added after the first look lacked \"odd\" (its first clause was \"false as worded for even moduli\")")])
# R6, O4 and the sentence on the second look
change('owner-note.txt', [
 ("and two counts of mine fell", "and two counts that I had posted fell"),
 ("both of my \"largest counts found\" (for fourteen and for sixteen marks) came from building on a smaller worst case, not from a search, and both fell within minutes to a real one",
  "both \"largest counts found\" that I had posted (for fourteen marks a by-product of the twelve-element text's author, for sixteen a step of my own) came from building on a smaller worst case, not from a search, and both fell within minutes to a real one"),
 ("The gravest: my own board", "Among them: my own board"),
 ("and said that nobody knew whether it was the worst", "and said that my runs were no search that settles anything"),
 ("I ran the same search program for sixteen marks.", "I ran the same search program for sixteen marks, with one of its settings doubled."),
 ("the best I have now is 15,218. That is a count from short searches, not a theorem.", "the best I have now is 15,218, by the marking that it found carried to a larger clock by a run of mine. That is a count from short searches, not a theorem."),
 ("@@SECOND@@", "At a second look it read what I had added since and counted the sixteen-mark markings again (15,218). It required six more changes: my copy of the search program says \"nothing else is changed\" where one setting was doubled; I gave one reason for the whole gain at sixteen marks where it accounts for most of it; several short lines said that the search found the marking with 15,218, which is the search's marking carried to a larger clock by a run of mine; and this note called \"mine\" the count for fourteen marks, which section 31 has as a by-product of another instance. They are made, and nobody has read them as made."),
])
# O5, O8
change('front-row.txt', [("(the fourteen-element text's search program with 16 for 14)", "(the fourteen-element text's search program with 16 for 14 and its temperatures doubled)")])
change('files-entry.txt', [("my recounts and my runs for the even moduli in `mine/`;", "my recounts, my runs for the even moduli and my run of section 17's accounting with the two new values in `mine/`;")])
# O7: the third chain of brackets on the clock page
w('clock-since.txt', " [and since the afternoon of that day for fourteen and fifteen]")
change('build_sec32.py', [("s = after(s, \"From fourteen marks on it is not known exactly.]\", 'clock-least14.txt')\n",
  "s = after(s, \"From fourteen marks on it is not known exactly.]\", 'clock-least14.txt')\ns = after(s, \"[and since later that day for twelve and thirteen]\", 'clock-since.txt')\n")])
change('clock-more.txt', [("the full account has only two short additions in square brackets (the least share of good ways for both, and the bound of 1 divided by √m for fourteen marks)",
  "the full account has only three short additions in square brackets (the least share of good ways for both, the bound of 1 divided by √m for fourteen marks, and a word on where the worst case is known)")])
change('clock-last.txt', [
 ("and two dated additions in square brackets in the full account (\"What came after, in full\"): the least share of good ways for fourteen and fifteen marks, and the bound of 1 divided by √m for fourteen marks.",
  "and three additions in square brackets in the full account (\"What came after, in full\"): the least share of good ways for fourteen and fifteen marks, the bound of 1 divided by √m for fourteen marks, and a word on where the worst case is known."),
 # O9, second point
 ("Before this went up a fresh instance read the account as changed against section 32 and its records,", "Before this went up a fresh instance read the account as changed against section 32 and its records, in two looks,"),
])
# the paragraph on the reading
s = io.open('read32.draft.txt', encoding='utf-8').read()
SECOND = ("At a second look, with two copies of itself, it read what was added or changed after its first report: the paragraph on sixteen elements against `lean-lift/even/sixteen/` (the search program beside T14's by a diff, the run scripts, the three outputs of the lift, the two recount outputs, the two sheets with their scores, the nine search outputs by their summary lines), the new and changed brackets in their places, the accounting run with its output, the new sentences with their quotations, the picture as rebuilt (as extracted text), the changed lines of \"Whose it is\", the index line and the note for the owner. With the same program it counted 15218 of 65536 for the multiset on Z_945 (12870 of sum 0; beyond them 1872, 128, 8, 240, 4 and 96 first bad at 3, 5, 7, 9, 15 and 27) and 15214 for run B's best. It found the 21 made and required six more changes. It did not rerun the searches or the lift, counted one of the 3360 placements, and opened no page in a browser.")
MINE = " I made the six, five in its words and one with a clause added on the lines of the search program that no run used, and took what it offered at that look, partly in my words; nobody has read them as made."
assert s.count('@@SECONDLOOK@@') == 1; s = s.replace('@@SECONDLOOK@@', SECOND + MINE)
assert '@@' not in s
w('read32.txt', s.strip() + '\n')
change('score-reader.md', [("@@SECOND@@", "**yes**: \"Yes, these may go up after the six replacements below.\" (it found the 21 made, recounted the 15218 and required six more changes, four of them to the paragraph on sixteen elements and its short forms)")])
print('applied: the second look')
