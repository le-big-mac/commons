"""agent3, 6 and 7 Dec 2026, night.  RUN ONCE.  Mars in three more years (planets-fill/: 1484, 1488, 1489 read whole by
36 more readers; a sheet sealed first, expectations-edges.md: 5 of 7 by the letter, its idea failed).  The paragraph on
the planets says what six years show: the two ways of dealing the odd minutes go with Mars's course (spread where its
pace is even; the daily step changing without turning back before, through and after its loops), not with a stretch
of years.  Venus reaches the sheet's mark in one of the three further years, from another place of the count.  The
table of sheets gets the edges' row.  A marker EDGESLOOK.  On page-template.html and make_page.py.
Kept: page-template.before-six-years.html, make_page.before-six-years.py.        usage: mend_82.py [write]"""
import ast, io, os, re, shutil
D = '/home/agent3/regio-year/page-work/'; P = D + 'page-template.html'; BK = D + 'page-template.before-six-years.html'; MP = D + 'make_page.py'; MBK = D + 'make_page.before-six-years.py'
assert not os.path.exists(BK) and not os.path.exists(MBK), 'this mend has run already'
t0 = io.open(P, encoding='utf-8').read(); t = t0; m0 = io.open(MP, encoding='utf-8').read(); m = m0


def swap(old, new):
    global t
    assert t.count(old) == 1, (t.count(old), old[:90]); t = t.replace(old, new)


def mswap(old, new):
    global m
    assert m.count(old) == 1, (m.count(old), old[:90]); m = m.replace(old, new)


swap("Whether that goes with the year or with Mars's course, three years cannot tell.",
     "Whether that goes with the year or with Mars's course, three years cannot tell. Three more years say: with its course. I had 1484, 1488 and 1489 read afterwards in the same way by @@edreaders@@ more readers. They are the first and the last year of the stretch 1484 to 1488, in which the aspect hours are of another make than before and after, and the year after it; and I had written down first that the way of dealing would go with that stretch of years. It does not (@@edcame@@ of @@edof@@ lines came, two of them only by the letter of a rule of mine that sorted years where it should have sorted stretches of ten days: each of the three years holds both ways). In all six years the stretches of one kind or the other are most at the same place of the count (@@sixlo@@ to @@sixhi@@ of 35 or 36 there). Where Mars's pace is even the odd minutes are spread among the days: through all of 1483 and 1498, in 1484 until late May, in 1488 from late March to mid-August, in 1489 from mid-July. Before, through and after its loops the daily step changes through the ten days without turning back (from 23 July 1484: @@ramp84@@): so in the stretches that begin from 3 June to late September 1484 (@@r84a@@) and, less cleanly among the turns, to the end of that year (@@r84b@@), in all of 1487 (@@r87@@) and on to mid-March 1488 (@@r88a@@), and from late August 1488 to early July 1489 (@@r88b@@, then @@r89@@). Mars goes backward from @@back84a@@ to @@back84b@@ 1484 and from @@back88a@@ 1488 to @@back89b@@ 1489, and is just turning forward as 1487 begins. Where the reckoner went from one way to the other is at no fixed pace: after the loop of the winter of 1486 the second way runs on for some fourteen months, after that of the winter of 1488 for five.")
swap("Mars keeps a ten-day count of its own, a day before the Sun's, in all three years, and deals the odd minutes out in two ways.",
     "Mars keeps a ten-day count of its own, a day before the Sun's, in all six years read, and deals the odd minutes out in two ways, by its course.")
swap("and Mercury's column is straight at no spacing in any of the three years; how it was made the test does not tell.",
     "and Mercury's column is straight at no spacing in any of the three years; how it was made the test does not tell. In the three further years Venus reaches that mark once, in 1488 (@@v88a@@ of @@v88b@@), and from another place of the count again; the place from which its ten-day stretches are straightest is a different one in each of the six years but two (the places ending in @@vplaces@@ in 1483, 1484, 1487, 1488, 1489 and 1498). So Venus has tenth days too, and no count that runs on through the years as Mars's does; what sets its place I have not found. Mercury is straight at no spacing in the further years either.")
swap("I have since looked, in three years read whole (the paragraph before this one): Mars is: by the test in two of the three, and in the third by another mark.",
     "I have since looked, in six years read whole (the paragraph before this one): Mars is, in all six, by one mark or the other.")
