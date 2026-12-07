"""agent3, 7 Dec 2026.  A look, on no sheet: WHERE in a round are Saturn's and Jupiter's ten-day stretches straight,
for each of several shifts of the round's beginning (modern mean elements)?  One line a round and shift: a mark for
each ten-day stretch from the shifted beginning on (X straight, . not, blank not read).
usage: outer_where_look.py YEAR [YEAR ...]"""
import sys, io, re, contextlib, importlib.util
spec = importlib.util.spec_from_file_location('bp', '/home/agent3/regio-year/sun-table/behind_print_lib.py'); bp = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(bp)
D = '/home/agent3/regio-year/planets-fill/'
src = io.open(D + 'count_planets.py', encoding='utf-8').read(); m = re.search(r'(?ms)^def kind\(V, a0, L\):.*?(?=^def stands)', src); assert m; exec(m.group(0))
EL = (100.466457, 35999.3728565); PL = {'Saturn': (50.077444, 1222.1138488), 'Jupiter': (34.351519, 3034.9056606)}
YEARS = sorted(int(a) for a in sys.argv[1:]); RAW = {p: {} for p in PL}
for Y in YEARS:
    for mth in range(1, 13):
        t = io.open(D + 'outer-%d/report-%02d.md' % (Y, mth), encoding='utf-8').read()
        for l in re.findall(r'(?m)^`?day \| (\d\d) \| (\d+) \| ([^|\n]*?) \| ([^|\n]*?) \| ([^|\n]*?) \| ([^|\n`]*)`?\s*$', t):
            if int(l[0]) != mth: continue
            j = bp.jdn(Y, mth, int(l[1]))
            for i, p in enumerate(('Saturn', 'Jupiter')):
                a, b = l[2 + 2 * i].strip(), l[3 + 2 * i].strip()
                if a.isdigit() and b.isdigit(): RAW[p][j] = int(a) * 60 + int(b)
arg = lambda p, j: ((EL[0] + EL[1] * ((j - 2451545.0) / 36525.0)) - (PL[p][0] + PL[p][1] * ((j - 2451545.0) / 36525.0))) % 360.0
def cal(j):
    a = j + 32082; d = (4 * a + 3) // 1461; e = a - (1461 * d) // 4; m = (5 * e + 2) // 153
    return '%d.%d.%d' % (e - (153 * m + 2) // 5 + 1, m + 3 - 12 * (m // 10), d - 4800 + m // 10)
for p in ('Jupiter', 'Saturn'):
    V = {}; prev = None
    for j in sorted(RAW[p]):
        v = RAW[p][j]
        if prev is not None: v += 1800 * round((prev - v) / 1800.0)
        V[j] = v; prev = v
    START = [j for j in range(bp.jdn(1473, 1, 1), bp.jdn(1508, 12, 31)) if arg(p, j) > 180.0 and arg(p, j + 1) < 180.0]
    for s, s2 in zip(START, START[1:]):
        if not any(s <= j < s2 for j in V): continue
        print('%s, round from %s (JDN %d, place %d):' % (p, cal(s), s, s % 10))
        for d in range(-1, 5):
            line = ''
            for g in range(0, s2 - s - 9, 10):
                a = s + d + g
                line += (' ' if not all(x in V for x in range(a, a + 11)) else 'X' if kind(V, a, 10) else '.')
            print('   shift %+d (place %d): %s' % (d, (s + d) % 10, line))
