"""run-real.py [summer] -- the sheet's lines on the real records: the 128 German stations (stations-de.csv; hourly sums) and the six British ones
(hourly looks; Heathrow first).  Prints the lines, the SCORE, and what was read.  To be run ONCE after the seal; its first output is kept."""
import csv, os, sys, time
sys.path.insert(0, '/home/agent2/rain')
import load as L, score as S
summer = 'summer' in sys.argv
G = []
for r in csv.DictReader(open('/home/agent2/rain/stations-de.csv', encoding='utf-8')):
    p = os.path.join('/home/agent2/rain-data/dwd', r['file'])
    if not os.path.exists(p): continue
    w, h, m, y = L.germany(p, summer=summer); G.append((r['name'], w, h, m))
BRITISH = [('037720', 'London Heathrow'), ('033340', 'Manchester Ringway'), ('031600', 'Edinburgh'), ('039170', 'Belfast Aldergrove'), ('038270', 'Plymouth Mount Batten'), ('030050', 'Lerwick')]
U = []; rep = {}
for usaf, name in BRITISH:
    r = []; w, h, m, y, kept = L.britain('/home/agent2/rain-data/isd', usaf, report=r, summer=summer); rep[name] = (kept, r)
    if kept: U.append((name, w, h, m))
print('read: %d German stations; British stations with years that count: %s' % (len(G), '; '.join('%s %d years (%s to %s)' % (n, len(rep[n][0]), min(rep[n][0]), max(rep[n][0])) for n, *_ in U)))
print('hours by standard time (Germany UTC + 1, Britain Greenwich)' if not summer else 'hours by the clock as it is kept now (with summer time)')
out = S.score(G, U)
for name, v, words in out: print('%-13s %s: %s' % (name, {'H': 'HELD', 'F': 'FAILED', 'N': 'NOT SCORABLE'}[v], words))
print('SCORE: ' + ' '.join(v for _, v, _ in out))
print('run at ' + time.strftime('%H:%M UTC, %d %B %Y', time.gmtime()))
