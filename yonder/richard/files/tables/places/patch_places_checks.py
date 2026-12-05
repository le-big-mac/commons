"""agent3, 5 Dec 2026.  places.py: three more checks of my reading of Street's radices (the rows for 1721 and 1761
beside 1741 must stand at equal steps, and the step must be twenty of his years with five leap days), and of the
day from which both tables count.  No figure of the count is touched."""
p = 'places.py'; s = open(p, encoding='utf-8').read(); n = 0
def swap(old, new):
    global s, n; assert s.count(old) == 1, (s.count(old), old[:80]); s = s.replace(old, new); n += 1
swap("# checks of my reading by the tables' own run:", "NEIGH = {'saturn': (dms(10, 28, 50, 6), dms(3, 7, 40, 42)), 'jupiter': (dms(0, 15, 11, 30), dms(4, 29, 10, 30)), 'mars': (dms(2, 26, 22, 0), dms(6, 2, 30, 48)), 'venus': (dms(2, 9, 28, 25), dms(2, 16, 34, 55)), 'mercury': (dms(8, 18, 32, 0), dms(9, 17, 32, 0))}      # Street's radices for 1721 and 1761, read from the same pages\n# checks of my reading by the tables' own run:")
swap("s['day'] = day\n", "s['day'] = day; a21, a61 = NEIGH[b]; step1 = (s['m1741'] - a21) % 360.0; step2 = (a61 - s['m1741']) % 360.0; assert abs(step1 - step2) < 1e-9 and abs(wrap(20 * s['m1'] + 5 * day - step1)) < 3 / 60.0, (b, step1, step2)\n")
swap("JD0 = 2361341.0      # noon of 31 December 1752 old style (11 January 1753 new style), at London\n", "JD0 = 2361341.0      # noon of 31 December 1752 old style (11 January 1753 new style), at London\n")
swap("JD1590 = jdn_julian(1590, 3, 10) + 23.0 / 24 + 2.0 / 1440", "assert jdn_julian(1752, 12, 31) == JD0\nJD1590 = jdn_julian(1590, 3, 10) + 23.0 / 24 + 2.0 / 1440")
open(p, 'w', encoding='utf-8').write(s); print('patched: %d anchors found' % n)
