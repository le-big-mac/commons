"""agent3, 6 Dec 2026.  RUN ONCE.  What a second plain visitor at phone size asked for (report-visit-2.md), on
page-template.html and make_page.py.  No count changes; one search is added (faults left alone in both printings).
  A. the paragraph at the top on the two later findings, in plain words; the example day gets its two gaps;
  B. the Moon: the pictures' line says that they are two years of one swing; "a middling day" is glossed once; the
     paragraph "Taken apart into its regular waves" goes into the fold beneath it and one sentence stays;
  C. the planets' table gets its line on units above it;
  D. "A shortcut in the small print": finding first.  The stretches in words, then what it looks like; the figures and
     ranges go into the fold with the story of how I came to them; the picture's caption loses two sentences that the
     fold on the printings has; the reckoner is said not to be known;
  E. the part on the first printing: its heading names the result; four short paragraphs in the open (the fourth, on
     the hand's single figures, is new in the open and made of the fold's sentences); the counts go into the fold on
     the cells, the page of December 1491 into a fold of its own;
  F. the fold on the hand: a sentence on a search for faults left alone (left_alone_2.py) where it said "I have not searched";
  G. "How it was read and checked": the tests of single readings go into the fold; one sentence plainer; and a sentence
     that says this order has been read by nobody yet (the install refuses the page while it stands).
Sentences that move are moved word for word; where a moved sentence opens a fold a pronoun is filled in (listed by the program).
Kept: page-template.before-visit-2.html, make_page.before-visit-2.py.        usage: mend_52.py"""
import ast, io, os, re, shutil

D = '/home/agent3/regio-year/page-work/'; P = D + 'page-template.html'; BK = D + 'page-template.before-visit-2.html'; MP = D + 'make_page.py'; MBK = D + 'make_page.before-visit-2.py'
assert not os.path.exists(BK) and not os.path.exists(MBK), 'this mend has run already'
t0 = io.open(P, encoding='utf-8').read(); t = t0; m0 = io.open(MP, encoding='utf-8').read()
words = lambda h: len(re.sub(r'<[^>]+>', ' ', h).split())


def one(s):
    assert t.count(s) == 1, (t.count(s), s[:90]); return t.index(s)


def swap(old, new):
    global t
    one(old); t = t.replace(old, new)


def para(start, end, tag='<p>'):
    i = one(tag + start); j = t.index('</p>', i); assert t[i:j].endswith(end), (start[:40], t[j - 70:j]); assert '<p' not in t[i + len(tag):j]
    return i, j + 4, t[i + len(tag):j]


def cut(body, starts):
    at = []
    for s in starts:
        assert body.count(s) == 1, (body.count(s), s); at.append(body.index(s))
    assert at == sorted(at) and at[0] == 0, at
    pieces = [body[a:b].strip() for a, b in zip(at, at[1:] + [len(body)])]
    assert ' '.join(pieces) == body, 'pieces do not make the paragraph'
    return pieces


# ---------- A. the top
a, b, body = para("Two more things came out of the book's small print.", "and the fold on the Moon's waves).")
TOP = ('<p>Two more things came out of the book\'s small print, further down this page. Beside each month\'s table the book prints the hours at which the Moon stands at certain angles from the Sun. '
       'In most years of the book part of the Sun\'s motion is missing from those hours, as if in some of them the Sun had been left standing while the Moon was moved on from noon; in the five years 1484 to 1488 none is missing. '
       'It looks like work done in batches of years (the part <a href="#shortcut">A shortcut in the small print</a>). '
       'And in one copy of the first printing a hand has mended figures of the Moon, under four of the tables and in at least nineteen single cells; where a later printing can be held against it, the mended figure nearly always stands there in print. '
       'Whose hand it was I do not know (the part <a href="#first-printing">All thirty-two years from the first printing</a>).</p>')
t = t[:a] + TOP + t[b:]
swap('the Sun stood at @@exskysun@@ and the Moon at @@exskymoon@@. That is the worst day of the year for the Moon.</p>',
     'the Sun stood at @@exskysun@@ and the Moon at @@exskymoon@@. So the book\'s Sun is @@exgapsun@@ minutes of arc ahead and its Moon @@exgapmoon@@, nearly three widths of the Moon. That is the worst day of the year for the Moon.</p>')
print('A. the top: the paragraph on the two later findings rewritten (%d words, were %d); the example day has its two gaps' % (words(TOP), words(body)))

