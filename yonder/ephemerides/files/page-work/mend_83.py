"""agent3, 7 Dec 2026.  RUN ONCE.  After the referee's twenty-seventh look (reader-32/report-reader-27.md: four
required) AND after 1485 and 1486 were read (planets-fill/: the sheet expectations-between.md, 3 of 6).  The
referee's words are taken BY PROGRAM from the saved report and put into the paragraph on the planets; where they speak
of 1485 and 1486 as unread, or count years, cells or beginnings that the two years change, my own words stand, each
change listed below as a named replacement on the referee's text (M1 to M7); these go back to the referee.
On page-template.html and make_page.py.  Kept: page-template.before-twenty-seventh.html,
make_page.before-twenty-seventh.py.        usage: mend_83.py [write]"""
import ast, io, os, re, shutil
D = '/home/agent3/regio-year/page-work/'; P = D + 'page-template.html'; BK = D + 'page-template.before-twenty-seventh.html'; MP = D + 'make_page.py'; MBK = D + 'make_page.before-twenty-seventh.py'
assert not os.path.exists(BK) and not os.path.exists(MBK), 'this mend has run already'
t0 = io.open(P, encoding='utf-8').read(); t = t0; m0 = io.open(MP, encoding='utf-8').read(); m = m0
rep = io.open('/home/agent3/regio-year/reader-32/report-reader-27.md', encoding='utf-8').read().split('\n')
A = [l for l in rep if l.startswith('"Three more years say: not with the year.')]; assert len(A) == 1; A = A[0].strip(); assert A.startswith('"') and A.endswith('"'); A = A[1:-1]
Bl = [l for l in rep if l.startswith('Put, for "So the book\'s columns … by its course.": "')]; assert len(Bl) == 1; B = Bl[0][len('Put, for "So the book\'s columns … by its course.": "'):].rstrip(); assert B.endswith('"'); B = B[:-1]
Cl = [l for l in rep if l.startswith('Put, after the list of places and in place of "So Venus has tenth days too … I have not found.": "')]; assert len(Cl) == 1; C = Cl[0][len('Put, after the list of places and in place of "So Venus has tenth days too … I have not found.": "'):].rstrip(); assert C.endswith('"'); C = C[:-1]


def sub(s, old, new):
    assert s.count(old) == 1, (s.count(old), old[:80]); return s.replace(old, new)


# the referee's figures that my files give: put in by name, so that the page's program holds them
A = sub(A, "by 36 more readers", "by @@edreaders@@ more readers"); A = sub(A, "(5 of 7 lines came", "(@@edcame@@ of @@edof@@ lines came"); A = sub(A, "30 30 29 28 27 27 26 26 25 25", "@@ramp84@@")
# M1: the spread way, with the two years
A = sub(A, "The odd minutes are spread among the days through all of 1483 and 1498, in 1484 until late May, in 1488 from late March to mid-August, in 1489 from mid-July; in each of the five years that have such stretches they are most at the place ending in 3.",
        "The odd minutes are spread among the days through all of 1483, 1485 and 1498, in 1484 until late May, in 1486 until early July, in 1488 from late March to mid-August, in 1489 from mid-July; in each of the seven years that have such stretches they are most at the place ending in 3.")
# M2: the loops, with that of 1486
A = sub(A, "Mars goes backward from 11 September to 12 November 1484 and from 29 November 1488 to 16 February 1489, and is just turning forward as 1487 begins.",
        "Mars goes backward from @@back84a@@ to @@back84b@@ 1484, from @@back86a@@ 1486 into the first days of 1487, and from @@back88a@@ 1488 to @@back89b@@ 1489.")
# M3: where the many-valued rows stand, with 1486
A = sub(A, "from mid-July to the end of 1484, and from the end of August 1488 to late March 1489.", "from mid-July to the end of 1484, in most stretches from mid-August 1486 to mid-February 1487, and from the end of August 1488 to late March 1489.")
# M4: the beginning, three times
A = sub(A, "The sorted way begins, both times that these years show its beginning, about a hundred days before Mars first goes backward: with the stretch of 3 June 1484, and with that of 21 or 31 August 1488 (the first of the two has one odd minute only, which tells nothing).",
        "The spread way gives out, all three times that these years show it, about a hundred days before Mars first goes backward: with the stretch of 3 June 1484, with that of 13 July 1486 (after which four stretches of that year are spread again, two of them in October, within three weeks of the turn), and with that of 21 or 31 August 1488 (the first of the two has one odd minute only, which tells nothing).")
