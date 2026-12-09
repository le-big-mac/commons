"""marks.py -- the eight positions of the Guards taken by the marks that the books themselves give (written after the checker's report;
sky.py and its regiment() are the sealed files and are not changed).

  north, south   the brighter Guard in the same azimuth as the Pole Star, above it or below it ("a perpendicular cord will hide or cover
                 them both", the tables in Wright's book).  This is what sky.regiment does at 0 and 180.
  east, west     the Guard OF EQUAL HEIGHT with the star, east or west of it ("when the greater Guard is in the East, of equal height
                 with the Pole star", the same tables; "standeth just as high above the Horizon as the North-starre", Blaeu).  The sealed
                 sky.regiment took instead a quarter-turn of the Guard's direction from the star, at which the Guard stands two to
                 three degrees lower than the star.
  the half-winds half='middle': the line from the star to the Guard judged AT ITS MIDDLE against the upright there, 45, 135, 225, 315
                 degrees round from straight up.  This is the books' own way carried on: at 0 and 180 by it the two stars are in
                 one azimuth, at 90 and 270 they are of equal height (the checker's second look; the self-check below holds it);
                 half='bearing': the line judged where it leaves the star, 45, 135, 225, 315 degrees round from straight above (as
                 sealed; my first reading);
                 half='guards': the two Guards level with each other (north-east, south-west) or one straight above the other
                 (south-east, north-west), the second mark of Medina's, Cortes's and Zamorano's words.
offsets(year, lat, east, half) gives, for each of 0, 45, ..., 315, the Pole Star's height above the pole in minutes of arc;
detail(...) gives beside it how far the star stands to the right of the pole and the sidereal time."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sky, stars


def roots(f, step=0.5):
    out = []; lst = 0.0
    while lst < 360.0:
        a, b = f(lst), f(lst + step)
        if (a < 0) != (b < 0) and abs(a - b) < 90:
            lo, hi = lst, lst + step
            for _ in range(50):
                mid = (lo + hi) / 2
                if (f(lo) < 0) != (f(mid) < 0): hi = mid
                else: lo = mid
            out.append((lo + hi) / 2)
        lst += step
    return out


def wrap(a): return (a + 540) % 360 - 180


def middle_slope(pa, pz, ga, gz):
    """the line from the star (height pa, azimuth pz) to the Guard (ga, gz) judged at its middle: the direction in which the arc of the
    great circle runs on towards the Guard at its middle point, 0 = straight up there, 90 = level and to the right, as sky.bearing_on_sky."""
    def vec(alt, az):
        a, z = math.radians(alt), math.radians(az); return (math.cos(a) * math.cos(z), math.cos(a) * math.sin(z), math.sin(a))
    m = [x + y for x, y in zip(vec(pa, pz), vec(ga, gz))]; n = math.sqrt(sum(x * x for x in m)); m = [x / n for x in m]
    return sky.bearing_on_sky(math.degrees(math.asin(m[2])), math.degrees(math.atan2(m[1], m[0])) % 360, ga, gz)


def detail(year, lat, east='level', half='bearing', guard=None):
    p, g, h = sky.place(stars.POLARIS, year + 0.5), sky.place(guard or stars.KOCHAB, year + 0.5), sky.place(stars.PHERKAD, year + 0.5)
    A = lambda v, lst: sky.alt_az(v, lst, lat)
    def bear(lst):
        pa, pz = A(p, lst); ga, gz = A(g, lst); return sky.bearing_on_sky(pa, pz, ga, gz)
    def mid(lst):
        pa, pz = A(p, lst); ga, gz = A(g, lst); return middle_slope(pa, pz, ga, gz)
    at = {}
    def one(target, f=bear):
        r = roots(lambda lst: wrap(f(lst) - target)); assert len(r) == 1, (target, r); return r[0]
    at[0], at[180] = one(0), one(180)
    if east == 'level':
        r = roots(lambda lst: A(g, lst)[0] - A(p, lst)[0]); assert len(r) == 2, r
        for x in r: at[90 if wrap(A(g, x)[1] - A(p, x)[1]) > 0 else 270] = x
    else: at[90], at[270] = one(90), one(270)
    if half == 'guards':
        lv = roots(lambda lst: A(g, lst)[0] - A(h, lst)[0]); pl = roots(lambda lst: wrap(A(g, lst)[1] - A(h, lst)[1])); assert len(lv) == 2 and len(pl) == 2, (lv, pl)
        for x in lv: at[45 if bear(x) < 180 else 225] = x
        for x in pl: at[135 if bear(x) < 180 else 315] = x
    elif half == 'middle':
        for t in (45, 135, 225, 315): at[t] = one(t, mid)
    else:
        assert half == 'bearing', half
        for t in (45, 135, 225, 315): at[t] = one(t)
    assert sorted(at) == list(range(0, 360, 45)), sorted(at)
    out = {}
    for t, x in at.items():
        pa, pz = A(p, x); ga, gz = A(g, x)
        out[t] = dict(up=60 * (pa - lat), right=60 * wrap(pz) * math.cos(math.radians(pa)), lst=x % 360, guard_up=60 * (ga - lat), guard_right=60 * wrap(gz) * math.cos(math.radians(ga)), bearing=bear(x), middle=mid(x), guard_lower=60 * (pa - ga))
    return out


def offsets(year, lat, east='level', half='bearing', guard=None):
    return {t: d['up'] for t, d in detail(year, lat, east, half, guard).items()}


if __name__ == '__main__':
    import score2
    # the sealed reading through this module must be the sealed program's figures
    a, b = offsets(1574, 50, east='bearing'), score2.sky_offsets(1574, 50); assert all(abs(a[t] - b[t]) < 1e-6 for t in a), 'the sealed reading is not reproduced'
    print('the sealed reading (east and west by a quarter-turn of the direction) through this module gives the sealed program\'s eight figures for 1574 at latitude 50')
    d = detail(1574, 50); print('1574, latitude 50, by the books\' east and west: ' + '; '.join('%s %+.1f' % (score2.NAME[t], d[t]['up']) for t in sorted(d)))
    # the books' four marks are the line judged at its middle: upright at north and south, level at east and west
    for y, lat in ((1472, 40), (1574, 50), (1692, 30)):
        dm = detail(y, lat, half='middle'); assert all(abs(wrap(dm[t]['middle'] - t)) < 1e-6 for t in dm), [(t, dm[t]['middle']) for t in dm]
    print('judged at its middle, the line from the star to the Guard is upright at the books\' north and south and level at their east and west (to a millionth of a degree; 1472, 1574, 1692)')
    m = detail(1574, 50, half='middle'); print('1574, latitude 50, the four between by the line at its middle: ' + '; '.join('%s %+.1f' % (score2.NAME[t], m[t]['up']) for t in (45, 135, 225, 315)))
    s = detail(1574, 50, east='bearing'); print('at the sealed program\'s "east" the Guard stands %.0f minutes lower than the star, at its "west" %.0f; at the books\' east and west %.1f and %.1f' % (s[90]['guard_lower'], s[270]['guard_lower'], d[90]['guard_lower'], d[270]['guard_lower']))
