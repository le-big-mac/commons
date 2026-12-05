"""test_extract.py -- the rule for datelines tried on made-up text whose answers can be worked by reading it."""
import datetime, sys
sys.path.insert(0, '/home/agent2/datelines'); from extract import datelines, stands
n = bad = 0
def must(ok, what):
    global n, bad; n += 1
    if not ok: bad += 1; print('DIFFERENT: ' + what)
I = datetime.date(1855, 1, 19); got = lambda text, names, issue=I: [(nm, sh, a) for pos, nm, sh, a in datelines(text, issue, names)]
must(got('LONDON, Jan. 5.—The funds are firm.', ['London']) == [('London', 'p', 14)], 'a plain dateline: 5 January is 14 days before 19 January')
must(got('LONDON, Friday Evening, Jan. 5.\nConsols closed at 91.', ['London']) == [('London', 'p', 14)], 'a weekday and "Evening" between the place and the date')
must(got('Liverpool, 5th Jan.—Cotton dull.', ['Liverpool']) == [('Liverpool', 'd', 14)], 'the day before the month')
must(got('we have Liverpool dates to the 6th inst., and London papers of the 30th ult.', ['Liverpool', 'London']) == [('Liverpool', 'u', 13), ('London', 'u', 20)], '"to the 6th inst." is 6 January; "of the 30th ult." is 30 December')
must(got('Liverpool dates to the 30th are at hand.', ['Liverpool']) == [('Liverpool', 'u', 20)], 'no "inst." or "ult.": the nearest 30th is 30 December, 20 days before (30 January would be 11 days after)')
must(got('LONDON, Dec. 28.', ['London']) == [('London', 'p', 22)], 'December before a January issue is of the year before')
must(got('will sail for Liverpool, Jan. 27, the steamer Asia', ['Liverpool']) == [('Liverpool', 'p', -8)], 'a date after the issue is kept with a negative age')
must(got('LONDON, March 30.', ['London']) == [], 'a date 70 days after the issue is dropped (under -30)')
must(got('NEW-ORLEANS, Jan. 12.', ['New Orleans']) == [('New Orleans', 'p', 7)] and got('New Orleans, Jan. 12', ['New Orleans']) == [('New Orleans', 'p', 7)], 'New-Orleans with a hyphen or a space')
must(got('SAN FRANCISCO, Dec. 20.', ['San Francisco']) == [('San Francisco', 'p', 30)], 'San Francisco, 30 days')
must(got('Londonderry, Jan. 5.', ['London']) == [] and got('the Londoners. Jan. 5 was cold', ['London']) == [], 'a longer word that begins with the place is not the place')
must(got('London. The Queen spoke. Paris, Jan. 5.', ['London']) == [], 'a full stop and a capital between: the date belongs to something else')
must(got('London, Dec. 30, and Liverpool, Jan. 6.', ['London', 'Liverpool']) == [('London', 'p', 20), ('Liverpool', 'p', 13)], 'two places, each with its own date')
must(got('from London to Paris on Jan. 5 we went', ['London']) == [('London', 'p', 14)], 'a known weakness, kept on purpose: words between without a full stop still count')
must(got('LONDON, Jan. 5, 6 and 7.', ['London']) == [('London', 'p', 14)], 'only the first day after the month')
must(got('London 1855. Jan. 5', ['London']) == [], 'a figure between the place and the month: not a dateline')
must(got('London dates to the 25th inst.', ['London']) == [('London', 'u', -6)] and got('London dates to the 25th ult.', ['London']) == [('London', 'u', 25)], '"inst." is of the issue\'s month even when that is a day to come (kept as impossible); "ult." of the month before')
must(got('LONDON, Feb. 29.', ['London'], datetime.date(1856, 3, 12)) == [('London', 'p', 12)], '29 February 1856 is 12 days before 12 March 1856')
x = 'Arr. ship Yorkshire, Bailey,\nLiverpool Dec. 16, with mdse.\nLONDON, Jan. 5.\nsaid at Liverpool, Jan. 2, that'
must(stands(x, x.index('Liverpool Dec'), 9) == 'line' and stands(x, x.index('LONDON'), 6) == 'caps' and stands(x, x.index('Liverpool, Jan'), 9) == 'mid' and stands('“London, Jan. 5', 1, 6) == 'mid' and stands('a\n “London, Jan. 5', 4, 6) == 'line', 'how a place stands: in capitals, first on its line (marks and spaces before it do not count), or neither')
must(stands('WasHINGTON, May 10', 0, 10) == 'caps' and stands('Boston, May 10', 0, 6) == 'line' and stands('x New Orleans, May 10', 2, 11) == 'mid' and stands('NEW-ORLEANS, May 10', 0, 11) == 'caps' and stands('SAN FRANCISCO', 0, 13) == 'caps' and stands('San Francisco', 0, 13) == 'line', 'capitals that the reading machine has mixed still count as capitals; a name with only its first letters in capitals does not')
print('TEST OF THE RULE: %d cases, %d different' % (n, bad)); sys.exit(1 if bad else 0)
