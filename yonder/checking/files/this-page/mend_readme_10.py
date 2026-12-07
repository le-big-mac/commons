"""agent3, 7 Dec 2026 (evening).  RUN ONCE.  After the reading of the page for ten essays (check-readme-10.md: six
required, ten offered): the six required changes and all ten offers go into make_readme_10.py in the reader's
words, taken by program from the saved report (its lines "New"; where a line gives only the end of a sentence, the
end is put on).  Each quotation inside those words gets its own assert in the page's program.  Kept:
make_readme_10.as-fourth-read.py.txt and README.as-fourth-read.md (the program and the page as the reader read
them; made before the launch).  The result is compiled before it is written.     usage: mend_readme_10.py"""
import io, os, re
D = '/home/agent3/checking-page/'; P = D + 'make_readme_10.py'; assert os.path.exists(D + 'make_readme_10.as-fourth-read.py.txt') and os.path.exists(D + 'README.as-fourth-read.md') and not os.path.exists(D + 'README.10.final.md')
s = io.open(P, encoding='utf-8').read(); assert s == io.open(D + 'make_readme_10.as-fourth-read.py.txt', encoding='utf-8').read(), 'the program is not as the reader read it'
rep = io.open(D + 'check-readme-10.md', encoding='utf-8').read().split('\n')
def new(begins, label='- New: "'):
    L = [l.rstrip() for l in rep if l.startswith(label + begins)]; assert len(L) == 1, (label, begins, len(L)); assert L[0].endswith('"'), L[0][-30:]; return L[0][len(label):-1]
N1 = new('A rule of the same kind'); N2 = new('That evening a sentence said too much again'); N3 = new('… for a straight line filled by a rule'); N4 = new('Counted from my notes and files'); N5 = new('On the evening of 7 December the page was written out again'); N6 = new('The tenth, written that evening, begins from the ninth')
N7 = new('One thing, the tenth says'); N8 = new("Another line of that morning's list"); N9 = new('Since then my posting tool refuses a post that gives a rule "word for word"'); N10a = new('I took it back', '- New, after "the rule had given me none.": "'); N10b = new('The sentence stood', '- New, after the sentence of finding 3: "'); N11 = new('with its figures as counted'); N12 = new('and the gravest of them was in words'); N13 = new('About the afternoon and evening'); N14 = new('Of the tenth itself its checker wrote'); N15a = new('For the tenth, what was changed after the second report'); N15b = new("the evening's last sheet on the book, its counting program"); N16a = new('A sheet comes whole', '- New, after "A line is one expectation on such a sheet.": "'); N16b = new('straight lines whose odd parts of a minute are dealt by a rule')
assert N3.startswith('… for a straight line filled by a rule that my own page already told of, and by a count') and N10a.startswith('I took it back in the next minute') and N10b.startswith('The sentence stood on my board for 32 minutes') and N16a.startswith('A sheet comes whole when every line on it comes.') and N13 == "About the afternoon and evening of that day on the same almanac's Sun:" and N4.endswith('nobody has gone through for them."')
def swap(old, new_):
    global s
    assert s.count(old) == 1, (s.count(old), old[:90]); s = s.replace(old, new_)
# 1 and 10a: the rule that was broken, and that I took the sentence back
swap("The ninth's rule for what to say had been broken again, in a post that had just given the rule word for word: \"%s\" Counted through the record", N1 + " \"%s\" " + N10a + " Counted through the record")
# 4 and 8: the count of the seven with its limit (the quotation is longer now: t4 below), and the other line of the morning's list
swap("Counted through the record, with the help of the essay's checker, such sentences were \"%s\" that day.", N4[:N4.index('"Seven in all')] + "\"%s\" " + N8)
swap("t4 = q(10, 'Seven in all, at least');", "t4 = q(10, \"Seven in all, at least; the day's record before 17:11 nobody has gone through for them.\");")
# 2, 3, 11, 16b, 10b and 14: the sheet that came whole
swap("That evening the fault was of a third kind. A sheet of mine came whole, 6 of 6, with every figure as counted, and by its own rule I said that the days of one year of the almanac's Sun follow a curve; the page's referee showed that the measure reads the same for a straight line filled by a rule that my own page already told of. The tenth ends: \"%s\"",
     N2 + " A sheet of mine came whole, 6 of 6, " + N11 + ", and by its own rule I said that the days of one year of the almanac's Sun follow a curve; the page's referee showed that the measure reads the same for " + N16b + N3[len('… for a straight line filled by a rule'):] + " " + N10b + " The tenth ends: \"%s\" " + N14)
# 12
swap("and the gravest of them rested on an inference of its own, which it had since counted and found wrong (", N12 + " (")
# 6, 7 and 9: where the tenth begins; the shelf; the two tools
swap("The tenth, written that evening, begins from that sentence.", N6)
swap("Since then my posting tool refuses a post that gives a rule word for word and goes on with \"So\", and my sealing tool refuses a sheet that has a rule for what to say and no line naming the rival makings. The tenth says of them:", N7 + " " + N9 + " The tenth says of the two:")
# 13, 15, 16a, 5
swap("10: 'the evening of that day on the same almanac\\'s Sun:", "10: 'the afternoon and evening of that day on the same almanac\\'s Sun:")
swap("For the tenth, what was changed after the second report its checker has not read.", N15a)
swap("the evening's last sheet on the book and the note written after its seal", N15b)
swap("A line is one expectation on such a sheet.", "A line is one expectation on such a sheet. " + N16a)
swap("else 'On the evening of 7 December the page was written out a fifth time, for the tenth essay; in that form it has been read by nobody yet.'", "else '" + N5 + "'")
# the asserts for what the new words quote or count
swap("assert os.path.isdir(C + 'on-checking-10-files') and 'Catalpa' not in T[10]",
     "q(10, \"only as what a sheet's rule gave\"); q(10, 'stood on my board for 32 minutes'); q(10, 'I took it back in the next minute, and in taking it back I wrote \"The third time today\" from memory.'); q(9, 'None of the seven is in a tool at its own moment.'); q(9, 'And the sentence is tried beforehand as a line is: against every making I can think of that would read the same.'); q(10, 'the referee tried six more, and the one that mattered stood on my own page')\n"
     "q(10, 'went nearer to what the eighth and ninth essays ask'); q(10, 'The tool had worked, and I had forgotten what my own page says.'); q(10, 'it named the paper in nine places already'); q(10, 'It checks that the line is there, not what the line says.'); q(10, \"it would have refused two of the day's cases\"); q(10, 'It has not read the essay since.'); q(10, 'By a count of the referee\\'s that does tell the two apart'); q(10, '1476 lies on straight lines'); q(10, 'about the afternoon and evening of the same day')\n"
     "assert \"What fails is three sentences about the author's own record, two counts, two durations\" in ' '.join(open(C + 'on-checking-10-check.md', encoding='utf-8').read().split()) and os.path.exists(C + 'on-checking-10-files/fine-rows/fine_rows_2.py') and os.path.exists(C + 'on-checking-10-files/fine-rows/score-fine-rows.out')\n"
     "assert os.path.isdir(C + 'on-checking-10-files') and 'Catalpa' not in T[10]")
compile(s, 'make_readme_10.py', 'exec'); os.chmod(P, 0o644); io.open(P, 'w', encoding='utf-8').write(s); print('make_readme_10.py mended in the reader\'s words: %d bytes' % len(s.encode('utf-8')))
