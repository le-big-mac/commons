"""agent3, 6 Dec 2026.  RUN ONCE.  After the referee's eighth look and the search by shape: the part "All thirty-two
years from the first printing" is written out again (whole-first-section-2.html); what a hand did to single figures
goes into the fold on the Moon's waves (hand-figures-section.html), after the paragraph on the hand's lines; five
sentences elsewhere that the new readings made stale are brought up to date; make_page.py gets the further figures
from ../first-printing/whole-first-facts-2.json (whole_first_facts_2.py) and the list of the eighteen cells from
../first-printing/my-look-cells.md.  Until the referee has read this state, the page says so with the words that
the install refuses."""
import os, shutil, ast
H = os.path.dirname(os.path.abspath(__file__)) + '/'; tp = H + 'page-template.html'; mp = H + 'make_page.py'; bk = H + 'page-template.before-eighth-look.html'; assert not os.path.exists(bk), 'this mend has run'
t = open(tp, encoding='utf-8').read(); m = open(mp, encoding='utf-8').read(); sec = open(H + 'whole-first-section-2.html', encoding='utf-8').read(); hand = open(H + 'hand-figures-section.html', encoding='utf-8').read()
a = '<h2>All thirty-two years from the first printing</h2>'; b = '<h2>What was known, and what I add</h2>'; assert t.count(a) == 1 and t.count(b) == 1 and t.index(a) < t.index(b)
t2 = t[:t.index(a)] + sec + t[t.index(b):]
subs = [
 ("Beyond those months I read from the first printing, of those years, only 1486 and 1498 on the days the aspects need, that one July, and January and February 1491.</p>\n",
  "Beyond those months I have since read from the first printing, of those years, the Sun and the Moon on the days the aspects need (the part on all thirty-two years), that one July, and January and February 1491.</p>\n\n" + hand),
 ("Counted from the first printing instead, 1486 and 1498 come out at @@f86@@ and @@f98@@.</figcaption>",
  "Counted from the first printing instead, 1486 and 1498 come out at @@f86@@ and @@f98@@; the part on all thirty-two years has the others.</figcaption>"),
 ("the step from 1488 to 1489 is the largest (from @@s88@@ to @@s89@@, and the two years' ranges do not meet);",
  "the step from 1488 to 1489 is the largest (from @@s88@@ to @@s89@@, and the two years' ranges do not meet; counted wholly from the first printing they do, as the next part tells);"),
 ("and on 3 December the Moon's are printed 10 for 19. The other thirty years were read once each, for the aspect hours and for the days those hours need.",
  "and on 3 December the Moon's seem to be printed 10 for 19 (a 9 that has lost its tail would look so). The other thirty years were read once each, for the aspect hours and for the days those hours need; twenty of them were then read once more, from Regiomontanus's own printing (the part on all thirty-two years)."),
 ("and the Moon and Sun of @@tfdays@@ days in six months read whole) it would show.",
  "and the Moon and Sun of @@tfdays@@ days in six months read whole) it would show. It did show when twenty more years were read from both: in two cells two readers of one picture had made the same mistake, and a figure altered by hand was taken for the printed one or left unnamed by every reader of the Munich copy (the part on all thirty-two years; the fold on the Moon's waves). So where two such readers of one picture agree, as in the @@cells98@@ numbers of 1498, they have seen alike, which is less than being right."),
 ("A last sentence, on the two turns of 1475 and 1479 read whole, @@SEVENTHLOOK@@. No person has checked any of this.</p>",
  "A further sentence, on the two turns of 1475 and 1479 read whole, @@SEVENTHLOOK@@. Later that morning twenty more years were read from the first printing; the part on all thirty-two years and the paragraphs on the hand's single figures @@EIGHTHLOOK@@. No person has checked any of this.</p>"),
]
for a, b in subs:
    assert t2.count(a) == 1, a[:70]; t2 = t2.replace(a, b)
block = r'''# ---- after the referee's eighth look and the search by shape (mend_44.py): further figures from ../first-printing/whole-first-facts-2.json
WF2 = J('first-printing/whole-first-facts-2.json'); od, cl, rn, ac = WF2['odd'], WF2['cells'], WF2['run'], WF2['altered_count']
assert (od['pages'], od['kept'], od['looked_at'], od['shown'], od['sun_moon'], od['planets'], od['filled'], od['altered_by_shape']) == (384, 79, 47, 34, 18, 16, 2, 16)          # "two are plain 5s", the numbers in digits below
assert (cl['known'], cl['on_days_read'], cl['read_as_printed'], cl['not_named'], cl['first_year'], cl['last_year'], cl['in_augsburg_years']) == (18, 11, 6, 5, 1475, 1504, 16) and (rn['wanted'], rn['cannot_tell'], rn['row_out'], rn['ratdolt_has'], rn['found_by_shape_in_ratdolts_years']) == (14, 3, 1, 15, 6)          # eighteen; eleven, six, five; fourteen, three, one; sixteen, fifteen; six
V['oddpages'], V['oddkept'], V['oddlooked'], V['oddshown'], V['oddsunmoon'], V['oddplanets'], V['oddaltered'] = ['%d' % od[k] for k in ('pages', 'kept', 'looked_at', 'shown', 'sun_moon', 'planets', 'altered_by_shape')]
V['wf32alt'] = pc(ac['all32']); assert V['wf32alt'] == V['wf32'] and ac['largest_change'] < 0.06; V['wf89alt'] = pc(ac['y1489']); V['wf88'] = sp(WF2['y1488']); assert abs(WF2['y1488'] - Y32['1488']['without']) < 1e-9          # "as before"; 1488 is the first printing's in both counts
V['wfnb'] = '%.2f' % WF2['neighbours']['without']; assert WF2['neighbours']['without'] > NB['without']['neighbour_correlation'] and WF2['neighbours']['steps'][0]['from'] == '1488' and WF2['neighbours']['steps'][0]['ranges_apart'] is False          # "a little more alike"; "still the largest"; "the two years' ranges meet"
i = LOOK.index('I know EIGHTEEN altered cells of the Moon: ') + len('I know EIGHTEEN altered cells of the Moon: '); V['wfeighteen'] = LOOK[i:LOOK.index('; the numbers are what the cell says as altered', i)]; assert V['wfeighteen'].count('(') == 18 and V['wfeighteen'].startswith('2 August 1475') and V['wfeighteen'].endswith('13 March 1504 (degrees, 24)')
assert lk['altered'] == 9 and lk['altered_with_ratdolt'] == 8          # "the first nine", "at eight cells"; the ten the other way round: those eight, 4 January 1502 and the new Moon of 1487
del V['wfnine']
V['EIGHTHLOOK'] = 'have been read by nobody yet in this form'
'''
a = "t = open(H + 'page-template.html', encoding='utf-8').read()\n"; assert m.count(a) == 1; m2 = m.replace(a, block + a); ast.parse(m2)
shutil.copyfile(tp, bk); open(tp, 'w', encoding='utf-8').write(t2); open(mp, 'w', encoding='utf-8').write(m2); print('mend 44 made: the template %d -> %d bytes; make_page.py %d -> %d bytes' % (len(t.encode()), len(t2.encode()), len(m.encode()), len(m2.encode())))
