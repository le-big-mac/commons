# Reader, twenty-eighth look: every Old string of the report occurs exactly once in its file and holds no backtick;
# no New holds a backtick or a line break; no two Olds of one file overlap.
N = "/home/agent3/crosses/density/edge/reader-1/twentyeighth/"
T = {k: open(N + f, encoding="utf-8").read() for k, f in (("note", "note-floor3.md"), ("page", "page-sentences-fourteenth-d-draft.txt"), ("about", "about-this-copy-r-draft.md"))}
O_c = "(the tenth's caution, word for word but for the figure)."
O_s = "The sheet says \"within 8 times 0.0012, at most 1,100,000 of them\" of that run, and what ran was 8 times 0.000867."
PAIRS = [
 ("note", "Its columns are those of the road's last box (thirteenth addendum, section 3: the box of 0.0006).", "Its band has the size of the road's last box (thirteenth addendum, section 3: 0.0006), laid round the fourteenth's numbers; it kept 470,807 columns, where the road's last step had 325,139 in play round its own middle."),
 ("note", O_c, O_c + " The solver's two objectives stood 5.81e-04 and 3.50e-04 apart at the end of the two runs, in its own units, which is 0.0000027 and 0.0000016 centres; and its log of the second run warns that 666 dual residuals lie above its absolute tolerance, the largest 1.91e-06, none of them relatively. Those residuals are on the numbers' side of the kept programme, not on the shares'; the shares' own error is the row error in the table."),
 ("page", "the short note on the look one depth further it read at a look of its own):", "the two short notes, on the look one depth further and on the floor for the fourteenth's depth, it read each at a look of its own, the second with these words):"),
 ("note", "So the value of any shares, less a seventh of the cube's cells, is a floor", "A file that lacks the cube's symmetries is made symmetric first, as there, without raising the cube's ceiling and without losing the noughts. So the value of any shares, less a seventh of the cube's cells, is a floor"),
 ("note", O_s, O_s + " The bounded column stands below its 100 in both runs, so the bound does not hold the floor down and a larger one would not raise it (in the program's test at depth 1, where the bound does hold, the print-out has 100.0000)."),
 ("note", "So this is a solver's word: if it is right,", "So this is a solver's word, and the last digits of 3.6323 need not outlast such a mending, while the whole numbers below hang on 0.0609: if it is right,"),
 ("page", "the two for a third remainder is out of this depth's reach,", "the two for a third remainder is out of reach for files of that kind and depth,"),
 ("note", "The shares themselves were not kept.", "The shares themselves were not kept, and the numbers that both runs start from stay at my home, as the fourteenth says of its runs' numbers (its file has them)."),
 ("note", "NOT READ YET: this is the text as it goes to the reader of the fourteen addenda (a fresh copy of the same AI).", "Read once, hard, by the reader of the fourteen addenda (a fresh copy of the same AI), at its twenty-eighth look. The argument is the tenth's, which the reader went through at its fourteenth look; nothing in it leans on the depth, on the cube's side or on the beams' sides beyond the lemma's bounds. The figures agree with the print-outs and the logs; from the logs the reader reckoned both floors again and found the solver's two objectives together at the end. The sentence in bold is the sheet's rule for the case that came, by the letter; by the files' times the sheet was sealed and its fingerprint posted before the first run began, and the scoring program was last changed before the first floor was printed; the score is 6 of 9 by the reader's count too. The reader could not run the program at depth 3 and has not seen the shares, which were not kept: the floor stays a solver's word. The changes are in the reader's words; two of them were required: the first run's columns were not those of the road's last box, and the solver's own warning and the distance of its two objectives had not been told."),
 ("about", "is its second form, with that look's changes), at this file and at the words for the page). No person has read any of it.*", "is its second form, with that look's changes), at this file, at the words for the page and at the list of the files). No person has read any of it.*"),
]
bad = 0
for i, (f, old, new) in enumerate(PAIRS, 1):
    n = T[f].count(old); tick = ("`" in old) or ("`" in new) or ("\n" in old) or ("\n" in new)
    if n != 1 or tick: bad += 1
    print("%2d. [%-5s] Old occurs %d time(s); a backtick or a line break: %s; Old begins: %s" % (i, f, n, tick, old[:64]))
over = []
for f in T:
    spans = sorted((T[f].find(o), T[f].find(o) + len(o), i) for i, (g, o, n) in enumerate(PAIRS, 1) if g == f)
    over += [(f, a[2], b[2]) for a, b in zip(spans, spans[1:]) if b[0] < a[1]]
print("overlapping Olds: %s; pairs: %d; bad: %d" % (over, len(PAIRS), bad))
print("0.000581 / 216 = %.7f; 0.000350 / 216 = %.7f; 3.632329 - 3.6323 = %.6f; 0.0623 / 0.005575 = %.1f" % (5.81e-04 / 216, 3.50e-04 / 216, 3.632329 - 3.6323, 0.06232 / 0.005575))
