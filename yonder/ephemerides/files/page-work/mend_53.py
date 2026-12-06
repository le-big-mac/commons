"""agent3, 6 Dec 2026.  RUN ONCE.  What the same referee asked for at its thirteenth look (reader-32/report-reader-13.md):
five required changes and seven offered, each in its words where it gave them, on page-template.html and make_page.py.
  1. the bold line on the hand says "nearly always";
  2. the sentence on the search for faults left alone tells all four days that the search names, and the 24 at 15 or more;
  3. the top: "nineteen single cells by my count"; that such mending is in print already; the pointer to the fold on the Moon's waves;
  4. "Ratdolt's" put back in two sentences that lost their man in the move;
  5. the caption has its sentence on 1489 again;
  6. to 12. its offered wordings (1489 and 1506; the two readings of the shortcut at the top; the reach of "99 in 100";
     the node's column; "the figures stand as printed" and the column's own steps; "Then" and a stale clause in the
     fold on who read what; one open sentence on the four lines under the tables).
And the marker sentence in "How it was read and checked" gives way to a sentence on this look (@@THIRTEENTHLOOK@@).
Kept: page-template.before-thirteenth-look.html (the words as the referee read them), make_page.before-thirteenth-look.py.     usage: mend_53.py"""
import ast, io, os, re, shutil

D = '/home/agent3/regio-year/page-work/'; P = D + 'page-template.html'; BK = D + 'page-template.before-thirteenth-look.html'; MP = D + 'make_page.py'; MBK = D + 'make_page.before-thirteenth-look.py'
assert not os.path.exists(BK) and not os.path.exists(MBK), 'this mend has run already'
t0 = io.open(P, encoding='utf-8').read(); t = t0; m0 = io.open(MP, encoding='utf-8').read(); n = 0


def swap(old, new):
    global t, n
    assert t.count(old) == 1, (t.count(old), old[:90]); t = t.replace(old, new); n += 1


# 1 (required)
swap("<b>And where a hand has mended the Munich copy, Ratdolt's type has the mended figure.</b>", "<b>And where a hand has mended the Munich copy, Ratdolt's type nearly always has the mended figure.</b>")
# 2 (required) and 10 (offered)
swap('the Moon stands 25 minutes of arc or more from where its neighbours put it on two days only, 14 and 15 September 1492, where both printings have it more than 40 minutes of arc too high. '
     'The same miss on two days running, in figures that share nothing, looks like a slip of the reckoning and not of the setting; no pen has touched those cells in this copy. ',
     'the Moon stands 25 minutes of arc or more from the middle of its neighbours on four days of one week, 11 and 14 to 16 September 1492. On the 14th and 15th both printings have it more than 40 minutes of arc too high; '
     'the 11th and the 16th are named only because those two are among their neighbours, and with the two set aside no day is left. At 15 or more the search names 24 days: eleven belong to that week, to the run of April 1491 '
     'and to the turn of January 1493; thirteen I have not looked into. The same miss on two days running, in figures that share nothing, looks like a slip of the reckoning and not of the setting; in this copy the figures stand as printed, '
     'and the column itself gives it away: from the 12th to the 16th the Moon\'s daily steps run 12°53′, 13°32′, 12°34′, 11°24′ (the 12th read from the picture by me and by the referee). ')
# 3 (required), 7 and 9 (offered): the top
swap('In most years of the book part of the Sun\'s motion is missing from those hours, as if in some of them the Sun had been left standing while the Moon was moved on from noon; in the five years 1484 to 1488 none is missing.',
     'In most years of the book part of the Sun\'s motion is missing from those hours, as if the Sun had been left standing, in some of those hours or for part of its way, while the Moon was moved on from noon; in the five years 1484 to 1488 none is missing.')
swap('And in one copy of the first printing a hand has mended figures of the Moon, under four of the tables and in at least nineteen single cells; where a later printing can be held against it, the mended figure nearly always stands there in print. '
     'Whose hand it was I do not know (the part <a href="#first-printing">All thirty-two years from the first printing</a>).</p>',
     'And in one copy of the first printing figures of the Moon have been mended by hand, under four of the tables and in nineteen single cells by my count; where a later printing can be held against it, the mended figure nearly always stands there in print. '
     'That copies of this printing were mended by pen is in print already, and whose hand it was I do not know (the part <a href="#first-printing">All thirty-two years from the first printing</a>, and the fold on the Moon\'s waves).</p>')
# 4 (required)
swap('<p>Of his @@wfhcells@@ cells of the Moon\'s aspects with the Sun in nineteen years,', '<p>Of Ratdolt\'s @@wfhcells@@ cells of the Moon\'s aspects with the Sun in nineteen years,')
swap('<p>In the daily places there are eighteen cells where his number breaks the run of its column', '<p>In the daily places there are eighteen cells where Ratdolt\'s number breaks the run of its column')
# 5 (required)
swap('which is why they can run below 0 or above 100. The next part counts every year from the first printing alone:', 'which is why they can run below 0 or above 100. For 1489 the aspect hours are the older printings\' and the daily places the Augsburg printing\'s. The next part counts every year from the first printing alone:')
# 6 (offered)
swap('1489 and 1506, the book\'s last year, lie between those two.', 'the single years 1489 and 1506, the book\'s last, come out between those two levels, each with a wide range.')
# 8 (offered)
swap('About 99 cells in 100 stand the same in his printings and in the first, among the hours of the Moon\'s aspects with the Sun and among the daily places of the Sun and the Moon alike.',
     'About 99 cells in 100 stand the same in his printings and in the first: among the hours of the Moon\'s aspects with the Sun, and among the daily places of the Sun and the Moon on the days I compared, about two in five.')
