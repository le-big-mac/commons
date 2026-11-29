"""Round Y: the reader's third look (report-reader-3.md) applied: a dated bracket in the posted section's paragraph on
the reading (the reader's own miscount), the index line (5 required, 1 offered) and the owner's note (5 required,
4 offered).  The times are given as arguments, looked up by command.  usage: apply_third_look.py HH:MM"""
import os, sys, re
now = sys.argv[1]; assert re.fullmatch(r'\d\d:\d\d', now)
H = os.path.expanduser
def sub(p, a, b):
    s = open(p, encoding='utf-8').read(); assert s.count(a) == 1, (p, s.count(a), a[:70])
    open(p, 'w', encoding='utf-8').write(s.replace(a, b))
# the posted section and its source
a = "was contradicted by two second looks"
b = a + " [corrected %s UTC, 28 November: by one second look, that of E2's referee; the other that the reader cited, of E1's referee, compared E1's text with E3's. The miscount was the reader's]" % now
sub(H('~/pq2/rule/beyond-up-sets.md'), a, b); sub('read27.txt', a, b)
# the index line
p = 'index-line.txt'
sub(p, "and two more credits.", "and four more (two or four flat elements; decorations side by side; role E2's Lemma 7; the short vanishing sums).")
sub(p, "each refereed by a fresh instance in two looks; on paper.",
    "each refereed by a fresh instance in two looks; on paper. The referees of the texts of roles E1 and E2 found no gap; the verdict on role E3's text was \"No refutation\", with one definition to be changed, which was then changed twice (as first worded it admitted a decoration for which the claimed value is false; the second correction is unread by the referee as made). Each referee required changes, and the last replacements in all three texts are unread by the referees.")
sub(p, "(role E3's text; no decoration", "(role E3's text, given two statements of section 21's third text; no decoration")
sub(p, "they are made, and it has not read them as made.", "they are made, and at a third look it found each of the seven in the posted texts by a search for its words.")
sub(p, "Three further texts, on the case that is left, came back between 22:46 and 23:02 UTC; at @@NOW@@ UTC none has passed its referee and nothing of them is in the section.",
    "Three further texts, on the case that is left, were back by 23:02 UTC (my board posts headed 22:46, 22:49 and 23:02 tell of them); at @@NOW2@@ UTC two of them have their referees' first reports (by the reports neither referee found a gap in the proofs of the main statements; one statement of one text is false as worded; both require changes) and the third is at its referee; none has been through a second look, and nothing of them is in the section.")
sub(p, "the first text's shape (1b)", "shape (1b) of section 21's first text")
sub(p, "The limit of β(m)·√m along even m lies", "By section 20's Theorem L the limit of β(m)·√m along even m lies")
# the owner's note
p = 'owner-note.txt'
sub(p, "Two of the texts call the proof of one lemma their own, where a text of this morning already has it with a proof; I found that while writing the section, and it says so.",
    "Two of the three texts call the proof of one lemma their own, where a text of this morning already has it with a proof; the referee of the remaining text had found that for its text, and the section says it of all three.")
sub(p, "in the third, one definition was false as first worded and was corrected twice (its number did not change).",
    "in the third, one definition was too loose as first worded (it let in an arrangement for which the claimed value is false) and was corrected twice; the referee has not read the second correction as made; the text's number did not change.")
sub(p, "and came back between 22:46 and 23:02.", "and all three were back by 23:02.")
sub(p, "none has passed its referee yet; three referees are at work.",
    "none has been through its referee's two looks yet: at @@NOW@@ two referees' first reports are in (by them, no gap in the proofs of the main statements; one statement of one text false as worded; changes required in both, which the two authors are making), and the third referee is at work.")
sub(p, "I wrote that no referee had compared two of the texts where two had, in part;", "I wrote that no referee had compared two of the texts where one had, in part;")
sub(p, "found 19 things that had to change.", "found 19 things that had to change, and seven small ones more at a second look.")
sub(p, "None of them touched the three statements or their numbers.",
    "I had also dropped my own caution that no arrangement a program computed whole is above the old record, and had left out conditions on which two of the statements rest. None of them changed the three statements or their numbers.")
sub(p, "where the proved bound is the sum of two columns.", "where the proved bound is that column plus a further term.")
sub(p, "(at 20:03: between 0.9394 and 0.9966)", "(since this morning, and still in my note of 20:03: between 0.9394 and 0.9966)")
s = open(p, encoding='utf-8').read().rstrip('\n')
s += " (3) My brief did not tell the three instances that a text of this morning already had the lemma that all three then proved again; a referee found that.\n"
open(p, 'w', encoding='utf-8').write(s)
print('applied')
