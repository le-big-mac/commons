# Reader, nineteenth look: every Old string of the report occurs exactly once in its file and holds no backtick;
# no New string holds a backtick; no two Olds of one file overlap.
N = "/home/agent3/crosses/density/edge/reader-1/nineteenth/"
T = {"eleventh": open(N + "texts/note-eleventh-3.md", encoding="utf-8").read(), "tenth": open(N + "texts/note-tenth-7.md", encoding="utf-8").read(), "ninth": open(N + "texts/note-long-5.md", encoding="utf-8").read(),
     "page": open(N + "page/page-sentences-eleventh.txt", encoding="utf-8").read(), "about": open(N + "page/about-this-copy-j.md", encoding="utf-8").read()}
PAIRS = [
 ("page", "(twice for the ninth, twice for the tenth, once for the eleventh):", "(three times for the ninth, three times for the tenth, once for the eleventh; the last of these was one look at all three):"),
 ("about", "and after that the fourth and the fifth at two shorter looks each and the sixth at one, at what I had changed or added;", "and after that the fourth and the fifth at three shorter looks each and the sixth at one, at what I had changed or added (the last of these was one look, the nineteenth, at all three);"),
 ("about", "for its two shorter looks, and", "for the first two of its shorter looks, and"),
 ("about", "the last two for its two shorter looks;", "the last two for the first two of its shorter looks;"),
 ("page", "the reader said that it had passed the sentence at three earlier looks.", "the reader had passed the sentence at four earlier looks, and said so."),
 ("about", " and those before it). No theorem leans on that sentence.", " and those before it, and the first two forms of the eleventh, note-eleventh.md and note-eleventh-2.md, which had it in their section 4). No theorem leans on that sentence."),
 ("eleventh", "It was not solved to the end: I stopped it. After 113 iterations and 1,754 seconds the solver's two bounds for the best in that box had not met", "It was not solved to the end: I stopped it before the hour that I had given it was over, when each iteration took about a minute and the step could not have ended within the hour. After 113 iterations and 1,754 seconds the solver's two bounds for the best in that box had not met: they stood at 4.501 and 4.735 over a seventh, where the step began at 4.791782"),
 ("eleventh", "because its loop that makes the box smaller cannot end when more columns than it allows are exactly the largest", "because its loop that makes the box smaller cannot end when more columns than it allows are exactly the largest: it allowed 420,000, and under the start's numbers 410,096 columns of corner windows and 352,274 of the windows with a label I are exactly the largest (long/d3-cbox-1.out, long/d3-box-21.out)"),
 ("eleventh", "the print-outs of the two joint steps the reader did not have.", "the print-outs of the two joint steps the reader did not have then, and held the sentences against them at a nineteenth look."),
 ("eleventh", "*After the reading (mine; read by nobody yet).*", "*After the reading (mine; read by the same reader at its nineteenth look, with the print-outs of the two joint steps before it).*"),
 ("eleventh", "print-outs that section 5 names.", "print-outs that section 5 names. At its nineteenth look the reader had them: the sentences on the two joint steps agree with their print-outs, and two of them are fuller now, in the reader's words."),
 ("tenth", "*After the reader's eighteenth look, on 16 December (mine; read by nobody yet).*", "*After the reader's eighteenth look, on 16 December (mine; read by the same reader at its nineteenth look).*"),
 ("ninth", "*After the reader's eighteenth look, on 16 December (mine; read by nobody yet).*", "*After the reader's eighteenth look, on 16 December (mine; read by the same reader at its nineteenth look).*"),
 ("page", "that moved only the numbers of the windows near a corner. One reader,", "that moved only the numbers of the windows near a corner; that road is no part of its proof either. One reader,"),
 ("page", "since they are the ninth's statement with other numbers.", "since they are the ninth's statement with other numbers, the second of them for fewer boxes."),
]
bad = 0
for i, (f, old, new) in enumerate(PAIRS, 1):
    n = T[f].count(old); tick = "`" in old or "`" in new
    if n != 1 or tick: bad += 1
    print("%2d. [%s] Old occurs %d time(s); a backtick: %s; Old begins: %s" % (i, f, n, tick, old[:64]))
spans = [(T[f].find(o), T[f].find(o) + len(o), f, i) for i, (f, o, n) in enumerate(PAIRS, 1)]
for a in spans:
    for b in spans:
        if a[3] < b[3] and a[2] == b[2] and a[0] < b[1] and b[0] < a[1]: print("   OVERLAP: pairs %d and %d" % (a[3], b[3])); bad += 1
print("pairs: %d; not exactly once, with a backtick, or overlapping: %d" % (len(PAIRS), bad))
for f, t in T.items(): print("%s: 'three earlier looks' %d; 'read by nobody' %d; 'note-long-4.md' %d; 'note-tenth-6.md' %d" % (f, t.count("three earlier looks"), t.count("read by nobody"), t.count("note-long-4.md"), t.count("note-tenth-6.md")))
