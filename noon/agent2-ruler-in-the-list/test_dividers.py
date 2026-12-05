"""test_dividers.py -- the dividers on made-up shores whose lengths are known by reasoning, before any real shore is measured.
Every expected figure below is worked from geometry, not from the program."""
import math, sys, os, tempfile
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dividers as D, gshhg
bad = 0; n = 0
def must(ok, what):
    global bad, n
    n += 1; print(('ok: ' if ok else 'DIFFERENT: ') + what); bad += 0 if ok else 1
def plane(x, y):                      # a small flat patch at the equator: x, y in km -> points on the sphere
    return D.xyz(np.degrees(np.asarray(x) / D.R_EARTH), np.degrees(np.asarray(y) / D.R_EARTH))
def flat(x, y):                       # a flat sheet, exactly: the walk does not care where its points lie
    return np.stack([np.asarray(x, dtype=np.float64), np.asarray(y, dtype=np.float64), np.zeros(len(x))], axis=1)
# 1. a square of 40 km side, its corners only, walked from a corner.
#    On a flat sheet, opening 10 or 40: the dividers land on the sides' own points and on the corners, 160 km.  (This is a knife's edge: a
#    corner missed by a centimetre puts the next point fourteen metres off, so it is tried on the exactly flat sheet only.  My first form of
#    this test had it on the sphere and "failed": the worked answer was the one at fault.)
#    Opening 30 (any surface): (30, 0); then up the far side to (40, 28.284), since 10-28.284-30; then along the top to (12.383, 40), since
#    11.716-27.617-30; then down the near side to (0, 12.674), since 12.383-27.326-30; the start is then 12.674 away: 4 x 30 + 12.674.
#    Opening 45: (40, 20.616), since 40-20.616-45, and from there the next point 45 away is the starting corner itself: 90 km.
#    Opening 50: (40, 30), then the starting corner (40-30-50 twice): 100 km.  Opening 60: no point of the square is 60 km from a
#    corner (its diagonal is 56.57): nothing.
fs = flat([0, 40, 40, 0, 0], [0, 0, 40, 40, 0])
for r, want in ((10, 160.0), (40, 160.0)):
    st, rem = D.walk(fs, r); got = st * r + rem; must(abs(got - want) < 1e-6, 'square of 40 km on a flat sheet, opening %d km from a corner: %.6f km (worked: %.0f)' % (r, got, want))
sq = plane([0, 40, 40, 0, 0], [0, 0, 40, 40, 0])
for r, want in ((30, 132.674), (45, 90.0), (50, 100.0), (60, 0.0)):
    for name, shape in (('a flat sheet', fs), ('the sphere', sq)):
        st, rem = D.walk(shape, r); got = st * r + rem; must(abs(got - want) < 0.01, 'square of 40 km on %s, opening %d km from a corner: %.3f km (worked: %.3f)' % (name, r, got, want))
must(abs(D.raw_length(sq) - 160.0) < 0.01, 'the square\'s own length: %.3f km (worked: 160)' % D.raw_length(sq))
# 2. a circle of radius 50 km, 3,600 points.  Opening 10: each step turns through 2 asin(10/100); 31 whole steps fit, and the walk closes
#    with the chord of what is left.
th = 2 * math.asin(10 / 100.0); N = int(2 * math.pi / th); want = N * 10 + 2 * 50 * math.sin((2 * math.pi - N * th) / 2)
a = np.linspace(0, 2 * math.pi, 3601); ci = plane(50 * np.cos(a), 50 * np.sin(a)); st, rem = D.walk(ci, 10.0); got = st * 10 + rem
must(st == N == 31 and abs(got - want) < 0.02, 'circle of radius 50 km, opening 10 km: %d steps, %.3f km (worked: %d steps, %.3f km; the circle itself is %.3f)' % (st, got, N, want, 2 * math.pi * 50))
must(abs(D.length(ci[:-1], 10.0, True, 4) - want) < 0.02, 'the same from four starting points, averaged: %.3f km' % D.length(ci[:-1], 10.0, True, 4))
# 3. a Koch curve on a base of 9 km, six levels deep (4,096 stretches).  With an opening of 9 / 3**k km the dividers land on the corners
#    of the k-th level, 4**k steps: the length is 9 (4/3)**k km, and the slope of log length on log opening is 1 - log 4 / log 3.
def koch(p, q, depth):
    if depth == 0: return [p]
    d = (q - p) / 3; a = p + d; b = p + 2 * d; c = a + d * complex(0.5, math.sqrt(3) / 2)
    return koch(p, a, depth - 1) + koch(a, c, depth - 1) + koch(c, b, depth - 1) + koch(b, q, depth - 1)
