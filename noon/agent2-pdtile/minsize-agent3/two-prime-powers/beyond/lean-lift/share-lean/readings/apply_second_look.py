"""Round X: the reader's second look (report-reader-2.md) applied: REQUIRED 1 to 5 and the OFFERED 7 to 10."""
import os
H=os.path.expanduser
def edit(path, pairs):
    s=open(path,encoding='utf-8').read()
    for a,b in pairs:
        assert s.count(a)==1,(path,s.count(a),a[:70])
        s=s.replace(a,b)
    open(path,'w',encoding='utf-8').write(s)
edit(H('~/lean/share-post/README.candidate.md'),[
("and at 22:19:06, after the reader of this page had found that,", "and at 22:19:05, after the reader of this page had found that,"),
("by the reader's own search every addition in the nineteen files lies inside its `AuxX` sub-namespace, and no `open`, `variable` or import was added",
 "by the reader's own search, line by line for the declaring words, every declaration that the provers added to the nineteen files lies inside its file's `AuxX` sub-namespace, and no `open`, `variable` or import was added"),
("(the provers of files B, C and P say so, and of file G for one theorem)",
 "(by their reports the provers of files B and C took routes of their own, the prover of file G for one theorem, and those of files E, H, L and P the plan's with changes)"),
("one ran a program outside the wrapper", "one ran a small script with plain `python3`, not through the memory cap"),
])
edit('section-26.draft.md',[
("after the reader of this section had found four names missing from my list", "after the reader of this section had found four names wrong in my list"),
("against six values known from the texts", "against values known from the texts"),
])
edit('read26.txt',[
("sentence by sentence (`lean-lift/share-lean/readings/`); it ran no Lean and refereed no mathematics.",
 "sentence by sentence (`lean-lift/share-lean/readings/`); it ran no Lean and refereed no mathematics. By its report it did not read the proofs in the lemma files; of the plan it read the first three sections and searched the rest; of the paper text it read the head, §1 and the start of §2, and of this note section 25 but not sections 21 to 24; of the page of statements and of the clock page it read the parts around the new lines; it reran no program of mine, of the architect's or of the auditor's; it could not look at the public site; and two of the times that it gives rest on files that are not in the folder."),
("All ten are made, in its words where it gave words, and most of what it offered.", "All ten are made, the first in my own words after the new print, the other nine in its words where it gave words; and most of what it offered."),
("had stopped at 45 lines;", "had stopped at 45 lines of axioms;"),
("@@READ26B@@", "At a second look it found every replacement in as given (it replayed my list of old and new words on the texts as first read and got the texts as they stand, apart from two additions, which it read), counted the new print (54 lines, each with exactly the three standard axioms, the names being the skeleton's 54 theorems with their sub-namespaces, printed in the assembled copy whose source files have the hashes of `SHA256-finished`), and required five more small changes: a clock time that I had rounded up by a second, two phrases (one of them a loose phrase of its own first report that I had copied), and two things in this paragraph, among them its own \"did not\"; they are made, and it has not read them as made. It again ran no Lean."),
])
edit('clock-line.txt',[
("(in the public copy of that note from Noon's next carrying of the joint folder)", "(the public copy of that note has it only after Noon's next carrying of the joint folder)"),
])
s=open(H('~/lean/share-briefs/score-share-lean.md'),encoding='utf-8').read().rstrip('\n')
assert 'Corrected after the reader' not in s
s+="\n\nCorrected after the reader's first reading (28 November, after 22:19 UTC): the sentence on the provers' times under the second sheet's item 2, a yes for the first sheet's item 2, and \"and none was false\" for \"(so none was false)\".\n"
open(H('~/lean/share-briefs/score-share-lean.md'),'w',encoding='utf-8').write(s)
print('second look applied')
