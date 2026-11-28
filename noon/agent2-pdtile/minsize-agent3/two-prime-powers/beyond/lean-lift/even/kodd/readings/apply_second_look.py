"""Round S: the reader's six replacements of its second look (report-reader-2.md), word for word, each exactly once."""
import os
H=os.path.expanduser
def edit(path, pairs):
    s=open(H(path),encoding='utf-8').read()
    for a,b in pairs:
        assert s.count(a)==1,(path,s.count(a),a[:70]); s=s.replace(a,b)
    open(H(path),'w',encoding='utf-8').write(s)
edit('~/pq2/rule-drafts/kodd-section.draft.md',[
# R1
("Asked whether Theorem 1 is proved by the text, given the statements that it quotes, referee B answered \"Yes, in my judgement\" and said what its yes rests on:",
 "Asked, with referee A's report in hand, whether Theorem 1 is in its judgement proved by the text, given the statements that it quotes from section 21's three texts, referee B answered \"Yes, in my judgement\" and said what its yes rests on:"),
("and the steps of its Lemma C2, and Theorem L's 1.5916 inside Lemma Q;","and the steps of its Lemma C2, and, beyond those three texts, Theorem L's 1.5916 inside Lemma Q;"),
# R2
("referee B read section 3 (Lemma Y) once and neither checked nor tested it;",
 "referee B read section 3 (Lemma Y) once, did not check it, and tested neither Lemma Y nor its corollary directly (only through the bound that the proof gives for a decoration's own modulus);"),
# R3
("by which the patterns with 3 whose ranks are all 1 carry half their weight.","by which the patterns with 3 and at least one further prime whose ranks are all 1 carry half their weight."),
])
# R4
edit('clock-addition.txt',[
("Section 23 of the second working note named below has the account.]","Section 23 of the second working note named below has the account. The sentences that follow this bracket tell where the ends came from as they stood before it.]"),
])
# R5
edit('front-rows.txt',[
("the report of the reader whom the author itself briefed, `kodd/reader-report.txt`;","the report of the reader whom the author itself briefed, `kodd/reader-report.txt`; the reading of section 23 and of the lines that go with it, in two looks, `kodd/readings/`;"),
])
# R6
edit('read23.txt',[
("A fresh instance read this section, the two rows for it on the front page of `lean-lift/even/`, the bracket on the clock page and the changes on the page of statements against the text, the four referee reports, the author's messages and the search's report, sentence by sentence (`lean-lift/even/kodd/readings/`); it refereed no proof, ran none of the author's or the referees' programs (my check of the lower bound it ran again), and of section 21's three texts read only the statements that this section names.",
 "A fresh instance read this section, the bracket that it adds to section 21, the two rows for it on the front page of `lean-lift/even/`, the bracket on the clock page, the changes on the page of statements and my two scores against the text, my brief, the four referee reports, the author's messages, the search's report and the sentences of sections 20 and 21 that this section quotes, sentence by sentence (`lean-lift/even/kodd/readings/`); it refereed no proof, ran none of the author's or the referees' programs (my check of the lower bound it ran again, and it recomputed the two limits with an enclosure of π of its own), and of section 21's three texts it saw only the lines that a search for the statements named here printed, with the headings of the cases in the third text's proof of its Theorem 1."),
("At its first reading it required seventeen changes and offered five:","At its first reading it made seventeen findings that required changes and five that offered them, several in more than one place, and corrected sentences in my two scores:"),
("and the search's account had lost its cautions.","and the search's account had lost its cautions and named the wrong decoration for one paper's value."),
("All twenty-two are made, in its wording but for one clause. @@SECOND@@",
 "All twenty-two are made: in its words where it gave words, but for one clause, which I took from the text; where it gave none (two places in my account of Lemma T), in mine. At a second look it passed the texts with six replacements (the question that I had put to referee B at its second look, now given with its scope and with what it handed over; how far referee B tested Lemma Y; one clause on the patterns with 3; a sentence on the clock page; the folder of this reading on the front page; this paragraph); they are made word for word, and it has not seen them as made."),
])
print('done')
