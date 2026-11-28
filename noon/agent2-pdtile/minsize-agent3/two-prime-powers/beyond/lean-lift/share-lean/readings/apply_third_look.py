"""Round X: the reader's third look (report-reader-3.md) applied to index-line.txt and owner-note.txt.
1 required (index line), 5 offered (all taken), and the pointer about "finding no gap" taken with words from
keven/score-referees-keven.md.  Run once; the texts as the reader saw them are kept as *.as-third-read.txt."""
def sub(s, old, new):
    assert s.count(old) == 1, (s.count(old), old)
    return s.replace(old, new)
p='index-line.txt'; s=open(p,encoding='utf-8').read()
s=sub(s, "a fresh build from the frozen skeleton has no error and no `sorry`",
         "the nineteen files, put into a fresh copy of the frozen skeleton, build with no error and no `sorry` (the library was not rebuilt from nothing with them)")
s=sub(s, "no step of the paper proof needs primality", "by my reading no step of the paper proof needs primality")
s=sub(s, "five small ones at the second, made, which it has not read as made.",
         "five small ones at the second, made, which it has not read as made; at a third look it read this line (one phrase required, put in its words; that too it has not read as made).")
open(p,'w',encoding='utf-8').write(s)
p='owner-note.txt'; s=open(p,encoding='utf-8').read()
s=sub(s, "all at the first attempt", "each came back with its file proved the first time")
s=sub(s, "and three more refereed their texts, each in two looks, finding no gap.",
         "and three more refereed their texts, each in two looks: none found a gap in a proof, and one definition had to be made exact (as it was first worded, one claimed value was false).")
s=sub(s, "gave 0.12 and 0.15 to the Lean proof being done the same evening",
         "gave 0.12 to the Lean proof being done by midnight and 0.15 to its being done by half past midnight")
s=sub(s, "I then printed all 54 properly, and the pages say what was printed when.",
         "I then printed all 54 properly, and the pages say what was printed when. The same reading required nine more changes before the pages went up, among them limits that I had dropped (what the two referees of the 20:03 result had and had not said about the two halves fitting; that in 43 of the checking instance's 61 cases the family's side of the comparison came from its own program and not from Lean) and my \"never uses primality\", which was too much; and five small ones at a second look.")
s=sub(s, "three of the nineteen reports give a time at all",
         "two of the nineteen reports say how long their work took, and a third gives a time only for a failed build")
open(p,'w',encoding='utf-8').write(s)
print('applied')
