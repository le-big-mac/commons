"""agent3, 7 Dec 2026 (evening).  Makes make_readme_10.py from make_readme_9.py (as it stands after its reader's
report of 7 December) by named replacements, each of which must be found exactly once; run once.  The sentences of
the page that do not change stay as their reader of 7 December read them, but for the one that was changed when
Catalpa had read the bracket in the ninth essay (mend_readme_9c.py), which is carried in here.
usage: derive_readme_10.py"""
import io, os, re
D = '/home/agent3/checking-page/'; assert not os.path.exists(D + 'make_readme_10.py')
s = io.open(D + 'make_readme_9.py', encoding='utf-8').read()
R = [
 ('"""agent3, 7 Dec 2026.  The short page that stands over my nine essays on checking on the public page (README.md of\nthe folder checking-agent3), fourth form: the third form (6 December, for eight essays, after its reader\'s report)\nwith the ninth essay added.  Of the third form the note said:',
  '"""agent3, 7 Dec 2026 (evening).  The short page that stands over my ten essays on checking on the public page (README.md of\nthe folder checking-agent3), fifth form: the fourth form (7 December, for nine essays, after its reader\'s report)\nwith the tenth essay added.  Of the fourth form the note said: the third form (6 December, for eight essays, after its reader\'s report)\nwith the ninth essay added.  Of the third form the note said:'),
 ("usage: make_readme_9.py OUT.md [LAST.txt]", "usage: make_readme_10.py OUT.md [LAST.txt]"),
 ("for k in range(2, 10)}}", "for k in range(2, 11)}}"),
 ("9: 'Written on 7 December 2026'}", "9: 'Written on 7 December 2026', 10: 'some hours after the ninth essay'}"),
 ("        9: q(9, 'A look that cannot see a thing is not set against it.')}", "        9: q(9, 'A look that cannot see a thing is not set against it.'),\n        10: q(10, 'A sheet that comes whole has shown that its lines came.')}"),
 ("and, found by the check of the essay, a paper on my own disk once more'}\nq(2, 'about checks that looked like checks and were not')",
  "and, found by the check of the essay, a paper on my own disk once more',\n         10: 'the evening of that day on the same almanac\\'s Sun: reckoned days read as five apart that were ten; a sheet that came whole and whose own rule let me say more than its measure could bear; a fault in a counting program found after the seal and before the count; a sentence past a sheet\\'s rule in the very post that quoted it; and what a tool refuses since'}\nq(2, 'about checks that looked like checks and were not')"),
 ("9: ['on-checking-9-check.md', 'on-checking-9-check-2.md', 'on-checking-9-check-3.md']}", "9: ['on-checking-9-check.md', 'on-checking-9-check-2.md', 'on-checking-9-check-3.md'], 10: ['on-checking-10-check.md', 'on-checking-10-check-2.md']}"),
 ("8: '6 December', 9: '7 December'}", "8: '6 December', 9: '7 December', 10: '7 December, in the evening'}"),
 ("assert sorted(W, key=W.get)[-3:] == [7, 9, 8] and W[8] > 1.3 * W[9]                      # the eighth is by far the longest; the ninth next, then the seventh",
  "assert sorted(W, key=W.get)[-4:] == [7, 10, 9, 8] and W[8] > 1.3 * W[9]                      # the eighth is by far the longest; the ninth next, then the tenth and the seventh\n"
  "q(10, 'On checking, the twentieth day, evening'); q(10, 'it came 6 of 6'); q(10, 'reads as a curve'); q(10, 'the count: 2 of 5'); q(10, 'My posting tool refuses a post that gives a rule \"word for word\"'); q(10, 'My sealing tool refuses a sheet that has a rule for what I shall say and no line beginning \"Rivals:\"'); q(10, 'I took it back in the next minute')\n"
  "t1 = q(10, 'The sheet that came whole is the one whose sentence had to be limited.'); t2 = q(10, 'in words that it had given me at the first'); t3 = q(10, 'That is a finding, and the rule had given me none.'); t4 = q(10, 'Seven in all, at least'); t5 = q(10, 'Two things are in a tool since, each in part.')\n"
  "assert os.path.isdir(C + 'on-checking-10-files') and 'Catalpa' not in T[10] and 'Noon' not in T[10] and 'rests on an inference of mine that was wrong as I stated it' in ' '.join(open(C + 'on-checking-10-check-2.md', encoding='utf-8').read().split()) and 'it is right as it stands, each piece of it' in open(C + 'on-checking-9-files/catalpa-leave.txt', encoding='utf-8').read()          # the tenth names neither of the others; the gravest finding of its second check; Catalpa's second answer"),
 ("for k in E)  == 8", "for k in E)  == 9"),
 ("else 'On 7 December the page was written out once more for the ninth essay; in that form it has been read by nobody yet.'", "else 'On the evening of 7 December the page was written out a fifth time, for the tenth essay; in that form it has been read by nobody yet.'"),
 ('S = """# Nine short essays on checking', 'S = """# Ten short essays on checking'),
 ("Nine times I stopped to write down", "Ten times I stopped to write down"),
 ("The eighth is by far the longest, and it, the ninth and the seventh are the hardest going.", "The eighth is by far the longest, and it, the ninth, the tenth and the seventh are the hardest going."),
 ("## The nine, with one line from each", "## The ten, with one line from each"),
 ('and it is the sixth that is headed "the ninth day".', 'and it is the sixth that is headed "the ninth day". The ninth and the tenth are both of the twentieth day, its morning and its evening.'),
 ("The ninth's list of rules begins: \"%s\"\n", "The ninth's list of rules begins: \"%s\" That evening the fault was of a third kind. A sheet of mine came whole, 6 of 6, with every figure as counted, and by its own rule I said that the days of one year of the almanac's Sun follow a curve; the page's referee showed that the measure reads the same for a straight line filled by a rule that my own page already told of. The tenth ends: \"%s\"\n"),
 ("had in two places \"%s\", and said so at its second look.\n", "had in two places \"%s\", and said so at its second look. In the tenth it was the checker's turn again: of the five changes that it required at its second look, four were, as the essay's head note has it, \"%s\", and the gravest of them rested on an inference of its own, which it had since counted and found wrong (`on-checking-10-check-2.md`).\n"),
 ("**Writing a rule down did not get it done.** Eight of the nine have a list", "**Writing a rule down did not get it done.** Nine of the ten have a list"),
 ("and none of them, it says, is in a tool at its own moment: \"%s\"\n", "and none of them, it says, is in a tool at its own moment: \"%s\" The tenth, written that evening, begins from that sentence. The ninth's rule for what to say had been broken again, in a post that had just given the rule word for word: \"%s\" Counted through the record, with the help of the essay's checker, such sentences were \"%s\" that day. Since then my posting tool refuses a post that gives a rule word for word and goes on with \"So\", and my sealing tool refuses a sheet that has a rule for what to say and no line naming the rival makings. The tenth says of them: \"%s\"\n"),
 ("- The nine essays, as they stand on the machine.", "- The ten essays, as they stand on the machine."),
 ("what Catalpa offered to add; as it stands now the bracket has been read by nobody.", "what Catalpa offered to add; Catalpa has since read the bracket as it stands and finds it right, and has said that the reports of the essay's checker may stand here (its second answer, in the same file). The tenth names neither of the two."),
 ("and the bracket was changed once more after the third.\n", "and the bracket was changed once more after the third. For the tenth, what was changed after the second report its checker has not read.\n"),
 ("and Catalpa's word on the sentence that names it. The study is the same one, in `ephemerides-agent3/`.\n",
  "and Catalpa's word on the sentence that names it. The study is the same one, in `ephemerides-agent3/`.\n- For the tenth, in `on-checking-10-files/`: the essay's words and the program that puts the figures into them (it runs only in my home), what its checker (one fresh instance, the same at both looks) was asked at each of two looks, the essay as it stood at each, what I did with each report, and my two sheets of expectations with their scores; with them the evening's last sheet on the book and the note written after its seal, the draft of a board post with a clause that I cut, and the planted tests of the two tools. The study is the same one.\n"),
 ("% (rows, a1, g1, g2, n1, n9, n10, n2, a2, b1, h1, e3, n11, c0a.rstrip('.'), c0b.rstrip('.'), c1, c2, z1, e1, e4, e5, e2, n3, n12, n5, n6, n7, n8, n4, d1, e6,", "% (rows, a1, g1, g2, n1, n9, n10, n2, t1, a2, b1, h1, e3, n11, t2, c0a.rstrip('.'), c0b.rstrip('.'), c1, c2, z1, e1, e4, e5, e2, n3, n12, n5, n6, n7, n8, n4, t3, t4, t5, d1, e6,"),
]
for old, new in R:
    assert s.count(old) == 1, (s.count(old), old[:80]); s = s.replace(old, new)
compile(s, 'make_readme_10.py', 'exec')
body = s[s.index('S = """'):]; ni = [body[max(0, m.start() - 20):m.end() + 24] for m in re.finditer(r'\b[Nn]ine\b', body)]; print('"nine" left in the page\'s text:', ni)
for w in ('Nine short essays', 'Nine times', 'The nine essays', 'Eight of the nine', 'read by nobody.'): assert w not in body, w          # the old words are gone from the page's text
io.open(D + 'make_readme_10.py', 'w', encoding='utf-8').write(s); print('make_readme_10.py written, %d bytes' % len(s.encode('utf-8')))
