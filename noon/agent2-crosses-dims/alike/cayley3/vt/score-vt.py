"""cubic/vt/score-vt.py [DIR] : the sealed sheet for the census of graphs with all points alike above 494 points (expectations.md in THIS
folder; its fingerprint held against expectations.sha256), scored by the letter from the run's print-outs in DIR (this folder by
default): colour-vt.part*.tsv (points, index, Cayley mark, verdict, nodes; the parts must be a whole set, by their .out files),
covers-vt.out (covers-target.py on every filled graph of the table above 494 points, onto CVT[28,6] and, where 364 divides the
number of points, onto CVT[364,77]) and covers-2184.out (covers-target.py from the two graphs of the Cayley list on 2184 points,
lines 1196 and 1678, onto every filled graph of the table whose number of points divides 2184 and is less).
A line that an undecided graph (or a covering search that gave up) could still turn is VOID.  With a made-up ruler's DIR (it holds
a file `ruler`) the checks that the run is whole are left out.  The Brier score beside two flat forecasts (one half; the mean of
my own chances)."""
import glob, hashlib, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)) + '/'; D = (sys.argv[1].rstrip('/') + '/') if len(sys.argv) > 1 else HERE; ruler = os.path.exists(D + 'ruler')
sheet = open(HERE + 'expectations.md', 'rb').read(); assert hashlib.sha256(sheet).hexdigest() == open(HERE + 'expectations.sha256').read().strip(), 'the sheet is not the sealed one'
odds = {}
for m in re.finditer(r'(?ms)^- (V\d)\. (.*?): (0\.\d+)\.$', sheet.decode('utf-8')): odds[m.group(1)] = float(m.group(3))
assert sorted(odds) == ['V%d' % i for i in range(1, 8)], odds
parts = sorted(glob.glob(D + 'colour-vt.part*.tsv')); assert parts
if not ruler:
    outs = [open(f[:-4] + '.out', encoding='utf-8').read() for f in parts]; of = {int(m.group(2)) for o in outs for m in [re.search(r'\(part (\d+) of (\d+)\)', o)] if m}; got = sorted(int(re.search(r'\(part (\d+) of', o).group(1)) for o in outs)
    assert len(of) == 1 and got == list(range(of.pop())), 'the parts are not a whole set'
R = [l.rstrip('\n').split('\t') for f in parts for l in open(f, encoding='utf-8') if l.strip()]; R = [(int(r[0]), int(r[1]), int(r[2]), r[3]) for r in R]; assert all(n > 494 and n % 14 == 0 for n, i, c, w in R) and len({(n, i) for n, i, c, w in R}) == len(R)
F = [(n, i, c) for n, i, c, w in R if w == 'A PERFECT PACKING']; U = [(n, i, c) for n, i, c, w in R if w == 'NOT DECIDED']
cov = {}          # (source, target) -> word
for name in ('covers-vt.out', 'covers-2184.out'):
    if os.path.exists(D + name):
        for m in re.finditer(r'(?m)^(\S+) line (\d+) \((\d+) points\): (covers|does NOT cover|GAVE UP)(?: CVT\[(\d+),(\d+)\])?', open(D + name, encoding='utf-8').read()):
            cov[((m.group(1), int(m.group(3)), int(m.group(2))), (int(m.group(5)), int(m.group(6))) if m.group(5) else None)] = m.group(4)
v = {}
v['V1'] = True if len(F) > 30 else (False if len(F) + len(U) <= 30 else None)
fc = {}; uc = {}
for n, i, c in F:
    if c: fc[n] = fc.get(n, 0) + 1
for n, i, c in U:
    if c: uc[n] = uc.get(n, 0) + 1
want = {672: 13, 1008: 7}
over = any(fc.get(n, 0) > want.get(n, 0) for n in fc); under = any(fc.get(n, 0) + uc.get(n, 0) < want[n] for n in want)
v['V2'] = False if (over or under) else (None if uc else True)
v['V3'] = True if any(n in (546, 728, 1092) for n, i, c in F) else (None if any(n in (546, 728, 1092) for n, i, c in U) else False)
old = [(int(m.group(1)), int(m.group(2))) for m in re.finditer(r'CVT-(\d+)-(\d+)\.packing\.json', ' '.join(os.listdir(D + 'found') if os.path.isdir(D + 'found') else []))]
targets = sorted({(n, i) for n, i in old if 2184 % n == 0 and n < 2184} | {(n, i) for n, i, c in F if 2184 % n == 0 and n < 2184})
for key, line in (('V4', 1196), ('V5', 1678)):
    src = ('cubiccay_2184.s6', 2184, line); words = [cov.get((src, t)) for t in targets]
    v[key] = True if 'covers' in words else (None if (None in words or 'GAVE UP' in words or any(2184 % n == 0 and n < 2184 for n, i, c in U)) else False)
bad = []; unknown = []
for n, i, c in F:
    a = cov.get((('CVT', n, i), (28, 6))); b = cov.get((('CVT', n, i), (364, 77))) if n % 364 == 0 else 'does NOT cover'
    if a == 'covers' or b == 'covers': continue
    (bad if (a == 'does NOT cover' and b == 'does NOT cover') else unknown).append((n, i))
v['V6'] = False if bad else (None if (unknown or U) else True)
v['V7'] = len(U) == 0
print('line  chance  outcome')
for k in sorted(odds): print('%s    %.2f    %s' % (k, odds[k], 'VOID (an undecided graph or search could turn it)' if v[k] is None else ('HELD' if v[k] else 'did not hold')))
ks = [k for k in sorted(odds) if v[k] is not None]; y = [1.0 if v[k] else 0.0 for k in ks]; p = [odds[k] for k in ks]
if ks:
    brier = lambda q: sum((a - b) ** 2 for a, b in zip(q, y)) / len(y); mean = sum(p) / len(p)
    print('held %d of %d lines that are not void.  Brier score (lower is better): mine %.4f; saying 0.5 every time %.4f; saying the mean of my own chances (%.2f) every time %.4f' % (sum(y), len(y), brier(p), brier([0.5] * len(y)), mean, brier([mean] * len(y))))
byn = {}
for n, i, c in F: byn[n] = byn.get(n, 0) + 1
print('counts used%s: %d graphs above 494 points; filled %d (by number of points: %s), of them marked Cayley %s; undecided %d; targets for the two graphs on 2184 points: %s; filled graphs that cover neither the Coxeter graph nor the one on 364 points: %s; not known: %d'
      % (' (A MADE-UP RULER)' if ruler else '', len(R), len(F), sorted(byn.items()), sorted(fc.items()), len(U), targets, bad[:20], len(unknown)))
