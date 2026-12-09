"""looks3.py -- a look after the sheets (on no sheet) at a THIRD READING of the eight positions: the brighter Guard's place taken about the
POLE, not about the Pole Star (straight above the pole, then every 45 degrees round by the east).  Since the Guard goes round the pole
evenly, these eight moments are exactly three hours apart.  Every line that begins FIG is a figure for make-numbers.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sky, stars, score2


def moments(year, lat, guard=None):
    p, g = sky.place(stars.POLARIS, year + 0.5), sky.place(guard or stars.KOCHAB, year + 0.5)
    def bear(lst):
        ga, gz = sky.alt_az(g, lst, lat); return sky.bearing_on_sky(lat, 0.0, ga, gz)
    off = {}
    for target in range(0, 360, 45):
        f = lambda lst: (bear(lst) - target + 540) % 360 - 180; lst = 0.0; found = None
        while lst < 360.0:
            a, b = f(lst), f(lst + 0.5)
            if (a < 0) != (b < 0) and abs(a - b) < 90:
                lo, hi = lst, lst + 0.5
                for _ in range(50):
                    mid = (lo + hi) / 2
                    if (f(lo) < 0) != (f(mid) < 0): hi = mid
                    else: lo = mid
                found = (lo + hi) / 2; break
            lst += 0.5
        assert found is not None, target; off[target] = 60 * (sky.alt_az(p, found, lat)[0] - lat)
    return off


def rms(off, ks=None): ks = ks or tuple(score2.RULE); return math.sqrt(sum((score2.RULE[b] - off[b]) ** 2 for b in ks) / len(ks))


if __name__ == '__main__':
    BIG, SMALL = (0, 45, 180, 225), (90, 135, 270, 315)
    for lat in (40, 50):
        O = {y: moments(y, lat) for y in range(1300, 1701)}
        for name, ks in (('all', None), ('large', BIG), ('small', SMALL)):
            f = {y: rms(O[y], ks) for y in O}; by = min(f, key=lambda y: (f[y], y)); ok = [y for y in f if f[y] <= f[by] + 2.0]
            print('PART3 | %d | %s | %d | %.1f | %d | %d | %.1f | %.1f' % (lat, name, by, f[by], min(ok), max(ok), f[1498], f[1574]))
            print('FIG part3_%s_%d_year %d' % (name, lat, by)); print('FIG part3_%s_%d_rms %.1f' % (name, lat, f[by])); print('FIG part3_%s_%d_lo %d' % (name, lat, min(ok))); print('FIG part3_%s_%d_hi %d' % (name, lat, max(ok)))
        by = min(O, key=lambda y: (rms(O[y]), y))
        for y in (by, 1574):
            print('POS3 | %d | %d | %s' % (lat, y, ' | '.join('%s %+.1f (rule %+d)' % (score2.NAME[b], O[y][b], score2.RULE[b]) for b in sorted(score2.RULE))))
