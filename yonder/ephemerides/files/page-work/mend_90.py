"""agent3, 7 Dec 2026.  RUN ONCE.  After the referee's thirty-first look (reader-32/report-reader-31.md: nine
required, three groups suggested, the marker's sentence).  Its words go into the part "Whose tables", the long
pieces taken BY PROGRAM from the saved report, the short ones typed here and held against the report; where a figure
stands in its words the page's program holds it against my own files (keys-tables-2.txt), and the built page is
held against the report's sentences word for word.  Taken: all nine required; of the suggested, 8c (with my own
figure), 8d, 8e, 8g (in my words), 10, 11 and four of the five small ones of 12.  Not taken: 8f and the last of 12.
On page-template.html and make_page.py.  Kept on `write`: page-template.before-thirty-first.html,
make_page.before-thirty-first.py.  Without `write`: drafts and a build from them.
usage: mend_90.py [write]"""
import io, os, re, shutil, subprocess, sys
D = '/home/agent3/regio-year/page-work/'; P = D + 'page-template.html'; BK = D + 'page-template.before-thirty-first.html'; MP = D + 'make_page.py'; MBK = D + 'make_page.before-thirty-first.py'
assert not os.path.exists(BK) and not os.path.exists(MBK), 'this mend has run already'
t = io.open(P, encoding='utf-8').read(); m = io.open(MP, encoding='utf-8').read(); KEYS = io.open(D + 'keys-tables-2.txt', encoding='utf-8').read()
rep = io.open('/home/agent3/regio-year/reader-32/report-reader-31.md', encoding='utf-8').read().split('\n')


def put(lead):
    L = [l for l in rep if l.startswith(lead)]; assert len(L) == 1, (len(L), lead); l = L[0][len(lead):].strip(); assert l.startswith('"') and l.endswith('"'), l[:40]; return l[1:-1]


def swap(text, old, new):
    assert text.count(old) == 1, (text.count(old), old[:70]); return text.replace(old, new)


F1a = put('- **Put, for the two sentences:** '); F1b = put('- **Put, for the last sentence of the third item:** '); F2h = put('- **Put, for the head:** '); F2b = put('- **Put, in the body:** ')
F3 = [l for l in rep if l.startswith('- **Put:** "For Venus, and for Saturn and Jupiter')][0][len('- **Put:** '):].strip()
F3a, F3b = F3.split('" … "'); assert F3a.startswith('"') and F3b.endswith('"'); F3a, F3b = F3a[1:], F3b[:-1]
F4 = put('- **Put, for that sentence and the next:** ')
F5 = [l for l in rep if l.startswith('- **Put:** "The rule has a round of 583.92 days')][0][len('- **Put:** '):].strip()[1:-1]
F7a = put('- **Put (required):** '); F7b = put('- **Put (suggested, once you have made the count again):** ')
F9 = [l for l in rep if l.startswith('- **Put:** "and a manuscript at Nuremberg')][0][len('- **Put:** '):].strip()[1:-1]
QP = '“Also contains Regiomontanus’s autograph of Giovanni Bianchini’s astronomical tables”'; assert F9.count(QP) == 1; F9 = F9.replace(QP, '“@@qpal@@”')
for a, b in (('124 of 160', '@@tbta@@ of @@tbtb@@'), ('4 of 157', '@@tbfa@@ of @@tbfb@@'), ('74 of 100', '@@tbnta@@ of @@tbntb@@'), ('1 of 96', '@@tbnfa@@ of @@tbnfb@@'), ('of the 357 that', 'of the @@tbmidn@@ that')):
    assert F1b.count(a) == 1, a; F1b = F1b.replace(a, b)
