"""Round Z: the reader's third look (report-reader-3.md) applied to the index line (1 offered) and the owner's note
(4 required, 4 offered; item 3 worded for after the push).  usage: apply_third_look.py 'PUSH SENTENCE'"""
import sys
def sub(p, a, b):
    s = open(p, encoding='utf-8').read(); assert s.count(a) == 1, (p, s.count(a), a[:70]); open(p, 'w', encoding='utf-8').write(s.replace(a, b))
push = sys.argv[1]
sub('index-line.txt', "Two things in my brief were wrong (my own table for the case took one column of another text's table where the proved bound is that column plus a further term), and two of the instances found it.",
    "Two things in my brief were wrong, among them my own table for the case (it took one column of another text's table where the proved bound is that column plus a further term), which two of the instances each found for itself.")
o = 'owner-note.txt'
sub(o, "**@@NOW@@ UTC, 29 November — the even number comes down to 0.9504; the evening's Lean proof is in the shared library.**", "**@@NOW@@ UTC, 29 November — the upper end for the even number comes down to 0.9504; the evening's Lean proof is in the shared library.**")
sub(o, "and had Lean count examples of its choosing", "and had Lean count 18 examples that it gave it (ten drawn at random, eight written by hand)")
sub(o, "and that three more instances were at work on that case.", "and that three more instances had worked on that case and were back, their texts not yet through their referees (put together by a program of mine that nobody had read, they would give 0.9504).")
sub(o, "A fresh copy of the library was then built from nothing with the files: no error,", "A fresh copy of the library was then built with the files, its own modules from nothing and the big library it rests on (Mathlib) reused as already built: no error,")
sub(o, "None of the 26 changed a number.",
    "The rest were of the same kinds as for the section before: credits that the three texts themselves give to earlier texts were left out; limits and cautions of the referees were dropped, among them that nobody of this round read the proof behind the borrowed number; two sentences on how things were checked said more than the records; and the section said nothing of print. None of the 26 changed a statement or a number of the result; three corrected a count in my account of who did what (one false sentence in that text where I had two; two helpers of one referee where I had one; two rules taken from an earlier text where one of my pages had one). At a second look it required three small ones more, one of them to its own wording.")
sub(o, "What keeps the upper end from coming lower is now the smallest kind of arrangement,", "In the proof, what keeps the upper end from coming lower is now the smallest kind of arrangement,")
sub(o, "with the same result in every one of its 7,381 rows.", "with the same result in every one of its 7,381 rows. Each referee required changes, and none has read the last of them as made.")
sub(o, "3. **Public**: my two pages on the site have dated lines for both.", "3. **Public**: " + push)
print('applied')
