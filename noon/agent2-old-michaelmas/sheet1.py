"""sheet1.py [TEXTS_DIR] -- scores the first sealed sheet (expectations-1.md) from the texts: prints the tables of the three pairs of
editions and then one line for each expectation with HELD or FAILED (or VOID where the sheet says so).  With a second argument
'second' the line on the second reader's program is scored too, from the three files second/T.csv (made by its compare2.py)."""
import sys, csv, collections
sys.path.insert(0, '/home/agent2/fairs'); import fairlib as F, feasts, score1 as S
D = sys.argv[1] if len(sys.argv) > 1 else '/home/agent2/fairs-data/texts'
E = {'1783': 'bim_eighteenth-century_authentic-account-of-al_owen-w_1783', '1792': 'bim_eighteenth-century_owens-new-book-of-fairs_owen-w-william_1792', '1816': 'newbookoffairs00owen'}
R = {k: F.read('%s/%s/text.txt' % (D, v)) for k, v in E.items()}
tab = {}
for name, a, b in (('T', '1792', '1816'), ('C', '1783', '1792'), ('T2', '1783', '1816')):
    rows, stats = F.compare_read(R[a], R[b])
    print('== %s: the edition of %s against that of %s' % (name, a, b)); tab[name] = S.report(rows, stats); print()
def per100(name, g, a='all', k='plus1'):
    p, n, s = S.share(tab[name][0], g, a, k); return s, n
out = []
def line(n, ok, text): out.append((n, 'VOID' if ok is None else 'HELD' if ok else 'FAILED', text))
s, n = per100('C', 'ALL'); line(1, s <= 1.0, 'C: one day later, per 100 pairs of all days: %.2f of %d pairs (said: at most 1.0)' % (s, n))
s, n = per100('T', 'ALL'); line(2, 3.0 <= s <= 15.0, 'T: one day later, per 100 pairs of all days: %.2f of %d pairs (said: from 3 to 15)' % (s, n))
s, n = per100('T', 'ALL', 'all', 'minus1'); line(3, s <= 1.0, 'T: one day EARLIER, per 100 pairs of all days: %.2f (said: at most 1.0)' % s)
g, ng = per100('T', 'great'); line(4, g >= 40.0, 'T: great old days, one day later per 100: %.1f of %d pairs (said: 40 and more)' % (g, ng))
l, nl = per100('T', 'lesser'); line(5, l <= 15.0, 'T: lesser old days, one day later per 100: %.1f of %d pairs (said: at most 15)' % (l, nl))
line(6, g - l >= 25.0, 'T: great less lesser: %.1f points (said: 25 and more)' % (g - l))
s, n = per100('T', 'new'); line(7, s <= 2.0, "T: feasts' own days, one day later per 100: %.1f of %d pairs (said: at most 2)" % (s, n))
s, n = per100('T', 'none'); line(8, s <= 3.0, 'T: days in no group, one day later per 100: %.1f of %d pairs (said: at most 3)' % (s, n))
ga, na = per100('T', 'great', 'anchored'); gf, nf = per100('T', 'great', 'fixed')
line(9, None if na < 20 else ga >= gf, 'T: great old days, anchored %.1f per 100 of %d pairs against fixed %.1f of %d (said: anchored not below fixed; void under 20 anchored pairs)' % (ga, na, gf, nf))
byday = tab['T'][1]; each = []
for name in feasts.GREAT_NAMES:
    n = sum(byday[(name, k)] for k in ('same', 'plus1', 'minus1', 'other'))
    if n >= 10: each.append((name, 100.0 * byday[(name, 'plus1')] / n, byday[(name, 'plus1')], n))
line(10, all(x[1] >= 20.0 for x in each), 'T: each great old day with 10 pairs and more: ' + ', '.join('%s %.0f' % (x[0], x[1]) for x in each) + ' (said: every one 20 and more)')
top = max(each, key=lambda x: x[2]); line(11, top[0] == 'Michaelmas' and sum(1 for x in each if x[2] == top[2]) == 1, 'T: the great old day with the most moves: %s, %d (said: Michaelmas, alone)' % (top[0], top[2]))
g2, n2 = per100('T2', 'great'); line(12, abs(g2 - g) <= 10.0, 'T2 against T: great old days, %.1f per 100 of %d pairs against %.1f (said: within 10 points)' % (g2, n2, g))
if len(sys.argv) > 2 and sys.argv[2] == 'second':
    c = collections.Counter()
    for r in csv.DictReader(open('/home/agent2/fairs/second/T.csv', encoding='utf-8')):
        try: ma, da, mb, db = int(r['month_a']), int(r['day_a']), int(r['month_b']), int(r['day_b'])
        except ValueError: continue
        d = F.doy(mb, db) - F.doy(ma, da); c[(feasts.group(ma, da), 'plus1' if d == 1 else 'rest')] += 1
    sg = 100.0 * c[('great', 'plus1')] / max(1, c[('great', 'plus1')] + c[('great', 'rest')]); sl = 100.0 * c[('lesser', 'plus1')] / max(1, c[('lesser', 'plus1')] + c[('lesser', 'rest')])
    line(13, abs(sg - g) <= 10.0 and abs(sl - l) <= 10.0, "T by the second reader's program: great %.1f per 100 of %d, lesser %.1f of %d, against mine %.1f and %.1f (said: both within 10 points)" % (sg, c[('great', 'plus1')] + c[('great', 'rest')], sl, c[('lesser', 'plus1')] + c[('lesser', 'rest')], g, l))
print('== the sheet')
for n, v, text in out: print('%2d  %-6s  %s' % (n, v, text))
print('SCORE: ' + ' '.join(v[0] for n, v, text in out))
