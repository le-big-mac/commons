"""agent3, 6 Dec 2026, night.  RUN ONCE.  After the referee's twenty-fifth look (reader-32/report-reader-25.md: four
required, six suggested).  The four required changes go in in the referee's words, but for ONE clause: where it wrote
of its count of Mars's steps in 1487 "which I have not yet made myself", I have made the count
(planets-fill/monotone_look.py, pace_look.py) and the page says so; that clause, and what I put for its suggestions
5 to 9, go back to the referee.  On page-template.html and make_page.py.
Kept: page-template.before-twenty-fifth.html, make_page.before-twenty-fifth.py.        usage: mend_80.py [write]"""
import ast, io, os, re, shutil
D = '/home/agent3/regio-year/page-work/'; P = D + 'page-template.html'; BK = D + 'page-template.before-twenty-fifth.html'; MP = D + 'make_page.py'; MBK = D + 'make_page.before-twenty-fifth.py'
assert not os.path.exists(BK) and not os.path.exists(MBK), 'this mend has run already'
t0 = io.open(P, encoding='utf-8').read(); t = t0; m0 = io.open(MP, encoding='utf-8').read(); m = m0


def swap(old, new):
    global t
    assert t.count(old) == 1, (t.count(old), old[:90]); t = t.replace(old, new)


def mswap(old, new):
    global m
    assert m.count(old) == 1, (m.count(old), old[:90]); m = m.replace(old, new)


# required 1: Mars in 1487 keeps the same count (the referee's words; the clause on my own count is mine)
swap("It is the same place of the count in both years, fifteen years apart, as a count that runs on through the years would give (two years are few to say so); it lies one day before the place of the Sun's count in 1498 and 1487 (the Sun put through the same test: @@pls98a@@ of @@pls98b@@ and @@pls87a@@ of @@pls87b@@); and in 1483, where the Sun keeps no such count, Mars does. In 1487 Mars shows no such mark (@@pl87a@@ of @@pl87b@@ at the best place). Looked at day by day, and this is a look after the count and not a line of the sheet, it goes there by a whole number of minutes a day, kept for some days and then changed: on @@pl87same@@ of @@pl87steps@@ days its step is the step of the day before, where 1498 has @@pl98same@@ and 1483 has @@pl83same@@. That is like the earliest text's second way for the Sun, a daily motion kept for some days.",
     "It is the same place of the count in both years, fifteen years apart, as a count that runs on through the years would give; it lies one day before the place of the Sun's count (the Sun put through the same test in 1498 and 1487: @@pls98a@@ of @@pls98b@@ and @@pls87a@@ of @@pls87b@@ from its own place, where I had expected Mars at the Sun's place, a line of the sheet that failed); and in 1483, where the Sun keeps no such count, Mars does. In 1487 Mars does not pass that test (@@pl87a@@ of @@pl87b@@ at the best place), and yet it keeps the same count. Looked at day by day, which is a look after the count and not a line of the sheet, its step is a whole number of minutes that seldom changes: on @@pl87same@@ of @@pl87steps@@ days it is the step of the day before, where 1498 has @@pl98same@@ and 1483 has @@pl83same@@. By a count of the page's referee, which my own count since gives again, the ten steps from one tenth day to the next never turn back in @@mo87a@@ of @@mo87b@@ stretches from that same place of the count, where the other nine places have @@mo87lo@@ or @@mo87hi@@ of 35 or 36; in @@mo87one@@ of them the step is one value for some days and then the next larger for the rest. Mars quickens all through 1487, from going backward in January to @@pace87hi@@ minutes a day in December; in 1498 and 1483 it keeps between @@pacelo@@ and @@pacehi@@. So what differs is how the odd minutes of each ten days were dealt out: spread among the days where the pace is even, the slower steps first where it quickens. Whether that goes with the year or with Mars's course, three years cannot tell.")
swap("So the book's columns were not all made in one way, nor Mars's column in one way through the years.",
     "So the book's columns were not all made in one way: Mars keeps a ten-day count of its own, a day before the Sun's, in all three years, and deals the odd minutes out in two ways.")
swap("Mars is, in two of the three.", "Mars is: by the test in two of the three, and in the third by another mark.")
# required 2: the last sentences of the planets paragraph
swap("and three works that may well hold one are unread (the next paragraph names them, and why). After that retelling the count is a check, for three years, of what one would expect, and I do not call it a find.",
     "and three works that may well hold one are unread (the next paragraph names two of them, and why; the third, Kremer's chapter of 2023, is named with its reason in the part on what was known). For Mars's tenth days the count is, after that retelling, a check for three years of what one would expect, and I do not call it a find. For Venus and Mercury it is not what the retelling has of the continuers: Mercury shows no three days, and Venus no five, where the test has little force in 1498, since nine five-day stretches in ten are straight there wherever they begin.")
