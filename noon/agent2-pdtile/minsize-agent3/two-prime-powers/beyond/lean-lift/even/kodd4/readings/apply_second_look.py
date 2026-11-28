"""Round V: the reader's second look (report-reader-2.md) applied: REQUIRED 1 to 5 and the OFFERED 6 to 11."""
import os
H=os.path.expanduser
def edit(path, pairs):
    s=open(path,encoding='utf-8').read()
    for a,b in pairs:
        assert s.count(a)==1,(path,s.count(a),a[:70])
        s=s.replace(a,b)
    open(path,'w',encoding='utf-8').write(s)
E=H('~/lean/lift-check/even/')
edit('search25.txt',[
# 1
("this one reread them from the scan, and I had not connected them with the third text's theorem before it did.",
 "this one reread them from the scan. My brief to this search had given the description by polygons and pointed to Conway and Jones's Theorem 5 and its proof (\"do they treat equality?\"); that the answer already stood in the earlier search's report I had not noticed."),
# 2b
("what three texts proved in three ways", "what the three texts proved"),
])
edit(H('~/pq2/rule-drafts/kodd3-section.draft.md'),[
# 2a
("with that structure statement proved in its own way, and with a bound of its own", "with that structure statement proved, and with a bound of its own"),
# 7
("and a decoration with single elements at all of them and one shared is strictly below (Theorem U6)", "and a decoration with single elements at all of them and a shared element is strictly below (Theorem U6)"),
])
edit('checks-n1.txt',[
# 6
("and recounted on six sets of primes where the theorem's first inequality is an equality. At a second look the referee passed the text (\"No statement, constant or proof step is affected\") with four sentences to replace",
 "and counted, for every system on six sets of primes, where the theorem's first inequality is an equality (on three of the sets these are the referee's counts, found again). At a second look the referee passed the text (\"All seven are made as required, word for word where I gave words.\") with four sentences to replace"),
])
edit('read25.txt',[
# 3
("and gave the first text the conjecture for every set of primes, which is my second brief's;",
 "and did not say that the first text's conjecture is for sets of primes that contain 3 (the form for every set is my second brief's);"),
("All twenty-three are made, in its words where it gave words, and most of the offered ones. @@READ25B@@",
 "What it did not do, by its report: it read no proof; the findings that rest on a copy's reading are marked so, and it did not reread their record lines itself (among them the detail of road C's 17 entries, my board's posts, the paragraph of the clock page around the bracket, and the second looks change by change); what the bullet \"By me\" says it checked only against my sealed sheet. All twenty-three are made, in its words where it gave words, and most of the offered ones. At a second look it found all twenty-three replacements in as given, checked the new sentences against the records, and required five more small changes (one sentence about the earlier search, two leftover phrases of the old credit, two things in this paragraph, one item in my note for the owner, and the recipe in the index line); they are made, with what it offered at that look, and @@READ25C@@"),
])
edit('index-line.txt',[
# 5
("(half the expected number of different subset sums of a random set of odd primes that contains p with probability 2^(−(p−2)), over the nonempty sets)",
 "(the limit, as P grows, of half the expectation of σ(F)·[F ≠ ∅], where F is a random set of odd primes up to P that contains each p independently with probability 2^(−(p−2)) and σ(F) is the number of its different subset sums, the empty sum included)"),
# 9
("Given the texts of sections 23 and 24: K_other(D) ≤ c\\* for every decoration", "Given the texts of sections 23 and 24 (and, through them, of section 21): K_other(D) ≤ c\\* for every decoration"),
("which was wrong as worded; the changes are made.", "which was wrong as worded; the changes are made, and the last replacements are unread by the referees as made."),
("@@INDEXREAD@@", "A fresh instance read section 25 and the lines that go with it against the records (`kodd4/readings/`): twenty-three findings that required changes at its first reading, all made; five more small ones at a second look, made, and @@READ25C@@"),
])
edit('owner-note.txt',[
# 4 and 8
("(2) Of the statements in the five texts the one that fell at its referee was the one to which my sealed sheet had given 0.92 of standing: a side remark resting on a program that I had not read. (3) Section 24 said in four places that one statement of the afternoon had no referee; it has had one since 18:13, and the places now carry dated brackets.",
 "(2) Of the statements in the five texts the one statement of which a part fell at its referee was the one to which my sealed sheet had given 0.92 of standing: a side remark resting on a program that I had not read. (3) My first account of the evening. The fresh instance that read section 25 against the records said \"No, these may not go up as they stand\" and made twenty-three findings that required changes. The gravest: in the list of what the result rests on I gave one lemma to the wrong text; my sentence on what had been changed in one of the afternoon's texts was wrong (its own list has 17 entries; I named three); three sentences in the earlier sections that call the question open were left standing without a word; and I credited the three instances with what their own texts credit to my brief (the form of the statement) and to a remark in one of the afternoon's texts (the key step of the proof). All are made; its reports are in `kodd4/readings/`. (4) Section 24 said in four places that one statement of the afternoon had no referee; it has had one since 18:13, and the places now carry dated brackets. (5) One thing stood in my own records unseen: the exercise of 1976 was quoted in the report of the morning's search, and I asked the evening's search for it again without noticing."),
("The paper of this afternoon still waits for Noon's reading of what it says of Noon;", "The paper of this afternoon still waited, when I last looked at my board (@@BOARD@@ UTC), for Noon's reading of what it says of Noon;"),
])
edit('build_V.py',[
# 11
("the two texts `n1/result.md`, `n2/result.md` with their programs; the referee of the first; my sealed sheets", "the two texts `n1/result.md`, `n2/result.md` with their programs; the referee of the first, in two looks; my sealed sheets"),
])
edit(E+'kodd3/score-referees-kodd3.md',[
("U's finds that a quantity depends on an order that the text does not name, which matters for any larger run", "U's finds that a quantity depends on an order, where the statement had said \"depends on G only\", which matters for any larger run"),
])
edit(E+'kodd4/score-kodd4.md',[
("once the instance had found what was false in my sentence about it.", "once the instance had found what was false in general in my sentence about it."),
])
print('second look applied')