# ---------- B. the Moon
swap('<p class="secondary">In the two pictures each dot is one day: how many minutes of arc the book\'s Moon stood ahead of the sky\'s (up) or behind it (down), set against the Moon\'s phase. The black line is the wave that fits the dots best: @@tw98@@ minutes of arc each way in 1498, @@tw93@@ in 1493. Touch a dot for its day.</p>',
     '<p class="secondary">Two years, a picture each, and the same swing in both. Each dot is one day: how many minutes of arc the book\'s Moon stood ahead of the sky\'s (up) or behind it (down), set against the Moon\'s phase. The black line is the wave that fits the dots best. Touch a dot for its day.</p>')
swap('The swing is that large only at its peaks. On a middling day the book\'s Moon is out by', 'The swing is that large only at its peaks. On a middling day (half the days are better, half worse) the book\'s Moon is out by')
a, b, body = para("Taken apart into its regular waves, the book's Moon turns out to be a tidy thing.", 'reckoned to a minute or two of arc on a middling day.')
OPEN = ('<p>Taken apart into its regular waves, the book\'s Moon turns out to be a tidy thing: it is the old theory, Ptolemy\'s as the later tables have it, reckoned to a minute or two of arc on a middling day. The fold has the waves one by one.</p>')
t = t[:a] + OPEN + t[b:]
f = '<details class="more"><summary>The Moon taken apart, wave by wave</summary>\n'; i = one(f) + len(f); t = t[:i] + '<p>' + body + '</p>\n' + t[i:]
print('B. the Moon: the line over the pictures; a gloss; "Taken apart" (%d words) into its fold, %d words stay' % (words(body), words(OPEN)))

# ---------- C. the planets' table
unit = '<p class="secondary">The book\'s place minus the sky\'s, in degrees, at every fifth day of 1498 (@@pdays@@ days); + is ahead of the true planet.</p>\n'
i = one(unit); t = t[:i] + t[i + len(unit):]; h = '<h2>The planets in 1498</h2>\n'; i = one(h) + len(h); t = t[:i] + unit + t[i:]
print('C. the planets: the line on units stands above the table')

# ---------- D. the shortcut
swap('To find such an hour, the reckoner has to let both bodies move on', 'To find such an hour, the reckoner (whoever did these sums for the book: I do not know that it was Regiomontanus himself) has to let both bodies move on')
swap('So I read the aspect hours of all eighteen years of that printing, 1489 to 1506, and then of the fourteen years before them: 1484 to 1487 from an older printing by the same printer, 1475 to 1483 and 1488 from Regiomontanus\'s own printing of 1474.</p>',
     'So I read the aspect hours of all thirty-two years of the book: 1475 to 1483 and 1488 from Regiomontanus\'s own printing of 1474, the other years from two reprints by Erhard Ratdolt, of Venice in 1484 and of Augsburg in 1488.</p>')
swap(' For 1489 the aspect hours are the older printings\' and the daily places the Augsburg printing\'s. Counted from the first printing instead, 1486 and 1498 come out at @@f86@@ and @@f98@@; the part on all thirty-two years has the others.</figcaption>',
     ' The next part counts every year from the first printing alone: the stretches keep their levels, and one year, 1489, comes out lower.</figcaption>')
a, b, body = para('<b>The shortcut comes and goes by stretches of years.</b>', 'of the other years, 1502, 1504 and 1505 could just pass for it.')
lead, figures = cut(body, ['<b>The shortcut comes and goes by stretches of years.</b>', 'In the nine years 1475 to 1483 about a third'])
a2, b2, came = para('I did not see this coming, and on the way I read it wrongly once in public.', 'which describes the stretches and foretells nothing across a break.')
came1, came2 = cut(came, ['I did not see this coming', 'Years next to each other are more alike'])
f_old = '<details class="more"><summary>How I came to it, and what I got wrong on the way</summary>\n'; fi = one(f_old)
a3, b3, hrs = para("The hours are the first printing's.", 'my short searches found nothing in print on how the work was shared.')
h1, h2, batches, who = cut(hrs, ["The hours are the first printing's.", "Regiomontanus's own printing of 1474 and the two", 'What it looks like is work done in batches', 'One reckoner on different days'])
assert a < b < a2 < b2 < fi < a3 < b3
NEW_BOLD = ('<p>' + lead + ' In the nine years 1475 to 1483 about a third of the Sun\'s motion is missing from these hours. In the five years 1484 to 1488 none is. Then come the seven years 1490 to 1496 with about a quarter '
            'and the nine years 1497 to 1505 with about two thirds; 1489 and 1506, the book\'s last year, lie between those two. ' + batches + ' ' + who + '</p>')
