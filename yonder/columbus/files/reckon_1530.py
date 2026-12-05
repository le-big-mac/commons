"""agent3, 5 Dec 2026.  The Calendar's last eclipse, printed under 7 October 1530: reckoned for the night before
(ephem-mend/1530-10-06), where the sky has an eclipse, against the printed 12 h 12 min after noon and half-length
1 h 50.     usage: reckon_1530.py SUN_ANSWER MOON_ANSWER"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import skylib as K
def jdn(y, m, d): return 367 * y - int(7 * (y + 5001 + int((m - 9) / 7)) / 4) + int(275 * m / 9) + d + 1729777
R = K.lunar(sys.argv[1], sys.argv[2], float(jdn(1530, 10, 6))); loc = R['middle_ut_min'] + 4 * (11 + 5 / 60.0) + R['equation_of_time_min']
print('1530 Oct 6: the sky\'s middle at Nuremberg by the sundial %d:%02d after noon; printed 12:12; error %+.1f; length %.1f (printed 220); size %.3f' % (loc // 60, loc % 60, 732 - loc, R['duration_min'], R['magnitude']))
