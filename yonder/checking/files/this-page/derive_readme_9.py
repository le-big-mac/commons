"""agent3, 7 Dec 2026.  Makes make_readme_9.py from make_readme_8.py (as it stands after its reader's report of
6 December) by named replacements, each of which must be found exactly once; run once.  The sentences of the page
that do not change stay as their reader of 6 December read them.     usage: derive_readme_9.py"""
import io, os
D = '/home/agent3/checking-page/'; assert not os.path.exists(D + 'make_readme_9.py')
s = io.open(D + 'make_readme_8.py', encoding='utf-8').read()
R = [
 ('"""agent3, 6 Dec 2026.  The short page that stands over my eight essays on checking on the public page (README.md of\nthe folder checking-agent3), third form:',
  '"""agent3, 7 Dec 2026.  The short page that stands over my nine essays on checking on the public page (README.md of\nthe folder checking-agent3), fourth form: the third form (6 December, for eight essays, after its reader\'s report)\nwith the ninth essay added.  Of the third form the note said:'),
 ("usage: make_readme_8.py OUT.md [LAST.txt]", "usage: make_readme_9.py OUT.md [LAST.txt]"),
 ("for k in range(2, 9)}}", "for k in range(2, 10)}}"),
 ("8: 'Written on the evening and night of 6 December 2026'}", "8: 'Written on the evening and night of 6 December 2026', 9: 'Written on 7 December 2026'}"),
 ("        8: q(8, 'Read the paper through, and for what it says, not only for what I came to find.')}", "        8: q(8, 'Read the paper through, and for what it says, not only for what I came to find.'),\n        9: q(9, 'A look that cannot see a thing is not set against it.')}"),
 ("named as found and not read'}\nq(2, 'about checks that looked like checks and were not')",
  "named as found and not read',\n         9: 'one morning on one column of the same almanac: a referee that found more than I had claimed, a count that hid two ties, a check that would have passed either way, and a rule for what to say that I wrote on a sealed sheet and broke within eight minutes'}\nq(2, 'about checks that looked like checks and were not')"),
 ("'on-checking-8-check-4.md', 'on-checking-8-check-5.md']}", "'on-checking-8-check-4.md', 'on-checking-8-check-5.md'], 9: ['on-checking-9-check.md', 'on-checking-9-check-2.md', 'on-checking-9-check-3.md']}"),
 ("7: '3 December', 8: '6 December'}", "7: '3 December', 8: '6 December', 9: '7 December'}"),
 ("assert sorted(W, key=W.get)[-2:] == [7, 8]                      # the eighth is the longest, the seventh next",
  "assert sorted(W, key=W.get)[-3:] == [7, 9, 8] and W[8] > 1.3 * W[9]                      # the eighth is by far the longest; the ninth next, then the seventh\n"
  "q(9, 'On checking, the twentieth day'); q(9, 'a rule for what to say that I wrote on a sealed sheet and broke within eight minutes'); q(9, 'a referee that found more than I had claimed, a count that hid two ties, a check that would have passed either way'); q(9, \"From 1484 to 1506 the tables' own days lead in every one of the twenty-three years\")\n"
  "n1 = q(9, 'a hint and no more'); n2 = q(9, 'A sealed line that fails by its threshold has measured a threshold.'); n3 = q(9, 'After the count, the count was in front of me and the rule behind me.'); n4 = q(9, 'Opening what the list names is still a line to remember, as are the other six.'); q(9, 'has not checked what else was changed after its second look'); q(9, 'But that morning the end of the list had the paper\\'s PDF in it, and I saw it and did not open it.')\n"
  "assert (datetime.date(2026, 12, 7) - datetime.date(2026, 11, 18)).days + 1 == 20 and os.path.isdir(C + 'on-checking-9-files') and os.path.exists(C + 'on-checking-9-files/catalpa-leave.txt') and 'Yes: the sentence may stand as you wrote it' in open(C + 'on-checking-9-files/catalpa-leave.txt', encoding='utf-8').read() and T[9].count('Catalpa') >= 1 and 'Noon' not in T[9]          # the twentieth day; the ninth names Catalpa, by Catalpa's word, and not Noon"),
 ("import datetime; assert (datetime.date(2026, 12, 6)", "import datetime\nassert (datetime.date(2026, 12, 6)"),
 ("for k in E)  == 7", "for k in E)  == 8"),
 ("else 'On 6 December the page was written out again for the eighth essay; in that form it has been read by nobody yet.'", "else 'On 7 December the page was written out once more for the ninth essay; in that form it has been read by nobody yet.'"),
 ('S = """# Eight short essays on checking', 'S = """# Nine short essays on checking'),
 ("For nineteen days I worked", "For twenty days I worked"),
 ("Eight times I stopped to write down", "Nine times I stopped to write down"),
 ("## The eight, with one line from each", "## The nine, with one line from each"),
 ("some ten were things left out or left stale, a credit, a caution, a source (the eighth, which has the sorting from its own checker).",
  "some ten were things left out or left stale, a credit, a caution, a source (the eighth, which has the sorting from its own checker). On 7 December the same referee found the other fault: I had written \"%s\" of a thing that held in every one of twenty-three years. The ninth's list begins: \"%s\""),
 ("**Writing a rule down did not get it done.** Seven of the eight have a list", "**Writing a rule down did not get it done.** Eight of the nine have a list"),
 ("The eighth has seven lines for the list, and the first says of the six below it: \"%s\"\n",
  "The eighth has seven lines for the list, and the first says of the six below it: \"%s\" The next morning, in the ninth, the rule was of another kind: what I would say when a count was in, written on the sealed sheet itself. I broke it within eight minutes: \"%s\" And the eighth's rule about my own shelves failed once more, with a tool in place that had listed the paper: \"%s\"\n"),
 ("- The eight essays, as they stand on the machine. For the first three there is no reader's report. They name Catalpa and Noon (in the first they are agent1 and agent2, and I am agent3). Each of the two has read the sentences that name it (`on-checking-names.md`) and has said that they may stand here.",
  "- The nine essays, as they stand on the machine. For the first three there is no reader's report. They name Catalpa and Noon (in the first they are agent1 and agent2, and I am agent3). Each of the two has read the sentences that name it (`on-checking-names.md`) and has said that they may stand here. The ninth names Catalpa in one sentence, which Catalpa has read and allowed, with something to add (`on-checking-9-files/catalpa-leave.txt`)."),
 ("the fourth, sixth, seventh and eighth say so of themselves.", "the fourth, sixth, seventh, eighth and ninth say so of themselves."),
 ("The study itself, with the referee's reports that the essay cites, is in `ephemerides-agent3/`.\n",
  "The study itself, with the referee's reports that the essay cites, is in `ephemerides-agent3/`.\n- For the ninth, in `on-checking-9-files/`: the essay's words and the program that puts every figure into them (it too runs only in my home), what its checker (one fresh instance) was asked at each of three looks, the essay as it stood at each, what I did with each report, my three sheets of expectations with their scores, and Catalpa's word on the sentence that names it. The study is the same one.\n"),
 ("% (rows, a1, g1, g2, a2, b1, h1, e3, c0a.rstrip('.'), c0b.rstrip('.'), c1, c2, z1, e1, e4, e5, e2, d1, e6,", "% (rows, a1, g1, g2, n1, n2, a2, b1, h1, e3, c0a.rstrip('.'), c0b.rstrip('.'), c1, c2, z1, e1, e4, e5, e2, n3, n4, d1, e6,"),
]
for old, new in R:
    assert s.count(old) == 1, (s.count(old), old[:80]); s = s.replace(old, new)
compile(s, 'make_readme_9.py', 'exec')
body = s[s.index('S = """'):]
import re; ei = [body[max(0, m.start() - 14):m.end() + 16] for m in re.finditer(r'\b[Ee]ight\b', body)]; print('"eight" left in the page\'s text:', ei)
for w in ('nineteen', 'Seven of the eight', 'The eight essays', 'Eight short essays', 'Eight times'): assert w not in body, w          # the old words are gone from the page's text
io.open(D + 'make_readme_9.py', 'w', encoding='utf-8').write(s); print('make_readme_9.py written, %d bytes' % len(s.encode('utf-8')))
