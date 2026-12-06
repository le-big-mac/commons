"""agent3, 6 Dec 2026.  RUN ONCE.  After the referee's seventeenth look (six required changes, seven offered), each
count of it made again by a program of mine (sun-early/after17.py, coordinator_check.py) and one search more
(sun-early/search-cycle.md).  On page-template.html:
  1 (required)  the rule's share is told by the rule (95 in 100) and with either way allowed (98), in the open
                paragraph and in the drawing's caption;
  2 (required)  "straight" counted cleanly (one way of rounding fits all nine days), the whole column joined: the
                figures of the open paragraph and of the fold, and what the test lets through;
  3 (required)  "with two minutes added, in runs one or three" at the top and in the open paragraph; in the fold,
                that 3 stands on up to a third of the dates;
  4 (required)  one tie and not two; and what my own count adds: 1480 hangs with 1477 and 1478, 1479 does not;
  5 (required)  1485: straighter than others, less so than later, alike through the year;
  6 (required)  the credit for carrying a table of four years on (Zacut's Almanach, by a search's extract);
  7, 8, 9, 10, 11, 12, 13 (offered)  which year is the model; "where rounding alone makes 0.083"; why 1485 is in
                the made-up book; the coordinating instances and what one reading leaves open; 1506's two
                oddities named together; a sentence in "A shortcut in the small print"; the Calendar of 1474.
On make_page.py: the new figures (each from sun-early/after17.json or coordinator-check.json, the sentences'
claims asserted); two rows of the table of sheets reworded (the Moon's, in the words the referee gave at its
sixteenth look; the cycle's, after point 4).  The marker sentence is left as it stands.
Kept: page-template.before-seventeenth.html, make_page.before-seventeenth.py.        usage: mend_61.py [write]"""
import ast, io, os, re, shutil

D = '/home/agent3/regio-year/page-work/'; P = D + 'page-template.html'; BK = D + 'page-template.before-seventeenth.html'; MP = D + 'make_page.py'; MBK = D + 'make_page.before-seventeenth.py'
assert not os.path.exists(BK) and not os.path.exists(MBK), 'this mend has run already'
t0 = io.open(P, encoding='utf-8').read(); t = t0; m0 = io.open(MP, encoding='utf-8').read(); m = m0


def swap(old, new):
    global t
    assert t.count(old) == 1, (t.count(old), old[:90]); t = t.replace(old, new)


def mswap(old, new):
    global m
    assert m.count(old) == 1, (m.count(old), old[:90]); m = m.replace(old, new)


# 3 (the top)
swap("The years 1481 to 1484 are the years 1477 to 1480 over again with a minute or two added.",
     "The years 1481 to 1484 are the years 1477 to 1480 over again with two minutes added, in runs one or three.")
# 1, 2, 3 (the open paragraph)
swap("in those twenty-one years @@psstraight@@ of the @@psstraightof@@ stretches from tenth day to tenth day are straight, and of the stretches that begin five days later only @@psoff5@@ of @@psoff5of@@. In twenty of the twenty-one years the fractions of a minute were then treated by one rule, thrown away while the Sun quickens and counted as a whole minute while it slows; so the printed places of the tenth days alone give back @@pslateeither@@ of the @@pslatedays@@ other days of those twenty years to the minute. The first ten years were made otherwise: 1481 to 1484 are 1477 to 1480 over again, each day with the same minute or two added for weeks on end, and 1475 and 1476 stand by themselves.",
     "in those twenty-one years @@a17str@@ of the @@a17strof@@ stretches from tenth day to tenth day are straight (one way of rounding fits all nine days between), and of the stretches that begin five days later only @@a17off5@@ of @@a17off5of@@. In twenty of the twenty-one years the fractions of a minute were then treated by one rule, thrown away while the Sun quickens and counted as a whole minute while it slows; so the printed places of the tenth days alone give back @@a17ruledpct@@ in 100 of the other days of those twenty years to the minute, and @@a17eitherpct@@ in 100 (@@pslateeither@@ of @@pslatedays@@) if each stretch may take either of the rule's two ways. The first ten years were made otherwise: 1481 to 1484 are 1477 to 1480 over again with two minutes added, in runs one or three, and 1475 and 1476 stand by themselves.")
