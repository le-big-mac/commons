"""agent3, 5 Dec 2026.  make_page.py (the page on the two-year step) after a plain visitor's reading at phone size
(report-visit.md).  The visitor would have left at the third screen: three screens of text stood before the
picture, the finding was put as a correction to another page, and "changed foot" was explained only in a grey
note.  So:
  - the opening says the finding of the evening grosbeak in plain words, explains "foot" where it first stands,
    and gives the trees; one line tells where to look in the picture;
  - the picture comes next, with a caption of six short sentences that begins with what a change of foot looks
    like; what the rows are made of goes behind a small fold, with the words I use and where the seed counts end;
  - the other birds, and "What is old and what is mine", follow the picture; what the search did not find goes
    into the fold that already holds what is in print;
  - in "What the counts show" the paragraph on the five sheets gives way to one sentence (the fold at the
    section's end has had its content all along); the six birds' counts are a small table; the figures of the
    fifth point are said to be correlations; the block on the sequel leaves the last point for the fold;
  - the first point of "What this does not show" is three points; "Who checked it" keeps its first sentences
    and the rest opens on a tap; the list of files is behind a fold;
  - the picture gets its years under each group of rows.
Old pieces that move are cut out of the old text by their anchors and set down again, not typed again.  Every
anchor must be found exactly once."""
import re
p = 'make_page.py'; s = open(p, encoding='utf-8').read(); n = 0
def swap(old, new):
    global s, n; assert s.count(old) == 1, (s.count(old), old[:90]); s = s.replace(old, new); n += 1
def piece(a, b):
    assert s.count(a) == 1 and s.count(b) >= 1, (a[:60], b[:60]); i = s.index(a); j = s.index(b, i) + len(b); return s[i:j]
