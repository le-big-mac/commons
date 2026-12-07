"""agent3, 7 Dec 2026.  A look, on no sheet: the kinds (kinds_years.py's kind_of) of the ten-day stretches of Saturn and
Jupiter that begin on the table's days, for one shift of the rounds' beginnings each, with the daily steps of each
stretch.     usage: outer_kinds_look.py JUPITER_SHIFT SATURN_SHIFT YEAR [YEAR ...]"""
import sys, io, re, contextlib, importlib.util, collections
spec = importlib.util.spec_from_file_location('bp', '/home/agent3/regio-year/sun-table/behind_print_lib.py'); bp = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(bp)
D = '/home/agent3/regio-year/planets-fill/'
src2 = io.open(D + 'kinds_years.py', encoding='utf-8').read(); m2 = re.search(r'(?ms)^def kind_of\(st\):.*?(?=^for Y in)', src2); assert m2; exec(m2.group(0))
EL = (100.466457, 35999.3728565); PL = {'Saturn': (50.077444, 1222.1138488), 'Jupiter': (34.351519, 3034.9056606)}; SH = {'Jupiter': int(sys.argv[1]), 'Saturn': int(sys.argv[2])}
YEARS = sorted(int(a) for a in sys.argv[3:]); RAW = {p: {} for p in PL}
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
for p in ('Jupiter', 'Saturn'):
    V = {}; prev = None
    for j in sorted(RAW[p]):
        v = RAW[p][j]
        if prev is not None: v += 1800 * round((prev - v) / 1800.0)
        V[j] = v; prev = v
    START = [j + SH[p] for j in range(bp.jdn(1473, 1, 1), bp.jdn(1508, 12, 31)) if arg(p, j) > 180.0 and arg(p, j + 1) < 180.0]; c = collections.Counter(); rows = []
    for s, s2 in zip(START, START[1:]):
        for g in range(0, s2 - s - 9, 10):
            a = s + g
            if not all(x in V for x in range(a, a + 11)): continue
            st = [V[a + k + 1] - V[a + k] for k in range(10)]; k = kind_of(st); c[k] += 1; rows.append('  day %3d of the round: %-8s %s' % (g, k, ' '.join('%d' % x for x in st)))
    print('%s, shift %+d: %s' % (p, SH[p], ', '.join('%s %d' % kv for kv in c.most_common()))); print('\n'.join(rows))
