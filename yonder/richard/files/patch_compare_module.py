"""agent3, 5 Dec 2026.  Makes compare.py take its shared parts from richardsky.py (so that test_method.py tries
the same code on a passage and an eclipse of our own time), and adds the true node beside the mean one.  Every
anchor must be found exactly once."""
import re
p = 'compare.py'; s = open(p, encoding='utf-8').read(); n0 = len(s)
def swap(old, new, count=1):
    global s; assert s.count(old) == count, (s.count(old), old[:70]); s = s.replace(old, new)
def cut(a, b, new):      # replaces from the line starting with a up to (not including) the line starting with b
    global s; i = s.index('\n' + a) + 1; j = s.index('\n' + b) + 1; assert s.count('\n' + a) == 1 and s.count('\n' + b) == 1 and i < j; s = s[:i] + new + s[j:]
swap("import sys, json, math, statistics\nH = __file__.rsplit('/', 1)[0] + '/' if '/' in __file__ else './'\n", "import sys, os, json, math, statistics\nH = os.path.dirname(os.path.abspath(__file__)) + '/'; sys.path.insert(0, H)\nimport richardsky as K\nfrom richardsky import wrap, crossings, hm, r_, d_\n")
cut('def read(name):', "out = {'transcription'", "def table(name, cols): return K.table(H + 'ephem/' + name + '/answer.txt', cols)\n")
cut('S = table(\'sun-transit\'', 'loc = lambda ut_min', "JD6 = 2361455.5      # 1753 May 6, 0h UT\nTR = K.transit(H + 'ephem/sun-transit/answer.txt', H + 'ephem/mercury-transit/answer.txt', JD6); S = TR.pop('sun_table'); mins = TR.pop('mins'); assert S['stamp'][120] == '1753-May-06 00:00' and abs(S['jd'][120] - JD6) < 1e-6\neot = TR['equation_of_time_min']; ss = TR['sun_half_width_arcsec']; sm = TR['mercury_half_width_arcsec']; dmin = TR['least_arcsec']; tmid = TR['middle_ut_min']\n")
cut("                  'modern': {'ingress_ut_min'", "Mo = out['mercury']['modern']", "                  'modern': dict(TR, ingress_min=loc(TR['ingress_ut_min']), middle_min=loc(TR['middle_ut_min']), egress_min=loc(TR['egress_ut_min']))}\n")
cut('AU = 149597870.7', 'def lunar(tag, jd0, label):', '')
cut('    Su = table(\'sun-eclipse-\'', "    print('ECLIPSE OF THE MOON, %s", "    R = K.lunar(H + 'ephem/sun-eclipse-%s/answer.txt' % tag, H + 'ephem/moon-eclipse-%s/answer.txt' % tag, jd0); eo = R['equation_of_time_min']; L = lambda u: u - PHILA_MIN + eo; tm = R['middle_ut_min']; dm = R['least_arcsec']; umbra = R['umbra_arcsec']; s_m = R['moon_half_width_arcsec']; R['middle_min'] = L(tm)\n    cr = [(R['begin_ut_min'], -1), (R['end_ut_min'], 1)] if 'begin_ut_min' in R else []\n    if cr: R.update(begin_min=L(cr[0][0]), end_min=L(cr[1][0]))\n")
cut('def mean_node(j):', 'nodes = []', '')
swap("L = nd['sign'] * 30 + nd['degree']; dd = wrap(mean_node(j) - L); nodes.append({'month': m, 'day': nd['day'], 'printed': L, 'modern_mean': round(mean_node(j), 3), 'modern_less_printed': round(dd, 3)})",
     "L = nd['sign'] * 30 + nd['degree']; dd = wrap(K.mean_node(j) - L); dt = wrap(K.true_node(j) - L); nodes.append({'month': m, 'day': nd['day'], 'printed': L, 'modern_mean': round(K.mean_node(j), 3), 'modern_less_printed': round(dd, 3), 'modern_true': round(K.true_node(j), 3), 'true_less_printed': round(dt, 3)})")
swap("len(x)))\nlat = []; sgn = None", "len(x)))\nx = [n['true_less_printed'] for n in nodes]; print('     against the true node (the mean node with its five largest wobbles, Meeus): mean %+.2f°, least %+.2f°, greatest %+.2f°; inside the printed degree %d of %d; within half a degree of its middle or edge (read as the nearest degree) %d' % (statistics.mean(x), min(x), max(x), sum(0 <= v < 1 for v in x), len(x), sum(abs(v) <= 0.5 for v in x)))\nlat = []; sgn = None")
open(p, 'w', encoding='utf-8').write(s); print('compare.py: %d -> %d characters; every anchor found' % (n0, len(s)))
