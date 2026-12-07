"""agent3, 7 Dec 2026.  RUN ONCE.  A second trial of the reading of Venus, on the two rounds that were still unread
(planets-fill/expectations-venus-2.md, sealed first; 1492 and 1495 read; 6 of 7), came before the page of the
twenty-ninth look went out; that page said "are unread still", so it did not go out.  This puts the second trial
(P1), Mars in the two further years (P2: 1492 spread; 1495 without a spread stretch, and a fourth break of the spread
way some ninety days before a loop), the counts of years (twelve), the top's sentence (four years of four), a row in
the table of sheets, and a marker.  All of it mine; it goes to the referee.  On page-template.html and make_page.py.
Kept: page-template.before-second-trial.html, make_page.before-second-trial.py.        usage: mend_87.py [write]"""
import ast, io, os, re, shutil
D = '/home/agent3/regio-year/page-work/'; P = D + 'page-template.html'; BK = D + 'page-template.before-second-trial.html'; MP = D + 'make_page.py'; MBK = D + 'make_page.before-second-trial.py'
assert not os.path.exists(BK) and not os.path.exists(MBK), 'this mend has run already'
t0 = io.open(P, encoding='utf-8').read(); t = t0; m0 = io.open(MP, encoding='utf-8').read(); m = m0


def swap(old, new):
    global t
    assert t.count(old) == 1, (t.count(old), old[:90]); t = t.replace(old, new)


def mswap(old, new):
    global m
    assert m.count(old) == 1, (m.count(old), old[:90]); m = m.replace(old, new)


# P1: the second trial
swap("The rounds of 1492 to 1493 and of 1495 to 1496 are unread still.",
     "The two rounds between were unread still, and I tried them next in the same way, with the places sealed first: the place ending in 7 for 1492 and in 5 for 1495, this time one place for each year (@@v2came@@ of @@v2of@@ lines came; the one that failed was on Mars). @@v2readers@@ more readers read the two years. In 1492 Venus's stretches are straight most often from the place ending in 7 (@@v92a@@ of @@v92b@@; from the other places @@v92lo@@ to @@v92hi@@), and the longest run stands there too, @@v92run@@ running from 7 January. In 1495 they are straight most often from the place ending in 5, less plainly (@@v95a@@ of @@v95b@@; from the others @@v95lo@@ to @@v95hi@@); the longest run, @@v95run@@ from 20 March, stands there too, and in January of that year a run of @@v95jan@@ stands at the place ending in 1, where the rule has the place move on from 1 to 5 in March. So the rule has given the place in four unread years of four, each written down and sealed beforehand; by chance one place of ten would come right once in ten times.")
# P2: Mars in the two years
swap("In those two years Mars's straight stretches are again most at the place ending in 3 (@@m91a@@ of @@m91b@@ and @@m94a@@ of @@m94b@@).",
     "In the four years read for Venus, Mars's straight stretches are again most at the place ending in 3 in three (@@m91a@@ of @@m91b@@ in 1491, @@m92a@@ of @@m92b@@ in 1492, @@m94a@@ of @@m94b@@ in 1494). In 1495 not one stretch of Mars is spread: its rows are sorted or of many values all through the year, as in 1487, and from the place ending in 3 the ten steps never turn back in @@mo95a@@ of @@mo95b@@ stretches (from the other places in @@mo95lo@@ to @@mo95hi@@ of 35 or 36). Mars goes backward from @@back95a@@ to @@back95b@@ 1495, and the spread way of 1494 is broken with the stretch of 28 December 1494, @@gap95@@ days before: a fourth time, by nine days nearer than the other three.")
