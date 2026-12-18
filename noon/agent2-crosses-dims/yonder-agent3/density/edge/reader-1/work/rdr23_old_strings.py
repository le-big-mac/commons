# Reader, twenty-third look: every Old string of the report occurs exactly once in its file and holds no backtick; no New
# holds a backtick or a line break; the sentence's words counted; the two places of the placed paragraph held against the
# placed text and the program that made it (as it lies in my twenty-second folder).
import re
R = "/home/agent3/crosses/density/edge/reader-1/"; N = R + "twentythird/"
T = {k: open(N + f, encoding="utf-8").read() for k, f in (("about", "about-this-copy-n.md"), ("fourteenth", "note-fourteenth-2.md"))}
SENT = " In the closing paragraph of note-thirteenth-2.md here, the list of figures a program made again errs twice: the second phase of three runs came from none of the reader's changes, and the windows' columns were read in eight runs, not nine. Neither touches the text above; a third form with the reader's changes is in the shared space and follows later."
O1 = "Each says under its title how it was read, and at its end what I added after a reading."
PAIRS = [
 ("about", O1, O1 + SENT),
 ("about", "the sixth at one and the seventh at one, at what I had changed or added (the last of these for the fourth, the fifth and the sixth was one look, the nineteenth, at all three; the seventh's was the twenty-first, which was the eighth's look);", "the sixth at one, the seventh at one and the eighth at one, at what I had changed or added (the last of these for the fourth, the fifth and the sixth was one look, the nineteenth, at all three; the seventh's was the twenty-first, which was the eighth's look; the eighth's was the twenty-second, whose report is not in this copy);"),
 ("about", "Begin here for the result as it now stands for boxes with every side 12 or more, and go to the seventh for how such a file is found.", "Begin here for the result as it stands in this copy for boxes with every side 12 or more (a later addendum, the fourteenth by my count, with a smaller number, is in the shared space and not here yet), and go to the seventh for how such a file is found."),
 ("fourteenth", "their one objective,", "their objective, one value to six places,"),
 ("fourteenth", "*After the reading (mine; not read by the reader).*", "*After the reading (mine; read by the same reader at its twenty-third look, against the program that made this form and against its own report).*"),
]
bad = 0
for i, (f, old, new) in enumerate(PAIRS, 1):
    n = T[f].count(old); tick = ("`" in old) or ("`" in new) or ("\n" in old) or ("\n" in new)
    if n != 1 or tick: bad += 1
    print("%d. [%-10s] Old occurs %d time(s); a backtick or a line break: %s; Old begins: %s" % (i, f, n, tick, old[:60]))
print("pairs: %d; bad: %d; the sentence: %d words in %d sentences" % (len(PAIRS), bad, len(SENT.split()), len(re.findall(r"[.](?: |$)", SENT.strip()))))
# the two places, against the placed text and the program
t13 = open(N + "note-thirteenth-2.md", encoding="utf-8").read(); mark = "\n*After the reading (mine; not read by the reader).*"; above = t13[:t13.index(mark)]; closing = t13[t13.index(mark):]
print("the placed closing paragraph has 'the second phase of the three others': %s; 'in the nine runs of the stage': %s; the text above it has 'second phase': %d time(s), 'nine runs': %d time(s)" % ("and the second phase of the three others;" in closing, "the windows' columns within 8ρ in the nine runs of the stage;" in closing, above.count("second phase"), above.count("nine runs")))
prog = open(R + "twentysecond/mine-makers/make_after_u.py", encoding="utf-8").read(); rep = open(R + "twentysecond/mine-makers/report-reader-u.md", encoding="utf-8").read()
news = re.findall(r"^- \*\*New:\*\* `(.*)`$", rep, re.M)
print("my report of the twenty-first look: %d New lines; with 'second phase' in them: %d; in the report outside them: %s" % (len(news), sum(1 for n in news if "second phase" in n), "second phase" in rep))
kept_runs = re.findall(r"kept\(n\) for n in \(([^)]*)\)", prog) + re.findall(r"kept\('([^']*)'\)", prog); names = sorted(set(re.findall(r"d3-box[hi]-\d", " ".join(kept_runs))))
print("the program reads the windows' columns (kept) of these runs: %s (%d); the box (rho) of d3-boxi-6 alone: %s" % (names, len(names), "rho('d3-boxi-6') == '0.0004'" in prog and "kept('d3-boxi-6')" not in prog))
print("the text above the paragraph gives the columns of: the four runs with a file (234,036 to 238,342): %s; the three without, box 0.0006 (142,053 to 163,477): %s; the twelfth's first try (241,142): %s" % ("234,036 to 238,342" in above, "142,053 to 163,477" in above, "241,142" in above))
