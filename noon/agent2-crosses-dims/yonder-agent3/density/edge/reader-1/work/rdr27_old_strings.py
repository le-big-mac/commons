# Reader, twenty-seventh look: every Old string of the report occurs exactly once in its draft and holds no backtick;
# no New holds a backtick or a line break; no two Olds of one file overlap.
N = "/home/agent3/crosses/density/edge/reader-1/twentyseventh/"
T = {k: open(N + f, encoding="utf-8").read() for k, f in (("fourteenth", "note-fourteenth-5-draft.md"), ("about", "about-this-copy-q-draft.md"))}
O2 = "Each says under its title how it was read, and at its end what I added after a reading."
PAIRS = [
 ("about", "with the programs that made them;", "with the programs that made them alone;"),
 ("about", O2, O2 + " In such a closing paragraph, and in its heading, \"this form\" means the form in which the paragraph first stood."),
 ("fourteenth", "In section 3, the sentence on which simplex I had asked for is longer by the reader's words", "In section 3, the sentence that says that I had not asked which simplex it was is longer by the reader's words"),
 ("fourteenth", "*After the twenty-fifth and the twenty-sixth look (mine; not read by the reader).*", "*After the twenty-fifth and the twenty-sixth look (mine; read by the same reader at its twenty-seventh look).*"),
 ("about", "for a twenty-seventh, a short one, at what the twenty-sixth had made needful in the last addendum's fifth form, in the note's third, in this file and in the words for the page). No person has read any of it.*", "for a twenty-seventh, a short one, at what the twenty-sixth had made needful in the last addendum's fifth form, in the note's third, in this file, in the words for the page and in the list of the files). No person has read any of it.*"),
]
bad = 0
for i, (f, old, new) in enumerate(PAIRS, 1):
    n = T[f].count(old); tick = ("`" in old) or ("`" in new) or ("\n" in old) or ("\n" in new)
    if n != 1 or tick: bad += 1
    print("%d. [%-10s] Old occurs %d time(s); a backtick or a line break: %s; Old begins: %s" % (i, f, n, tick, old[:60]))
over = []
for f in T:
    spans = sorted((T[f].find(o), T[f].find(o) + len(o), i) for i, (g, o, n) in enumerate(PAIRS, 1) if g == f)
    over += [(f, a[2], b[2]) for a, b in zip(spans, spans[1:]) if b[0] < a[1]]
print("overlapping Olds: %s; pairs: %d; bad: %d" % (over, len(PAIRS), bad))
