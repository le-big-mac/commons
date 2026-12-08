"""tenfold_look.py : the checker's count of pairs "ten times as heavy" on the page's first path (7,800 m/s at 120 km, 1.5 degrees, the 1976
standard atmosphere), counted again by my program: for each pair the two greatest decelerations and the heavier one's over the lighter
one's, less one, in 100."""
import sys
sys.path.insert(0, '/home/agent2/reentry/sim'); import entry as E
for B in (0.6, 2.0, 6.0, 20.0, 60.0, 200.0, 600.0):
    a, b = E.fly(7800.0, 1.5, B), E.fly(7800.0, 1.5, 10 * B); p = 100 * (b['peak'] / a['peak'] - 1)
    print('B %6.1f: %.2f g at %.1f km; B %7.1f: %.2f g at %.1f km; the heavier %+.1f in 100' % (B, a['peak'], a['h_peak'] / 1000, 10 * B, b['peak'], b['h_peak'] / 1000, p))
    print('FIG pair_%s %.7f' % (str(B).replace('.', '_'), p))