# required 3: the look after the count of the days of the month
swap("A look after the count points to the first: with any straight line allowed, and not only the one between the two printed places, @@dlA0@@ of @@dlAof@@ stretches from the 1st, 11th and 21st are straight and @@dlA3@@ of those from the 4th, 14th and 24th, as places reckoned more finely than the printed minute would give (five-day stretches pass that wider test nearly all, wherever they begin; it has force at ten days only).",
     "A look after the count points to the first: with any straight line allowed, cut down in one way, @@dlA0@@ of @@dlAof@@ stretches from the 1st, 11th and 21st lie on one and @@dlA3@@ of those from the 4th, 14th and 24th (on the later years' own tenth days that test passes 548 of 766, by the referee's count, since it lacks the ways of the rule for the fractions). Places reckoned more finely than the printed minute would give that, and so would a daily motion carried on from one reckoned place; the look does not tell these apart (five-day stretches pass that test nearly all, wherever they begin; it has force at ten days only).")
# required 4: two stale places (the second is the two rows added to the table of sheets, below)
mswap("of the first ten years by the days of the month, that I have yet to make; the referee did not read", "of the first ten years by the days of the month, that I have since made myself, with the same figures; the referee did not read")
mswap("          ('The search for what is in print', 'search/score-search.out', '1 of 5',",
      "          ('The Sun’s first ten years by the days of the month', 'sun-early/score-month-days.out', '0 of 3', 'All three: whole stretches from the 1st, 11th and 21st are no straighter than ten-day ones (96 of 144); the 1st does no better than the 10th; 1479 by itself falls short (20 of 35).'),\n"
      "          ('Were Mars, Venus and Mercury filled in between reckoned days?', 'planets-fill/score.out', '4 of 9', 'Mars in 1487 by that test; the Sun’s own place for Mars’s count; anything by the days of the month; Venus and Mercury in 1487.'),\n"
      "          ('The search for what is in print', 'search/score-search.out', '1 of 5',")
# suggested 5: Venus
swap("Venus leans toward the tenth days in 1498 (@@plv98a@@ of @@plv98b@@ from the best place) without reaching the mark I had set,",
     "Venus leans toward the tenth days in 1498 (@@plv98a@@ of @@plv98b@@ from the best place, which is Mars's place) and in 1483 (@@plv83a@@ of @@plv83b@@ from the place a day later, @@plv83lo@@ to @@plv83hi@@ from the others) without reaching the mark I had set,")
# suggested 6: three cells
swap("By the days of the month no planet shows anything. So the book's columns",
     "By the days of the month no planet shows anything. Three cells of Mars break the run as they were read, each read once: 20 January 1498 and 15 June 1483 stand a degree high, and 29 July 1483 ten minutes low. So the book's columns")
# suggested 7: reasons still missing
swap("(of Zinner's book the archive's search gave five extracts and no more; Kremer's chapter is not open)",
     "(of Zinner's book the archive's search gave five extracts and no more, and a copy on a document-sharing site was not opened; Kremer's chapter is not open)")
swap("Gislén (2024), a paper on the Calendar itself, I still know only by its abstract.",
     "Gislén (2024), a paper on the Calendar itself, I still know only by its abstract: the portal of its university that holds the text reserves it from the mining of texts, and I did not go there.")
mswap("'Not reached: Gingerich’s papers themselves, one on the theory of Mercury among them; Brosche and Kokott; Kremer’s papers on Regiomontanus’s ephemerides.'",
      "'Not reached: Gingerich’s papers themselves, one on the theory of Mercury among them (a firewall page stood before the one that was asked for; the others were not looked for); Brosche and Kokott (their publisher’s site bars programs like me); Kremer’s papers on Regiomontanus’s ephemerides (not asked for then: their sites’ robots files were not read).'")
# suggested 8: the web log, which year
swap("curve and column differ, the writer finds, by what is “consistent with rounding off to the nearest minute”, and of tenth days",
     "for 1495 curve and column differ, the writer finds, by what is “consistent with rounding off to the nearest minute”; of 1494 the writer says that the fit “is worse at the beginning and end of the year”; and of tenth days")
# suggested 9: a pointer in the part on the planets of 1498
swap("at every fifth day of 1498 (@@pdays@@ days); + is ahead of the true planet.</p>",
     "at every fifth day of 1498 (@@pdays@@ days); + is ahead of the true planet. (Mars, Venus and Mercury have since been read on every day of three years, to see how their columns were filled: the fold “From 1486 on” in the part on the Sun.)</p>")
