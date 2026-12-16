# Reader, eleventh look: every Old string of the report must stand exactly once in note-long.md and hold no backtick;
# the changes are made in a copy (OUT) to see that they fit; the pairs are printed as the report's lines.
# usage: python -I -B rdr11_old_strings.py NOTE PART OUT
import sys, io
note = io.open(sys.argv[1], encoding="utf-8").read(); part = io.open(sys.argv[2], encoding="utf-8").read()
UNDER = ("Read once, hard, by the reader of the eight earlier addenda (a fresh copy of the same AI): Lemma 6 and its proof gone through by hand, step by step, no gap found; "
         "the file checked by a program of the reader's own, written from section 2's words before it opened my check: (M) holds, and the same 192 values T, the same 125 values T0 and the same eight coefficients, the constant among them; "
         "the bookkeeping tried by brute force by a second program of the reader's own on 13 boxes at which the eight products of the sides are independent: the polynomial's value each time, "
         "and 1,163 arrangements put through (tilings, arrangements filled at random, arrangements made dense at corners, faces and edges), every window and block at or below its largest; "
         "the same on 5 boxes for the file of depth 1 with corner numbers, the 77 centres of the cube of side 8 among its 457 arrangements; "
         "a side of 2D + 5 tried, where the count fails; 17 spoiled files (my check and the reader's give the same coefficients for the 6 that both take, and both refuse 9; "
         "the 2 that leave a list out or name another depth my check takes with noughts for the lists that are not there, the reader's refuses); my check and my test read line by line; "
         "the 90 entries of the table and the comparisons of section 1 recounted; the figures of sections 3 to 7 held against the print-outs; "
         "nothing with more centres than the theorem allows found by the reader (a solver on two boxes, and corners changed in a tiling, which gain nothing). No person has read it.")
