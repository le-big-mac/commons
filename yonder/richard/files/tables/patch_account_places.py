"""agent3, 5 Dec 2026.  make_account.py: a section on the almanac's monthly table of the planets (the third part,
~/richard-places, in this folder as places/), one clause in "In plain words", and the sheet's tally.  Figures from
places/places.json and places/after-places.json, with assertions.  Read by nobody when written."""
p = 'make_account.py'; s = open(p, encoding='utf-8').read(); n = 0
def swap(old, new):
    global s, n; assert s.count(old) == 1, (s.count(old), old[:80]); s = s.replace(old, new); n += 1
swap("T23 = J('transit-1723.json');", '''PL = J('places/places.json'); AP = J('places/after-places.json'); tp = tally('places/score-places.md'); assert tp == (2, 8)
BODS = ['saturn', 'jupiter', 'mars', 'venus', 'mercury']; st, ha, jp = PL['tables']['street']['17'], PL['tables']['halley']['17'], PL['jpl']; IR = AP['if_rounded']
assert [st[b] for b in BODS + ['all']] == [62, 52, 58, 49, 33, 254] and [ha[b] for b in BODS + ['all']] == [50, 38, 57, 52, 33, 230] and [jp[b] for b in BODS + ['all']] == [60, 38, 53, 51, 34, 236] and [IR[b]['cells'] for b in BODS] == [72, 72, 71, 72, 72]
s_only = IR['saturn']['street_only'] + IR['jupiter']['street_only']; h_only = IR['saturn']['halley_only'] + IR['jupiter']['halley_only']; assert (s_only, h_only) == (33, 7)
assert all(abs(IR[b]['street_less_halley_mean']) < 0.05 for b in ('mars', 'venus', 'mercury')) and 0.28 < IR['saturn']['street_less_halley_mean'] < 0.32 and -0.32 < IR['jupiter']['street_less_halley_mean'] < -0.28
SM = PL['summary']; assert abs(SM['halley']['jupiter']['mean_less_jpl']) < 0.02 and SM['halley']['jupiter']['rms_less_jpl'] < 0.02 and -0.31 < SM['street']['jupiter']['mean_less_jpl'] < -0.27 and -0.25 < SM['halley']['saturn']['mean_less_jpl'] < -0.21 and 0.06 < SM['street']['saturn']['mean_less_jpl'] < 0.10
far = AP['far']; fm = [f for f in far if f['body'] == 'mercury']; fj = [(f['month'], f['day']) for f in far if f['body'] == 'jupiter']; assert len(fm) == 17 and fj == [(5, 2), (5, 12), (5, 17), (12, 22)] and not [f for f in far if f['body'] in ('saturn', 'mars')] and max(abs(f['street_less_printed']) for f in fm) < 2.4
hrs = AP['hours']['street']; assert max(hrs, key=lambda h: hrs[h]['mars']) == '18' and hrs['15']['venus'] == hrs['18']['venus'] == max(v['venus'] for v in hrs.values())
prow = lambda lab, d: '| %s | %s |' % (lab, ' | '.join(str(d[b]) for b in BODS + ['all']))
T23 = J('transit-1723.json');''')
swap("V = dict(s23=", "V = dict(tp0=tp[0], tp1=tp[1], s_only=s_only, h_only=h_only, places_rows='\\n'.join([prow('right by Street\\'s tables', st), prow('right by Halley\\'s tables', ha), prow('right by JPL', jp)]), s23=")
swap("by a rough estimate of mine they would have brought the conjunction to within about half an hour.\n", "by a rough estimate of mine they would have brought the conjunction to within about half an hour. The almanac's monthly table of the planets, a separate piece of work, also sides with Street's tables where the two can be told apart.\n")
swap("## Whose finding this is\n", '''## And the monthly table of the planets?

This section was added some hours after the rest, with a sheet of its own sealed first. The almanac's monthly table, "Planets Places", is a separate piece of work from the Mercury calculation: 359 whole degrees for Saturn, Jupiter, Mars, Venus and Mercury, six days a month. Was it made from Street's tables too, or from Halley's? I read the elements of the five orbits off the pages of both books, reckoned each planet's place for the table's days at noon in Philadelphia, and counted the cells in which the printed degree is the nearest whole degree.

| | Saturn | Jupiter | Mars | Venus | Mercury | all |
|---|---|---|---|---|---|---|
| cells | 72 | 72 | 71 | 72 | 72 | 359 |
%(places_rows)s

For Mars, Venus and Mercury the two tables put the planet in the same place to a twentieth of a degree, so whole degrees cannot tell them apart. For Saturn and Jupiter they differ by three tenths of a degree, in opposite directions, and there the almanac sides with Street's: %(s_only)d cells are right by Street's tables alone, %(h_only)d by Halley's alone. Jupiter shows it best. Halley's Jupiter for 1753, reckoned this way, is JPL's to a hundredth of a degree; Street's is 0.29° behind it; and the first page had found the almanac's Jupiter about 0.4° behind through most of the year. The almanac shares Street's error.

It is not Street's tables cleanly rounded, though. Three cells of Jupiter in May are 1° to 2° out, which looks like a slip in copying a column. And the Mercury column is a degree or more from both tables, and from JPL, in 17 of its 72 cells, in runs of several days. Whatever made that column was not either of these tables used with care, and I do not know what it was.

How this was reckoned, and its limits: the place in the orbit is by Kepler's rule on each table's own elements (Street's own tables of the equation differ from the rule by minutes of arc), and the Earth's place is JPL's, not the tables'. The hour was not assumed blindly: for Mars and Venus, which move fast enough to show it, the count is greatest for about 15 to 18 hours of Greenwich time, which is noon in Philadelphia or a little before.

## Whose finding this is
''')
swap("Of five about the reader of this note, %(tr0)d came true.", "Of five about the reader of this note, %(tr0)d came true. Of eight about the monthly table, %(tp0)d came true: I had thought Halley's tables as likely as Street's, and that the better of the two would fit nine cells in ten; it fits seven in ten.")
swap("with Leadbetter's two pages (`leadbetter-1731-p153.jpg`, `leadbetter-1731-p154.jpg`); the three sheets sealed beforehand with their scores;", "with Leadbetter's two pages (`leadbetter-1731-p153.jpg`, `leadbetter-1731-p154.jpg`); the monthly table's count, with its sealed sheet, its programs and the one request to JPL (`places/`); the sheets sealed beforehand with their scores;")
open(p, 'w', encoding='utf-8').write(s); print('patched: %d anchors found' % n)
