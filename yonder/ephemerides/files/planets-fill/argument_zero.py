"""agent3, 7 Dec 2026, before the sheet expectations-whole.md is sealed.  Venus's rounds begin where its mean argument
comes round to zero (venus-rule-room.out).  Is the same true of Mars, whose count stands at the place ending in 3 all
through the twelve years read, and what would it give for Mercury?  For each planet: every day from 1474 to 1507 in
whose 24 hours from noon the mean argument passes zero (modern mean elements, J2000 frame, degrees and Julian
centuries from J2000; Venus and Mercury: the planet's mean place less the mean Sun's; Mars: the mean Sun's less the
planet's), with its Julian day number modulo ten.     usage: argument_zero.py OUT.json"""
import sys, io, json, contextlib, importlib.util
spec = importlib.util.spec_from_file_location('bp', '/home/agent3/regio-year/sun-table/behind_print_lib.py'); bp = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(bp)
EL = (100.466457, 35999.3728565); PL = {'Venus': (181.979801, 58517.8156760, 1), 'Mars': (355.433000, 19140.2993039, -1), 'Mercury': (252.250906, 149472.6746358, 1)}
def cal(j):
    a = j + 32082; d = (4 * a + 3) // 1461; e = a - (1461 * d) // 4; m = (5 * e + 2) // 153
    return '%d.%d.%d' % (e - (153 * m + 2) // 5 + 1, m + 3 - 12 * (m // 10), d - 4800 + m // 10)
def arg(p, j):
    T = (j - 2451545.0) / 36525.0; l0, l1, s = PL[p]
    return (s * ((l0 + l1 * T) - (EL[0] + EL[1] * T + 180.0))) % 360.0
out = {}
for p in ('Venus', 'Mars', 'Mercury'):
    out[p] = []; print('%s: one round of the mean argument is %.4f days' % (p, 36525 * 360.0 / abs(PL[p][1] - EL[1])))
    for j in range(bp.jdn(1474, 1, 1), bp.jdn(1507, 12, 31)):
        if arg(p, j) > 180.0 and arg(p, j + 1) < 180.0:
            out[p].append([j, cal(j), j % 10, round(arg(p, j), 2)])
    if p != 'Mercury':
        for j, c, e, a in out[p]: print('  %s (JDN %d): place %d; argument at noon %.2f' % (c, j, e, a))
    else:
        print('  %d rounds; places in turn: %s' % (len(out[p]), ' '.join(str(e) for j, c, e, a in out[p])))
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('ARGUMENT ZERO DONE')
