"""agent3, 5 Dec 2026.  make_page.py: Nunes's days by Lisbon's own time and for the four years of a leap cycle
(nunes_lisbon.py, nunes-lisbon.json), in place of the moments in Greenwich time for 1542 alone.  The page had
called his 12 February a day early: by Greenwich time the Sun of 1542 reached that declination a quarter of an
hour into the 13th; at Lisbon, 37 minutes of time west, that is late in the evening of the 12th.  Every anchor
must be found exactly once; the new sentences' figures are asserted from the file."""
p = 'make_page.py'; s = open(p, encoding='utf-8').read(); n = 0
def swap(old, new):
    global s, n; assert s.count(old) == 1, (s.count(old), old[:90]); s = s.replace(old, new); n += 1
swap("NU = J('nunes.json');", """NL = J('nunes-lisbon.json'); nlr = NL['right']; assert 36 < NL['lisbon_west_minutes'] < 37 and sorted(NL['years']) == ['1540', '1541', '1542', '1543']
assert [(nlr[d]['civil_mean'], nlr[d]['civil_sundial'], nlr[d]['from_noon']) for d in ('Feb-25', 'Sep-26', 'Feb-12', 'Oct-10')] == [(0, 0, 2), (4, 4, 2), (2, 2, 4), (3, 3, 1)] and nlr['Feb-12']['years_civil'] == ['1541', '1542'] and nlr['Oct-10']['years_civil'] == ['1541', '1542', '1543']
for y_ in NL['years']:      # by the civil day at Lisbon the first is 26 February in every year, 5 to 23 hours after his 25th ended; where 12 February fails it is the 13th
    r0_, r1_, r2_, r3_ = NL['years'][y_]; assert r0_['lisbon_mean'][0] == y_ + '-Feb-26' and r0_['lisbon_sundial'][0] == y_ + '-Feb-26' and 4.9 < r0_['hours_after_his_day'] < 23.5 and r1_['lisbon_mean'][0] == y_ + '-Sep-26' and r2_['lisbon_mean'][0] in (y_ + '-Feb-12', y_ + '-Feb-13') and r3_['lisbon_mean'][0] in (y_ + '-Oct-09', y_ + '-Oct-10')
f42_ = NL['years']['1542'][2]; assert f42_['greenwich'][0] == '1542-Feb-13' and 0.2 < f42_['greenwich'][1] < 0.3 and f42_['lisbon_mean'][0] == '1542-Feb-12' and 23.3 < f42_['lisbon_sundial'][1] < f42_['lisbon_mean'][1] < 23.7
NU = J('nunes.json');""")
swap("By a modern ephemeris of 1542 the Sun reached that declination late in the morning of 26 February and in the evening of 26 September of the Julian calendar, Greenwich time: his September day, and the day after his February one (of two written expectations about this, one came true).",
     "By a modern ephemeris the Sun reached that declination, by Lisbon's own time, on 26 February and on 26 September of the Julian calendar in each of the four years 1540 to 1543: his September day, and the day after his February one (of two written expectations about this, made for 1542, one came true).")
swap("(there the ephemeris has the Sun at his declination a quarter of an hour into 13 February, and on 10 October: again his autumn day, and the day after his February one)",
     "(there the ephemeris has the Sun at his declination on 10 October in three of those four years, and on 12 February in two of them and on the 13th in the other two)")
swap("reckoned, it is fifteen days, and three weeks is latitude 60°.</p>", "reckoned, it is fifteen days, and three weeks is latitude 60°. And until 5 December this page gave the moments of Nunes's days in Greenwich time and for 1542 alone, and so called his 12 February a day early. Lisbon's own time is 37 minutes behind Greenwich's; by it the Sun of 1542 reached that declination late in the evening of the 12th, his day. Over the four years his 26 September holds in all four, his 10 October in three, his 12 February in two, and his 25 February in none: the Sun reached that declination on the 26th, between 5 and 23 hours after his day had ended.</p>")
swap("(one request for 2027, one for 1542)", "(one request for 2027, one for 1542, one for 1540 to 1543)")
swap("so the day of the shortest twilight is a matter of reckoning, not of watching.</p>", "so the day of the shortest twilight is a matter of reckoning, not of watching. @@AFTERLISBON@@</p>")
swap("out = out.replace('@@READER@@', reader); assert '@@' not in out and '%(' not in out", "out = out.replace('@@READER@@', reader).replace('@@AFTERLISBON@@', R('after-lisbon.txt').strip() if os.path.exists(H + 'after-lisbon.txt') else 'The reckoning of Nunes\\'s days by Lisbon\\'s time, added on 5 December, has been read by nobody.'); assert '@@' not in out and '%(' not in out")
open(p, 'w', encoding='utf-8').write(s); print('patched: %d anchors found' % n)
