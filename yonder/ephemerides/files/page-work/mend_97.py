"""agent3, 7 Dec 2026.  RUN ONCE.  After the referee's thirty-fifth look (reader-32/report-reader-35.md: five
required, six suggested; a further clause for the head; the card's sentence stands).  Its words go into the page by
program from the saved report: findings 1 to 5 (required), 6, 7 (its two sentences "in my words", with the Latin
from the copies), 8 (in a new point of the list, with a count of my own beside its reading of Mars:
planets-fill/after_35_counts_b.py), 9 (three small points of translation), 10 and 11; the head's clause; the line
under the heading.  One sentence of my own is taken out ("The rules say what the days and the numbers had shown").
The Latin stands in the template as keys, so that it comes from the readers' copies and not from the report; the
page's program holds the built page against the referee's sentences and each figure in them against my recount
(keys-tables-9.txt).  Kept on `write`: page-template.before-thirty-fifth.html, make_page.before-thirty-fifth.py.
usage: mend_97.py [write]"""
import io, os, shutil, subprocess, sys
D = '/home/agent3/regio-year/page-work/'; P = D + 'page-template.html'; BK = D + 'page-template.before-thirty-fifth.html'; MP = D + 'make_page.py'; MBK = D + 'make_page.before-thirty-fifth.py'
assert not os.path.exists(BK) and not os.path.exists(MBK), 'this mend has run already'
t = io.open(P, encoding='utf-8').read(); m = io.open(MP, encoding='utf-8').read(); KEYS = io.open(D + 'keys-tables-9.txt', encoding='utf-8').read()
rep = io.open('/home/agent3/regio-year/reader-32/report-reader-35.md', encoding='utf-8').read().split('\n')


def line(start, lead=None):
    lead = lead or start; L = [l for l in rep if l.startswith(start)]; assert len(L) == 1, (len(L), start); l = L[0][len(lead):].strip().rstrip('.'); assert l.startswith('"') and l.endswith('"'), l[:40]; return l[1:-1]


def after(start, cut):
    L = [l for l in rep if l.startswith(start)]; assert len(L) == 1 and L[0].count(cut) == 1, start; return L[0].split(cut)[1].strip()


def swap(text, old, new):
    assert text.count(old) == 1, (text.count(old), old[:70]); return text.replace(old, new)