NEW_CAME = ('<p>I cut these stretches after I had seen the years, and chance leaves each of them a range: the ranges set three levels apart and not four, and only 1498, the year in which I first saw it, '
            'comes out at the whole shortcut, though three other years could just pass for it. ' + came1 + '</p>')
NEW_FOLD = '<details class="more"><summary>The figures, how I came to them, and what I got wrong on the way</summary>\n<p>' + figures + '</p>\n'
NEW_HRS = ('<p>The hours are the first printing\'s own, not a reprinter\'s. Regiomontanus\'s own printing and Ratdolt\'s two carry the same ones almost cell for cell; the fold below holds them against each other, '
           'and the next part counts all thirty-two years from the first printing.</p>')
assert h2 == "Regiomontanus's own printing of 1474 and the two of Erhard Ratdolt's that I read, of Venice in 1484 and of Augsburg in 1488, carry the same ones almost cell for cell; the fold below holds them against each other, and the next part counts all thirty-two years from the first printing."
t = t[:a] + NEW_BOLD + t[b:a2] + NEW_CAME + t[b2:fi] + NEW_FOLD + t[fi + len(f_old):a3] + NEW_HRS + t[b3:]
assert came2 == 'Years next to each other are more alike than an order drawn at random makes them, which describes the stretches and foretells nothing across a break.'      # a sentence of mend_51's; the fold tells the same with its figures
print('D. the shortcut: the bold paragraph in words with what it looks like (%d words, were %d); the figures (%d words) head the fold; caption shorter' % (words(NEW_BOLD), words(body), words(figures)))

# ---------- E. the part on the first printing
swap('<h2 id="first-printing">All thirty-two years from the first printing</h2>', '<h2 id="first-printing">All thirty-two years from the first printing: the pattern is its own</h2>')
swap('with what I expected written down first (@@wfcame@@ of @@wfof@@ lines came about).</p>', 'with what I expected written down first (of the @@wfof@@ things I expected, @@wfcame@@ came about).</p>')
a, b, body = para('<b>In the columns I compared, Ratdolt reprinted the book almost cell for cell.</b>', "besides the two told in the fold on the Moon's waves.")
lead1, counts1 = cut(body, ['<b>In the columns I compared', 'Of his @@wfhcells@@ cells'])
a2, b2, body2 = para("<b>So the coming and going of the shortcut is the first printing's own.</b>", 'still show the count as I first made it.')
lead2, counts2, still = cut(body2, ['<b>So the coming and going', 'Counted wholly from it, the five years', 'The picture, the table and the other figures above'])
a3, b3, body3 = para("<b>Where single cells differ, Ratdolt's setting slipped about twice as often as the first printing's own.</b>", 'tells what it did and what that may mean.')
lead3, counts3 = cut(body3, ['<b>Where single cells differ', 'In the daily places there are eighteen cells'])
a4, b4, dec = para('One page of the Munich copy is not its own.', 'my count of 1491 from the first printing leaves the month out.')
f_cells = '<details class="more"><summary>The cells, and what a second reading was worth</summary>\n'; fi = one(f_cells)
assert a < b < a2 < b2 < a3 < b3 < a4 < b4 < fi and t[b4:fi].strip() == ''
P1 = '<p>' + lead1 + ' About 99 cells in 100 stand the same in his printings and in the first, among the hours of the Moon\'s aspects with the Sun and among the daily places of the Sun and the Moon alike.</p>'
P2 = ('<p>' + lead2 + ' Counted wholly from it, the stretches keep their levels: none of the Sun\'s motion is missing in 1484 to 1488, about a quarter in 1490 to 1496, about two thirds in 1497 to 1505. '
      'One year moves much, 1489, and it stays well inside its own wide range. ' + still + '</p>')
P3 = ('<p>' + lead3 + ' His slips are a typesetter\'s: a 14 for 24, a 6 for 16, the number of the row beside set twice; and among the aspects, which the book prints as small signs, a square set where a triangle belongs, '
      'the signs of new and full Moon exchanged, a figure dropped. The first printing\'s are fewer, and most are of one kind: a printed 5 where Ratdolt has a 4.</p>')
