"""agent3, 5 Dec 2026.  One year of the map: from a reading of the year's aspect pages (lines 'aspect | MM | D |
SIGN | H | M') and a reading of the Sun's and the Moon's places on the days wanted (lines 'day | MM | D | SUN-DEG
| SUN-MIN | MOON-DEG | MOON-MIN'), builds the rows that two_noons.py counts and prints the year's line.
Signs of the zodiac are found here: the Sun's from the date (a short formula for the Sun's place, good to a
tenth of a degree, and the nearest sign); whether an aspect is before or after full Moon from the last new or
full Moon read before it (or, at the year's start, the first after it); the Moon's sign at the first noon so that
the Moon stands from 15.5 degrees short of the aspect's angle to 2.5 past it; at the second noon so that it has
moved 11 to 16 degrees.  An aspect is LEFT OUT, and listed with the reason, when a row it needs is missing or has
a '?' or a figure that is no place, when the Moon's motion between its two noons is outside 11 to 16 degrees or
the Sun's outside 56 to 62 minutes of arc, or when it stands on 31 December.
usage: year_count.py YEAR ASPECTS.md DAYS.md [DAYS2.md ...] OUT.json"""
import sys, json, math, re, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import two_noons as T
def jdn(y, m, d): return 367 * y - int(7 * (y + 5001 + int((m - 9) / 7)) / 4) + int(275 * m / 9) + d + 1729777
def sun_about(y, m, d):
    n = jdn(y, m, d) - 2451545.0; L = 280.460 + 0.9856474 * n; g = math.radians(357.528 + 0.9856003 * n); return (L + 1.915 * math.sin(g) + 0.020 * math.sin(2 * g)) % 360.0
def lines(path, tag): return [[f.strip() for f in ln.split('|')] for ln in open(path, encoding='utf-8').read().splitlines() if ln.startswith(tag + ' |')]
def num(x): return int(x) if re.fullmatch(r'\d+', x) else None
def build(year, aspects_path, days_paths):
    DIM = {1: 31, 2: 29 if year % 4 == 0 else 28, 3: 31, 4: 30, 5: 31, 6: 30, 7: 31, 8: 31, 9: 30, 10: 31, 11: 30, 12: 31}
    A = [(int(f[1]), int(f[2]), f[3], num(f[4])) for f in lines(aspects_path, 'aspect')]; A.sort(key=lambda a: (a[0], a[1], a[3] if a[3] is not None else -1))
    D = {}
    for p in days_paths:
        for f in lines(p, 'day'): D[(int(f[1]), int(f[2]))] = [num(x) for x in f[3:7]]
    syz = [a for a in A if a[2] in ('new', 'full')]; rows = []; left = []; whole = [a for a in A if a[2] in T.ANG]
    for (m, d, sign, hour) in whole:
        key = '%02d-%02d' % (m, d)
        if hour is None: left.append((key, sign, 'the hour is unread')); continue
        if (m, d) == (12, 31): left.append((key, sign, '31 December')); continue
        m1, d1 = (m, d + 1) if d < DIM[m] else (m + 1, 1); r0, r1 = D.get((m, d)), D.get((m1, d1))
        if r0 is None or r1 is None: left.append((key, sign, 'a row is missing')); continue
        if None in r0 or None in r1: left.append((key, sign, 'a row has an unread figure')); continue
        if not all(0 <= r[0] <= 29 and 0 <= r[1] <= 59 and 0 <= r[2] <= 29 and 0 <= r[3] <= 59 for r in (r0, r1)): left.append((key, sign, 'a figure that is no place')); continue
        before = [s for s in syz if (s[0], s[1]) <= (m, d)]; last = before[-1][2] if before else ('new' if [s for s in syz if (s[0], s[1]) > (m, d)][0][2] == 'full' else 'full')
        target = T.ANG[sign][0] if last == 'new' else T.ANG[sign][1]
        def sun(mm, dd, r): a = sun_about(year, mm, dd); return min((30.0 * s + r[0] + r[1] / 60.0 for s in range(12)), key=lambda v: abs(T.wrap(v - a)))
        s0, s1 = sun(m, d, r0), sun(m1, d1, r1); want = (s0 + target - 6.5) % 360.0; m0 = min((30.0 * s + r0[2] + r0[3] / 60.0 for s in range(12)), key=lambda v: abs(T.wrap(v - want))); mo1 = min((30.0 * s + r1[2] + r1[3] / 60.0 for s in range(12)), key=lambda v: abs(T.wrap(v - m0 - 13.5)))
        mm_, sm_ = T.wrap(mo1 - m0), 60.0 * T.wrap(s1 - s0)
        if not 11.0 <= mm_ <= 16.0: left.append((key, sign, 'the Moon moves %.2f degrees between the two noons' % mm_)); continue
        if not 55.999 <= sm_ <= 62.001: left.append((key, sign, 'the Sun moves %.0f minutes of arc between the two noons' % sm_)); continue
        rows.append({'key': key, 'sign': sign, 'hour': hour, 'sun0': s0, 'moon0': m0, 'sun1': s1, 'moon1': mo1, 'after': last})
    return rows, left, len(whole), len(syz)
if __name__ == '__main__':
    year = int(sys.argv[1]); rows, left, n_whole, n_syz = build(year, sys.argv[2], sys.argv[3:-1]); c = T.count(rows); c.update({'year': year, 'whole_hour_aspects_read': n_whole, 'new_and_full_read': n_syz, 'left_out': left})
    json.dump(c, open(sys.argv[-1], 'w'), indent=1); print(T.line(str(year), c)); print('   whole-hour aspects read %d, new and full Moons read %d; left out %d: %s' % (n_whole, n_syz, len(left), left or 'none'))
