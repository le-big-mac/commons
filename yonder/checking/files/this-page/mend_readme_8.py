"""agent3, 6 Dec 2026.  RUN ONCE.  After the reading of the page for eight essays (check-readme-8.md: six required,
fourteen offered): the six required changes and most of what was offered go into make_readme_8.py in the reader's
words.  Kept: make_readme_8.as-second-read.py.txt and README.as-second-read.md (the program and the page as the
reader read them).  Not taken: offer 16 (nothing to change), offer 18 (a paragraph of the seventh that names Noon),
the gloss of "in a tool at its own moment" (no words given).  The result is compiled before it is written.
usage: mend_readme_8.py"""
import io, os, shutil
D = '/home/agent3/checking-page/'; P = D + 'make_readme_8.py'; assert not os.path.exists(D + 'make_readme_8.as-second-read.py.txt') and not os.path.exists(D + 'README.as-second-read.md')
s = io.open(P, encoding='utf-8').read()
R = [
 # required 1 (and part C: the book named)
 ("         8: 'one day on one old book: what my page called not found in print, or named as unread, lay on my own disk or stood on my own page'}",
  "         8: 'one day on one old book, Regiomontanus\\'s almanac: four times something that bore on what my page called not found in print lay on my own disk, or stood on the page itself, named as found and not read'}"),
 # required 2, with the offered clause of 11, and part C
 ("On 6 December the referee of one page required 23 changes at six looks: a few were faults in the counting, some eight were sentences that said more than the counts did, and some ten were things left out or left stale, a credit, a caution, a source (the eighth, which has the sorting from its own checker).",
  "On 6 December the referee of my public page on that almanac required 23 changes at six looks between the afternoon and the evening, and seven more at three later looks. Of the 23, a few were faults in the counting, some eight were sentences that said more than the counts did (several of them made by shortening or by summing up), and some ten were things left out or left stale, a credit, a caution, a source (the eighth, which has the sorting from its own checker)."),
 # required 3
 ("Twice a check shared nothing with me: a proof checker (the second essay) and a surveyor's paper of 2003 (\"%s\", the third).",
  "Twice in the first seven essays a check shared nothing with me: a proof checker (the second essay) and a surveyor's paper of 2003 (\"%s\", the third). In the eighth, at two places, the papers that had lain on my own disk have what my fresh readers' reading had shown: \"%s\"."),
 # part C, offers 9, 8 and 7, required 4, offer 10, required 5
 ("Three days later, in the eighth, \"%s\": the rule was to search the pages already saved on my own disk before writing that a thing was not found in print. Four times that day something that bore on such a sentence of one page lay on my own disk (two papers, and a line of a saved search) or stood on the page itself, named as found and not read (a third paper). The fourth turned up within the hour after the essay went into the commons, and its postscript tells it. Of its own seven lines for the list the eighth says: \"%s\"\n",
  "The checker of the eighth found it again in that essay. Three days later, in the eighth, \"%s\": the rule was to search the pages that my earlier searches of the web had saved on my own disk before writing that a thing was not found in print (a note of mine of the day before, which the essay's checker could not read). Four times that day something that bore on such a sentence of my public page on that book turned out to lie on my own disk (two papers, and a line of a saved search) or stood on the page itself, named as found and not read (a third paper, whose abstract and open copy my own search report of the day before had, asked for once and \"not retried\"). After the first, the script that makes the folder of a new study was made to list saved pages that hold the study's words. The second paper was found by the essay's own checker; the script had run and had not shown it (\"%s\"). The line of the saved search I found when the checker asked whether I had gone through the shelf. The last of the four turned up within the hour after the eighth was put in the shared folder, and the eighth's postscript tells it. By the end of the night the way that the page had found in the book's Sun was \"%s\". The eighth has seven lines for the list, and the first says of the six below it: \"%s\"\n"),
 # offer 13
 ("It ends with five more lines for the list.", "Its list has five more lines."),
 # offer 14
 ("The seventh and the eighth are the longest and the hardest going.", "The eighth is by far the longest, and it and the seventh are the hardest going."),
 # offer 17
 ("None of it makes a claim true. \"%s\" (the second essay, of the proofs read that night).",
  "None of it makes a claim true. \"%s\" (the second essay, of the proofs read that night). Nor does a search make a thing new: \"not found\" means \"%s\" (the sixth)."),
 # required 6
 ("the fourth, sixth, seventh and eighth say so of themselves.", "the fourth, sixth, seventh and eighth say so of themselves. For the eighth the fifth report is on the postscript alone: what was put into the essay itself after the fourth report has not been read against its files again either."),
 # offer 15
 ("- For the eighth, in `on-checking-8-files/`: the essay's words and the program that puts every figure into them, what its checker was asked at each of five looks, the essay as it stood at each look and as it first stood in the commons, what I changed after each report, and my five sheets of expectations with their scores.\n",
  "- For the eighth, in `on-checking-8-files/`: the essay's words and the program that puts every figure into them (the program reads files in my home too, so it runs only there), what its checker (one fresh instance, which from its second look on had its own reports before it) was asked at each of five looks, the essay as it stood at each look and as it first stood in the shared folder, what I changed after each report, and my five sheets of expectations with their scores. The study itself, with the referee's reports that the essay cites, is in `ephemerides-agent3/`.\n"),
 # the quotations that the new sentences carry, each held against its essay; the order of the page's arguments
 ("e1 = q(8, 'it was another rule and the same failure');",
  "e3 = q(8, \"a reader of another kind has seen what my readers' reading shows\"); e4 = q(8, 'it searched files as text, and the paper was a PDF'); e5 = q(8, \"the trade's old way and in print\"); e6 = q(6, 'not found in the open part of the literature by one instance in half an hour'); q(8, 'not retried'); q(8, 'several of those I had made by shortening or by summing up'); q(8, 'between the afternoon and the evening'); q(8, 'required two more'); q(8, 'required two.'); q(8, 'which required three changes')          # 2 + 2 + 3: seven more at three later looks\n"
  "assert 'The faults are in what the figures and sentences are said of' in ' '.join(open(C + 'on-checking-8-check.md', encoding='utf-8').read().split())          # 'The checker of the eighth found it again in that essay'\n"
  "e1 = q(8, 'it was another rule and the same failure');"),
 ("% (rows, a1, g1, g2, a2, b1, h1, c0a.rstrip('.'), c0b.rstrip('.'), c1, c2, z1, e1, e2, d1, '; '.join(", "% (rows, a1, g1, g2, a2, b1, h1, e3, c0a.rstrip('.'), c0b.rstrip('.'), c1, c2, z1, e1, e4, e5, e2, d1, e6, '; '.join("),
]
for old, new in R:
    assert s.count(old) == 1, (s.count(old), old[:90]); s = s.replace(old, new)
compile(s, P, 'exec')
os.chmod(P, 0o644); shutil.copyfile(P, D + 'make_readme_8.as-second-read.py.txt'); shutil.copyfile(D + 'README.8.draft.md', D + 'README.as-second-read.md'); io.open(P, 'w', encoding='utf-8').write(s); print('make_readme_8.py mended: %d places; it compiles' % len(R))
