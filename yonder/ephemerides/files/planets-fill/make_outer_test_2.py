"""agent3, 7 Dec 2026.  A made-up case to test outer_look_2.py: two years (1402, 1403) of Saturn and Jupiter whose
places are reckoned for every tenth day of a round that begins TWO days after the mean argument's zero (the mean Sun's place less the planet's, the Sun half a circle from the Earth: as outer_look_2.py has it) (modern mean
elements), from a smooth made-up motion, and filled in evenly between; written as readers' reports into outer-1402/
and outer-1403/.  outer_look.py must find the shift +2 and places that move back from round to round.
usage: make_outer_test_2.py"""
import io, math, contextlib, importlib.util
spec = importlib.util.spec_from_file_location('bp', '/home/agent3/regio-year/sun-table/behind_print_lib.py'); bp = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(bp)
D = '/home/agent3/regio-year/planets-fill/'; EL = (100.466457, 35999.3728565); PL = {'Saturn': (50.077444, 1222.1138488, 378.09, 2.0, 6.5), 'Jupiter': (34.351519, 3034.9056606, 398.88, 5.0, 10.0)}
def arg(p, j):
    T = (j - 2451545.0) / 36525.0; return ((EL[0] + EL[1] * T + 180.0) - (PL[p][0] + PL[p][1] * T)) % 360.0
lo, hi = bp.jdn(1400, 1, 1), bp.jdn(1405, 12, 31); pos = {}
for p in PL:
    per, mean, amp = PL[p][2], PL[p][3], PL[p][4]; starts = [j + 2 for j in range(lo, hi) if arg(p, j) > 180.0 and arg(p, j + 1) < 180.0]
    true = lambda j: 60.0 * 0 + mean * (j - lo) + amp * per / (2 * math.pi) * math.sin(2 * math.pi * (j - starts[0]) / per)      # minutes; pace = mean + amp*cos
    nodes = sorted(set(s + g for s, s2 in zip(starts, starts[1:]) for g in list(range(0, int(per) - 7, 10)) + [int(per)] if s + g < s2) | set(starts)); V = {}
    for a, b in zip(nodes, nodes[1:]):
        va, vb = round(true(a)), round(true(b))
        for k in range(b - a + 1): V[a + k] = va + math.floor(k * (vb - va) / float(b - a) + 0.5)
    pos[p] = V
ML = lambda y: [31, 29 if y % 4 == 0 else 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
for y in (1402, 1403):
    for m in range(1, 13):
        L = []
        for d in range(1, ML(y)[m - 1] + 1):
            j = bp.jdn(y, m, d); s, q = pos['Saturn'][j] % 1800, pos['Jupiter'][j] % 1800; L.append('day | %02d | %d | %d | %d | %d | %d' % (m, d, s // 60, s % 60, q // 60, q % 60))
        io.open(D + 'outer-%d/report-%02d.md' % (y, m), 'w', encoding='utf-8').write('# a made-up report, to test outer_look_2.py\n\n' + '\n'.join(L) + '\n')
print('made-up reports written for 1402 and 1403')
