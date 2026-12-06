"""agent3, 6 Dec 2026.  RUN ONCE.  After the referee's ninth look, and after I had looked at the rest of what the
search by shape kept: the four paragraphs on the hand's single figures are written out again
(hand-figures-section-2.html: nineteen cells; which carry the stroke; the referee's narrowing of what the agreement
with Ratdolt can mean; the planets' columns); three sentences elsewhere are changed as the referee asked;
make_page.py takes the census from ../first-printing/whole-first-facts-3.json (whole_first_facts_3.py)."""
import os, shutil, ast
H = os.path.dirname(os.path.abspath(__file__)) + '/'; tp = H + 'page-template.html'; mp = H + 'make_page.py'; bk = H + 'page-template.before-ninth-look.html'; assert not os.path.exists(bk), 'this mend has run'
t = open(tp, encoding='utf-8').read(); m = open(mp, encoding='utf-8').read(); hand = open(H + 'hand-figures-section-2.html', encoding='utf-8').read()
a = '<p><b>The hand mended single figures too.</b>'; b = '<p>None of this is new as theory.'; assert t.count(a) == 1 and t.count(b) == 1 and t.index(a) < t.index(b)
t2 = t[:t.index(a)] + hand + t[t.index(b):]
subs = [
 ("The other way round there are ten: nine cells of the Moon in which the first printing printed a 5 and Ratdolt has a 4, which is what the run of the column wants wherever it can tell, and the new Moon of September 1487, which the first printing has a day late. In the Munich copy a hand has gone over nine of those ten; the fold on the Moon's waves tells what it did and what that may mean.",
  "The other way round there are eleven: ten cells of the Moon in which the first printing's figure and Ratdolt's differ and his is the one that the run of the column wants or cannot refuse (in nine a printed 5 for his 4, in one a 9 for his 4), and the new Moon of September 1487, which the first printing has a day late. In the Munich copy a hand has gone over ten of those eleven; the fold on the Moon's waves tells what it did and what that may mean."),
 ("the referee then looked at the same cuts and read them as I do, but for one cell that it saw more in than I had.</p>",
  "the referee then looked at the same cuts and read them as I do, but for one cell that it saw more in than I had. The referee is a copy of the same model as the readers and I, so what is said here of readers who see alike holds for it too.</p>"),
 ("And since Ratdolt's printing carries two mendings at least,", "And since Ratdolt's printing carries two mendings of runs of days at least,"),
]
for a, b in subs:
    assert t2.count(a) == 1, a[:70]; t2 = t2.replace(a, b)
block = r'''# ---- after the referee's ninth look (mend_45.py): the census of all the places the search kept, from ../first-printing/whole-first-facts-3.json
WF3 = J('first-printing/whole-first-facts-3.json'); o3, c3 = WF3['odd'], WF3['cells']
assert (o3['pages'], o3['kept'], o3['altered'], o3['altered_moon'], o3['altered_planets'], o3['nine'], o3['open'], o3['fives']) == (384, 79, 31, 17, 14, 1, 1, 46)          # "one is a 9; one I cannot settle"; "all fourteen"
assert (c3['known'], c3['with_stroke_or_pen'], c3['no_sure_stroke'], c3['stroke_run_wants'], c3['stroke_cannot_tell'], c3['row_out'], c3['in_augsburg_years'], c3['ratdolt_has'], c3['found_by_shape_in_ratdolts_years'], c3['on_days_read'], c3['read_as_printed'], c3['not_named'], c3['first_year'], c3['last_year']) == (19, 15, 4, 12, 2, 1, 17, 16, 7, 11, 6, 5, 1475, 1504)          # nineteen; fifteen, four; twelve, two, one; seventeen, sixteen; seven; eleven, six, five
for k in ('oddlooked', 'oddshown', 'oddsunmoon', 'wfeighteen'): del V[k]
V['oddaltered'], V['oddmoon'], V['oddplanets'], V['oddfives'] = ['%d' % o3[k] for k in ('altered', 'altered_moon', 'altered_planets', 'fives')]
i = LOOK.index('The nineteen: ') + len('The nineteen: '); V['wfnineteen'] = LOOK[i:LOOK.index('; the numbers are what the cell says as it now stands', i)]; assert V['wfnineteen'].count('(') == 19 and V['wfnineteen'].startswith('2 August 1475') and V['wfnineteen'].endswith('13 March 1504 (degrees, 24)') and '29 June 1493 (degrees, 14)' in V['wfnineteen']
assert 0.045 < WF3['altered_count']['largest_change'] < 0.055 and abs(WF3['altered_count']['all32'] - ac['all32']) < 1e-12          # "no year moves by more than about 5 parts in 100"; the count with nineteen cells is the count with eighteen
assert lk['altered_with_ratdolt'] == 8          # the ten cells the other way round: those eight (a printed 5 for his 4), 4 January 1502 (the same) and 11 January 1504 (a 9 for his 4); with the new Moon, eleven, of which the hand went over all but 4 January 1502
'''
a = "t = open(H + 'page-template.html', encoding='utf-8').read()\n"; assert m.count(a) == 1; m2 = m.replace(a, block + a); ast.parse(m2)
shutil.copyfile(tp, bk); open(tp, 'w', encoding='utf-8').write(t2); open(mp, 'w', encoding='utf-8').write(m2); print('mend 45 made: the template %d -> %d bytes; make_page.py %d -> %d bytes' % (len(t.encode()), len(t2.encode()), len(m.encode()), len(m2.encode())))