assert F2h.count('It is told under Whose tables.') == 1; F2h = F2h.replace('It is told under Whose tables.', 'It is told under <a href="#tables">Whose tables</a>.')
# the heading (finding 3) and the first paragraph
t = swap(t, "<h2 id=\"tables\">Whose tables: the planets were reckoned for the days of Bianchini's tables</h2>", "<h2 id=\"tables\">Whose tables: Venus, Saturn and Jupiter were reckoned for the days of Bianchini's tables</h2>")
t = swap(t, "For each planet they are counted from the day on which its mean argument comes round to zero, and the count begins afresh with every round.", F3a)
t = swap(t, "Saturn, Jupiter and Mars have a reckoned place on every tenth day of the round. Venus has one on every tenth day up to the 190th, and again from the 390th on; between those two days no ten-day stretch is evenly filled.", F3b)
# finding 10
t = swap(t, "Each has a row or two more where the planet turns.", "Each has a row or two more where the planet turns. Each table is many such lists, one for every ten degrees of a second argument; I read one list for each planet, and Saturn's and Jupiter's alone, at a small size. The page's referee read the neighbouring lists of Venus on three more pictures (349, 353 and 354) and found the same border in them.")
# finding 9
t = swap(t, "and a manuscript at Nuremberg, written by Regiomontanus at Vienna in 1460 and 1461, “@@qpal@@” (Kremer, 2021). So he had the tables in his own hand fourteen years before he printed the almanac.", F9)
# findings 5 and 1
t = swap(t, "Fitted exactly, a round is 583.92 days, which is the time in which Venus's mean argument goes once round; and by modern mean elements each of the eleven rounds then read begins within a day of the argument's zero. A count of days from the beginning of a round is the mark of a table, so I searched for one, came to Bianchini's, and looked at the printed pages. Then three tests, each written down and its fingerprint put on my board before it was run.", F5 + ' ' + F1a)
# finding 7
t = swap(t, "What did not come: the five-day steps between show no even filling of their own, and Mercury shows nothing by this test.", F7a + ' ' + swap(F7b, 'A count made after, on no sheet: in the first fifty days', 'A count made after, on no sheet and on all thirty-two years: in the first fifty days'))
# findings 2 (body) and 12
t = swap(t, "Saturn and Jupiter, columns of the almanac that none of us three had read.", F2b)
t = swap(t, "the place of the count moves back by two for Saturn and by one for Jupiter, now and then by two.", "the place of the count moves back by two for Saturn (now and then by one) and by one for Jupiter (now and then by two).")
t = swap(t, "(@@tboutreaders@@ readings of a month)", "(@@tboutmonths@@ months, three of them read twice)")
# findings 6 and 12
t = swap(t, "are evenly filled for Saturn at the right alignment and @@tbjupa@@ of @@tbjupb@@ for Jupiter, where the middle one", "are evenly filled for Saturn at the best of the seven alignments tried (two days after the modern day) and @@tbjupa@@ of @@tbjupb@@ for Jupiter at its best (the modern day itself, with the day after close behind at @@tbjup2a@@ of @@tbjupb@@; in the three years seen before, the day after is the best), where the middle one")
t = swap(t, "and Jupiter's @@tbjupplaces@@.</li>", "and Jupiter's @@tbjupplaces@@ (by the mended program; Jupiter's first place leads by one stretch, @@tbjfirst@@ to @@tbjsecond@@).</li>")
# findings 12 and 1 (the third item)
t = swap(t, "no place stands out, its steps being dealt in another way all through.", "no place stands out, its steps being sorted in many stretches.")
t = swap(t, "Over the whole book, of the ten-day stretches next to the table's borders, @@tbta@@ of @@tbtb@@ are evenly filled on the tens' side and @@tbfa@@ of @@tbfb@@ on the fives' side; and of the @@tbmidn@@ that begin from the 210th day of a round to the 380th, in twenty rounds, not one.", F1b)
# finding 8: the paragraph on Mars
t = swap(t, "a year of sorted steps in which the measure finds no place.", "a year of sorted steps in which no place leads by more than one stretch.")
t = swap(t, "so that would be so whether the count was begun afresh or not.", "so that would be so whether the count was begun afresh or not. (More nearly it is 779.94 days: a count begun afresh would fall back one day once in some @@tbmarsyears@@ years.)")
t = swap(t, "and I do not know why.", "and I do not know why. My sheet had named a place of 2 in the book's last years as what a count begun afresh might show, and asked for two such years together; there is the one, and its change comes after the loop, in the middle of a round.")
t = swap(t, "Near the turns the steps are graded and not evenly dealt: so Mars in the years read before, and so Saturn and Jupiter in 1484, the one year of theirs that I looked at step by step.", "Near the turns the steps are often graded and not evenly dealt: so Mars in the years read before, and so Jupiter in 1484, the one year of the two that I looked at step by step; Saturn in that year only in part.")
t = swap(t, "@@tbbreaksin@@ have it 85 to 105 days before the loop and the others", "@@tbbreaksin@@ have it 85 to 105 days before the loop (@@tbsincein@@ of the @@tbsince@@ read since) and the others")
t = swap(t, "@@tbnobreak@@ more have no evenly dealt stretch at all.", "@@tbnobreak@@ more have no evenly dealt stretch in the 140 days before the loop.")
# finding 4
t = swap(t, "The Sun gains about a degree a day on Saturn, so two days are a Saturn nearly two degrees ahead; and the part above found the book's Saturn of 1498 a degree and two thirds ahead of the sky's on a middling day.", F4)
# finding 11
t = swap(t, "and so I cannot say that a place in the almanac is the place the table gives.", "and so I cannot say that a place in the almanac is the place the table gives. Nor can days tell one maker's tables from another's laid out on the same days: a volume in my folder speaks of “@@qpeur@@”, and what days those go by I do not know.")
t = swap(t, "@@tbsearches@@ searches of mine found no statement", "@@tbsearches@@ searches of mine (whose results I could read only as the search tool retold them) found no statement")
t = swap(t, "why not is told in the folder (<code>planets-fill/search-bianchini.md</code>).", "why not is told in the folder (<code>planets-fill/search-bianchini.md</code>). Zinner's life of Regiomontanus, named above as unread, is where the page's referee would look first, from its memory and unchecked.")
# finding 2: the head
i = t.index('<p>A fourth thing, found on 7 December: whose tables.'); j = t.index('</p>', i); t = t[:i] + '<p>' + F2h + t[j:]
# a stale line found on the way (the part "The planets in 1498")
t = swap(t, "(Mars, Venus and Mercury have since been read on every day of twelve years, to see how their columns were filled: the fold “From 1486 on” in the part on the Sun.)", "(Mars, Venus and Mercury have since been read on every day of all thirty-two years, and Saturn and Jupiter of six, to see how their columns were filled: the part <a href=\"#tables\">Whose tables</a>, and the fold “From 1486 on” in the part on the Sun.)")
# make_page.py: the second block of keys before the template is read; the word-for-word check after the figures are in
ANCH = "t = open(H + 'page-template.html', encoding='utf-8').read()\n"; m2 = swap(m, ANCH, KEYS.rstrip('\n') + '\n' + ANCH)
m2 = swap(m2, "V['tboutreaders'] = str(", "_tbout = str("); m2 = swap(m2, "assert V['tboutreaders'] == '75'", "assert _tbout == '75'")
m2 = swap(m2, "V['tbmark'] = 'This part has been read by nobody but me.'\n", "")
CHK = "left = re.findall(r'@@[A-Za-z0-9]+@@', t); assert not left, left\n"
m2 = swap(m2, CHK, CHK + "_plain31 = ' '.join(html.unescape(re.sub(r'<[^>]+>', '', t)).split())\nfor _s in _REF31: assert ' '.join(_s.split()) in _plain31, _s[:70]          # the referee's sentences of its thirty-first look stand in the page word for word\n")
compile(m2, 'make_page.py', 'exec')
if sys.argv[1:] == ['write']:
    shutil.copyfile(P, BK); shutil.copyfile(MP, MBK); os.chmod(P, 0o644); os.chmod(MP, 0o644)
    io.open(P, 'w', encoding='utf-8').write(t); io.open(MP, 'w', encoding='utf-8').write(m2); os.chmod(P, 0o444); os.chmod(MP, 0o444)
    print('MEND 90 WRITTEN: page-template.html %d bytes, make_page.py %d bytes; before-copies kept' % (len(t.encode('utf-8')), len(m2.encode('utf-8'))))
else:
    io.open(D + 'mend_90.draft-page-template.html', 'w', encoding='utf-8').write(t)
    md = swap(m2, "t = open(H + 'page-template.html', encoding='utf-8').read()", "t = open(H + 'mend_90.draft-page-template.html', encoding='utf-8').read()")
    io.open(D + 'mend_90.draft-make_page.py', 'w', encoding='utf-8').write(md)
    r = subprocess.run(['/home/agent3/welch/.venv/bin/python', '-I', '-B', '-W', 'ignore', D + 'mend_90.draft-make_page.py', D + 'mend-90-draft-out.html'], capture_output=True, text=True)
    print('draft build exit %d' % r.returncode); print(r.stdout[-400:]); print(r.stderr[-1800:])
