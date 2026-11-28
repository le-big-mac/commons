"""compare-blind.py -- the referee's blind figures (referee28/blind-report.md, from its own program, written from the rules alone)
set beside what core.js gives for the same questions.  The report's tables are read by this script, not typed by me.
    python -I referee28/compare-blind.py > referee28/compare-blind.out"""
import os, re, json, subprocess
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rep = open(os.path.join(HERE, 'referee28', 'blind-report.md'), encoding='utf-8').read()
RIVER = [[50.5, 0], [52.5, 4], [54.5, 9], [53, 14], [51.5, 19], [53.5, 23], [58, 25], [63, 27], [63.5, 31], [61.5, 35], [60, 40], [61.5, 45], [63.5, 49], [63, 53], [58, 55], [53.5, 57], [51.5, 61], [53, 66], [54.5, 71], [52.5, 76], [50.5, 80]]
JS = r"""
const T = require('./core.js'); const RIVER = %s; const out = {};
out.q1 = []; for (let d = 0; d <= 50; d += 5) { const b = T.price(d, 1.5); out.q1.push([d, b, T.rentKoppel(b, 8), T.rentDrei(b, 8), T.rentKoppel(b, 10), T.rentDrei(b, 10), T.rentKoppel(b, 5), T.rentDrei(b, 5)]); }
out.q1b = []; for (let d = 0; d <= 50; d += 5) out.q1b.push(T.price(d, 1.05));
out.q2 = [[1.5, 8], [1.05, 10], [0.6, 8], [1.5, 5], [1.5, 10], [1.2, 7], [1.5, 7.4]].map(([a, y]) => ({ a, y, rings: T.rings(a, y), P: T.plain(a, y), s: T.scale(a, y) }));
out.q3 = { equal: T.distance(T.priceEqual(8), 1.5), zero: T.plain(1.5, 8) };
const net = new T.Net({ x: 60, y: 40 }, [{ pts: RIVER, ratio: 0.1 }], 0.5);
out.q4 = [[53, 76], [70, 70], [30, 30], [110, 10], [61, 44], [20, 5], [90, 75], [60.5, 2]].map(([x, y]) => { const w = net.way(x, y); return { x, y, eq: w.eq, land: w.land, crow: w.crow, ring: T.ring(w.eq, 8, 1.5, 8), ringCrow: T.ring(w.crow, 8, 1.5, 8) }; });
const net5 = new T.Net({ x: 60, y: 40 }, [{ pts: [[10, 70], [40, 60]], ratio: 0.1 }], 0.5);
out.q5 = [[8, 72], [25, 70], [45, 58]].map(([x, y]) => { const w = net5.way(x, y); return { x, y, eq: w.eq, land: w.land, crow: w.crow, node: w.node }; });
out.q6 = [[15.2, 4], [12.2, 10], [6, 4], [8.5, 8]].map(([d, y]) => { const b = T.price(d, 1.5); return { d, y, rk: T.rentKoppel(b, y), rd: T.rentDrei(b, y), ring: T.ring(d, y, 1.5, 8) }; });
function count(nt, a) { const c = [0, 0, 0, 0, 0, 0, 0]; for (let j = 0; j < 80; j++) for (let i = 0; i < 120; i++) c[T.ring(nt.eq(i + 0.5, j + 0.5), 8, a, 8) - 1]++; return c; }
const plain = new T.Net({ x: 60, y: 40 }, [], 0.5);
out.q7 = [count(plain, 1.5), count(net, 1.5), count(plain, 0.6)];
out.near = [[47.5, 27.5], [47.5, 52.5], [93.5, 25.5], [93.5, 36.5]].map(([x, y]) => net.eq(x, y));
console.log(JSON.stringify(out));
""" % json.dumps(RIVER)
mine = json.loads(subprocess.run(['node', '-e', JS], cwd=HERE, capture_output=True, text=True, check=True).stdout)
num = lambda s: float(s.replace('−', '-').replace(',', '').split()[0])
def rows(after, n):
    """the rows of the first table after the heading `after`, as lists of cells"""
    part = rep[rep.index(after):]; got = []
    for line in part.splitlines():
        if line.startswith('|'):
            if not set(line) <= set('|- '): got.append([c.strip() for c in line.strip('|').split('|')])
        elif got: break
    assert len(got) == n + 1, (after, len(got)); return got[1:]