z = np.array(koch(0j, 9 + 0j, 6) + [9 + 0j]); kc = flat(z.real, z.imag); Ls = []          # (on the flat sheet: every landing is on a corner)
for k in (1, 2, 3, 4):
    r = 9 / 3.0 ** k; st, rem = D.walk(kc, r); got = st * r + rem; want = 9 * (4 / 3.0) ** k; Ls.append((r, got))
    must(st == 4 ** k and abs(got - want) < 1e-6 * want, 'Koch curve, opening 9/3^%d km: %d steps, %.4f km (worked: %d steps, %.4f km)' % (k, st, got, 4 ** k, want))
slope = (math.log(Ls[-1][1]) - math.log(Ls[0][1])) / (math.log(Ls[-1][0]) - math.log(Ls[0][0]))
must(abs((1 - slope) - math.log(4) / math.log(3)) < 1e-6, 'the Koch curve\'s dimension from those lengths: %.4f (known: %.4f)' % (1 - slope, math.log(4) / math.log(3)))
must(abs(D.raw_length(kc) - 9 * (4 / 3.0) ** 6) < 1e-3, 'the Koch curve\'s own length: %.4f km (worked: %.4f)' % (D.raw_length(kc), 9 * (4 / 3.0) ** 6))
# 4. an open line walked from both ends: a straight line of 100 km, opening 30: three steps and 10 km left, 100 km either way.
ln = plane(np.linspace(0, 100, 201), np.zeros(201)); must(abs(D.length(ln, 30.0, False) - 100.0) < 0.01, 'a straight 100 km, opening 30 km, from both ends: %.3f km (worked: 100)' % D.length(ln, 30.0, False))
# 5. the sphere itself: a quarter of the equator in one-degree stretches.  Its straight stretches add up to 90 chords of one degree; with an
#    opening equal to the chord of ten degrees the dividers take nine steps.
eq = D.xyz(np.arange(0, 91), np.zeros(91)); ch1 = 2 * D.R_EARTH * math.sin(math.radians(0.5)); ch10 = 2 * D.R_EARTH * math.sin(math.radians(5))
st, rem = D.walk(eq, ch10); must(abs(D.raw_length(eq) - 90 * ch1) < 1e-6 and st == 9 and rem < 0.05, 'a quarter of the equator: %.3f km in one-degree chords (worked: %.3f); nine steps of the ten-degree chord, %.3f km left' % (D.raw_length(eq), 90 * ch1, rem))
# 6. the reader: two made-up polygons written in the dataset's structure and read back.
d = tempfile.mkdtemp(prefix='noon-coast-'); p = os.path.join(d, 'made_up.b')
gshhg.write(p, [dict(id=0, level=1, area=1600.0, lon=np.degrees(np.array([0, 40, 40, 0]) / D.R_EARTH) - 10.0, lat=np.degrees(np.array([0, 0, 40, 40]) / D.R_EARTH)), dict(id=1, level=2, area=5.0, lon=[1.0, 1.1, 1.1], lat=[2.0, 2.0, 2.1])])
g = gshhg.read(p, levels=(1,)); g2 = gshhg.read(p, levels=(1, 2))
got = D.walk(np.concatenate([D.xyz(g[0]['lon'], g[0]['lat']), D.xyz(g[0]['lon'][:1], g[0]['lat'][:1])]), 30.0); got = got[0] * 30.0 + got[1]
must(len(g) == 1 and len(g2) == 2 and g[0]['n'] == 4 and abs(g[0]['area'] - 1600.0) < 0.05 and abs(g[0]['lon'][0] + 10.0) < 1e-6 and abs(got - 132.674) < 0.05,
     'a square written in the dataset\'s structure at 10 degrees west and read back: %d land polygon, area %.1f km2, opening 30 from its first corner: %.3f km (worked: 132.674)' % (len(g), g[0]['area'], got))
# 7. what the knife's edge does on the sphere (not a test: for the record).  The same Koch curve laid on the sphere at the equator.
ks = plane(z.real, z.imag); print('for the record: the Koch curve laid on the sphere, same openings: ' + '; '.join('%d steps (flat: %d)' % (D.walk(ks, 9 / 3.0 ** k)[0], 4 ** k) for k in (1, 2, 3, 4)))
print('TEST OF THE DIVIDERS: %d cases, %d different' % (n, bad)); sys.exit(1 if bad else 0)
