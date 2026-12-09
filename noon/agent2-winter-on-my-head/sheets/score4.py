"""score4.py DATADIR -- the scorer of sheet 4: reads rare.tsv and rare-status.txt ("answered" or "no data") and prints the five verdicts
and the tally.  The oldest admitted page is the one with the earliest date; of two of one day, the one with the lower page number."""
import csv, datetime, re, sys
D = sys.argv[1].rstrip('/') + '/'; ODDS = {1: 0.50, 2: 0.75, 3: 0.45, 4: 0.80, 5: 0.90}
rows = list(csv.DictReader(open(D + 'rare.tsv', encoding='utf-8'), delimiter='\t')); status = open(D + 'rare-status.txt', encoding='utf-8').read().strip()
seq = lambda a: int(re.search(r'sp=(\d+)', a).group(1)) if re.search(r'sp=(\d+)', a) else 0
adm = sorted((r for r in rows if r['admitted'] == 'yes'), key=lambda r: (r['date'], seq(r['where']))); out = {}
def say(n, v, why): out[n] = v; print('LINE %d (odds %.2f): %-10s | %s' % (n, ODDS[n], v, why))
say(1, 'HELD' if adm else 'NO VERDICT' if status != 'answered' else 'FAILED', 'pages read: %d; admitted: %d; the Library: %s' % (len(rows), len(adm), status))
if adm:
    o = adm[0]; y, m, d = (int(x) for x in o['date'].split('-')); wd = datetime.date(y, m, d).strftime('%A')
    say(2, 'HELD' if wd == 'Saturday' else 'FAILED', 'the oldest admitted page: %s, page %d, a %s' % (o['date'], seq(o['where']), wd))
    say(3, 'HELD' if o['date'] <= '1875-12-04' else 'FAILED', 'its date: %s' % o['date'])
    say(4, 'NO VERDICT' if 'unread' in (o['joiner'], o['word']) else 'HELD' if (o['joiner'], o['word']) == ('and', 'heart') else 'FAILED', 'its joiner: %s; its word: %s' % (o['joiner'], o['word']))
    say(5, 'HELD' if o['houssaye'] == 'yes' else 'FAILED', 'Houssaye in the 8,000 characters before the passage: %s' % o['houssaye'])
else:
    for n in (2, 3, 4, 5): say(n, 'NO VERDICT', 'line 1 does not hold')
sc = [(n, v) for n, v in sorted(out.items()) if v in ('HELD', 'FAILED')]
print('TALLY: 5 lines; %d held, %d failed, %d no verdict' % (sum(v == 'HELD' for n, v in sc), sum(v == 'FAILED' for n, v in sc), 5 - len(sc)))
if sc: m = sum(ODDS[n] for n, v in sc) / len(sc); print('BRIER over the %d settled: mine %.3f; flat one half %.3f; flat at the mean of my odds (%.2f) %.3f' % (len(sc), sum((ODDS[n] - (v == 'HELD')) ** 2 for n, v in sc) / len(sc), 0.25, m, sum((m - (v == 'HELD')) ** 2 for n, v in sc) / len(sc)))