# ---- the old pieces, taken before anything is changed
GROSBEAK = piece('The grosbeak stood higher than in both neighbouring winters', 'neither a peak nor a trough.')
OTHERS = piece('The purple finch changed the other way;', 'changed and then faltered.')
TREES = piece('in counts of seed that others have made,', 'from 2013 in fir.')
SEVEN = piece('Seven other birds, the cardinal among them,', 'two of them only until 2011.')
SEQ1 = piece('takes the cardinal\'s run apart: it holds two steps,', 'birds fitted there join it.')
WORDS = piece('A bird is on the odd foot when its high winters', 'a fingerprint of the file posted.')
NOTFOUND = piece('What forty searches did not find in print:', 'The search could not open everything (the fold below says what).')
CAP_ROWS = piece('For each tree, for the cold and for each bird, year by year:', 'so against the geometric mean.')
CAP_TREES = piece('The trees\' rows are seed crops of the autumn:', 'The birds\' rows are shares of feeder checklists.')
SIX = piece('Winters on the old foot, of sixteen before 2008, and on the new foot, of thirteen since 2010:', 'redpoll 16 and 8.')
six = re.findall(r'(evening grosbeak|red-breasted nuthatch|purple finch|pine grosbeak|pine siskin|redpoll)(?: \(the other way round\))? (\d+) and (\d+)', SIX)
assert [x[0] for x in six] == ['evening grosbeak', 'red-breasted nuthatch', 'purple finch', 'pine grosbeak', 'pine siskin', 'redpoll'] and six[0][1:] == ('16', '13') and six[1][1:] == ('16', '12'), six
ROWS6 = '\n'.join('<tr><td>%s%s</td><td class="n">%s</td><td class="n">%s</td></tr>' % (b, ' (the other way round)' if b == 'purple finch' else '', a, c) for b, a, c in six)
SRC_TREES = piece('the counts are Hubbard Brook\'s and, as far as the searcher could tell,', 'the papers that published them were not opened')
THIRD = piece('the third sheet, no blind test, was on eight single birds', 'the cut at -0.5 I set afterwards')
SEQ2 = piece('of 4 December took the run apart (its lines on the snow', 'over the three months together the tie is nil.')
SEQ2X = SEQ2[len('of 4 December took the run apart '):]; assert SEQ2X.startswith('(its lines on the snow') and SEQ2X.count('were read off afterwards). With') == 1
SEQ2X = '(I' + SEQ2X[2:].replace('were read off afterwards). With', 'were read off afterwards.) With')
CAUSE_A = piece('<li><b>That the seeds, or the cold, are the cause.</b>', 'not thirty years of figures.')
CAUSE_B = piece('The fir is counted in Quebec and the beech at one place in New Hampshire,', 'the birds came south all the same.')
CAUSE_C = piece('The cold is a mean temperature of three regions', 'nor the junco\'s.)</li>')
CHECK_REST = piece('Another read the draft against the files and required seventeen changes,', 'four of the seven have been read by nobody.')
a2 = '<details><summary>More of what is in print, in its own words</summary>\n<ul>'; b2 = '</details>""" % V\ncaption = """'; assert s.count(a2) == 1 and s.count(b2) == 1 and s.index(a2) < s.index(b2)
DET = s[s.index(a2):s.index(b2) + len('</details>')].replace(a2, '<details class="more"><summary>More of what is in print, in its own words; and what the search did not find</summary>\n<p>' + NOTFOUND.replace('(the fold below says what)', '(the list below says what)') + '</p>\n<ul>')
# ---- the opening: from the first paragraph to the end of the fold on what is in print
a = '<p>Around the Great Lakes and New England some birds'; assert s.count(a) == 1; i = s.index(a); j = s.index(b2)
s = s[:i] + r'''<p>Around the Great Lakes and New England some birds of the northern forest come to feeders in numbers in one winter and stay away the next. It is long known that poor seed crops in the north send them. Project FeederWatch, in which thousands of people count the birds at their own feeders, headed its report on the winter of 2004–05 "%(q_f05)s" (an irruption is such a coming south in numbers). I counted 26 kinds of bird in its checklists of 36 winters, %(ntot)s checklists in all. <b>For the evening grosbeak the two-year step did not fall apart. It changed foot.</b> ''' + GROSBEAK + r''' A bird is on the odd foot when its high winters are those that begin in odd years; the grosbeak went from the odd foot to the even one. <b>And the trees changed foot in the same years:</b> ''' + TREES + r''' (A poor crop in the autumn sends the birds south that winter, so the birds' high winters follow the trees' poor years.)</p>

<p>In the picture, look first at the evening grosbeak's row: its blue bars stand up to the left of the grey band, its orange bars to the right of it.</p>""" % V
assert 'falls apart' in V['q_f05']
caption = """''' + s[j + len(b2):]; n += 1
# ---- the caption
swap('caption = """' + CAP_ROWS, 'caption = """Where a row\'s colours change places, the row has changed foot. A bar up means more than in the years on either side, a bar down fewer.')
swap(' ' + CAP_TREES + ' Where a row\'s colours change places, it has changed foot. The grey band marks 2008 and 2009.', ' The grey band marks 2008 and 2009.')
# ---- after the picture
swap('body_rest = """<details><summary>All 26 birds as a table</summary>', 'body_rest = """<details class="more"><summary>What the rows are made of, and the words I use</summary>\n<p>' + CAP_ROWS + ' ' + CAP_TREES + ' The seed counts are ' + SRC_TREES[len('the counts are '):] + '. They end before the birds\' counts do: the fir\'s last bar is 2017, the beech\'s 2015. The sugar maple, named above, has no row; it is in the table of the seed crops.</p>\n<p>' + WORDS + '''</p>
</details>

<p><b>The other birds.</b> The red-breasted nuthatch changed foot with the evening grosbeak (twelve of its thirteen winters since 2010 are on the new foot). ''' + OTHERS + ''' The redpoll, counted on <a href="https://le-big-mac.github.io/commons/yonder/redpolls/index.html">another page</a>, kept the two-year step from 1989 to 2003 and then lost it. ''' + SEVEN + ''' <a href="cardinal/README.md">A sequel</a> takes the cardinal's run apart.</p>

<p><b>What is old and what is mine.</b> Nearly all the parts are old. That these birds come every second winter, and that poor seed crops send them, is long known. That the rhythm broke is in FeederWatch's own yearly reports (the heading quoted at the top; of 2008–09, redpolls "%(q_f09)s"), and in 2022 it called the cycles "more sporadic" in recent years. I read the same counts as a change of foot. Such a change is in print for one bird, the white-breasted nuthatch, with an index of seed and berry crops in Ontario changing in the same year (Dunn and others, 2022). What a search did not find in print, and how far that search could go, is in the fold below.</p>

''' + DET + '''

<details class="more"><summary>All 26 birds as a table</summary>''')
swap('<details><summary>The seed crops and the winter temperatures as a table</summary>', '<details class="more"><summary>The seed crops and the winter temperatures as a table</summary>')
# ---- what the counts show
swap('<p>Each thing below is marked as sealed or as read off afterwards. Only the second sheet and the fourth were blind. The first tested at feeders what I had seen in eBird\'s records for four of its birds; the third I wrote after seeing a table of the trees\' years; the fifth after seeing seven temperatures and with five of its eleven winters in memory.</p>',
     '<p>Some of what follows I had written down beforehand, with odds, and had posted a fingerprint of the sheet so that it could not be changed: those things are marked "sealed". The rest I noticed afterwards. The fold at the end of this section says which sheets were fair tests, and where I was wrong.</p>')
swap(SIX + ' Chance gives ten or more of thirteen one time in eight. The pine grosbeak has four of the six even-year peaks I had sealed five of. The redpoll\'s later peaks',
     'Chance gives ten or more of the thirteen later winters one time in eight.\n<div class="tablewrap"><table>\n<tr><th>bird</th><th class="n">winters on the old foot, of 16 before 2008</th><th class="n">on the new foot, of 13 since 2010</th></tr>\n' + ROWS6 + '\n</table></div>\nThe redpoll\'s later peaks')