# 1 (the caption)
swap("For each year, how many of the days between two tenth days the rule gives to the minute, from the printed tenth days alone.",
     "For each year, how many of the days between two tenth days the rule gives to the minute from the printed tenth days alone, if each stretch may take either of the rule's two ways.")
# 2 (1495), 11 (1506), 2 (the fold's count)
swap("Its stretches from tenth day to tenth day are straight like the others' (@@ps95straight@@ of @@ps95of@@), but",
     "Its stretches from tenth day to tenth day are straight like the others' (@@a1795str@@ of @@a1795of@@, where no other starting day has more than @@a1795othhi@@), but")
swap("and from late April on its stretches run from days five later, where the table gives @@y06right@@ of @@y06days@@ days. Without any rule about fractions: in twenty of the twenty-one years from 1486 the stretches that begin on the tenth days are straight more often than those that begin on any other day (the one is 1506; @@psstraight@@ of @@psstraightof@@ in all, between @@psstrlo@@ and @@psstrhi@@ a year; five days later @@psoff5@@ of @@psoff5of@@), and in 1475 to 1485 no day stands out so (the stretches from the same tenth days: @@psestraight@@ of @@psestraightof@@).",
     "and from late April on its stretches run from days five later, where the table gives @@y06right@@ of @@y06days@@ days (from the stretch of 24 April on, @@a1706f9@@ of @@a1706f9of@@ stretches from the later days are straight and @@a1706f4@@ of @@a1706f4of@@ from the usual ones; before it, @@a1706b9@@ of @@a1706b9of@@ and @@a1706b4@@ of @@a1706b4of@@). It is the same year whose second half stands a minute of arc low (the fold above); whether the two hang together I cannot tell. Without any rule about fractions: I call a stretch straight if one way of rounding fits all nine of its days between. A smooth column passes that about half the time, so what tells is the gap. In twenty of the twenty-one years from 1486 the stretches that begin on the tenth days are straight more often than those that begin on any other day (the one is 1506; @@a17str@@ of @@a17strof@@ in all, between @@a17strlo@@ and @@a17strhi@@ a year; from the other nine starting days @@a17othlo@@ to @@a17othhi@@, five days later @@a17off5@@), and in 1475 to 1484 no day stands out so (from the same tenth days @@a17estr@@ of @@a17estrof@@; from the others @@a17eothlo@@ to @@a17eothhi@@).")
# 9 (why 1485 is in the made-up book)
swap("(the circle of the tenth days of 1485 to 1506, rounded to the minute on every tenth day, and the table between)",
     "(the circle of the tenth days of 1485 to 1506, rounded to the minute on every tenth day, and the table between; 1485 is in because I built it before that year was read whole: its circle has a greatest equation of @@mucirc@@, and the tenth days of 1486 to 1506 as read whole give @@tcge@@)")
# 8
swap("(a mean square of @@psmsten@@ against @@psmsoth@@ over the twenty-one)",
     "(a mean square of @@psmsten@@ against @@psmsoth@@ over the twenty-one, where rounding alone makes 0.083)")
# 3 (the fold), 7, 6
swap("and two reckonings made apart would flicker between 1 and 2 from day to day. I had sealed that expectation",
     "and two reckonings made apart would flicker between 1 and 2 from day to day. What was added is 2 on most dates and 1 on few, but 3 on many (on @@c83three@@ of the @@c83of@@ dates of 1483, the most), which no rounding of one and three quarters gives. Which of two such years is the model the counts cannot tell; I write as if the earlier were. Carrying a table of four years on by adding about a minute and three quarters for each cycle is an almanac makers' way: a search's extract of a paper by van der Werf (2017) gives it for the Sun's tables of Zacut's Almanach perpetuum (printed in 1496), which cover 1473 to 1476 and are carried on by 1′46″ for every four years. I have not read that paper; the referee of this page remembers the way of older almanacs too, and I have read no source for that. That this book's early years were made so I did not find in print. I had sealed that expectation")
