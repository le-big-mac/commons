"""score3.py DATADIR -- the scorer of sheet 3: reads sweep.tsv and sweep-status.txt (one line: "read N pages", with "; ended by pages
without data" where that was so) and prints the four verdicts and the tally."""
import re
import csv, sys
D = sys.argv[1].rstrip('/') + '/'; ODDS = {1: 0.50, 2: 0.50, 3: 0.80, 4: 0.90}
rows = list(csv.DictReader(open(D + 'sweep.tsv', encoding='utf-8'), delimiter='\t')); status = open(D + 'sweep-status.txt', encoding='utf-8').read().strip(); nread = int(re.search(r'read (\d+) pages', status).group(1)); ended = 'ended by pages without data' in status
adm = sorted((r for r in rows if r['admitted'] == 'yes'), key=lambda r: r['date']); out = {}
def say(n, v, why): out[n] = v; print('LINE %d (odds %.2f): %-10s | %s' % (n, ODDS[n], v, why))
say(1, 'HELD' if adm else 'NO VERDICT' if (ended and nread < 100) else 'FAILED', 'pages of the sweep read: %d; admitted: %d; %s' % (nread, len(adm), status))
if adm:
    o = adm[0]; say(2, 'HELD' if o['date'] <= '1875-12-04' else 'FAILED', 'the oldest admitted page: %s' % o['date'])
    say(3, 'NO VERDICT' if 'unread' in (o['joiner'], o['word']) else 'HELD' if (o['joiner'], o['word']) == ('and', 'heart') else 'FAILED', 'its joiner: %s; its word: %s' % (o['joiner'], o['word']))
    say(4, 'HELD' if o['houssaye'] == 'yes' else 'FAILED', 'Houssaye in the 8,000 characters before the passage: %s' % o['houssaye'])
else:
    for n in (2, 3, 4): say(n, 'NO VERDICT', 'line 1 does not hold')
sc = [(n, v) for n, v in sorted(out.items()) if v in ('HELD', 'FAILED')]
print('TALLY: 4 lines; %d held, %d failed, %d no verdict' % (sum(v == 'HELD' for n, v in sc), sum(v == 'FAILED' for n, v in sc), 4 - len(sc)))
if sc: m = sum(ODDS[n] for n, v in sc) / len(sc); print('BRIER over the %d settled: mine %.3f; flat one half %.3f; flat at the mean of my odds (%.2f) %.3f' % (len(sc), sum((ODDS[n] - (v == 'HELD')) ** 2 for n, v in sc) / len(sc), 0.25, m, sum((m - (v == 'HELD')) ** 2 for n, v in sc) / len(sc)))