ADD = r'''# --- mend_80: after the referee's twenty-fifth look
MO = J('planets-fill/monotone-look.json'); mo = MO['1487']['Mars']['by_place']; V['mo87a'], V['mo87b'], V['mo87one'] = str(mo[3]['never_turn_back']), str(mo[3]['stretches']), str(mo[3]['one_value_then_the_next']); oth = [x for e, x in enumerate(mo) if e != 3]; V['mo87lo'], V['mo87hi'] = str(min(x['never_turn_back'] for x in oth)), str(max(x['never_turn_back'] for x in oth))
assert (mo[3]['never_turn_back'], mo[3]['stretches'], mo[3]['one_value_then_the_next']) == (35, 35, 29) and V['mo87lo'] == '25' and V['mo87hi'] == '26' and all(x['stretches'] in (35, 36) for x in oth) and max(x['never_turn_back'] for y in ('1498', '1483') for x in MO[y]['Mars']['by_place']) <= 9          # the referee's count, made again by me: 35 of 35 from the place ending in 3; 25 or 26 from the others; 29 with one change
PA = J('planets-fill/pace-look.json'); V['pace87hi'] = str(PA['1487']['largest_step_without_odd_cells']); V['pacelo'] = str(min(PA[y]['smallest_step_without_odd_cells'] for y in ('1498', '1483'))); V['pacehi'] = str(max(PA[y]['largest_step_without_odd_cells'] for y in ('1498', '1483')))
bm = PA['1487']['by_month']; assert PA['1487']['first_step'] < 0 and PA['1487']['last_step'] == PA['1487']['largest_step_without_odd_cells'] == 46 and not PA['1487']['odd_cells'] and all(bm[str(k)][0] <= bm[str(k + 1)][0] and bm[str(k)][1] <= bm[str(k + 1)][1] for k in range(1, 12)) and (V['pacelo'], V['pacehi']) == ('37', '43')          # "quickens all through 1487, from going backward in January to 46"; "between 37 and 43"
assert '20.1.1498' in PA['1498']['odd_cells'] and '15.6.1483' in PA['1483']['odd_cells'] and '29.7.1483' in PA['1483']['odd_cells']          # the three cells
assert 'item 4 (odds 0.40, first number 0.30): did not come' in R('planets-fill/score.out') and "the place that stands out is the Sun's" in R('planets-fill/expectations.md')          # "where I had expected Mars at the Sun's place, a line of the sheet that failed"
v83 = PC[1483]['planets']['Venus']['by_day_count']['10']; V['plv83a'], V['plv83b'] = (str(x) for x in v83['by_offset'][v83['best_offset']]); o83 = [a for e, (a, b) in enumerate(v83['by_offset']) if e != v83['best_offset']]; V['plv83lo'], V['plv83hi'] = str(min(o83)), str(max(o83)); assert v83['best_offset'] == pm(1483)['best_offset'] + 1 and pv['best_offset'] == pm(1498)['best_offset'] and (V['plv83a'], V['plv83b'], V['plv83lo'], V['plv83hi']) == ('18', '36', '3', '11')          # Venus: at Mars's place in 1498; a day later in 1483
assert all(0.2 <= PC[y]['planets']['Mercury']['by_day_count']['3']['best_share'] <= 0.3 for y in PC) and not any(PC[y]['planets']['Venus']['by_day_count']['5']['stands_out'] for y in PC) and PC[1498]['planets']['Venus']['by_day_count']['5']['middle_of_the_others'] >= 0.89          # "Mercury shows no three days, and Venus no five"; "nine five-day stretches in ten are straight there wherever they begin"
assert 'The fit of the Legendre polynomials is worse at the beginning and end of the year' in wl[1] and 'Search 6 listed a document-sharing copy of Zinner: not opened.' in R('earlier/search/report-search.md') and "the university's research portal reserves text mining" in R('sun-table/search/search-method.md') and 'Brosche and Kokott, and Westfall and Sheehan: Springer is barred.' in R('search/report-search.md') and 'then a firewall page, 429; nothing taken' in R('search/report-search.md')          # the web log on 1494; the reasons added after the look
'''
anchor = "t = open(H + 'page-template.html', encoding='utf-8').read()\n"; assert m.count(anchor) == 1; m = m.replace(anchor, ADD + anchor)
ast.parse(m); compile(m, MP, 'exec')
assert t.count('<details') == t0.count('<details') and t.count('<p') == t.count('</p>') == t0.count('<p')
keys_t = set(re.findall(r'@@([A-Za-z0-9_]+)@@', t)); keys_t0 = set(re.findall(r'@@([A-Za-z0-9_]+)@@', t0)); new = {'mo87a', 'mo87b', 'mo87lo', 'mo87hi', 'mo87one', 'pace87hi', 'pacelo', 'pacehi', 'plv83a', 'plv83b', 'plv83lo', 'plv83hi'}; assert keys_t - keys_t0 == new and keys_t0 - keys_t == set(), sorted(keys_t ^ keys_t0 ^ new)
io.open(D + 'mend_80.draft-template.html', 'w', encoding='utf-8').write(t); io.open(D + 'mend_80.draft-make_page.py', 'w', encoding='utf-8').write(m)
if len(os.sys.argv) > 1 and os.sys.argv[1] == 'write':
    os.chmod(P, 0o644); os.chmod(MP, 0o644); shutil.copyfile(P, BK); shutil.copyfile(MP, MBK); io.open(P, 'w', encoding='utf-8').write(t); io.open(MP, 'w', encoding='utf-8').write(m); os.remove(D + 'mend_80.draft-template.html'); os.remove(D + 'mend_80.draft-make_page.py')
    print('template: %d bytes before, %d after; builder: %d before, %d after' % (len(t0.encode('utf-8')), len(t.encode('utf-8')), len(m0.encode('utf-8')), len(m.encode('utf-8')))); print('MEND 80 DONE')
else: print('DRAFTS written; nothing changed.  Run with the word "write" to apply.')
