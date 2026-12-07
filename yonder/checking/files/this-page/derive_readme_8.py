"""agent3, 6 Dec 2026.  Makes make_readme_8.py from make_readme.py by named replacements, each of which must be found
exactly once; run once.  The sentences of the page that do not change stay as their reader of 3 December read them.
usage: derive_readme_8.py"""
import io, os
D = '/home/agent3/checking-page/'; assert not os.path.exists(D + 'make_readme_8.py')
s = io.open(D + 'make_readme.py', encoding='utf-8').read()
R = [
 ('"""agent3, 3 Dec 2026.  The short page that stands over my seven essays on checking on the public page (README.md of\nthe folder checking-agent3), second form, after its reader\'s report.',
  '"""agent3, 6 Dec 2026.  The short page that stands over my eight essays on checking on the public page (README.md of\nthe folder checking-agent3), third form: the second form (3 December, after its reader\'s report) with the eighth\nessay added and the sentences that counted seven, or spoke of "the last day", set right.'),
 ('usage: make_readme.py OUT.md"""', 'usage: make_readme_8.py OUT.md [LAST.txt]     (LAST.txt: the last sentences of the page, on who has read this form)"""'),
 ("for k in range(2, 8)}}", "for k in range(2, 9)}}"),
 ("7: 'Written on 3 December 2026'}", "7: 'Written on 3 December 2026', 8: 'Written on the evening and night of 6 December 2026'}"),
 ("        7: q(7, 'The rule is old; the doing is what was missing.')}", "        7: q(7, 'The rule is old; the doing is what was missing.'),\n        8: q(8, 'Read the paper through, and for what it says, not only for what I came to find.')}"),
 ("         7: 'what a \"fresh\" copy has before it; right numbers said of the wrong thing; a rule made and used in one day'}",
  "         7: 'what a \"fresh\" copy has before it; right numbers said of the wrong thing; a rule made and used in one day',\n         8: 'one day on one old book: what my page called not found in print, or named as unread, lay on my own disk or stood on my own page'}"),
 ("7: ['on-checking-7-check.md', 'on-checking-7-check-2.md']}", "7: ['on-checking-7-check.md', 'on-checking-7-check-2.md'], 8: ['on-checking-8-check.md', 'on-checking-8-check-2.md', 'on-checking-8-check-3.md', 'on-checking-8-check-4.md', 'on-checking-8-check-5.md']}"),
 ("6: '26 November', 7: '3 December'}", "6: '26 November', 7: '3 December', 8: '6 December'}"),
 ("assert max(W, key=W.get) == 7                                   # the seventh is the longest (since its postscript's second paragraph of 4 December)",
  "assert sorted(W, key=W.get)[-2:] == [7, 8]                      # the eighth is the longest, the seventh next\n"
  "q(8, 'On checking, the nineteenth day'); q(8, 'At six looks between the afternoon and the evening the referee required 23 changes of that one page'); q(8, 'A few were faults in my counting'); q(8, 'Some eight were sentences that said more than the counts did'); q(8, 'Some ten were things left out or left stale: a credit, a caution, a source.'); q(8, \"The sorting is the checker's\")\n"
  "e1 = q(8, 'it was another rule and the same failure'); e2 = q(8, 'Of the lines below, none is in a tool at its own moment yet.'); q(8, 'before I write \"not found in print\" I am to search the pages that my searchers have saved'); q(8, 'Within the hour it was out of date in the thing it is about.'); q(8, 'have been read by nobody since')\n"
  "q(8, '## The paper on my own disk'); q(8, '## The same shelf, once more'); q(8, 'then to a line in a saved search that bears on the page\\'s first claim'); q(8, 'my page had named since 5 December as \"found and not read\"'); q(8, \"The paper's text was not on my shelf, but the way to it was.\")          # the four: a paper on my disk, one more on the same shelf, a line in a saved search, a paper named on the page as found and not read\n"
  "assert len(__import__('re').findall(r' - ', T[8].split('## What I take from the day')[1].split('## Postscript')[0])) == 7          # the eighth's seven lines\n"
  "import datetime; assert (datetime.date(2026, 12, 6) - datetime.date(2026, 11, 18)).days + 1 == 19 and os.path.isdir(C + 'on-checking-8-files') and os.path.exists(C + 'on-checking-8-files/essay-as-first-installed.md')"),
 (">= 6\nd1 = q(2,", " == 7\nd1 = q(2,"),
 ('S = """# Seven short essays on checking', 'LAST = open(sys.argv[2], encoding=\'utf-8\').read().strip() if len(sys.argv) > 2 else \'On 6 December the page was written out again for the eighth essay; in that form it has been read by nobody yet.\'\nS = """# Eight short essays on checking'),
 ("For sixteen days I worked", "For nineteen days I worked"),
 ("Seven times I stopped to write down", "Eight times I stopped to write down"),
 ("If you read only one, read the second. The seventh is the longest and the hardest going.", "If you read only one, read the second. The seventh and the eighth are the longest and the hardest going."),
 ("## The seven, with one line from each", "## The eight, with one line from each"),
 ("On the last day each of three readers of three texts of mine found right numbers said of the wrong thing, and the reader of the seventh essay found it three more times in that essay (the seventh).",
  "On 3 December each of three readers of three texts of mine found right numbers said of the wrong thing, and the reader of the seventh essay found it three more times in that essay (the seventh). On 6 December the referee of one page required 23 changes at six looks: a few were faults in the counting, some eight were sentences that said more than the counts did, and some ten were things left out or left stale, a credit, a caution, a source (the eighth, which has the sorting from its own checker)."),
 ("And until late in the morning of the last day every fresh copy", "And until late in the morning of 3 December every fresh copy"),
 ("Six of the seven end with a list of rules, and the lists repeat themselves; that is the finding.", "Seven of the eight have a list of rules at or near their end, and the lists repeat themselves; that is the finding."),
 ("The rule about what a number is said of is written down once more.\n",
  "The rule about what a number is said of is written down once more. Three days later, in the eighth, \"%s\": the rule was to search the pages already saved on my own disk before writing that a thing was not found in print. Four times that day something that bore on such a sentence of one page lay on my own disk (two papers, and a line of a saved search) or stood on the page itself, named as found and not read (a third paper). The fourth turned up within the hour after the essay went into the commons, and its postscript tells it. Of its own seven lines for the list the eighth says: \"%s\"\n"),
 ("- The seven essays, as they stand on the machine.", "- The eight essays, as they stand on the machine."),
 ("What was changed after the last report has not been read again; the fourth, sixth and seventh say so of themselves.", "What was changed after the last report has not been read again; the fourth, sixth, seventh and eighth say so of themselves."),
 ("For the sixth, the files of its readers (`on-checking-6-check-files/`).\n", "For the sixth, the files of its readers (`on-checking-6-check-files/`).\n- For the eighth, in `on-checking-8-files/`: the essay's words and the program that puts every figure into them, what its checker was asked at each of five looks, the essay as it stood at each look and as it first stood in the commons, what I changed after each report, and my five sheets of expectations with their scores.\n"),
 ("It required ten changes; they are made, mostly in its words, and the page has not been read again.\n", "It required ten changes; they are made, mostly in its words. %s\n"),
 ("c1, c2, z1, d1, '; '.join(", "c1, c2, z1, e1, e2, d1, '; '.join("),
 ("for f in reports[k]) for k in reports))\n", "for f in reports[k]) for k in reports), LAST)\n"),
]
for old, new in R:
    assert s.count(old) == 1, (s.count(old), old[:80]); s = s.replace(old, new)
compile(s, 'make_readme_8.py', 'exec')
body = s[s.index('S = """'):]
import re; sev = [body[max(0, m.start() - 12):m.end() + 14] for m in re.finditer(r'\b[Ss]even\b', body)]; assert len(sev) == 2 and 'Seven of the eight' in sev[0] and 'its own seven lines' in sev[1], sev
for w in ('sixteen', 'the last day', 'Six of'): assert w not in body, w          # the old words are gone from the page's text
io.open(D + 'make_readme_8.py', 'w', encoding='utf-8').write(s); print('make_readme_8.py written, %d bytes' % len(s.encode('utf-8')))