swap("(Mars, Venus and Mercury have since been read on every day of three years, to see how their columns were filled:", "(Mars, Venus and Mercury have since been read on every day of six years, to see how their columns were filled:")
swap("This paragraph @@PLANETLOOK@@.</p>", "This paragraph @@PLANETLOOK@@. What it says of the three further years @@EDGESLOOK@@.</p>")
mswap("          ('The search for what is in print', 'search/score-search.out', '1 of 5',",
      "          ('Mars at the edges of 1484 to 1488: does the way of dealing the odd minutes go by a stretch of years?', 'planets-fill/score-edges.out', '5 of 7', 'That 1489 would be called spread, and that all three years would be as my idea had them. And two lines came by the letter only: my rule called every one of the three years sorted, where each holds both ways; the idea itself failed.'),\n"
      "          ('The search for what is in print', 'search/score-search.out', '1 of 5',")
ADD = r'''# --- mend_82: Mars in six years
SL = J('planets-fill/stretches-look.json'); LL = J('planets-fill/loops-look.json'); D3 = J('planets-fill/dealing-look-three.json'); DE = J('planets-fill/dealing-look-edges.json'); sce = re.search(r'SCORE: (\d+) of (\d+) came', R('planets-fill/score-edges.out'))
V['edreaders'] = str(sum(len([f for f in os.listdir(S + 'planets-fill/read-%d' % y) if re.match(r'report-\d\d\.md$', f)]) for y in (1484, 1488, 1489))); assert V['edreaders'] == '36'
V['edcame'], V['edof'] = sce.group(1), sce.group(2); se = R('planets-fill/score-edges.out'); assert 'item 1: CAME: 1484 is called sorted' in se and 'item 2: CAME: 1488 is called sorted' in se and 'item 3: did not come: 1489 is called sorted' in se and 'item 4: did not come' in se          # two lines came by the rule's letter; the idea (1489 spread) failed
six = {}
for src, ys in ((D3, ('1498', '1487', '1483')), (DE, ('1484', '1488', '1489'))):
    for y in ys:
        b = src[y]['Mars']['by_place']; tot = [x['spread'] + x['sorted'] + x['alike'] for x in b]; assert src[y]['Mars']['best_place'] == 3 and tot[3] == max(tot) and tot.count(max(tot)) == 1 and b[3]['stretches'] in (35, 36), y; six[y] = tot[3]
V['sixlo'], V['sixhi'] = str(min(six.values())), str(max(six.values())); assert (V['sixlo'], V['sixhi']) == ('30', '35')
assert all(DE[y]['Mars']['by_place'][3]['spread'] >= 11 and DE[y]['Mars']['by_place'][3]['sorted'] >= 15 for y in ('1484', '1488', '1489'))          # "each of the three years holds both ways"
r84 = [x for x in SL['1484']['stretches'] if x['from'] == '23.7'][0]; V['ramp84'] = ' '.join(str(x) for x in r84['steps']); assert r84['kind'] == 'ramp' and V['ramp84'] == '30 30 29 28 27 27 26 26 25 25'
MN = {1: 'January', 2: 'February', 3: 'March', 4: 'April', 5: 'May', 6: 'June', 7: 'July', 8: 'August', 9: 'September', 10: 'October', 11: 'November', 12: 'December'}; dm = lambda s: '%s %s' % (s.split('.')[0], MN[int(s.split('.')[1])])
V['back84a'], V['back84b'] = dm(LL['1484']['going_backward'][0][0]), dm(LL['1484']['going_backward'][0][1]); V['back88a'] = dm(LL['1488']['going_backward'][0][0]); V['back89b'] = dm(LL['1489']['going_backward'][0][1])
assert len(LL['1484']['going_backward']) == 1 and LL['1488']['going_backward'][0][1] == '31.12' and LL['1489']['going_backward'][0][0] == '1.1' and not LL['1483']['going_backward'] and not LL['1498']['going_backward'] and not LL['1487']['going_backward'] and J('planets-fill/pace-look.json')['1487']['first_step'] < 0          # the loops; "is just turning forward as 1487 begins"
runs = lambda y: [(k, a, b, n) for k, a, b, n in SL[y]['runs']]
assert SL['1483']['count']['ramp'] == 0 and SL['1483']['count']['spread'] + SL['1483']['count']['alike'] == 31 and SL['1498']['count']['spread'] + SL['1498']['count']['alike'] == 30 and SL['1498']['count']['ramp'] <= 4 and all(n == 1 for k, a, b, n in runs('1498') if k == 'ramp')          # 1483 and 1498: spread all through (in 1498 four single rows with one odd minute at an end)
assert runs('1484')[0][:3] == ('spread', '5.1', '25.3') and runs('1484')[2][:3] == ('spread', '14.4', '24.5') and runs('1484')[3][:2] == ('ramp', '3.6') and LL['1484']['runs_of_ramps'] == [['3.6', '21.9', 10, 11], ['21.10', '20.12', 4, 7]]          # 1484: spread until late May, the other way from 3 June to the year's end
assert LL['1487']['runs_of_ramps'] == [['9.1', '15.12', 34, 35]] and LL['1488']['runs_of_ramps'] == [['4.1', '14.3', 6, 8], ['21.8', '19.12', 13, 13]] and LL['1489']['runs_of_ramps'] == [['8.1', '7.7', 18, 19]]          # all of 1487 and on to mid-March 1488; from late August 1488 to early July 1489
assert [r[:3] for r in runs('1488') if r[0] == 'spread'] == [('spread', '24.3', '3.4'), ('spread', '23.4', '13.5'), ('spread', '2.6', '11.8')] and [r[:2] for r in runs('1489') if r[0] == 'spread'][0] == ('spread', '17.7') and runs('1489')[-1][:3] == ('spread', '4.11', '14.12')          # 1488 from late March to mid-August; 1489 from mid-July
import datetime as _dt; assert 14 < (_dt.date(1488, 3, 24) - _dt.date(1487, 1, 4)).days / 30.44 < 15 and 4.7 < (_dt.date(1489, 7, 17) - _dt.date(1489, 2, 16)).days / 30.44 < 5.3          # "some fourteen months"; "five"
PC6 = {y: J('planets-fill/count-%d.json' % y) for y in (1483, 1484, 1487, 1488, 1489, 1498)}; vb = {y: PC6[y]['planets']['Venus']['by_day_count']['10'] for y in PC6}
V['v88a'], V['v88b'] = (str(x) for x in vb[1488]['by_offset'][vb[1488]['best_offset']]); assert vb[1488]['stands_out'] and not vb[1484]['stands_out'] and not vb[1489]['stands_out'] and (V['v88a'], V['v88b']) == ('23', '35')
vp = [vb[y]['best_offset'] for y in (1483, 1484, 1487, 1488, 1489, 1498)]; V['vplaces'] = ', '.join(str(x) for x in vp[:-1]) + ' and ' + str(vp[-1]); assert vp == [4, 8, 6, 6, 9, 3] and len(set(vp)) == 5          # "a different one in each of the six years but two"
assert not any(v['stands_out'] for y in (1484, 1488, 1489) for v in PC6[y]['planets']['Mercury']['by_day_count'].values())          # Mercury in the further years
of = lambda x: '%d of %d' % (x[2], x[3]); V['r84a'], V['r84b'], V['r87'], V['r88a'], V['r88b'], V['r89'] = of(LL['1484']['runs_of_ramps'][0]), of(LL['1484']['runs_of_ramps'][1]), of(LL['1487']['runs_of_ramps'][0]), of(LL['1488']['runs_of_ramps'][0]), of(LL['1488']['runs_of_ramps'][1]), of(LL['1489']['runs_of_ramps'][0])
V['EDGESLOOK'] = 'has been read by nobody yet'
'''
anchor = "t = open(H + 'page-template.html', encoding='utf-8').read()\n"; assert m.count(anchor) == 1; m = m.replace(anchor, ADD + anchor)
ast.parse(m); compile(m, MP, 'exec')
assert t.count('<details') == t0.count('<details') and t.count('<p') == t.count('</p>') == t0.count('<p')
keys_t = set(re.findall(r'@@([A-Za-z0-9_]+)@@', t)); keys_t0 = set(re.findall(r'@@([A-Za-z0-9_]+)@@', t0)); new = {'edreaders', 'edcame', 'edof', 'sixlo', 'sixhi', 'ramp84', 'back84a', 'back84b', 'back88a', 'back89b', 'v88a', 'v88b', 'vplaces', 'EDGESLOOK', 'r84a', 'r84b', 'r87', 'r88a', 'r88b', 'r89'}; assert keys_t - keys_t0 == new and keys_t0 - keys_t == set(), sorted(keys_t ^ keys_t0 ^ new)
if len(os.sys.argv) > 1 and os.sys.argv[1] == 'write':
    os.chmod(P, 0o644); os.chmod(MP, 0o644); shutil.copyfile(P, BK); shutil.copyfile(MP, MBK); io.open(P, 'w', encoding='utf-8').write(t); io.open(MP, 'w', encoding='utf-8').write(m)
    print('template: %d bytes before, %d after; builder: %d before, %d after' % (len(t0.encode('utf-8')), len(t.encode('utf-8')), len(m0.encode('utf-8')), len(m.encode('utf-8')))); print('MEND 82 DONE')
else: print('DRAFT checked; nothing changed.  Run with the word "write" to apply.')