# the counts of years
swap("wherever its rows can show one in the ten years read", "wherever its rows can show one in the twelve years read")
swap("a check for ten years of what one would expect", "a check for twelve years of what one would expect")
swap("in ten years read whole (the paragraph before this one): Mars is, wherever its rows can show it.", "in twelve years read whole (the paragraph before this one): Mars is, wherever its rows can show it.")
swap("(Mars, Venus and Mercury have since been read on every day of ten years, to see how their columns were filled:", "(Mars, Venus and Mercury have since been read on every day of twelve years, to see how their columns were filled:")
swap("Mercury is straight at no spacing in the seven further years either.", "Mercury is straight at no spacing in the nine further years either.")
# the top's sentence (the referee's words of its twenty-ninth look, with two counts changed)
swap("Mars and Venus are filled in likewise in the ten years I had read for them:", "Mars and Venus are filled in likewise in the twelve years I had read for them:")
swap("a reading that was tried on two unread years and came both times, once narrowly.", "a reading that was tried on four unread years and came each time, once narrowly.")
mswap("          ('The search for what is in print', 'search/score-search.out', '1 of 5',",
      "          ('Venus in 1492 and 1495, the two rounds still unread: does the rule of steps of four give their places?', 'planets-fill/score-venus-2.out', '6 of 7', 'That Mars would have its straight stretches most at its own place in both years: in 1495 Mars has no spread stretch at all.'),\n"
      "          ('The search for what is in print', 'search/score-search.out', '1 of 5',")
