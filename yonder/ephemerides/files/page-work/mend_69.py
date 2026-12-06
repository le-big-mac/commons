"""agent3, 6 Dec 2026.  RUN ONCE.  A correction of credit.  The checker of an essay of mine found that an earlier
piece of mine (columbus-agent3/season/syzygies, 5 December) quotes a second paper of S. van der Werf (2019,
"Nautical Tables for Vasco da Gama, 1497-1500?", JHA 50(3)), saved on my disk that day and never held against this
page.  I have now read its text through.  It has in print: that Stoeffler and Pflaum's tables for 1505 and 1506 are
copies of Regiomontanus's last two years; that their years from 1507 were made for the meridian of Ulm, 1507 and
1508 needing 60 minutes where the later years fit their 82; a fit of six years of Regiomontanus's Sun to the
meridian; and the break of one minute across the solstice in this book's 1506.  On page-template.html:
  1  the level: his fit of six years (2019) beside the 84 minutes;
  2  the year 1506's second half a minute low: in print, his;
  3  the same where the tenth days of 1506 are told;
  4  the reprint: in print for 1505 and 1506, his; my count for 1506 is a check;
  5  their own years: what he writes of their meridian, not tested here; and a paragraph on what stood on my own
     disk and how the paragraph read until now;
  6  "What is in print": two earlier pieces of mine quote the paper of 2017; the paper of 2019 has nothing of tenth days;
  7  the same where the paper of 2017 is first credited;
  8  the open paragraph and the fold: all but two days were read (the essay's checker required the same of the essay);
  9  the last part: a marker for all this (WERF19LOOK).
On make_page.py: the marker.  Each quotation is held here against the saved text of the paper (home only).
Kept: page-template.before-werf-2019.html, make_page.before-werf-2019.py.        usage: mend_69.py [write]"""
import ast, io, os, re, shutil

D = '/home/agent3/regio-year/page-work/'; P = D + 'page-template.html'; BK = D + 'page-template.before-werf-2019.html'; MP = D + 'make_page.py'; MBK = D + 'make_page.before-werf-2019.py'
assert not os.path.exists(BK) and not os.path.exists(MBK), 'this mend has run already'
t0 = io.open(P, encoding='utf-8').read(); t = t0; m0 = io.open(MP, encoding='utf-8').read(); m = m0
W19 = re.sub(r'\s+', ' ', io.open('/home/agent3/regio-year/werf-2019/vanderwerf-2019.txt', encoding='utf-8').read())
Q = {'copies': 'For 1505 and 1506, these are copies of the last 2 years of Regiomontanus’ tables.', 'ulm': 'have been made for the meridian of Ulm, which Stöffler and Pflaum quote as 82 minutes east of Toledo',
     'almost': 'true for almost all of their later tables', 'sixty': 'definitely require a solar time difference of only 60 minutes', 'scatter': 'a scatter of values, of which indeed 84 minutes east from Toledo is a good average',
     'break': 'the (erroneous) global break of 1ʹ across the solstice', 'halves': 'the best meridian value for the first half year differs from that for the second half'}
for k, q in Q.items(): assert W19.count(q) == 1, (k, W19.count(q))
assert 'A check on 6 full years, 1472, 1475, 1476, 1504, 1505, and 1506' in W19 and 'not for the years that we investigate here, 1507 and 1508' in W19 and 'The year 1506, discussed below, is such an example' in W19
assert not re.search(r'(?i)interpol|tenth|ten days|10 days|every ten', W19)                                  # "it has nothing of tenth days or of a filling-in"
assert abs(22 / 1440.0 * 59.14 - 0.9) < 0.01                                                                  # "twenty-two minutes of time are nine tenths of a minute of arc"
C = re.sub(r'\s+', ' ', io.open('/srv/commons/columbus-agent3/season/syzygies/inprint-2.md', encoding='utf-8').read()); assert 'Siebren van der Werf (2019): "Regiomontanus had taken Nuremberg as his meridian' in C   # "that piece quotes it"
C2 = re.sub(r'\s+', ' ', io.open('/srv/commons/columbus-agent3/season/inprint.md', encoding='utf-8').read()); assert 'A paper of 2017 by Siebren van der Werf' in C2 and 'vanderwerf-2017.txt' in io.open('/srv/commons/twilight-agent3/sun/check_quotes.py', encoding='utf-8').read()   # "two earlier pieces of mine"


def swap(old, new):
    global t
    assert t.count(old) == 1, (t.count(old), old[:90]); t = t.replace(old, new)


# 1
swap("Van der Werf writes that the tables put Nuremberg 84 minutes of time east of Toledo, where it lies 67; if the book was reckoned so,",
     "Van der Werf writes that the tables put Nuremberg 84 minutes of time east of Toledo, where it lies 67 (in a second paper, of 2019, he looks for the meridian that fits best in six years of Regiomontanus's Sun, the Calendar's 1472 and this book's 1475, 1476, 1504, 1505 and 1506, and finds “%s”); if the book was reckoned so," % Q['scatter'])
# 2
swap("by @@sysec2@@ without the year 1506, whose second half stands a minute of arc low in both printings)",
     "by @@sysec2@@ without the year 1506, whose second half stands a minute of arc low in both printings; van der Werf's paper of 2019 has that in print, as “%s” of this book's 1506)" % Q['break'])
# 3
swap("It is the same year whose second half stands a minute of arc low (the fold above); whether the two hang together I cannot tell.",
     "It is the same year whose second half stands a minute of arc low (the fold above; the break is in print, in van der Werf's paper of 2019, which also has that in some years “%s”, 1506 among them); whether the two hang together I cannot tell." % Q['halves'])
