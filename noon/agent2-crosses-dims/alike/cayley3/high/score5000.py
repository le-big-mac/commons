"""cubic/high/score5000.py [DIR] : the sealed sheet for the graphs above 2016 points (expectations.md in THIS folder; its fingerprint is held
against expectations.sha256) scored by the letter from the tally (DIR/tally.tsv, made by tally5000.py) and the covering search's
table (DIR/covers.tsv: points, line, word; the word begins "covers", "does NOT" or "GAVE UP").  A line that an undecided graph
could still turn is VOID.  With a made-up ruler's DIR (it holds a file `ruler`) the number of graphs is the tally's own.
The Brier score of my chances over the lines that are not void, beside two flat forecasts: one half every time, and the mean of my
own chances every time."""
import hashlib, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)) + '/'; D = (sys.argv[1].rstrip('/') + '/') if len(sys.argv) > 1 else HERE; ruler = os.path.exists(D + 'ruler')
sheet = open(HERE + 'expectations.md', 'rb').read(); assert hashlib.sha256(sheet).hexdigest() == open(HERE + 'expectations.sha256').read().strip(), 'the sheet is not the sealed one'
odds = {m.group(1): float(m.group(2)) for m in re.finditer(r'(?m)^- (M\d)\. .*: (0\.\d+)\.$', sheet.decode('utf-8'))}; assert sorted(odds) == ['M%d' % i for i in range(1, 9)], odds
rows = [l.rstrip('\n').split('\t') for l in open(D + 'tally.tsv', encoding='utf-8')][1:]; total = len(rows)
if not ruler: assert total == int(re.search(r'([\d,]+) graphs at 213 numbers of points', sheet.decode('utf-8')).group(1).replace(',', '')), total
F = [(int(r[0]), int(r[1])) for r in rows if r[5] == 'FILLED']; U = [(int(r[0]), int(r[1])) for r in rows if r[5] == 'UNDECIDED']; kund = sum(1 for r in rows if r[2] == 'not decided')
cov = {}
if os.path.exists(D + 'covers.tsv'):
    for l in open(D + 'covers.tsv', encoding='utf-8'):
        p = l.rstrip('\n').split('\t')
        if len(p) == 3: cov[(int(p[0]), int(p[1]))] = p[2]
cF = {}; cU = {}
for n, _ in F: cF[n] = cF.get(n, 0) + 1
for n, _ in U: cU[n] = cU.get(n, 0) + 1
EIGHT = [2352, 2688, 3024, 3360, 3696, 4032, 4368, 4704]; v = {}
v['M1'] = False if any(n % 336 for n, _ in F) else (None if any(n % 336 for n, _ in U) else True)
notcov = [k for k in F if cov.get(k, '').startswith('does NOT')]; unknown = [k for k in F if not cov.get(k, '').startswith(('covers', 'does NOT'))]
v['M2'] = False if notcov else (None if (U or unknown) else True)
v['M3'] = True if len(F) > 300 else (False if len(F) + len(U) <= 300 else None)
v['M4'] = True if len(F) > 500 else (False if len(F) + len(U) <= 500 else None)
v['M5'] = False if any(not cF.get(n) and not cU.get(n) for n in EIGHT) else (None if any(not cF.get(n) for n in EIGHT) else True)
top = cF.get(4032, 0); others = [n for n in set(cF) | set(cU) if n != 4032]
v['M6'] = True if all(top > cF.get(n, 0) + cU.get(n, 0) for n in others) and top > 0 else (False if any(cF.get(n, 0) >= top + cU.get(4032, 0) for n in others) or (top + cU.get(4032, 0) == 0) else None)
v['M7'] = kund * 100 < 5 * total
v['M8'] = len(U) == 0
print('line  chance  outcome')
for k in sorted(odds): print('%s    %.2f    %s' % (k, odds[k], 'VOID (an undecided graph could turn it)' if v[k] is None else ('HELD' if v[k] else 'did not hold')))
ks = [k for k in sorted(odds) if v[k] is not None]; y = [1.0 if v[k] else 0.0 for k in ks]; p = [odds[k] for k in ks]
if ks:
    brier = lambda q: sum((a - b) ** 2 for a, b in zip(q, y)) / len(y); mean = sum(p) / len(p)
    print('held %d of %d lines that are not void.  Brier score (lower is better): mine %.4f; saying 0.5 every time %.4f; saying the mean of my own chances (%.2f) every time %.4f' % (sum(y), len(y), brier(p), brier([0.5] * len(y)), mean, brier([mean] * len(y))))
print('counts used%s: %d graphs; filled %d (by number of points: %s); undecided at the end %d; left undecided by my own search %d (%.2f in 100); filled graphs that cover the Coxeter graph %d, that do not %d, not known %d'
      % (' (A MADE-UP RULER)' if ruler else '', total, len(F), sorted(cF.items()), len(U), kund, 100.0 * kund / max(total, 1), sum(1 for k in F if cov.get(k, '').startswith('covers')), len(notcov), len(unknown)))
