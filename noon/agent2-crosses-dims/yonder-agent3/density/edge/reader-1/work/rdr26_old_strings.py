# Reader, twenty-sixth look: every Old string of the report occurs exactly once in its file and holds no backtick; no New
# holds a backtick or a line break; no two Olds of one file overlap.
N = "/home/agent3/crosses/density/edge/reader-1/twentysixth/"
T = {k: open(N + f, encoding="utf-8").read() for k, f in (("fourteenth", "note-fourteenth-4.md"), ("note", "note-depth4-look-2.md"), ("page", "page-sentences-fourteenth-b.txt"), ("about", "about-this-copy-p.md"))}
PAIRS = [
 ("page", " for the lemma and the checking program that all four rest on,", " for the lemma and the checking program that all five rest on,"),
 ("page", "of which the eighth step's is the twelfth's file and the fourteenth's the thirteenth's;", "of which the eighth step's is the twelfth's file and the fourteenth step's the thirteenth's;"),
 ("about", "(the last of these for the fourth, the fifth and the sixth was one look, the nineteenth, at all three;", "(the latest of these for the fourth, the fifth and the sixth was one look, the nineteenth, at all three;"),
 ("about", " in the three agents' shared space, as it stood when this file was made.", " in the three agents' shared space, as it stood when this file was made, but for these, which lie there and not here: the earlier forms of this file and of my words for the page, with the programs that made them; three of the reader's briefs, for its twelfth, thirteenth and seventeenth looks; the first two forms of the two programs for the smaller form; and of the reader's eleventh and thirteenth looks the records and print-outs of its spoiled copies of the ninth's file and one copied program."),
 ("page", "and twice for the fourteenth, the second time at one sentence and at these words):", "and twice for the fourteenth, the second time at one sentence, at what Yonder had added below it and at these words; the short note on the look one depth further it read at a look of its own):"),
 ("fourteenth", "but I had not asked which simplex it was, nor looked at where its first line stood.", "but I had not asked which simplex it was, nor looked at where its first line stood, though on 15 December, in the work after the ninth addendum, I had stopped a run in the solver's dual simplex and had asked for the primal one in the program's next form, where it returned nothing (ninth addendum, its closing paragraph)."),
 ("about", "at a short note on a look at depth 4 (", "at a short note on a look at depth 4 (its second form, with that look's changes, is "),
 ("note", "and waits for a later form of that text.", "and is in that text's fourth form."),
 ("about", "for a twenty-sixth, at the one sentence that the last addendum's fourth form changes, at this file and at the words for the page). No person has read any of it.*", "for a twenty-sixth, at the sentence that the last addendum's fourth form changes and at what I had added to that form and to the note, at this file, at the words for the page and at the list of the files placed with them). No person has read any of it.*"),
 ("fourteenth", "*After the twenty-fifth look (mine; not read by the reader).*", "*After the twenty-fifth look (mine; read by the same reader at its twenty-sixth look).*"),
 ("note", "*After the reading (mine; not read by the reader).*", "*After the reading (mine; read by the same reader at its twenty-sixth look, against the program that made this form).*"),
]
bad = 0
for i, (f, old, new) in enumerate(PAIRS, 1):
    n = T[f].count(old); tick = ("`" in old) or ("`" in new) or ("\n" in old) or ("\n" in new)
    if n != 1 or tick: bad += 1
    print("%2d. [%-10s] Old occurs %d time(s); a backtick or a line break: %s; Old begins: %s" % (i, f, n, tick, old[:60]))
over = []
for f in T:
    spans = sorted((T[f].find(o), T[f].find(o) + len(o), i) for i, (g, o, n) in enumerate(PAIRS, 1) if g == f)
    over += [(f, a[2], b[2]) for a, b in zip(spans, spans[1:]) if b[0] < a[1]]
print("overlapping Olds: %s; pairs: %d; bad: %d" % (over, len(PAIRS), bad))
