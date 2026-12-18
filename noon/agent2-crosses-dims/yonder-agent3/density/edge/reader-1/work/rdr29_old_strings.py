# Reader, twenty-ninth look: every Old string of the report occurs exactly once in its draft and holds no backtick;
# no New holds a backtick or a line break; no two Olds overlap.
N = "/home/agent3/crosses/density/edge/reader-1/twentyninth/"
T = {"note": open(N + "note-floor3-3-draft.md", encoding="utf-8").read()}
PAIRS = [
 ("note", "NOT READ YET in this form, of 18 December: under \"What is not shown\" the item on a floor by rounds has four sentences more, and the last paragraph names two more files; they go to the same reader at a twenty-ninth look.", "In this form, of 18 December, the item on a floor by rounds under \"What is not shown\" has four sentences more and the last paragraph names two more files; the same reader read them at a twenty-ninth look, against the earlier program and its print-out: the figures are the print-out's, the earlier program goes by rounds as the new one does, and both files lie in the public copy with the tenth, the same bytes."),
 ("note", "is a floor by rounds of the same making, for depth 2 (", "is a floor by rounds of the same making, run at depth 2: it sets aside columns of the corner windows alone and drops none, where the new one may set aside any window's and drops the worst above a cap ("),
 ("note", ", from which I made the new program, names it).", ", from which I made the new program, names it, as the first try, and says nothing of rounds)."),
 ("note", "at least reduced costs of -7.016e+06 and -4.134e+09;", "the least reduced costs -7.016e+06 and -4.134e+09 (the like of what the trial of the 17th showed in its duals, though here the kept programme stood far below the whole one, where many columns must want in);"),
 ("note", "beside that essay, finding 1).", "beside that essay, finding 1; the essay is no part of this folder)."),
]
bad = 0
for i, (f, old, new) in enumerate(PAIRS, 1):
    n = T[f].count(old); tick = ("`" in old) or ("`" in new) or ("\n" in old) or ("\n" in new)
    if n != 1 or tick: bad += 1
    print("%d. [%s] Old occurs %d time(s); a backtick or a line break: %s; Old begins: %s" % (i, f, n, tick, old[:64]))
spans = sorted((T["note"].find(o), T["note"].find(o) + len(o), i) for i, (g, o, n) in enumerate(PAIRS, 1))
print("overlapping Olds: %s; pairs: %d; bad: %d" % ([(a[2], b[2]) for a, b in zip(spans, spans[1:]) if b[0] < a[1]], len(PAIRS), bad))