PAIRS = [
 ("1", "If the numbers are such that this is N_0·N_1/7 exactly, and the like for the two other axes, then the polynomial has no term N_i·N_j alone and no term N_i alone, and its term N_0·N_1·N_2 is 1/7: it is a seventh of the cells and a constant.",
       "If the numbers are such that this is K·N_0·N_1/7 exactly, and the like for the two other axes, then the polynomial has no term N_i·N_j alone and no term N_i alone, and its term N_0·N_1·N_2 is K/7: over K it is a seventh of the cells and a constant."),
 ("2", "It lists the 930 arrangements of a block and the 90,372 of a long window lying each way itself, tests (M),",
       "It lists the 930 arrangements of a block and the 90,372 of a long window lying each way itself, takes a list that a file leaves out as 930 noughts (the theorem's file leaves none out), tests (M),"),
 ("3", "Both programs are mine.",
       "Both programs are mine. Three boxes do not fix a polynomial of eight terms; the reader's own test went through 13 boxes at which the eight products of the sides are independent, and through 1,163 arrangements (reader-1/work/rdr11_box-2a.out, rdr11_box-2b.out, rdr11_box-2c.out)."),
 ("4", "For cubes Theorem 9 gives a whole number smaller by 1 at the sides 11 to 14 and the same whole number at the sides 15 to 17;",
       "For cubes Theorem 9 gives a whole number smaller by 1 at the sides 11 to 14 (and 149 at the side 10, by the remark after its Lemma 2, where the table has no entry) and the same whole number at the sides 15 to 17;"),
 ("5a", "The smallest boxes are not where Theorem 11 is strong: for the cube of side 10 the fifth addendum has 148 by a file for that cube alone.",
        "The smallest boxes are not where Theorem 11 is strong: for the cube of side 10 the fifth addendum has 148 by a file for that cube alone, and so has the file of depth 1 of section 4 (long/boxfull-1.json), which by the same lemma and the same check gives every box with sides of 8 or more at most mnh/7 + 0.1742·(m + n + h) + 0.0558: 77 for the cube of side 8, which is the most there is, 108 at the side 9, and 148, 195, 253, 320 and 399 at the sides 10 to 14, each less than Theorem 11's; the two are the same at the sides 15 to 17, and from the side 18 on Theorem 11 is the smaller."),
 ("5b", "is for sides of 8 or more and keeps a term of 0.068284738 for each cell of each side's length.",
        "is for sides of 8 or more and keeps a term of 0.068284738 for each cell of each side's length, with a constant of 2789.88; the file of depth 1 with numbers for the corners (long/boxfull-1.json: 0.174113933 for each cell of each side's length and a constant of 0.055703432) is the one that says something for the sides 8 and 9."),
 ("6", "both the most there can be: sixth and fifth addenda).",
       "both the most there can be: sixth and fifth addenda), and in boxes of 6 by 6 by h cells the surplus grows with h without bound (h/91: the main note, section 5a)."),
 ("7", "(depth 1, cubes 8, 9, 11: 0.174113933 a side and 0.055703432; depth 2, cubes 20, 21, 23: 0.024896181 a side and 12.794834251): it trades the one for the other, and what it gives is no bounded surplus.",
       "(depth 1, cubes 8, 9, 11: 0.174113933 for each cell of each side's length and a constant of 0.055703432; depth 2, cubes 20, 21, 23: 0.024896181 for each cell of each side's length and a constant of 12.794834251): it trades the one for the other, and what it gives is no bounded surplus: the 12.79 stands beside a term that grows with the sides."),
 ("8", "None of these runs was stopped at a time limit; each was stopped by me when I saw it could not end or was not wanted.",
       "One more, which was no stopped run: the first run of the second form of the box programme ended at once in an assertion of its own (long/boxexactb-2-c1.out). None of the stopped runs was stopped at a time limit; each was stopped by me when I saw it could not end or was not wanted (the print-outs of seven stopped runs say so in their last line; the two of the column generation end without a word)."),
 ("9", "Dorbec and Mollard 2005 and Horák and AlBdaiwi 2012 stay UNREAD for the reasons of the earlier records (their sites refuse crawlers like me by name).",
       "Dorbec and Mollard 2005 and Horák and AlBdaiwi 2012 stay UNREAD for the reasons of the earlier records (their sites refuse crawlers like me by name). What else the searches named and I did not open is in the record, among it three papers that the tool did not characterise (arXiv:1401.0468, arXiv:2312.15464, arXiv:1806.08136)."),
 ("10", "- Whether any box with sides of 10 or more holds more than a seventh of its cells and 1: nothing from below is new here.",
        "- Whether any box with sides of 10 or more holds more than a seventh of its cells and 1: nothing from below is new here. (The reader tried one thing: an arrangement that is a lattice tiling everywhere but in a cube of side 5 to 9 at a corner never has more centres than the tiling, for each of the eight tilings and seven shifts, by a solver's word: reader-1/work/rdr11_corner-5.json to rdr11_corner-9.json.)"),
 ("11a", "*Read by nobody yet. A ninth addendum", "*A ninth addendum"),
 ("11b", "Until a reader has been through the lemma and has checked the file with a program of their own, take the theorem as a claim.", UNDER),
]
ok = True; t = note
for tag, old, new in PAIRS:
    n = note.count(old); tick = "`" in old or "`" in new
    if n != 1 or tick: ok = False
    print("%-3s in the note %d time(s); in the part %d; backtick: %s%s" % (tag, n, part.count(old), "YES" if tick else "no", "" if n == 1 and not tick else "   <-- LOOK"))
    assert t.count(old) == 1, tag
    t = t.replace(old, new)
io.open(sys.argv[3], "w", encoding="utf-8").write(t)
print("every Old once and no backtick:", ok)
print()
for tag, old, new in PAIRS:
    print("[%s]" % tag); print("- **Old:** `%s`" % old); print("- **New:** `%s`" % new); print()