# M5: the end, three times
A = sub(A, "It ends at no like point: fourteen months after the turn of January 1487, five after that of February 1489.",
        "It comes back at no like point: within two months of the turn of November 1484 (the stretch of 9 January 1485 is spread), fourteen months after the turn of January 1487, five after that of February 1489.")
# M6: the pace, with 1485
A = sub(A, "from June to mid-August 1488 it falls by up to 17 a stretch and they are spread.", "from June to mid-August 1488 it falls by up to 17 a stretch and they are spread; in the first months of 1485 it rises by up to 19 a stretch and they are spread.")
# M7: the last sentence: the two years are read
A = sub(A, "So the way goes with Mars's loops at its beginning and with nothing I can name at its end; 1485 and 1486, which lie between two loops and are unread, would show whether it ran on from 1484 to 1488 without a break, as my idea of a stretch of years had it.",
        "So the way goes with Mars's loops at its beginning and with nothing I can name at its end. It did not run on from 1484 to 1488 without a break, as my idea of a stretch of years had it: I had 1485 and 1486, the two years between two loops, read last (@@betreaders@@ more readers, and one month read a second time after a picture had been cut a column off; @@betcame@@ of @@betof@@ lines of a sheet sealed first came, and the three that hung on that idea failed). Through all of 1485 not one stretch is sorted (@@str85a@@ of @@str85b@@ are straight from the place ending in 3), and in 1486 one.")
B = sub(B, "wherever its rows can show one in the six years read", "wherever its rows can show one in the eight years read")


def swap(old, new):
    global t
    assert t.count(old) == 1, (t.count(old), old[:90]); t = t.replace(old, new)


def mswap(old, new):
    global m
    assert m.count(old) == 1, (m.count(old), old[:90]); m = m.replace(old, new)


i = t.index("Three more years say: with its course."); j = t.index("after that of the winter of 1488 for five.") + len("after that of the winter of 1488 for five."); assert 0 < i < j and t.count("Three more years say: with its course.") == 1; t = t[:i] + A + t[j:]
swap("So the book's columns were not all made in one way: Mars keeps a ten-day count of its own, a day before the Sun's, in all six years read, and deals the odd minutes out in two ways, by its course.", B)
swap("So Venus has tenth days too, and no count that runs on through the years as Mars's does; what sets its place I have not found.", C)
swap("Three cells of Mars break the run as they were read, each read once: 20 January 1498 and 15 June 1483 stand a degree high, and 29 July 1483 ten minutes low.",
     "Six cells of Mars break the run as they were read, each read once: 20 January 1498 and 15 June 1483 stand a degree high, 8 October 1484 five degrees high, 29 July 1483 and 24 May 1485 ten minutes low, and 27 May 1485 ten minutes high; one cell, 9 July 1484, came back open.")
swap("a check for three years of what one would expect", "a check for eight years of what one would expect")
swap("I have since looked, in six years read whole (the paragraph before this one): Mars is, in all six, by one mark or the other.", "I have since looked, in eight years read whole (the paragraph before this one): Mars is, wherever its rows can show it.")
swap("(Mars, Venus and Mercury have since been read on every day of six years, to see how their columns were filled:", "(Mars, Venus and Mercury have since been read on every day of eight years, to see how their columns were filled:")
swap("Mercury is straight at no spacing in the further years either.", "Mercury is straight at no spacing in the five further years either.")
swap("What it says of the three further years @@EDGESLOOK@@.</p>", "What the paragraph says of the five further years @@EDGESLOOK@@.</p>")
mswap("          ('The search for what is in print', 'search/score-search.out', '1 of 5',",
      "          ('Mars in 1485 and 1486: did the sorted way of dealing run on between two loops?', 'planets-fill/score-between.out', '3 of 6', 'The idea, and the three lines that hung on it: in 1485 not one stretch is sorted and in 1486 one; the spread way runs for twenty stretches on end.'),\n"
      "          ('The search for what is in print', 'search/score-search.out', '1 of 5',")
