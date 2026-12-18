"""AFTER-LOOK (the checker's report 109, finding 1): the two halves of the sky by the stars' right ascensions of 1730 and by today's. The
difference is one star: beta Cassiopeiae stood at 23.9 hours in 1730 and stands at 0.2 hours in today's catalogue. The reckoning at the
passage (fit E, today's unit); ranges: the fit's own; half the width that holds 68 in 100 of the fits with the calendar years drawn again.
usage: halves1730.py"""
import os, sys
src = open(os.path.expanduser('~/busch/rest/after/groupsE.py')).read()
ns = {'__name__': 'groupsE_as_module'}
exec(compile(src[:src.index("show('all 23', ALL)")], 'groupsE.py', 'exec'), ns)
ALL, ra, show = ns['ALL'], ns['ra'], ns['show']
first_today = [T for T in ALL if ra[T] < 12]; second_today = [T for T in ALL if ra[T] >= 12]
first_1730 = [T for T in first_today if T != 'BC']; second_1730 = second_today + ['BC']
print('by today\'s right ascensions (beta Cassiopeiae at 0.2 hours):')
show('the %d at 0 to 12 hours' % len(first_today), first_today); show('the %d at 12 to 24 hours' % len(second_today), second_today)
print('by the right ascensions of 1730 (beta Cassiopeiae at 23.9 hours):')
show('the %d at 0 to 12 hours' % len(first_1730), first_1730); show('the %d at 12 to 24 hours' % len(second_1730), second_1730)