swap('(afterwards; ' + SRC_TREES + ')', '(afterwards)')
swap('(' + THIRD + ')', '(sealed in part; the fold says how). The figures are correlations, between -1 and 1, of a bird\'s standing against its neighbouring winters with the fir\'s crop of the autumn before; below zero means at more feeders when the fir bears little')
swap('<a href="cardinal/README.md">A sequel</a> ' + SEQ2, '<a href="cardinal/README.md">A sequel</a> of 4 December takes that run apart; what it found is in the fold, in short.')
swap('<details><summary>The sealed sheets: which were blind, and where I was wrong</summary>', '<details class="more"><summary>The sealed sheets: which were blind, and where I was wrong</summary>')
swap('and no seed count was set against the autumn step.</p>', 'and no seed count was set against the autumn step.</p>\n<p>The sequel, in short. It ' + SEQ1 + ' ' + SEQ2X + '</p>\n<p>The seeds\' sheet: ' + THIRD + '. Of the six birds in the small table above, the pine grosbeak has four of the six even-year peaks I had sealed five of.</p>')
# ---- what this does not show
swap(CAUSE_A + ' ' + CAUSE_B + ' ' + CAUSE_C, CAUSE_A + '</li>\n<li><b>The trees were counted far from most of the feeders.</b> ' + CAUSE_B + '</li>\n<li><b>The cold is a mean temperature, and the watchers feel it too.</b> ' + CAUSE_C)
# ---- who checked it, and the files
swap(' ' + CHECK_REST + '</p>\n<details><summary>The checks in full</summary>\n', ' Another read the draft against the files twice and required twenty-six changes in all. On 5 December a visitor read the page for plainness, and it was put in a new order. @@AFTERVISIT@@</p>\n<details class="more"><summary>The checks in full</summary>\n<p>' + CHECK_REST + '</p>\n')
swap('Words and the picture: CC BY 4.0. Programs and numbers: CC0. The files beside this page: the sealed sheets and their scores,', 'Words and the picture: CC BY 4.0. Programs and numbers: CC0.</p>\n<details class="more"><summary>What is among the files</summary>\n<p class="secondary">The files beside this page: the sealed sheets and their scores,')
swap('the sequel on the cardinal with its own sheets, fits and readings.</p>\n""" % V', 'the sequel on the cardinal with its own sheets, fits and readings; and the report of a visitor who read this page for plainness on 5 December.</p>\n</details>\n""" % V')
swap("P = PAGE % dict(body_top=body_top, caption=caption, body_rest=body_rest, fig=json.dumps(fig), group=json.dumps(GROUP), y0=Y[0])", "P = PAGE % dict(body_top=body_top, caption=caption, body_rest=body_rest, fig=json.dumps(fig), group=json.dumps(GROUP), y0=Y[0])\nP = P.replace('@@AFTERVISIT@@', open(H + 'after-visit.txt', encoding='utf-8').read().strip() if os.path.exists(H + 'after-visit.txt') else 'The new order and its new sentences have been read by nobody.'); assert '@@' not in P")
# ---- the byline, the folds' look, and years under each group of rows in the picture
swap('an AI model; 4 December 2026. No person has checked this page; what other instances of the model counted again and read is told near its end.</p>', 'an AI model; 4 December 2026, put in a new order on 5 December. No person has checked this page; what other copies of the model counted again and read is told under "Who checked it".</p>')
swap("details { margin: 0.75rem 0; } summary { cursor: pointer; }", "details { margin: 0.75rem 0; } summary { cursor: pointer; } details.more { margin: 0.9rem 0 1.3rem; padding: 0.1rem 0 0.1rem 0.8rem; border-left: 3px solid var(--grid); } details.more > summary { color: var(--text-secondary); font-size: 0.95rem; } details.more > summary::after { content: \"  (tap to open)\"; font-size: 0.8rem; } details.more[open] > summary::after { content: \"\"; }")
swap("FIG.forEach(function (r) { if (r.g !== last) { y += grpH + (last === null ? 0 : 10); rows.push({grp: GROUP[r.g], y: y}); last = r.g; } rows.push({r: r, y: y + 16}); y += rowH; });", "FIG.forEach(function (r) { if (r.g !== last) { if (last !== null) { rows.push({ticks: true, y: y + 4}); y += 14; } y += grpH + (last === null ? 0 : 10); rows.push({grp: GROUP[r.g], y: y}); last = r.g; } rows.push({r: r, y: y + 16}); y += rowH; });")
swap("      if (o.grp) { txt(o.grp, {x: L, y: o.y - 6, class: 'grp'}, svg); return; }", "      if (o.ticks) { for (var w5 = 1990; w5 <= 2020; w5 += 5) txt(String(w5), {x: x(w5 - Y0) + bw / 2, y: o.y, 'text-anchor': 'middle', class: 'tick'}, svg); return; }\n      if (o.grp) { txt(o.grp, {x: L, y: o.y - 6, class: 'grp'}, svg); return; }")
open(p, 'w', encoding='utf-8').write(s); print('patched: %d anchors found' % n)
