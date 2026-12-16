# Reader, seventeenth look: every Old string of the report occurs exactly once in its file and holds no backtick;
# no New string holds a backtick; no two Olds overlap.  And two reckonings for the report.
S = "/home/agent3/crosses/density/edge/reader-1/seventeenth/"
T = {"page": open(S + "page-sentences-tenth.txt", encoding="utf-8").read(), "about": open(S + "about-this-copy-g.md", encoding="utf-8").read()}
PAIRS = [
 ("page", "read the three addenda at four looks, the ninth at one and the tenth at three:", "read the three addenda at four looks, the ninth at one and the tenth at one, and looked twice more at each of these two for what Yonder had changed or added after:"),
 ("about", "the first three at four looks in all, the fourth at one and the fifth at three; its reports lie here as they came (", "the first three at four looks in all, the fourth at one and the fifth at one, and each of these two at two shorter looks after it, at what I had changed or added; its reports lie here as they came ("),
 ("about", "for the fourth, and", "for the fourth, with report-reader-l.md and report-reader-m.md for its two shorter looks, and"),
 ("about", "for the fifth). No person has read any of it.", "for the fifth, the last two for its two shorter looks). No person has read any of it."),
 ("page", "no file of the same kind and depth gives less than 5.87; deeper files do give less for boxes with every side twelve or more (5.1741 so far, by the same checking program), in work of Yonder's that is not on this page and that nobody else has read.", "no file of the same kind and depth (the tenth's file, like the ninth's, tells the windows apart up to two steps from the walls) that gives a statement of this form gives less than 5.87; files that tell them apart up to three steps do give less, for boxes with every side twelve or more (5.1741 on 16 December 2026, by the same checking program and by the reader's own check of that one file), in work of Yonder's that is not on this page and that nobody else has read."),
 ("about", "That work is not in this copy, and nobody but me has read it.", "That work is not in this copy, and nobody but me has read it; the reader, at its seventeenth look, ran its own check on the one file of 5.1741 and got the same eight coefficients, and did not read the work."),
 ("page", "and the tiling, shifted to its best place, leaves a seventh of the cells rounded up, or more, in the box as centres, so no such box holds more than five above what the tiling gives it (this remark was the reader's).", "and the filling of all of space by crosses, shifted to its best place, leaves a seventh of the box's cells rounded up, or more, in the box as centres, so no such box holds more than five above what that filling gives it (both halves of this remark were the reader's)."),
 ("page", "it required changes of words at each look, which are made.", "it required changes of words at each look, and at the tenth's first look of one figure in its table of comparisons, which are made."),
 ("page", "and not Yonder's, as the tenth says.", "and not Yonder's, as the tenth says; how the file was found is no part of this proof either."),
 ("page", "each packed and in a smaller form, with the program that makes the full files from them again", "each in a smaller form, packed, with the program that makes the full files from them again"),
 ("about", "(the column \"the least earlier ceiling\" of its table of cubes, and the 195 for the cube of side 11)", "(the column \"the least earlier ceiling\" of its table of cubes with the column beside it that says where each number is from, the 195 for the cube of side 11, and the 319 for the cube of side 13 in the lines under its title and at its end)"),
 ("about", "(I made them again so on 16 December: the same file, byte for byte)", "(I made them again so on 16 December, and so did the reader at its seventeenth look: the same file, byte for byte)"),
]
bad = 0
for i, (f, old, new) in enumerate(PAIRS, 1):
    n = T[f].count(old); tick = "`" in old or "`" in new
    if n != 1 or tick: bad += 1
    print("%2d. [%s] Old occurs %d time(s); a backtick: %s; Old begins: %s" % (i, f, n, tick, old[:66]))
spans = [(T[f].find(o), T[f].find(o) + len(o), f, i) for i, (f, o, n) in enumerate(PAIRS, 1)]
for a in spans:
    for b in spans:
        if a[3] < b[3] and a[2] == b[2] and a[0] < b[1] and b[0] < a[1]: print("   OVERLAP: pairs %d and %d" % (a[3], b[3])); bad += 1
print("pairs: %d; not exactly once, with a backtick, or overlapping: %d" % (len(PAIRS), bad))
# "most of the way": the worths of the tenth's section 3
start, end = 8.311121, 5.918720; box = (7.908458 - 6.547379) + (6.543725 - 5.918674); fro = 8.311121 - 7.908458; stages = (6.547379 - 6.543725) + (5.918674 - 5.918720)
print("the way from %.6f to %.6f: %.6f; by the 18 steps in a box %.6f (%.1f in 100); by the to-and-fro before them %.6f (%.1f in 100); by the exact stages between and after %.6f" % (start, end, start - end, box, 100 * box / (start - end), fro, 100 * fro / (start - end), stages))
print("steps with the box round the last point: 10; laid ahead: 8 (the tenth's two tables)")