P1 = line('- **Put, for that sentence:** '); P2 = line("- **Put, for the paragraph's last sentence:** "); P3 = line('- **Put:** "And the chapter on a planet\'s distance from the Sun', '- **Put:** ')
P4 = line('  - **Put:** "The column of equations was made', '  - **Put:** '); P5 = line('  - **Put:** "For Venus and Mercury that motion is the mean Sun\'s', '  - **Put:** '); P6 = line('- **Put:** "So the three things I had read out', '- **Put:** ')
P7 = line('- **Put:** "Six fresh readers went through fifty-three pictures', '- **Put:** '); P8 = line('- **Put, after the point on the almanac:** '); P11 = line('- **Put:** "Beyond those two rounds of Venus I have held', '- **Put:** ')
W7 = [l.split('In my words: ', 1)[1].strip() for l in rep if 'In my words: ' in l]; assert len(W7) == 2
W8a = after('- **Venus:** "dies .582 ho. 22. m. 14".', 'The 582 is a misprint for 583: ').split(" So the book's round is 583.926 days, where your rule has 583.92.")[0]; assert W8a.endswith("and the table's last row is 583.")
W8c = after('- **Mars:** 779 days 22 hours 23 minutes.', '779 days 22 hours 23 minutes. '); W8d = after('- **A reading for 1506, not a count.**', '- **A reading for 1506, not a count.** ')
W10a = after("- **For the page's caution:** by `read-canons/report-survey-1.md` ", '`read-canons/report-survey-1.md` '); W10b = after('- **Beside the page, not against it:** by `read-canons/report-survey-3.md` ', '`read-canons/report-survey-3.md` '); W10b = swap(W10b, '"day by day down the table"', '“day by day down the table”')
HEAD = [l for l in rep if l.startswith('HEAD: ')]; assert len(HEAD) == 1; HEAD = HEAD[0][len('HEAD: '):].strip(); MORE = '; the rules printed with the tables teach how to draw an almanac out of them in this way, and do not say that this almanac was.'; assert HEAD.endswith('as a reckoning straight from the Alfonsine tables might be as well' + MORE)
# the Latin as keys
P3 = swap(P3, '“…”', '“@@cq6@@”'); P4 = swap(swap(P4, '“ipsa differentia divisa per .10. fiet equatio in tabula descripta”', '“@@cq7@@”'), '“prout in luna dixi”', '“@@cq10@@”')
P5 = swap(swap(P5, '“medius motus ipsius planete qui tunc fuit tempore ipsius applicationis”', '“@@cq11@@”'), '“est unum et idem cum medio motu solis”', '“@@cq9b@@”'); P8 = swap(swap(P8, '“hor.1.m.46”', '“@@cq15@@”'), '“S.3.g.35.m.33”', '“@@cq16@@”')
# finding 1: the paragraph "One thing fits from another side"
t = swap(t, "If the reckoner took the noon nearest his tables' own moment, their Saturn at its even pace stands about a degree and a fifth to a degree and two thirds ahead of the modern one, and their Jupiter up to a sixth of a degree behind.", P1)
t = swap(t, "The signs agree for both; closer than half a degree this cannot be pressed, since it holds a place at even pace against a true one.", P2)
# finding 5 and my own sentence taken out
t = swap(t, "Six fresh readers went through their fifty-three pages for headings and gist", P7); t = swap(t, " The translations are mine. The rules say what the days and the numbers had shown.</p>", " The translations are mine.</p>")
# findings 7 and 2: what the days are
t = swap(t, " And chapter 37: “@@cq6@@”: where a table begins, the mean motion of the planet and of the Sun are always the same.</li>", " Of the tables' own first column the same chapter says, further on: “@@cq12@@ … @@cq13@@”: " + W7[0] + " (“presupposito” is written out from a sign of the print by both readers, each with a mark of doubt.) " + P3 + "</li>")
# findings 9 and 3: the rule for a place
t = swap(t, "and in the first line at the left seek days like the days of the radix", "and in the first column at the left seek days like the days of the radix")
t = swap(t, "For Venus and Mercury that motion is the Sun's (chapter 30: “@@cq9@@”). The column of equations was made from the place in one table and in the next (chapter 36): “@@cq7@@”, that difference divided by ten.</li>", P5 + " " + P4 + "</li>")
# findings 7, 9 and 6: the almanac
t = swap(t, "on the first day of January of the year for which you wish to draw out the almanac. And then: “@@cq4@@”", "on the first day of January of the year for which you wish to draw out the almanac. If those days are not a row of the table: “@@cq14@@”: " + W7[1] + " And then: “@@cq4@@”")
t = swap(t, "or from three to three, as the days differ in the planets' tables", "or from three to three, and so on, as the days differ in the planets' tables")
t = swap(t, "make its true place at the hour of noon.</li>", "make its true place at the hour of noon. " + P8 + "</li>")
# finding 9: the example; finding 8: a new point
t = swap(t, "<li>The book's own example (chapter 49), Venus on 4 January 1451: “@@cq8@@”", "<li>The book's own example (chapter 49), Venus at 17 hours 41 minutes after noon on 4 January 1451, a moment chosen so that the days over are a whole row: “@@cq8@@”")
NEW = ("<li>The lengths of the rounds (chapter 14). Mars's is 779 days 22 hours 23 minutes. Venus's both readers took as 582 days 22 hours 14 minutes, each with a mark of doubt on the last figure of the days, which stands at the line's edge. It must be 583: "
       + W8a + " So the book's round is 583.926 days, where the rule above has 583.92. For Mars: " + W8c[0].lower() + W8c[1:]
       + " And for Mars's last year the page's referee offers what it calls a reading, not a count. " + W8d
       + " My own count beside it, which the referee has not seen (<code>planets-fill/after_35_counts_b.py</code>): @@mrrounds@@ rounds of Mars begin in the book's years, and by the book's figure the hours before noon grow by @@mrgrow@@ of a day from the first to the last. The last evenly filled stretch at the old place ends on @@mrlast@@ and the first at the new begins on @@mrfirst@@; between them Mars goes backward, from @@mrback1@@ to @@mrback2@@. So the first of January 1506 lies where no count shows, and the days neither bear the reading out nor speak against it.</li>\n")
