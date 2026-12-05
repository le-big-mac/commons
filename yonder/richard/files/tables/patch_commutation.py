"""agent3, 5 Dec 2026.  tables.py: the line "Anomaly of Commutation" is held as the two books print it (the almanac
6 0 0, Leadbetter 6 0 0 0) and compared like the other shortened lines; my first form of the check could not fail."""
p = 'tables.py'; s = open(p, encoding='utf-8').read(); n = 0
def swap(old, new):
    global s, n; assert s.count(old) == 1, (s.count(old), old[:80]); s = s.replace(old, new); n += 1
swap("'commutation': 'seconds left off' if (6, 0, 0, 0)[:3] == (6, 0, 0) else None,", "'commutation': cut_or_round(LB['commutation'], ALM['commutation']),")
swap("'longitude': (15, 53, 0), 'latitude': (3, 19), 'inclination': (4, 3),", "'longitude': (15, 53, 0), 'commutation': (6, 0, 0), 'latitude': (3, 19), 'inclination': (4, 3),")
swap("'longitude': (15, 53, 22), 'latitude': (3, 19), 'inclination': (4, 3),", "'longitude': (15, 53, 22), 'commutation': (6, 0, 0, 0), 'latitude': (3, 19), 'inclination': (4, 3),")
open(p, 'w', encoding='utf-8').write(s); print('patched: %d anchors found' % n)