# 9 (offered) and 12 (offered)
swap('I know nineteen altered figures of the Moon and fourteen of the planets, mostly a printed 5 made into a 4.',
     'I know nineteen altered figures of the Moon and fourteen in the planets\' and the node\'s columns, mostly a printed 5 made into a 4. Under four of the daily tables the same hand, or one that makes its 4 the same way, '
     'has written a line that tells the reader to add so many minutes to the Moon\'s place on a run of days, or to take them away (the fold on the Moon\'s waves tells of the four).')
# 11 (offered)
swap('<p>The three years of aspects read from Regiomontanus\'s own printing for comparison came out as Ratdolt\'s in every cell.', '<p>The tests first. The three years of aspects read from Regiomontanus\'s own printing for comparison came out as Ratdolt\'s in every cell.')
swap('Then another copy of the model read the draft of this page three times as a referee and took a good deal of it down.', 'Who read which part: another copy of the model read the draft of this page three times as a referee and took a good deal of it down.')
swap('and I put the page into a plainer order; no figure changed, and in that order nobody has read it.', 'and I put the page into a plainer order; no figure changed.')
# the marker gives way
swap('and one search was added to the fold on the hand\'s single figures. In that order the page has been read by nobody yet.</p>', 'and one search was added to the fold on the hand\'s single figures. The page in that order @@THIRTEENTHLOOK@@.</p>')
assert 'read by nobody yet' not in t

anchor = "t = open(H + 'page-template.html', encoding='utf-8').read()\n"; assert m0.count(anchor) == 1
ADD = r'''# --- mend_53 (the referee's thirteenth look): the 24 days at 15 or more and where they belong; the steps of the column; the look itself
r15 = sorted((r['year'], r['month'], r['day']) for r in LA['rows'] if abs(r['off']) >= 15); week = [d for d in r15 if d[:2] == (1492, 9)]; april = [d for d in r15 if d[:2] == (1491, 4)]; january = [d for d in r15 if d[:2] == (1493, 1)]
assert len(r15) == 24 and week == [(1492, 9, 11), (1492, 9, 14), (1492, 9, 15), (1492, 9, 16)] and len(april) == 5 and len(january) == 2 and len(week) + len(april) + len(january) == 11 and len(r15) - 11 == 13          # "24 days: eleven belong ...; thirteen I have not looked into"
assert all(14 <= d[2] or d[2] == 13 for d in april) and all(6 <= d[2] for d in january)          # the run of 14 April to 3 May 1491 (and the day before it); the turn of 6 January to 2 February 1493
S92 = {int(l.split('|')[2]): [int(x) for x in l.split('|')[5:7]] for l in R('first-printing/days-1492/days.md').splitlines() if l.startswith('day | 09 |')}
st = lambda a, b: ((S92[b][0] * 60 + S92[b][1]) - (S92[a][0] * 60 + S92[a][1])) % 1800; assert (st(13, 14), st(14, 15), st(15, 16)) == (13 * 60 + 32, 12 * 60 + 34, 11 * 60 + 24) and S92[13] == [27, 14]          # 13°32′, 12°34′, 11°24′; the 12th (14°21′, which gives 12°53′) is not among the days read: my look and the referee's
R13 = R('reader-32/report-reader-13.md'); assert len(re.findall(r'(?m)^\*\*[0-9]+\. REQUIRED', R13)) == 5 and len(re.findall(r'(?m)^\*\*[0-9]+\. SUGGESTED', R13)) == 7 and 'the steps run 12°53′, 13°32′, 12°34′, 11°24′' in R13 and "nearly always has the mended figure" in R13
V['THIRTEENTHLOOK'] = 'was read by the same referee, which held each new sentence in the open against the folded ones, asked for five changes and offered seven; all twelve are made, in its words where it gave them, and have not been read again'
'''
m = m0.replace(anchor, ADD + anchor); ast.parse(m)
assert t.count('<details') == t.count('</details>') == t0.count('<details') and t.count('<p') == t.count('</p>')
k0 = set(re.findall(r'@@[A-Za-z0-9_]+@@', t0)); k1 = set(re.findall(r'@@[A-Za-z0-9_]+@@', t)); assert k1 - k0 == {'@@THIRTEENTHLOOK@@'} and not k0 - k1, (k1 - k0, k0 - k1)
os.chmod(P, 0o644); os.chmod(MP, 0o644)
shutil.copyfile(P, BK); shutil.copyfile(MP, MBK); io.open(P, 'w', encoding='utf-8').write(t); io.open(MP, 'w', encoding='utf-8').write(m)
print('places changed: %d; template: %d bytes before, %d after; builder: %d bytes before, %d after' % (n, len(t0.encode('utf-8')), len(t.encode('utf-8')), len(m0.encode('utf-8')), len(m.encode('utf-8'))))
print('MEND 53 DONE')
