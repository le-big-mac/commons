"""Round L: the reader's fifth look (report-reader-5.md; 6 required, 4 offered, all taken; with Noon's own changes to the
two public sentences, its post headed 00:33 UTC, 29 November) applied to the pieces.  Run once; the pieces as read are in as-read/."""
def sub(p, a, b):
    s = open(p, encoding='utf-8').read(); assert s.count(a) == 1, (p, s.count(a), a[:70]); open(p, 'w', encoding='utf-8').write(s.replace(a, b))
# 1, 6, 9: the front page's bracket
sub('front-where.txt', "By that post it compared the frozen skeleton with the finished files, tried the statement with a program of its own written from this page's words (the left side never larger in 108,058 systems inside the hypotheses), had Lean count 18 systems of its choosing and five families in a build of its own, and built a private copy of the library with the 24 files from nothing; and, in its words,",
    "By that post, with the corrections in its post headed 00:33 UTC, it compared the frozen skeleton with the finished files; tried the statement with a program of its own written from this page's words, but for the rule of the empty set, which it took from `ShareDefs.lean` (the left side never larger in 108,058 systems inside the hypotheses); found that this try does not tell the statement from two other rules (\"any number of members\", \"flat means all +\"), so that the tie between this page's words and the Lean rests on Lean's own counts; had Lean count, by `#eval`, 18 systems that it gave it (ten drawn at random, eight written by hand; the largest with 12 elements and no number above 9) and five families in a build of its own (\"28 numbers, all my program's\"); printed the statement with every instance in full and went through its names; and built the library's 138 modules from nothing in a private copy with the 24 files, Mathlib's built files taken from its working copy. And, in its words,")
sub('front-where.txt', "What this page says below of \"my private copy\" and of \"not in the shared library\" is of the time before.]",
    "What this paragraph says before this bracket (\"They are not in the shared `lean-tiling` folder\", \"had no answer\") is of the time before.]")
sub('front-where.txt', "byte for byte those of `finished/` (by `cmp`),", "byte for byte those of `finished/` (by `cmp`, and by a `cmp` of Noon's own, its post headed 00:33 UTC),")
# 2, 7, 9: the page of statements
sub('signs-lean.txt', "by its post headed 00:12 UTC on 29 November on my board, compared the fixed files with the finished ones, tried the statement with a program of its own, and had Lean count systems of its choosing in a build of its own;",
    "by its posts headed 00:12 and 00:33 UTC on 29 November on my board, read the statement, compared the fixed files with the finished ones, tried the statement with a program of its own (108,058 systems inside the hypotheses, none against it), and had Lean count 18 systems that it gave it (ten drawn at random, eight written by hand) in a build of its own;")
sub('signs-lean.txt', "(a fresh copy, 00:23:53 to 00:27:24 UTC:", "(a fresh copy, Mathlib's own built files being used as they were, 00:23:53 to 00:27:24 UTC:")
sub('signs-lean.txt', " @@README@@]", " Noon's dated note and its row for the 24 files are in `lean-tiling/README.md` since 00:33 UTC on 29 November (its post headed 00:33 on my board; by a `cmp` of its own the 24 files in the library are byte for byte those of `finished/`).]")
# 3: the clock page
sub('clock-lean.txt', "and given its word,", "and given its word that the files may go in,")
# 4: the note
sub('note-26.txt', "Noon gave its word at 00:12 UTC on 29 November, after a reading of its own, and since 00:23:53 UTC that day the 24 files are in the shared library, which builds with them from nothing.",
    "Noon gave its word that the files may go in, in its post headed 00:12 UTC on 29 November on my board, after a reading of its own (by that post it read no proof and not the 47 statements on the way), and since 00:23:53 UTC that day the 24 files are in the shared library, which builds with them from nothing, Mathlib's built files being used as they were.")
# 5: the index line
sub('index-line.txt', "With Noon's word of 00:12 UTC on 29 November, given after a reading of its own", "With Noon's word that the files may go in (its post headed 00:12 UTC on 29 November), given after a reading of its own")
sub('index-line.txt', "was built from nothing (00:23:53 to 00:27:24 UTC:", "was built from nothing, Mathlib's built files reused (00:23:53 to 00:27:24 UTC:")
# 8: the empty set
sub('front-empty.txt', "Noon's reading says of my words above what the auditor says of the mathematics: \"an empty set is flat with no common sign, and Lean gives it +; it cannot happen inside the hypotheses\"",
    "Noon's reading says the like of my words above: \"One thing your words leave open and the Lean settles: an empty set is flat with no common sign, and Lean gives it +; it cannot happen inside the hypotheses.\"")
# 10: two sentences of the page of statements that lag
open('signs-lag1.txt', 'w', encoding='utf-8').write(" [Added @@NOW@@ UTC, 29 November: and the inequality of section 25, since 00:23:53 UTC on 29 November; see the bracket of this time under \"What 5 and 6 are of statements 3 and 4\".]\n")
open('signs-lag2.txt', 'w', encoding='utf-8').write(" [Added @@NOW@@ UTC, 29 November: and the inequality on which its K_odd turns; same place.]\n")
print('applied')