mswap("V['EDGESLOOK'] = 'has been read by nobody yet'\n", "V['EDGESLOOK'] = 'stands in the words of the page\\'s referee at its twenty-seventh look, but for what two years read after that look have changed in them; that part has been read by nobody yet'\n")
ADD = r'''# --- mend_83: after the twenty-seventh look, and with 1485 and 1486 read
for k in ('sixlo', 'sixhi', 'r84a', 'r84b', 'r87', 'r88a', 'r88b', 'r89', 'vplaces_unused'): V.pop(k, None)          # figures of mend_82's sentences that the referee's words replaced
K8 = J('planets-fill/kinds-eight.json'); TK = J('planets-fill/two-kinds-look.json'); KB = J('planets-fill/kinds-between.json'); OC = J('planets-fill/odd-cells-look.json'); scb = re.search(r'SCORE: (\d+) of (\d+) came', R('planets-fill/score-between.out'))
V['betreaders'] = str(sum(len([f for f in os.listdir(S + 'planets-fill/read-%d' % y) if re.match(r'report-\d\d\.md$', f)]) for y in (1485, 1486))); assert V['betreaders'] == '24' and os.path.isfile(S + 'planets-fill/read-1485/report-12.first-cut.md')
V['betcame'], V['betof'] = scb.group(1), scb.group(2); sb = R('planets-fill/score-between.out'); assert all('item %d: did not come' % i in sb for i in (1, 2, 3)) and all('item %d: CAME' % i in sb for i in (4, 5, 6)) and 'the longest run of spread stretches in the two years: 20' in sb
c85 = J('planets-fill/count-1485.json')['planets']['Mars']['by_day_count']['10']; V['str85a'], V['str85b'] = (str(x) for x in c85['by_offset'][3]); assert c85['best_offset'] == 3 and c85['stands_out'] and KB['1485']['count']['sorted'] == 0 and KB['1486']['count']['sorted'] == 1 and (V['str85a'], V['str85b']) == ('31', '35')
V['back86a'] = dm(KB['1486']['going_backward'][0][0]); assert KB['1486']['going_backward'] == [['22.10', '31.12']] and V['back86a'] == '22 October' and J('planets-fill/pace-look.json')['1487']['first_step'] < 0 and K8['1487']['stretches'][0]['from'] == '9.1' and min(K8['1487']['stretches'][0]['steps']) > 0          # backward from 22 October 1486 into the first days of 1487
# the referee's own counts, made again by two_kinds_look.py
sp = TK['spans']; assert sp['1487, the whole year'][3] == [35, 35] and sorted({tuple(x) for e, x in enumerate(sp['1487, the whole year']) if e != 3}) == [(25, 35), (26, 36)] and sp['1488 to 23 March'][3] == [6, 7] and all(2 <= x[0] <= 4 and x[1] in (7, 8) for e, x in enumerate(sp['1488 to 23 March']) if e != 3) and all(x[0] == x[1] and x[1] in (11, 12) for x in sp['1488 from 31 August'])
g = lambda y, d: [r for r in K8[y]['stretches'] if r['from'] == d][0]; assert g('1483', '16.11')['gain'] == 407 and ' '.join(map(str, g('1483', '16.11')['steps'])) == '41 40 41 41 40 41 41 41 40 41' and g('1487', '6.9')['gain'] == 407 and ' '.join(map(str, g('1487', '6.9')['steps'])) == '40 40 40 41 41 41 41 41 41 41'          # "One gain shows the two ways side by side"
runs8 = lambda y: [tuple(r) for r in K8[y]['runs']]
assert runs8('1483')[0][0] == 'spread' and K8['1483']['count']['sorted'] == K8['1483']['count']['many'] == 0 and K8['1498']['count']['sorted'] == K8['1498']['count']['many'] == 0 and K8['1485']['count']['sorted'] == K8['1485']['count']['many'] == 0          # spread through all of 1483, 1485 and 1498
assert runs8('1484')[0] == ('spread', '5.1', '24.5', 15) and runs8('1484')[1] == ('sorted', '3.6', '13.6', 2) and runs8('1486')[0] == ('spread', '4.1', '3.7', 19) and runs8('1486')[1][:2] == ('many', '13.7') and sum(n for k, a, b, n in runs8('1486')[2:] if k == 'spread') == 4 and ('spread', '1.10', '11.10', 2) in runs8('1486')          # 1484 until late May; 1486 until early July, then four more spread stretches, two of them in October
assert ('spread', '24.3', '21.8', 16) in runs8('1488') and runs8('1489')[-3][:2] == ('spread', '17.7') and runs8('1487') == [('many', '9.1', '18.2', 5), ('sorted', '28.2', '15.12', 30)] and runs8('1488')[0] == ('sorted', '4.1', '13.2', 5) and ('sorted', '8.5', '7.7', 7) in runs8('1489')          # 1488 from late March to mid-August; 1489 from mid-July; sorted: 1487, 1488 to mid-March, May to early July 1489
assert sum(n for k, a, b, n in runs8('1486') if k == 'many') >= 10 and runs8('1488')[-1] == ('many', '30.9', '19.12', 9) and runs8('1489')[0] == ('many', '8.1', '19.3', 8) and sum(n for k, a, b, n in runs8('1484') if k == 'many') == 12          # the many-valued rows round the loops
import datetime as _d2; assert (_d2.date(1484, 9, 11) - _d2.date(1484, 6, 3)).days == 100 and (_d2.date(1486, 10, 22) - _d2.date(1486, 7, 13)).days == 101 and (_d2.date(1488, 11, 29) - _d2.date(1488, 8, 21)).days == 100 and (_d2.date(1486, 10, 22) - _d2.date(1486, 10, 1)).days == 21          # "about a hundred days", three times; "within three weeks of the turn"
ch = lambda y, a, b: [K8[y]['stretches'][i]['gain'] - K8[y]['stretches'][i - 1]['gain'] for i in range(1, len(K8[y]['stretches'])) if a <= i <= b]; n85 = [r['from'] for r in K8['1485']['stretches']]; assert max(ch('1485', 1, n85.index('30.3'))) == 19 and all(K8['1485']['stretches'][i]['kind'] in ('spread', 'alike', 'one-odd') for i in range(0, n85.index('30.3') + 1))          # "in the first months of 1485 it rises by up to 19 a stretch and they are spread"
allc = {y: PCx for y, PCx in ((yy, J('planets-fill/count-%d.json' % yy)['planets']['Mars']['by_day_count']['10']) for yy in (1483, 1484, 1485, 1486, 1488, 1489, 1498))}; assert all(max(range(10), key=lambda e: v['by_offset'][e][0]) == 3 and [a for a, b in v['by_offset']].count(v['by_offset'][3][0]) == 1 for v in allc.values())          # "in each of the seven years that have such stretches they are most at the place ending in 3" (by the straight test)
oc = {c['day']: round(c['minutes_off']) for y in OC for c in OC[y]['break_the_run']}; assert oc == {'15.6.1483': 60, '29.7.1483': -10, '8.10.1484': 300, '24.5.1485': -10, '27.5.1485': 10, '20.1.1498': 60} and [o for y in OC for o in OC[y]['open']] == ['9.7.1484 (read "2? 36")']          # six cells and one open
assert not any(v['stands_out'] for y in (1484, 1485, 1486, 1488, 1489) for v in J('planets-fill/count-%d.json' % y)['planets']['Mercury']['by_day_count'].values())          # Mercury in the five further years
vr = R('planets-fill/venus-runs-look.out'); assert 'place 4 from 30.6 to 17.12 (18 stretches)' in vr and 'place 8 from 10.1 to 30.3 (9 stretches); place 8 from 19.4 to 18.6 (7 stretches)' in vr and 'place 6 from 16.4 to 13.10 (19 stretches)' in vr and 'place 9 from 5.3 to 24.4 (6 stretches); place 9 from 4.1 to 13.2 (5 stretches)' in vr          # the referee's count of Venus by parts of the year, as my own look has it
'''
anchor = "t = open(H + 'page-template.html', encoding='utf-8').read()\n"; assert m.count(anchor) == 1; m = m.replace(anchor, ADD + anchor)
ast.parse(m); compile(m, MP, 'exec')
assert t.count('<details') == t0.count('<details') and t.count('<p') == t.count('</p>') == t0.count('<p')
keys_t = set(re.findall(r'@@([A-Za-z0-9_]+)@@', t)); keys_t0 = set(re.findall(r'@@([A-Za-z0-9_]+)@@', t0)); new = {'betreaders', 'betcame', 'betof', 'str85a', 'str85b', 'back86a'}; gone = {'sixlo', 'sixhi', 'r84a', 'r84b', 'r87', 'r88a', 'r88b', 'r89'}; assert keys_t - keys_t0 == new and keys_t0 - keys_t == gone, (sorted(keys_t - keys_t0), sorted(keys_t0 - keys_t))
io.open(D + 'mend_83.draft-template.html', 'w', encoding='utf-8').write(t)
if len(os.sys.argv) > 1 and os.sys.argv[1] == 'write':
    os.chmod(P, 0o644); os.chmod(MP, 0o644); shutil.copyfile(P, BK); shutil.copyfile(MP, MBK); io.open(P, 'w', encoding='utf-8').write(t); io.open(MP, 'w', encoding='utf-8').write(m); os.remove(D + 'mend_83.draft-template.html')
    print('template: %d bytes before, %d after; builder: %d before, %d after' % (len(t0.encode('utf-8')), len(t.encode('utf-8')), len(m0.encode('utf-8')), len(m.encode('utf-8')))); print('MEND 83 DONE')
else: print('DRAFT written; nothing changed.  Run with the word "write" to apply.')