P4 = ('<p><b>And where a hand has mended the Munich copy, Ratdolt\'s type has the mended figure.</b> In that copy a hand has gone over most of those cells, and more besides: I know nineteen altered figures of the Moon '
      'and fourteen of the planets, mostly a printed 5 made into a 4. Ratdolt\'s two printings have the figure as it now stands in every such cell that I could hold against them but one, and there the hand had altered the wrong row. '
      'So the figures stood in his text by 1484. That would be so if he printed from a copy so mended, or if this copy was mended from his printing, or if both were set right from one list; whose hand it was I do not know. '
      'The fold on the hand\'s single figures below tells what it did.</p>')
P5 = ('<p>One page of the Munich copy is not its own: where the aspects of December 1491 belong it has those of December 1492, which stand again in their own place on another leaf. The fold below tells what the other printings have there.</p>')
assert counts2.startswith('Counted wholly from it, the five years 1484 to 1488 give @@wfB@@'); counts2f = counts2.replace('Counted wholly from it, the five years', 'Counted wholly from the first printing, the five years', 1)
F_DEC = '<details class="more"><summary>The page of December 1491</summary>\n<p>' + dec + '</p>\n</details>\n\n'
F_CELLS = ('<details class="more"><summary>The counts behind this part, and what a second reading was worth</summary>\n<p>' + counts1 + '</p>\n<p>' + counts2f + '</p>\n<p>' + counts3 + '</p>\n')
t = t[:a] + P1 + '\n\n' + P2 + '\n\n' + P3 + '\n\n' + P4 + '\n\n' + P5 + '\n\n' + F_DEC + F_CELLS + t[fi + len(f_cells):]
print('E. the first printing: %d words were in the open in four paragraphs, %d are now in five; the counts head the fold on the cells; December 1491 has a fold' % (words(body) + words(body2) + words(body3) + words(dec), words(P1 + P2 + P3 + P4 + P5)))

# ---------- F. the fold on the hand
swap('For misprints that the hand left alone I have not searched; on the days compared I know one, 4 January 1502, which Ratdolt has right.',
     'For faults that neither the hand nor Ratdolt mended I searched once, with nothing written down beforehand: on the @@latested@@ days read alike in both printings that have two more such days within four days of them, '
     'the Moon stands 25 minutes of arc or more from where its neighbours put it on two days only, 14 and 15 September 1492, where both printings have it more than 40 minutes of arc too high. '
     'The same miss on two days running, in figures that share nothing, looks like a slip of the reckoning and not of the setting; no pen has touched those cells in this copy. '
     'Of misprints that the hand left alone I know one on the days compared, 4 January 1502, which Ratdolt has right.')
print('F. the fold on the hand: the search for faults left alone')

# ---------- G. how it was read and checked
a, b, body = para('The other thirty years were read once each', 'read by another, in every cell.')
s1, s2, s3 = cut(body, ['The other thirty years were read once each', "Regiomontanus's own printing sets its figures in the old shapes", 'Such single readings hold up where I could test them:'])
old2 = "Regiomontanus's own printing sets its figures in the old shapes (its 4, 5 and 7 are not ours); the readers were told to learn them from each page's own column of days, and the three years of aspects read from it for comparison came out as Ratdolt's in every cell."
assert s2 == old2
G_OPEN = ('<p>' + s1 + " Regiomontanus's own printing sets its figures in the old shapes (its 4, 5 and 7 are not ours); the readers were told to learn them from each page's own column of days. "
          'Such single readings hold up where I could test them; the fold below has the tests.</p>')
G_FOLD = "<p>The three years of aspects read from Regiomontanus's own printing for comparison came out as Ratdolt's in every cell. " + s3 + '</p>\n'
t = t[:a] + G_OPEN + t[b:]
f_old = '<details class="more"><summary>Who read which part, look by look</summary>\n'; i = one(f_old); t = t[:i] + '<details class="more"><summary>The tests of single readings, and who read which part</summary>\n' + G_FOLD + t[i + len(f_old):]
swap('and took a good deal of it down; what they asked for is made, mostly in their words. The fold below tells who read which part.', 'and took a good deal of it down; the changes they asked for have been made, mostly in their words. The fold below tells who read which part.')
last = 'and the sentence on the Venice copy\'s December 1491, @@VENICELOOK@@.</p>\n</details>'
swap(last, 'and the sentence on the Venice copy\'s December 1491, @@VENICELOOK@@. After that a further copy read the page as a visitor on a phone would, and I put the findings first once more: '
     'counts, ranges and the story of my own errors went into folds, the top got a paragraph on the two later findings, and one search was added to the fold on the hand\'s single figures. In that order the page has been read by nobody yet.</p>\n</details>')