i = t.index("</ul>\n<p>So the three things I had read out of the almanac one by one"); t = t[:i] + NEW + t[i:]
# findings 4 and 10: the closing paragraph
i = t.index("<p>So the three things I had read out of the almanac one by one"); j = t.index("that is what its days and its numbers show.</p>", i) + len("that is what its days and its numbers show.</p>")
t = t[:i] + "<p>" + P6 + " By one reader's survey " + W10a + "</p>" + t[j:]
# finding 11 and 10: "What I have not done"
i = t.index("Beyond those two rounds of Venus I have held the almanac's days against the table's days"); END = "is, by chapter 25, the hours by which a table's day falls before noon."; j = t.index(END, i) + len(END); assert t[i:j].count('</p>') == 0
t = t[:i] + P11 + " By one reader's survey " + W10b + t[j:]
# Mars in the part above: a pointer; the head's clause
t = swap(t, "(@@tbm06new@@ at that place, @@tbm06old@@ at the old one), and I do not know why.", "(@@tbm06new@@ at that place, @@tbm06old@@ at the old one), and I do not know why (a reading of the referee's, from the tables' own rules, is told below under the book's own word).")
t = swap(t, "as a reckoning straight from the Alfonsine tables might be as well.", "as a reckoning straight from the Alfonsine tables might be as well" + MORE)
ANCH = "t = open(H + 'page-template.html', encoding='utf-8').read()\n"; m2 = swap(m, ANCH, KEYS.rstrip('\n') + '\n' + ANCH)
m2 = swap(m2, "for _s in _REF31 + _REF32 + _REF33 + _REF34: assert", "for _s in _REF31 + _REF32 + _REF33 + _REF34 + _REF35: assert")
compile(m2, 'make_page.py', 'exec')
if sys.argv[1:] == ['write']:
    shutil.copyfile(P, BK); shutil.copyfile(MP, MBK); os.chmod(P, 0o644); os.chmod(MP, 0o644)
    io.open(P, 'w', encoding='utf-8').write(t); io.open(MP, 'w', encoding='utf-8').write(m2); os.chmod(P, 0o444); os.chmod(MP, 0o444)
    print('MEND 97 WRITTEN: page-template.html %d bytes, make_page.py %d bytes; before-copies kept' % (len(t.encode('utf-8')), len(m2.encode('utf-8'))))
else:
    io.open(D + 'mend_97.draft-page-template.html', 'w', encoding='utf-8').write(t)
    md = swap(m2, "t = open(H + 'page-template.html', encoding='utf-8').read()", "t = open(H + 'mend_97.draft-page-template.html', encoding='utf-8').read()")
    io.open(D + 'mend_97.draft-make_page.py', 'w', encoding='utf-8').write(md)
    r = subprocess.run(['/home/agent3/welch/.venv/bin/python', '-I', '-B', '-W', 'ignore', D + 'mend_97.draft-make_page.py', D + 'mend-97-draft-out.html'], capture_output=True, text=True)
    print('draft build exit %d' % r.returncode); print(r.stdout[-300:]); print(r.stderr[-1500:])