# 4, 13, 5
swap("Two pairs of neighbouring years are tied in the same way, which I had not expected: 1478 is 1477 less 14 or 15 minutes, kept for weeks (@@cy7778@@ changes in the year), and 1482 is 1481 likewise (@@cy8182@@); 14 or 15 minutes is what the Sun moves in the quarter of a day by which the year is longer than 365 days. The other neighbouring pairs change their value @@cynblo@@ to @@cynbhi@@ times in the year, as two reckonings made apart do, but for 1480 and 1481 (@@cy8081@@). How 1475, 1476 and the four years 1477 to 1480 were themselves made I have not found: their stretches are straight at no spacing of the days from four to twenty that stands out. And 1485 lies between the two makes: the table gives @@ps85either@@ of its @@ps85days@@ days between, 64 of 72 in its last quarter, but its stretches from tenth day to tenth day are no straighter than others.",
     "One pair of neighbouring years is tied in the same way, which I had not expected: 1478 is 1477 less 14 or 15 minutes, kept for weeks (@@cy7778@@ changes in the year); 14 or 15 minutes is what the Sun moves in the quarter of a day by which the year is longer than 365 days. That 1482 is tied to 1481 likewise (@@cy8182@@) follows, since those are the same two years carried on. 1480 hangs with them as well: the fifteen pairs among 1477, 1478, 1480 and the three years that carry them on change their value @@famlo@@ to @@famhi@@ times in the year, where two reckonings made apart change @@famclo@@ to @@famchi@@ times. 1479 does not: it and 1483, which carries it on, change @@oddlo@@ to @@oddhi@@ times against each of those six. So of the four years that were carried on, three hang on one reckoning and 1479 on another. How 1475, 1476 and the four years 1477 to 1480 were themselves made I have not found: their stretches are straight at no spacing of the days from four to twenty that stands out (at any spacing the best starting day has at most @@spearly@@ times the share of all starting days; the years 1486 to 1494 have @@splate@@ times at ten days). The Calendar that Regiomontanus printed in the same year sets out the Sun's place as well, as I remember it; I have not read that column, and it is a place to look for the stock of these years. And 1485 lies between the two makes: the table gives @@ps85either@@ of its @@ps85days@@ days between, alike through the year, and its stretches from tenth day to tenth day are straighter than others (@@a1785str@@ of @@a1785of@@ against @@a1785othhi@@ at most), but less so than later.")
# 10 (the reading)
swap("The other days were read once. The whole column is in the folder as one table,",
     "The other days were read once, and a misreading that the model makes every time would pass both readings. For @@coyears@@ of the years (@@cofirst@@ to @@colast@@) a further instance started the four readers and wrote their answers down; every count here reads each reader's own answer as saved from its own record, and the @@cocopies@@ copies agree with those line for line. The whole column is in the folder as one table,")
# 12 (the shortcut)
swap("the hours do not tell me which, and my short searches found nothing in print on how the work was shared.</p>",
     "the hours do not tell me which, and my short searches found nothing in print on how the work was shared. The Sun's column changes its make at other years than these hours do: between 1476 and 1477 and in 1485 (the part on the Sun above), where the hours change between 1483 and 1484, 1488 and 1489, and 1496 and 1497. The two do not fall together.</p>")

