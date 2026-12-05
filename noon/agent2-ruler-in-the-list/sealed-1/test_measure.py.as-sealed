"""test_measure.py -- the cutting into countries and the measuring, on a made-up shoreline with made-up map units, against figures worked
from geometry.  Two countries, AAA and BBB.  A square island of 40 km (all AAA).  A round island of radius 50 km in 3,600 points, its
first 1,800 points AAA and the rest BBB, with four stray points of BBB inside AAA's half (350 m of shore: a slip of the maps), which must
go back to AAA.  A dot of an island 2 km across (BBB).  A far island with no map unit (nobody's)."""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dividers as D, measure as M
bad = 0; n = 0
def must(ok, what):
    global bad, n
    n += 1; print(('ok: ' if ok else 'DIFFERENT: ') + what); bad += 0 if ok else 1
deg = lambda km: np.degrees(np.asarray(km, dtype=np.float64) / D.R_EARTH)
a = np.arange(3600) * (2 * math.pi / 3600)
polys = [dict(n=5, lon=deg([0, 40, 40, 0, 0]), lat=deg([0, 0, 40, 40, 0]), area=1600.0),
         dict(n=3600, lon=deg(300 + 50 * np.cos(a)), lat=deg(50 * np.sin(a)), area=7854.0),
         dict(n=4, lon=deg([600, 602, 602, 600]), lat=deg([0, 0, 2, 2]), area=4.0),
         dict(n=4, lon=deg([900, 930, 930, 900]), lat=deg([0, 0, 30, 30]), area=900.0)]
unit = np.concatenate([np.zeros(5, dtype=np.int16), np.concatenate([np.zeros(1800), np.ones(1800)]).astype(np.int16), np.ones(4, dtype=np.int16), -np.ones(4, dtype=np.int16)])
unit[5 + 700:5 + 704] = 1                                        # the four stray points
pc, nobody = M.pieces(polys, unit, ['AAA', 'BBB'], ['AAA', 'BBB'])
must(sorted(pc) == ['AAA', 'BBB'] and [x[0] for x in pc['AAA']] == [True, False] and [x[0] for x in pc['BBB']] == [False, True] and len(pc['AAA'][1][1]) == 1800 and len(pc['BBB'][0][1]) == 1800,
     'the pieces: AAA has the square whole and an arc of 1,800 points; BBB an arc of 1,800 points and the dot; the stray points went back to AAA')
must(abs(nobody - 120.0) < 0.01, 'the far island is nobody\'s: %.2f km (worked: 4 x 30)' % nobody)
# an arc of 1,800 points spans 1,799 stretches of a tenth of a degree.  Opening r: each step turns through 2 asin(r/100); the whole steps
# that fit, and the chord of what is left; the same from either end.
def arc(r):
    phi = 1799 * 2 * math.pi / 3600; th = 2 * math.asin(r / 100.0); N = int(phi / th); return N * r + 100 * math.sin((phi - N * th) / 2)
for r, sq in ((30.0, 132.674), (50.0, 100.0)):
    A = M.length_of(pc['AAA'], r); B = M.length_of(pc['BBB'], r)
    must(abs(A - (sq + arc(r))) < 0.05 and abs(B - arc(r)) < 0.05, 'opening %d km: AAA %.3f km (worked: %.3f + %.3f), BBB %.3f km (worked: %.3f; the dot counts nothing)' % (r, A, sq, arc(r), B, arc(r)))
rawA = M.raw_of(pc['AAA']); rawB = M.raw_of(pc['BBB']); ch = 100 * math.sin(math.pi / 3600)
must(abs(rawA - (160 + 1799 * ch)) < 0.02 and abs(rawB - (1799 * ch + 8)) < 0.02, 'the shoreline\'s own length: AAA %.3f km (worked: %.3f), BBB %.3f km (worked: %.3f)' % (rawA, 160 + 1799 * ch, rawB, 1799 * ch + 8))
must(M.entities(['NOW', 'NSV', 'FXX', 'GUF', 'ALD', 'ENG', 'CYN', 'SOL'], ['NOR', 'NOR', 'FRA', 'FRA', 'ALD', 'GBR', 'CYN', 'SOL']) == ['NOR', 'NSV', 'FRA', 'GUF', 'FIN', 'GBR', 'CYP', 'SOM'], 'the countries of eight map units are as the rule says')
# Crimea: a ring given to Russia, half of it inside the box, comes out as two arcs, one Ukraine's
ring = dict(n=8, lon=np.array([33.0, 34.0, 35.0, 36.0, 37.0, 38.0, 39.0, 38.0]), lat=np.array([45.0, 45.2, 45.0, 45.2, 45.0, 45.2, 45.0, 44.5]), area=1.0)
pc2, nb2 = M.pieces([ring], np.zeros(8, dtype=np.int16), ['RUS', 'UKR'], ['RUS', 'UKR'])
must(sorted(pc2) == ['RUS', 'UKR'] and len(pc2['UKR'][0][1]) == 4 and len(pc2['RUS'][0][1]) == 4, 'a shore given to Russia with four of its eight points inside the box round Crimea: four to Ukraine, four to Russia')
print('TEST OF THE MEASURING: %d cases, %d different' % (n, bad)); sys.exit(1 if bad else 0)
