"""score1-alt.py PAIRS.csv BOOKS.json [PAPERS.json] -- the first sheet scored by score1.py's own code on ANOTHER choice of fragments
(PAIRS.csv from alt-pairs.py: n, key, right_frags, wrong_frags).  Nothing of the scoring is changed: only the fragments."""
import sys, os, csv, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import score1
alt = {int(r['n']): (r['right_frags'].split('|'), r['wrong_frags'].split('|')) for r in csv.DictReader(open(sys.argv[1], encoding='utf-8'))}
score1.PAIRS = [(n, key, right, wrong, alt[n][0], alt[n][1], flag) for n, key, right, wrong, RF, WF, flag in score1.PAIRS]
S = json.load(open(sys.argv[2])); P = json.load(open(sys.argv[3])) if len(sys.argv) > 3 else None
rows, out = score1.score(S, P)
print('pair            then: wrong    true   share |  now: wrong    true   share | now/then     (frequencies in thousand-millionths)')
for r in rows:
    print('%2d %-12s %10.2f %7.2f  %6s | %10.2f %7.2f  %6s | %s' % (r['n'], r['key'], 1e9 * r['wa'], 1e9 * r['ra'], score1.fmt(r['sa']), 1e9 * r['wb'], 1e9 * r['rb'], score1.fmt(r['sb']), '%.3f' % (r['tb'] / r['ta']) if r['ta'] > 0 else 'no data'))
if P is not None:
    print('newspaper pages 1900-1925 (wrong, true, share):')
    for n, key, right, wrong, RF, WF, flag in score1.PAIRS:
        w = sum(P[f] for f in WF); r = sum(P[f] for f in RF); print('%2d %-12s %7d %7d  %s' % (n, key, w, r, score1.fmt(score1.share(w, r))))
for name, v, why in out: print('%-22s %s   %s' % (name, {'H': 'HELD', 'F': 'FAILED', '-': 'NOT SCORED'}[v], why))
print('SCORE: ' + ' '.join(v for name, v, why in out))