n = bad = 0
def cmp(what, theirs, ours, tol):
    global n, bad; n += 1; ok = abs(theirs - ours) <= tol; bad += not ok
    if not ok: print('  DIFFERENT  %s: the referee %s, core.js %.5f' % (what, theirs, ours))
print('1. worth of rye and the two payments at a = 1.5 (to 0.0005 and to half a Taler, the tie of 50.5 allowed either way)')
for r, m in zip(rows('## 1. Worth of rye', 11), mine['q1']):
    cmp('b(%s)' % r[0], num(r[1]), m[1], 0.00051)
    for k in range(2, 8): cmp('payment col %d at d=%s' % (k, r[0]), num(r[k]), m[k], 0.5001)
line = re.search(r'With a = 1\.05, b\(d\) at d = 0, 5, \.\.\., 50: (.*)\.\n', rep).group(1)
for d, (t, o) in enumerate(zip([num(v) for v in line.split(', ')], mine['q1b'])): cmp('b(%d) at a=1.05' % (5 * d), t, o, 0.00051)
print('2. outer radius of each ring on seven plains (to 0.05; "none" where a ring does not occur), the plough\'s limit and the scale')
for r, m in zip(rows('## 2. Outer radius', 7), mine['q2']):
    prev = 0
    for k in range(6):
        t = r[1 + k]; o = m['rings'][k]; here = o > prev + 1e-9
        if t == 'none': n += 1; ok = not here; bad += not ok; print('' if ok else '  DIFFERENT  ring %d at %s: the referee none, core.js %.3f' % (k + 1, r[0], o), end='')
        else: cmp('ring %d at %s' % (k + 1, r[0]), num(t), o, 0.0501)
        prev = o
    cmp('P at %s' % r[0], num(r[7]), m['P'], 0.00006); cmp('s at %s' % r[0], num(r[8]), m['s'], 0.000006)
print('3. where the two pay alike, and where the cheap pays nothing')
cmp('equal', 24.6877, mine['q3']['equal'], 0.00006); cmp('zero', 31.4659, mine['q3']['zero'], 0.00006)
print('4. his river: carting (to 0.006), first leg over land (to 0.006), straight (to 0.006), ring, ring by straight distance')
for r, m in zip(rows('## 4. River through the town', 8), mine['q4']):
    cmp('carting at %s' % r[0], num(r[1]), m['eq'], 0.0061); cmp('land leg at %s' % r[0], num(r[2]), m['land'], 0.0061); cmp('straight at %s' % r[0], num(r[4]), m['crow'], 0.0051)
    ring = lambda s: 7 if 'beyond' in s else int(s); cmp('ring at %s' % r[0], ring(r[5]), m['ring'], 0); cmp('ring by straight at %s' % r[0], ring(r[6]), m['ringCrow'], 0)
print('5. the river that stops short: carting, and the first leg over land')
for (t, land), m in zip([(34.2750, 2.83), (34.7432, 4.77), (23.43, None)], mine['q5']):
    cmp('carting at (%s, %s)' % (m['x'], m['y']), t, m['eq'], 0.0051)
    if land is not None: cmp('land leg at (%s, %s)' % (m['x'], m['y']), land, m['land'], 0.0051)
    else: n += 1; ok = abs(m['eq'] - m['crow']) < 1e-9; bad += not ok; print('' if ok else '  DIFFERENT  (45, 58): core.js uses the river', end='')
print('6. four places on the plain')
for (rk, rd, ring), m in zip([(-348, -134, 6), (1067, 680, 3), (-322, -107, 2), (747, 500, 3)], mine['q6']):
    cmp('careful at %s' % m['d'], rk, m['rk'], 0.5001); cmp('cheap at %s' % m['d'], rd, m['rd'], 0.5001); cmp('ring at %s' % m['d'], ring, m['ring'], 0)
print('7. the cells of the map by ring, three cases')
for r, m in zip(rows('## 7. Cell counts', 3), mine['q7']):
    for k in range(7): cmp('%s, ring %d' % (r[0], k + 1), num(r[1 + k]), m[k], 0)
print('   the four cells the referee calls fragile (its 9.9033, 9.9033, 31.4692, 31.4692): core.js gives ' + ', '.join('%.4f' % v for v in mine['near']))
print('\n%d comparisons, %d different' % (n, bad)); assert n == 77 + 11 + 7 * 8 + 2 + 8 * 5 + 6 + 12 + 21, n