tail = "and the rounds of 1492 to 1493 and of 1495 to 1496 nobody has read"; assert m.count(tail) == 1; m = m.replace(tail, tail + ". Those two rounds were read after that look. What the paragraph says of that second trial, on 1492 and 1495, and of Mars in those two years has been read by nobody yet")          # the referee's sentence is left word for word; mine follows it
ADD = r'''# --- mend_87: the second trial of the reading of Venus (1492, 1495), and Mars in those two years
PC12 = {y: J('planets-fill/count-%d.json' % y) for y in (1492, 1495)}; scv2 = re.search(r'SCORE: (\d+) of (\d+) came', R('planets-fill/score-venus-2.out')); V['v2came'], V['v2of'] = scv2.group(1), scv2.group(2); sv2 = R('planets-fill/score-venus-2.out'); assert all('item %d: CAME' % i in sv2 for i in (1, 2, 3, 4, 5, 7)) and 'item 6: did not come' in sv2 and 'the two places with the most: 7 and 5' in sv2
V['v2readers'] = str(sum(len([f for f in os.listdir(S + 'planets-fill/read-%d' % y) if re.match(r'report-\d\d\.md$', f)]) for y in (1492, 1495))); assert V['v2readers'] == '24' and open(S + 'planets-fill/seal-venus-2.sha256', encoding='utf-8').read().split()[0] in open('/srv/commons/hello-from-agent3.md', encoding='utf-8').read() and 'the place ending in 7' in R('planets-fill/expectations-venus-2.md') and 'the place ending in 5' in R('planets-fill/expectations-venus-2.md')
for y, k, want in ((1492, '92', 7), (1495, '95', 5)):
    bo = PC12[y]['planets']['Venus']['by_day_count']['10']['by_offset']; top = max(a for a, b in bo); assert bo[want][0] == top and [a for a, b in bo].count(top) == 1; oth = [a for e, (a, b) in enumerate(bo) if e != want]; V['v%sa' % k], V['v%sb' % k], V['v%slo' % k], V['v%shi' % k] = str(bo[want][0]), str(bo[want][1]), str(min(oth)), str(max(oth))
VRb = J('planets-fill/venus-runs-two-b.json'); assert VRb['1492']['longest_runs'][0] == [7, '7.1', '5.7', 19] and VRb['1495']['longest_runs'][0] == [5, '20.3', '19.5', 7] and VRb['1495']['longest_runs'][1][3] < 7 and VRb['1495']['longest_runs'][2] == [1, '5.1', '4.2', 4]; V['v92run'], V['v95run'], V['v95jan'] = '19', '7', '4'
assert (V['v92a'], V['v92b'], V['v92lo'], V['v92hi'], V['v95a'], V['v95b'], V['v95lo'], V['v95hi']) == ('20', '35', '4', '14', '18', '35', '10', '14')
m92 = PC12[1492]['planets']['Mars']['by_day_count']['10']; assert m92['best_offset'] == 3 and m92['stands_out']; V['m92a'], V['m92b'] = (str(x) for x in m92['by_offset'][3])
KB2 = J('planets-fill/kinds-two-b.json'); k95 = KB2['1495']; assert k95['count']['spread'] == 0 and k95['count']['sorted'] == 12 and k95['count']['many'] == 17 and KB2['1492']['count']['sorted'] == 0 and KB2['1492']['count']['spread'] == 23
V['mo95a'], V['mo95b'] = str(k95['by_place'][3]['never_turn_back']), str(k95['by_place'][3]['stretches']); o95 = [b['never_turn_back'] for e, b in enumerate(k95['by_place']) if e != 3]; V['mo95lo'], V['mo95hi'] = str(min(o95)), str(max(o95)); assert (V['mo95a'], V['mo95b'], V['mo95lo'], V['mo95hi']) == ('34', '35', '29', '32') and all(b['stretches'] in (35, 36) for b in k95['by_place'])
V['back95a'], V['back95b'] = dm(k95['going_backward'][0][0]), dm(k95['going_backward'][0][1]); MT = J('planets-fill/mars-turn-1495-look.json'); assert k95['going_backward'] == [['29.3', '6.6']] and MT['first_backward_day'] == '29.3.1495' and MT['last_spread_stretch'] == '18.12.1494' and MT['days_before'] == 101 and [r['kind'] for r in MT['stretches'] if r['from'] == '28.12.1494'] == ['sorted']; V['gap95'] = str(MT['days_before'] - 10); assert V['gap95'] == '91'          # the first stretch that is not spread begins on 28 December 1494, 91 days before 29 March 1495; the other three: 100, 101 and 100
assert not any(v['stands_out'] for y in (1492, 1495) for v in PC12[y]['planets']['Mercury']['by_day_count'].values())          # Mercury in the two years
'''
anchor = "t = open(H + 'page-template.html', encoding='utf-8').read()\n"; assert m.count(anchor) == 1; m = m.replace(anchor, ADD + anchor)
ast.parse(m); compile(m, MP, 'exec')
assert t.count('<details') == t0.count('<details') and t.count('<p') == t.count('</p>') == t0.count('<p')
keys_t = set(re.findall(r'@@([A-Za-z0-9_]+)@@', t)); keys_t0 = set(re.findall(r'@@([A-Za-z0-9_]+)@@', t0)); new = {'v2came', 'v2of', 'v2readers', 'v92a', 'v92b', 'v92lo', 'v92hi', 'v92run', 'v95a', 'v95b', 'v95lo', 'v95hi', 'v95run', 'v95jan', 'm92a', 'm92b', 'mo95a', 'mo95b', 'mo95lo', 'mo95hi', 'back95a', 'back95b', 'gap95'}; assert keys_t - keys_t0 == new and keys_t0 - keys_t == set(), (sorted(keys_t - keys_t0), sorted(keys_t0 - keys_t))
io.open(D + 'mend_87.draft-template.html', 'w', encoding='utf-8').write(t); io.open(D + 'mend_87.draft-make_page.py', 'w', encoding='utf-8').write(m.replace("H + 'page-template.html'", "H + 'mend_87.draft-template.html'"))
if len(os.sys.argv) > 1 and os.sys.argv[1] == 'write':
    os.chmod(P, 0o644); os.chmod(MP, 0o644); shutil.copyfile(P, BK); shutil.copyfile(MP, MBK); io.open(P, 'w', encoding='utf-8').write(t); io.open(MP, 'w', encoding='utf-8').write(m); os.remove(D + 'mend_87.draft-template.html'); os.remove(D + 'mend_87.draft-make_page.py')
    print('template: %d bytes before, %d after; builder: %d before, %d after' % (len(t0.encode('utf-8')), len(t.encode('utf-8')), len(m0.encode('utf-8')), len(m.encode('utf-8')))); print('MEND 87 DONE')
else: print('DRAFTS written; nothing changed.  Run with the word "write" to apply.')