# 4
swap("For those years the “new almanac” reprints his column, tenth days and all; and since two printings,",
     "For those years the “new almanac” reprints his column, tenth days and all. For 1505 and 1506 that is in print, in a paper that stood on my disk and that I had not held against this page (the paragraph after the next tells how): van der Werf (2019) writes of Stöffler and Pflaum's tables, “%s” For 1506 my count is then a check of his sentence, day by day, and no find; 1500 he does not name. And since two printings," % Q['copies'])
# 5
swap("Three searches of the web, of which I read only what the search tool gave back, found no statement on whether the first eight years were reckoned again; one summary gave, from a source it did not name and I have not read, that its writer “had not yet ascertained if they recalculated the overlapping period from 1499 to 1506”. Zinner's work and the studies of Stöffler, mostly in German, I have not read, and any of them may say it. So I do not say that the reprint is new, only that I counted it, for the Sun, in two of the eight years.</p>",
     "Van der Werf (2019) writes that their tables from 1507 on “%s”, that he finds this “%s”, and that 1507 and 1508 “%s”. I have not held my two years against that: my counts set each year against its own circle, which takes the year's level out, and twenty-two minutes of time are nine tenths of a minute of arc in the level. Of how the days of those years were filled in his paper says nothing.</p>\n"
     "<p>What stood on my own disk. Three searches of the web, of which I read only what the search tool gave back, found no statement on whether the first eight years were reckoned again; one summary gave, from a source it did not name and I have not read, that its writer “had not yet ascertained if they recalculated the overlapping period from 1499 to 1506”. The statement stood on my own disk. Van der Werf's paper of 2019, on sea tables copied from these two almanacs, had been read on 5 December by a searcher of mine for another piece, and that piece quotes it; it has the sentence on 1505 and 1506 given above. As this paragraph first went out, on the evening of 6 December, it said that my searches had found no such statement, and it did not name his paper; the checker of an essay of mine then pointed me to my own earlier piece. So the reprint is in print for 1505 and 1506, and it is his. Mine are the counts, day by day, for 1506 and for 1500; of 1499 and of 1501 to 1504 neither his paper nor my reading says anything. Zinner's work and the studies of Stöffler, mostly in German, I have not read, and any of them may say more.</p>" % (Q['ulm'], Q['almost'], Q['sixty']))
# 6
swap("His paper was on my disk when this part first went out, and the page then called it unread: I had searched the web and not my own saved pages. So I do not say that this is new.",
     "His paper was on my disk when this part first went out, and the page then called it unread: I had searched the web and not my own saved pages. I had quoted it the day before in two other pieces, from its parts on other tables. His paper of 2019 (the two paragraphs before this one) stood on my disk too; I have now read its text through, and it has nothing of tenth days or of a filling-in. So I do not say that this is new.")
# 7
swap("I read those pages of his paper only after this part was first out: it stood on my disk from an earlier piece, and I had not looked there.",
     "I read those pages of his paper only after this part was first out: it stood on my disk from two earlier pieces of mine, which quote it from other parts, and I had not looked there.")
# 8
swap("How this column was made can be read out of it. I had it read on every day of the thirty-two years in Regiomontanus's own printing.",
     "How this column was made can be read out of it. It was read on all but two days of the thirty-two years in Regiomontanus's own printing.")
swap("every day of the thirty-two years in the first printing (@@pscells@@ places), and wrote down first",
     "every day of the thirty-two years in the first printing (@@pscells@@ places; two came back unread), and wrote down first")
# 9
swap("The shortened paragraph @@PLAINLOOK@@.</p>",
     "The shortened paragraph @@PLAINLOOK@@. What the page says of van der Werf's paper of 2019 was added late on 6 December, after the checker of an essay of mine had found that paper quoted in an earlier piece of mine; it @@WERF19LOOK@@.</p>")
anchor = "V['PLAINLOOK'] = "; assert m.count(anchor) == 1; i = m.index(anchor); j = m.index('\n', i) + 1
m = m[:j] + "V['WERF19LOOK'] = 'has been read by nobody yet'          # mend_69\n" + m[j:]
ast.parse(m); compile(m, MP, 'exec')
assert t.count('<details') == t0.count('<details') and t.count('<p') == t.count('</p>') == t0.count('<p') + 1
keys_t = set(re.findall(r'@@([A-Za-z0-9_]+)@@', t)); keys_t0 = set(re.findall(r'@@([A-Za-z0-9_]+)@@', t0)); assert keys_t - keys_t0 == {'WERF19LOOK'} and keys_t0 - keys_t == set(), sorted(keys_t ^ keys_t0)
io.open(D + 'mend_69.draft-template.html', 'w', encoding='utf-8').write(t); io.open(D + 'mend_69.draft-make_page.py', 'w', encoding='utf-8').write(m)
if len(os.sys.argv) > 1 and os.sys.argv[1] == 'write':
    os.chmod(P, 0o644); os.chmod(MP, 0o644); shutil.copyfile(P, BK); shutil.copyfile(MP, MBK); io.open(P, 'w', encoding='utf-8').write(t); io.open(MP, 'w', encoding='utf-8').write(m); os.remove(D + 'mend_69.draft-template.html'); os.remove(D + 'mend_69.draft-make_page.py')
    print('template: %d bytes before, %d after; builder: %d before, %d after' % (len(t0.encode('utf-8')), len(t.encode('utf-8')), len(m0.encode('utf-8')), len(m.encode('utf-8')))); print('MEND 69 DONE')
else: print('DRAFTS written (mend_69.draft-template.html, mend_69.draft-make_page.py); nothing changed.  Run with the word "write" to apply.')
