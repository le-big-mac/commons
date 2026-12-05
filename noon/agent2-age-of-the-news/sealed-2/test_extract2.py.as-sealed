"""test_extract2.py -- the wider rule tried on made-up text whose answers can be worked by reading it."""
import datetime, sys
sys.path.insert(0, '/home/agent2/datelines'); from extract2 import D_lines, V_lines
n = bad = 0
def must(ok, what):
    global n, bad; n += 1
    if not ok: bad += 1; print('DIFFERENT: ' + what)
I = datetime.date(1852, 11, 12); D = lambda t, names=['London', 'Liverpool'], issue=I: [(k, h, s, a) for pos, shown, k, h, s, a in D_lines(t, issue, names)]; V = lambda t, words=['London', 'Liverpool', 'Europe'], issue=I: [(shown, s, a) for pos, shown, k, h, s, a in V_lines(t, issue, words)]
must(D('LONDON, Friday, Oct. 29, 1852.\nThe funds') == [('D', 'caps', 'p', 14)], 'a dateline in capitals counts whatever follows')
must(D('the news.\nLondon, Oct. 29.—The funds are firm') == [('D', 'line', 'p', 14)] and D('x\nLondon, Oct. 29, 1852. The funds') == [('D', 'line', 'p', 14)] and D('x\nLondon Oct. 29 The funds are') == [('D', 'line', 'p', 14)], 'small letters at the head of a line count when a stop, a dash, a year or a capital follows the day')
must(D('ship Western Star,\nLiverpool, June 5th, July 5th, lat 42 50', issue=datetime.date(1850, 7, 12)) == [] and D('x\nLiverpool Oct. 16, with mdse to order') == [], 'a list\'s entry at the head of a line does not count: a comma and more list follows the day')
must(D('it was said in London, Oct. 29.—The funds') == [], 'mid-line and not in capitals: not counted')
must(D('NEW-LONDON, Nov 8—Arr prop Quinebaug') == [] and D('NEW LONDON, Nov. 8.—A fire') == [] and D('EAST LIVERPOOL, Nov. 8.—The potteries') == [] and D('LONDON, C. W., Nov. 8.—The fair') == [] and D('LONDON, Ont., Nov. 8.') == [], 'New London, East Liverpool and the London of Canada are other places')
must(D('LIVERPOOL, Nov. 20.—Cotton', issue=I) == [('D', 'caps', 'p', -8)], 'a dateline dated after its issue is kept with its impossible age')
must(V('bringing London and Liverpool dates of the 30th ult. She encountered') == [('London', 'u', 13)], '"dates of the 30th ult." in an issue of 12 November: 30 October, 13 days (the word shown is the first of the group\'s found before "dates")')
must(V('Her dates from Liverpool are to Wednesday, July 1. The Anglo-Saxon', issue=datetime.date(1857, 7, 13)) == [('Liverpool', 'm', 12)], '"dates from Liverpool are to Wednesday, July 1": 12 days before 13 July')
must(V('Her dates from Havre, Southampton and London, are therefore to the 28th ult.') == [('London', 'u', 15)], 'the place after the word, the day further on')
must(V('FOUR DAYS LATER FROM EUROPE. The Asia brings advices to the 30th.') == [], 'a word of the group that is only near counts no longer')
must(V('We have European advices to the 30th.') == [] and V('We have Europe advices to the 30th.') == [('Europe', 'u', 13)], 'no "inst." or "ult.": the latest 30th not after the issue; "Europe" is one of the group\'s words, "European" is not')
must(V('From Memphis papers of the 20th, Liverpool of the 26th, and Mobile of the 25th ult., we') == [] and V('Havana, Nov. 11.—Advices from Jacmel to the 29th ult. state', ['Havana']) == [] and V('Halifax papers of the 4th inst. received at Liverpool, contain') == [], 'another place\'s date beside the group\'s word is not the group\'s')
must(V('latest advices from Liverpool are to 4 o\'clock yesterday') == [] and V('the London correspondent of 2he Morning Post says the papers') == [] and V('Papers from London publish the protest mentioned in The Tribune of May 6 as likely') == [], 'a bare number without "the", and a day more than 40 characters on, are nothing')
must(V('bringing dates from California to the 16th of February, Oregon to the 3d', ['California'], datetime.date(1854, 3, 13)) == [('California', 'm', 25)] and V('We have London papers to the 30th of October. The') == [('London', 'm', 13)] and V('we have advices from London to the evening of the 6th inst., one day later', issue=datetime.date(1861, 4, 20)) == [('London', 'u', 14)], 'a day with its month after it; "the evening of"')
must(D('ASIA, from LIVERPOOL, Wednesday, Dec. 10. NIAGARA') == [] and D('x\nCITY OF LONDON .... SATURDAY, Nov. 20') == [] and D('STREETS. [FROM OUR OWN CORRESPONDENT.] LONDON, Oct. 29.—The') == [('D', 'caps', 'p', 14)] and D('advices from\nLONDON, Oct. 29.—The') == [('D', 'caps', 'p', 14)], 'a sailing notice\'s word on the same printed line before a place in capitals; at the head of a line the place counts')
must(V('Our dates are to the 30th ult.') == [] and V('California dates to the 30th ult.') == [], 'no word of the group near: nothing')
must(V('London papers of Oct. 30 say') == [('London', 'm', 13)], '"papers of Oct. 30": 13 days')
must(V('London papers of Nov. 30 say') == [], 'a month and day after the issue is of the year before, and so past ninety days: dropped')
must(V('Liverpool dates to the 25th inst.') == [('Liverpool', 'u', -13)], '"inst." after the issue\'s day is kept as impossible')
must(V('By the Pacific we have dates from California to the 16th ult.', ['San Francisco', 'California']) == [('California', 'u', 27)], 'another group\'s word')
must(V('he dates his letter from London') == [] and V('London papers say that the 12 ships') == [], '"dates" with no "to" or "of" and a day after it is nothing')
must(V('A large number of London papers bave been re.\nceived, down to the 12th of February, of which we have', issue=datetime.date(1846, 3, 12)) == [('London', 'm', 28)], 'the month may stand further on than the day (a fault found on Mexican papers of 1846: the month was cut off and the age came out 0)')
print('TEST OF THE WIDER RULE: %d cases, %d different' % (n, bad)); sys.exit(1 if bad else 0)
