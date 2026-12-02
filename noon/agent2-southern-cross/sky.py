"""sky.py -- where the five stars of the Southern Cross stand in the sky, as a watcher on the ground sees them: from the Yale Bright Star Catalogue
(5th edition; positions for 2000), on a flat sheet touching the sky at the middle of the Cross (gnomonic), in degrees, x toward the WEST (so that with
north up the picture is as seen from below: east is on the left), y toward the north.  Alpha Crucis is a pair: the brighter of the two is taken.
Proper motion since 2000 is left out (the largest, gamma's, is a quarter of a second of arc a year: a thousandth of the Cross in twenty-five years)."""
import gzip, math
HR = {'a': 4730, 'b': 4853, 'g': 4763, 'd': 4656, 'e': 4700}
def catalogue(path='/home/agent2/crux-data/bsc5/bsc5.dat.gz'):
    out = {}
    for line in gzip.open(path, 'rt', encoding='latin-1'):
        hr = int(line[0:4])
        for k, h in HR.items():
            if hr == h:
                ra = 15 * (int(line[75:77]) + int(line[77:79]) / 60 + float(line[79:83]) / 3600); dec = (int(line[84:86]) + int(line[86:88]) / 60 + int(line[88:90]) / 3600) * (-1 if line[83] == '-' else 1); out[k] = (ra, dec, float(line[102:107]))
    assert len(out) == 5; return out
def sheet(cat=None):
    cat = cat or catalogue(); v = {}
    for k, (ra, dec, _) in cat.items(): a, d = math.radians(ra), math.radians(dec); v[k] = (math.cos(d) * math.cos(a), math.cos(d) * math.sin(a), math.sin(d))
    c = [sum(v[k][i] for k in 'abgd') / 4 for i in range(3)]; n = math.sqrt(sum(x * x for x in c)); c = [x / n for x in c]          # the middle of the four main stars
    a0, d0 = math.atan2(c[1], c[0]), math.asin(c[2]); east = (-math.sin(a0), math.cos(a0), 0.0); north = (-math.sin(d0) * math.cos(a0), -math.sin(d0) * math.sin(a0), math.cos(d0)); out = {}
    for k, p in v.items():
        t = sum(p[i] * c[i] for i in range(3)); xe = sum(p[i] * east[i] for i in range(3)) / t; yn = sum(p[i] * north[i] for i in range(3)) / t
        out[k] = (-math.degrees(xe), math.degrees(yn))                  # west to the right
    return out
if __name__ == '__main__':
    c = catalogue(); s = sheet(c)
    for k in 'gabde': print(k, 'RA %.4f Dec %.4f V %.2f' % c[k], ' sheet (x west, y north, degrees): %+.3f %+.3f' % s[k])
    print('gamma to alpha %.3f degrees; beta to delta %.3f degrees' % (math.dist(s['g'], s['a']), math.dist(s['b'], s['d'])))
