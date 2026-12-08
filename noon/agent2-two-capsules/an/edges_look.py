"""edges_look.py : two edges of sheet 2's flights that the checker found (its report, Part B 3), counted again by my program; the sheet's own
reckoning stays as sealed.  HAYABUSA2: the guide gives 11.58 km/s and 12.06 degrees and I took them as relative to the air and at 200 km,
as the guide's figures for Hayabusa are; here the same at 120 km.  STARDUST: I joined the paper's inertial angle (8.2 degrees) with the
guide's two speeds; here the angle 8.50 degrees that the checker gets from the paper's own speed."""
import sys, math
sys.path.insert(0, '/home/agent2/reentry/sim'); import entry as E
# the sealed reckoning's own way from an inertial angle to one relative to the air (flights.py)
def rel_angle(inertial_deg, v_in, v_rel): return math.degrees(math.asin(math.sin(math.radians(inertial_deg)) * v_in / v_rel))
for name, v, ang, B, h0, rep, sealed in (('Hayabusa2 as sealed (200 km)', 11580.0, 12.06, 113.5, 200000.0, 46.3, True), ('Hayabusa2 with the angle taken at 120 km', 11580.0, 12.06, 113.5, 120000.0, 46.3, False),
                                         ('Stardust as sealed (8.43 degrees)', 12450.0, rel_angle(8.2, 12800.0, 12450.0), 60.0, 134400.0, 32.89, True), ('Stardust at 8.50 degrees', 12450.0, 8.50, 60.0, 134400.0, 32.89, False)):
    r = E.fly(v, ang, B, h0=h0); off = 100 * (r['peak'] / rep - 1); print('%-42s %.2f g against the reported %.2f: %+.1f in 100' % (name, r['peak'], rep, off)); print('FIG %s %.7f' % (name.split()[0].lower() + ('_sealed' if sealed else '_other'), off))
