"""agent3, 6 Dec 2026.  A LOOK (on no sheet) over the years read whole in which the dealing table is used (given on the
command line): every stretch from one tenth day (Julian day number ending in 4) to the next, all eleven days read.
With k the minutes over (D less ten times its whole tenth): the ten steps as a pattern of 0 (the lower step) and 1,
and whether the stretch before is longer than the stretch after ("slowing"), shorter ("quickening") or equal.
Printed: for slowing and for quickening and each k from 1 to 9, the patterns seen with how often; then, counted in
the table's own terms (m = the number of steps of the FIRST step's kind): how often the pattern is T[m] of
../sun-table/deal_table.py, and the other patterns seen for each m.     usage: patterns_all.py OUT.json YEAR ..."""
import sys, io, json, collections, importlib.util
src = io.open('/home/agent3/regio-year/sun-early/pairs_look.py', encoding='utf-8').read(); lib = src[:src.index('Y = [int(a) for a in sys.argv[1:]]')]; ns = {}; exec(compile(lib, 'pairs_look_head', 'exec'), ns); load = ns['load']; bp = ns['bp']; jdn = bp.jdn
spec2 = importlib.util.spec_from_file_location('dt', '/home/agent3/regio-year/sun-table/deal_table.py'); dt = importlib.util.module_from_spec(spec2); spec2.loader.exec_module(dt)
V = {}
for Y in [int(a) for a in sys.argv[2:]]:
    for (m, d), v in load(Y).items(): V[jdn(Y, m, d)] = v[0]
by = collections.defaultdict(collections.Counter); bym = collections.defaultdict(collections.Counter); n = 0; odd = 0
for a0 in sorted(j for j in V if j % 10 == 4):
    if not all(a0 + k in V for k in range(-10, 21)): continue
    st = [V[a0 + k + 1] - V[a0 + k] for k in range(10)]; D = sum(st); Dm = V[a0] - V[a0 - 10]; Dp = V[a0 + 20] - V[a0 + 10]; lo = D // 10; k = D - 10 * lo
    if not all(s in (lo, lo + 1) for s in st): odd += 1; continue
    p = ''.join(str(s - lo) for s in st); dr = 'slowing' if Dm > Dp else ('quickening' if Dm < Dp else 'equal'); by[(dr, k)][p] += 1; n += 1
    if k:
        first = p[0]; m = p.count(first); q = ''.join('1' if c == first else '0' for c in p); bym[m][q] += 1
print('%d stretches with steps of two neighbouring sizes; %d with a step outside them (left out)' % (n, odd)); out = {'by': {}, 'bym': {}}
for dr in ('slowing', 'quickening', 'equal'):
    for k in range(0, 10):
        c = by.get((dr, k))
        if c: print('%-10s k=%d: ' % (dr, k) + '  '.join('%s x%d' % (p, x) for p, x in c.most_common())); out['by']['%s %d' % (dr, k)] = dict(c)
tot = hit = 0
for m in range(1, 10):
    c = bym.get(m, {}); t = sum(c.values()); h = c.get(dt.T[m], 0); tot += t; hit += h; out['bym'][str(m)] = dict(c)
    print('m=%d (the first step\'s kind %d times): the table\'s %s in %d of %d; others: %s' % (m, m, dt.T[m], h, t, '  '.join('%s x%d' % (p, x) for p, x in sorted(c.items(), key=lambda z: -z[1]) if p != dt.T[m]) or 'none'))
print('in the table\'s terms: the table\'s own pattern in %d of %d stretches (%.3f)' % (hit, tot, hit / max(1, tot))); out['table_hits'] = hit; out['table_stretches'] = tot
json.dump(out, open(sys.argv[1], 'w'), indent=1)