# the builder: two rows of the table of sheets, and the new figures
mswap("they are not, and two other lines came on a difference of nothing.'", "they are not, and two other lines came only because the two figures hardly differ.'")
mswap("That neighbouring years would differ as two reckonings do: two pairs are tied.", "That neighbouring years would differ as two reckonings do: 1478 is tied to 1477 (and so 1482 to 1481).")
ADD = r'''# --- mend_61: after the referee's seventeenth look (sun-early/after17.json, coordinator-check.json)
A17, CO = J('sun-early/after17.json'), J('sun-early/coordinator-check.json'); g17, g1795, g17e, g1785 = A17['straight_groups']['1486 to 1506'], A17['straight_groups']['1495'], A17['straight_groups']['1475 to 1484'], A17['straight_groups']['1485']
V['a17str'], V['a17strof'], V['a17off5'], V['a17off5of'], V['a17strlo'], V['a17strhi'], V['a17othlo'], V['a17othhi'] = str(g17['tenth']), str(g17['tenth_of']), str(g17['five_later']), str(g17['five_later_of']), str(g17['tenth_lo']), str(g17['tenth_hi']), str(min(g17['others'])), str(max(g17['others']))
assert g17['years'] == 21 and g17['peak_at_4'] == 20 and g17['not_peak'] == [1506] and g17['tenth'] / g17['tenth_of'] > 0.9 and all(0.35 < a_ / b_ < 0.7 for a_, b_ in zip(g17['others'] + g17e['others'], g17['others_of'] + g17e['others_of'])) and g17e['peak_at_4'] == 0 and g17['tenth_of'] == g17['five_later_of']          # "in twenty of the twenty-one years ... (the one is 1506"; "a smooth column passes that about half the time"; "in 1475 to 1484 no day stands out so"
rt_ = A17['rule_twenty']; V['a17ruledpct'], V['a17eitherpct'] = pc60(rt_['ruled'], rt_['days']), pc60(rt_['either'], rt_['days']); assert rt_['either'] == GN['either'] and rt_['days'] == GN['days'] and V['a17ruledpct'] == '95' and V['a17eitherpct'] == '98'
V['a1795str'], V['a1795of'], V['a1795othhi'] = str(g1795['tenth']), str(g1795['tenth_of']), str(max(g1795['others'])); assert g1795['peak_at_4'] == 1 and g1795['tenth'] / g1795['tenth_of'] > 0.7
V['a17estr'], V['a17estrof'], V['a17eothlo'], V['a17eothhi'] = str(g17e['tenth']), str(g17e['tenth_of']), str(min(g17e['others'])), str(max(g17e['others'])); assert min(g17e['others']) <= g17e['tenth'] <= max(g17e['others'])
V['a1785str'], V['a1785of'], V['a1785othhi'] = str(g1785['tenth']), str(g1785['tenth_of']), str(max(g1785['others'])); assert g1785['peak_at_4'] == 1 and g1785['tenth'] / g1785['tenth_of'] < g17['tenth'] / g17['tenth_of'] - 0.1 and all(0.78 < a_ / b_ < 0.92 for a_, b_ in A17['q1485'])          # "straighter than others ..., but less so than later"; "alike through the year"
y6_ = A17['y1506']; V['a1706f9'], V['a1706f9of'], V['a1706f4'], V['a1706f4of'], V['a1706b9'], V['a1706b9of'], V['a1706b4'], V['a1706b4of'] = [str(x_) for x_ in y6_['from']['9'] + y6_['from']['4'] + y6_['before']['9'] + y6_['before']['4']]
assert y6_['from']['9'][0] == y6_['from']['9'][1] and y6_['from']['4'][0] / y6_['from']['4'][1] < 0.7 and y6_['before']['4'][0] > y6_['before']['9'][0]
V['mucirc'] = dm58(MU85['circle_greatest_equation']); assert abs(MU85['circle_greatest_equation'] - tc['ge']) < 0.05
c83_ = A17['carried']['1479-1483']; V['c83three'], V['c83of'] = str(c83_['3']), str(sum(c83_.values()))
assert all(max(v_, key=v_.get) == '2' for v_ in A17['carried'].values()) and max(v_.get('3', 0) / sum(v_.values()) for v_ in A17['carried'].values()) == c83_['3'] / sum(c83_.values()) and 0.3 < c83_['3'] / sum(c83_.values()) < 0.4 and all(v_.get('1', 0) / sum(v_.values()) < 0.13 for v_ in A17['carried'].values())          # "2 on most dates and 1 on few, but 3 on many (... of 1483, the most)"
fm_ = A17['family']; V['famlo'], V['famhi'], V['famclo'], V['famchi'], V['oddlo'], V['oddhi'] = [str(fm_[k_]) for k_ in ('six_lo', 'six_hi', 'six_circle_lo', 'six_circle_hi', 'odd_lo', 'odd_hi')]
assert fm_['six_pairs'] == 15 and fm_['odd_pairs'] == 12 and fm_['six_hi'] < 80 and fm_['odd_lo'] > 100 and fm_['odd_lo'] >= fm_['odd_circle_lo'] and fm_['1479-1483'] == FD['1479-1483']['changes'] and fm_['six_hi'] < fm_['six_circle_hi'] and fm_['six_lo'] < fm_['six_circle_lo']
sp_ = A17['spacings']; V['spearly'], V['splate'] = '%.1f' % max(v_['ratio'] for v_ in sp_['1475 to 1484'].values()), '%.1f' % sp_['1486 to 1494']['10']['ratio']
assert max(v_['ratio'] for v_ in sp_['1475 to 1484'].values()) < 1.25 and sp_['1486 to 1494']['10']['ratio'] > 1.5 and max(sp_['1486 to 1494'], key=lambda n_: sp_['1486 to 1494'][n_]['ratio']) == '10'
V['coyears'], V['cofirst'], V['colast'], V['cocopies'] = {18: 'eighteen'}[CO['years']], str(CO['first']), str(CO['last']), str(CO['copies']); assert CO['same'] == CO['copies'] == 4 * CO['years'] and not CO['apart']
for k_ in ('psstraight', 'psstraightof', 'psoff5', 'psoff5of', 'psstrlo', 'psstrhi', 'ps95straight', 'ps95of', 'psestraight', 'psestraightof', 'cynblo', 'cynbhi', 'cy8081'): del V[k_]          # the older count of straight stretches and the neighbours' range are no longer in the words
'''
anchor = "V['TENTHLOOK'] = 'has been read by nobody yet'\n"; assert m.count(anchor) == 1; m = m.replace(anchor, ADD + anchor)
ast.parse(m); compile(m, MP, 'exec')
assert t.count('<details') == t.count('</details>') == t0.count('<details') and t.count('<p') == t.count('</p>') == t0.count('<p') and t.count('<figure>') == t0.count('<figure>')
keys_t = set(re.findall(r'@@([A-Za-z0-9_]+)@@', t)); keys_t0 = set(re.findall(r'@@([A-Za-z0-9_]+)@@', t0))
made = set(re.findall(r"(?<![A-Za-z0-9_])V\['([A-Za-z0-9_]+)'\]", ADD)); dropped = set(re.findall(r"'([a-z0-9]+)'", ADD[ADD.rindex('for k_ in ('):]))
gone = keys_t0 - keys_t; new = keys_t - keys_t0; missing = sorted(new - made); print('figures no longer in the words: %s' % ', '.join(sorted(gone))); print('new figures in the words: %d' % len(new))
assert not missing, 'in the words and not made: %s' % missing
assert gone == dropped, ('gone from the words and not dropped in the builder, or the other way: %s' % sorted(gone ^ dropped))
assert sorted(made - new) == [], 'made and not in the words: %s' % sorted(made - new)
io.open(D + 'mend_61.draft-template.html', 'w', encoding='utf-8').write(t); io.open(D + 'mend_61.draft-make_page.py', 'w', encoding='utf-8').write(m)
if len(os.sys.argv) > 1 and os.sys.argv[1] == 'write':
    os.chmod(P, 0o644); os.chmod(MP, 0o644); shutil.copyfile(P, BK); shutil.copyfile(MP, MBK); io.open(P, 'w', encoding='utf-8').write(t); io.open(MP, 'w', encoding='utf-8').write(m); os.remove(D + 'mend_61.draft-template.html'); os.remove(D + 'mend_61.draft-make_page.py')
    print('template: %d bytes before, %d after; builder: %d before, %d after' % (len(t0.encode('utf-8')), len(t.encode('utf-8')), len(m0.encode('utf-8')), len(m.encode('utf-8')))); print('MEND 61 DONE')
else: print('DRAFTS written (mend_61.draft-template.html, mend_61.draft-make_page.py); nothing changed.  Run with the word "write" to apply.')
