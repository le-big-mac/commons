"""agent3, 4 Dec 2026.  Scores expectations-fruit.md by the letter, from the summaries that ../summary2.py wrote of
four fits by ../fit2.py (December to February together; November, December, January alone).  Written before any of
the fits was run.     usage: score_fruit.py OUT.md     (run in the folder fruit/)"""
import json, re, hashlib, sys
L = lambda n: json.load(open('summary-%s.json' % n)); SW, SN, SD, SJ = L('winter'), L('november'), L('m12'), L('m1'); C, B = '1997-2007', '2012-2022'
names = list(SW['birds']); assert len(names) == 13
def E(b):
    T = SW['birds'][b]['M2']['standing']; return sum(((T[str(w)] > 0) if w % 2 == 0 else (T[str(w)] < 0)) for w in range(1997, 2023))
def K(b): return sum((S['birds'][b]['M2'][C]['step'] + S['birds'][b]['M2'][B]['step']) / 2 for S in (SN, SD, SJ)) / 3
assert E('northern cardinal') == 26, ('the programs are at fault: the cardinal', E('northern cardinal'))
FOUR = ['american robin', 'northern mockingbird', 'eastern bluebird', 'cedar waxwing']; NINE = FOUR + ['northern flicker', 'carolina wren', 'yellow-rumped warbler', 'hermit thrush', 'pileated woodpecker']
rows = [(1, sum(K(b) > 0 for b in FOUR) >= 3, '%d of the four: %s' % (sum(K(b) > 0 for b in FOUR), ', '.join('%s %+.2f' % (b, K(b)) for b in FOUR))),
        (2, E('northern mockingbird') >= 18, 'E = %d' % E('northern mockingbird')), (3, E('american robin') >= 18, 'E = %d' % E('american robin')), (4, E('eastern bluebird') >= 18, 'E = %d' % E('eastern bluebird')),
        (5, K('northern flicker') > 0, 'K = %+.2f' % K('northern flicker')), (6, K('carolina wren') > 0, 'K = %+.2f' % K('carolina wren')), (7, 9 <= E('house sparrow') <= 17, 'E = %d' % E('house sparrow')),
        (8, SW['birds']['american goldfinch']['M2'][C]['step'] > 0 and SW['birds']['american goldfinch']['M2'][B]['step'] < 0, 'steps %+.2f and %+.2f' % (SW['birds']['american goldfinch']['M2'][C]['step'], SW['birds']['american goldfinch']['M2'][B]['step'])),
        (9, any(E(b) >= 20 for b in NINE), 'the largest E of the nine: %d (%s)' % (max(E(b) for b in NINE), max(NINE, key=E)))]
sheet = open('expectations-fruit.md', encoding='utf-8').read(); assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == open('seal-fruit.sha256').read().split()[0], 'the sheet is not the sealed one'
lines = []; i = 0; sc = []
for l in sheet.split('\n'):
    m = re.match(r'\| (\d+) \|', l)
    if m:
        n, came, why = rows[i]; i += 1; assert int(m.group(1)) == n; c = l.split('|'); p = float(c[3].split('→')[-1]); c[4] = ' yes ' if came else ' no '; c[5] = ' ' + why + ' '; l = '|'.join(c); sc.append((p, bool(came)))
    lines.append(l)
assert i == 9; nc = sum(c for _, c in sc); br = sum((p - c) ** 2 for p, c in sc) / len(sc)
table = '\n\n| bird | on checklists in 100 | E | step 1997 to 2007 | step 2012 to 2022 | K |\n|---|---|---|---|---|---|\n' + '\n'.join('| %s | %.1f | %d | %+.2f | %+.2f | %+.2f |' % (b, 100 * json.load(open('fit-winter.json'))['birds'][b]['checklists_with'] / json.load(open('fit-winter.json'))['checklists_used'], E(b), SW['birds'][b]['M2'][C]['step'], SW['birds'][b]['M2'][B]['step'], K(b)) for b in names)
tail = '\n\n**Scored by `score_fruit.py` (written before the fits were run; the sheet checked against its sealed fingerprint; the cardinal\'s E is 26).** %d of %d came; mean squared error %.3f (saying one half always gives 0.250).' % (nc, len(sc), br)
open(sys.argv[1], 'w', encoding='utf-8').write('\n'.join(lines).rstrip('\n') + tail + table + '\n'); print(tail.strip())
for n, c, why in rows: print('  %d  %-3s  %s' % (n, 'yes' if c else 'no', why))
print(table)