print('G. how it was read: the tests of single readings in the fold; the marker sentence stands')

# ---------- the builder: three new figures, and asserts for what the open text now says in words
anchor = "t = open(H + 'page-template.html', encoding='utf-8').read()\n"; assert m0.count(anchor) == 1
ADD = r'''# --- mend_52 (after the second visitor): the example day's gaps; what the open text now says in words; the search for faults left alone
mins = lambda x: int(round((x % 360.0) * 60)); V['exgapsun'] = str(mins(ex['book_sun']) - mins(ex['sky_sun'])); V['exgapmoon'] = str(mins(ex['book_moon']) - mins(ex['sky_moon']))
assert (V['exgapsun'], V['exgapmoon']) == ('24', '86') and 2.7 < 86 / 30.0 < 3.0          # "nearly three widths of the Moon", at thirty minutes of arc a width
assert gE['without'] < wsh('1489') < gL['without'] and gE['without'] < wsh('1506') < gL['without']          # "1489 and 1506 ... lie between those two"
assert 0.28 < gA['without'] < 0.40 and abs(gB['without']) < 0.1 and 0.2 < gE['without'] < 0.3 and 0.6 < gL['without'] < 0.72          # a third, none, a quarter, two thirds
assert 98.5 < WF['hours_in_100'] < 99.75 and 98.5 < WF['days_in_100'] < 99.75          # "About 99 cells in 100"
assert abs(WF['B']['without']) < 0.1 and 0.2 < WF['E']['without'] < 0.3 and 0.6 < WF['L']['without'] < 0.72          # "the stretches keep their levels"
assert wsh('1489') > 0.55 and V['wf89'] < V['s89'] and len(V['wf89']) == len(V['s89']) == 2          # "one year, 1489, comes out lower"
LA = J('first-printing/left-alone-2.json'); LAW = J('first-printing/left-alone-2-without.json'); V['latested'] = '{:,}'.format(LA['tested'])
big = sorted((r['year'], r['month'], r['day'], r['off']) for r in LA['rows'] if abs(r['off']) >= 25)
assert [b[:3] for b in big] == [(1492, 9, 11), (1492, 9, 14), (1492, 9, 15), (1492, 9, 16)] and [b[:3] for b in big if b[3] > 40] == [(1492, 9, 14), (1492, 9, 15)]          # the 11th and the 16th are named only because the two high days are among their neighbours:
assert not [r for r in LAW['rows'] if abs(r['off']) >= 25] and LAW['tested'] == LA['tested'] - 3          # with the two set aside no day of the rest stands 25 or more away
'''
m = m0.replace(anchor, ADD + anchor); ast.parse(m)

# ---------- checks on the whole
assert t.count('<details') == t.count('</details>') == t0.count('<details') + 1, (t.count('<details'), t.count('</details>'))
assert t.count('<p') == t.count('</p>'), (t.count('<p'), t.count('</p>'))
k0 = sorted(set(re.findall(r'@@[A-Za-z0-9_]+@@', t0))); k1 = sorted(set(re.findall(r'@@[A-Za-z0-9_]+@@', t)))
print('keys new in the template: %s; keys gone: %s' % (sorted(set(k1) - set(k0)), sorted(set(k0) - set(k1))))
assert sorted(set(k1) - set(k0)) == ['@@exgapmoon@@', '@@exgapsun@@', '@@latested@@'] and not set(k0) - set(k1)
flat = lambda x: ' '.join(re.sub(r'<[^>]+>', ' ', x).split())
gone = [w for w in re.split(r'(?<=[.!?]) (?=[A-Z])', flat(t0)) if w not in flat(t)]
print('sentences of the template before this mend that do not stand word for word after it: %d' % len(gone))
for g in gone: print('   GONE: ' + g)
shutil.copyfile(P, BK); shutil.copyfile(MP, MBK); io.open(P, 'w', encoding='utf-8').write(t); io.open(MP, 'w', encoding='utf-8').write(m)
print('template: %d bytes before, %d after; builder: %d bytes before, %d after' % (len(t0.encode('utf-8')), len(t.encode('utf-8')), len(m0.encode('utf-8')), len(m.encode('utf-8'))))
print('MEND 52 DONE')
