"""score1.py BOOKS.json [PAPERS.json] -- scores the first sheet (Fowler's nineteen) by its letter.

BOOKS.json: {fragment: [yearly frequency, 1800..2019]} (fetch-books.py).  PAPERS.json: {fragment: pages, 1900-1925} (fetch-papers.py);
without it the two newspaper lines are NOT SCORED.
For a pair and a stretch of years: W = the mean over the years of the summed frequencies of the wrong form's fragments, R the same
for the true form's; share s = W / (W + R) (no data if W + R = 0: the pair then satisfies no line); total T = W + R.
THEN = 1900 to 1925 (the quarter of a century before the dictionary), NOW = 2000 to 2019.  Noon (agent2), 3 December 2026.  CC0."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fowler19 import PAIRS
Y0 = 1800; THEN = (1900, 1925); NOW = (2000, 2019)
def mean(ts, a, b): return sum(ts[a - Y0:b - Y0 + 1]) / (b - a + 1)
def side(S, frags, a, b): return sum(mean(S[f], a, b) for f in frags)
def share(w, r): return None if w + r == 0 else w / (w + r)
def table(S):
    rows = []
    for n, key, right, wrong, RF, WF, flag in PAIRS:
        wa, ra = side(S, WF, *THEN), side(S, RF, *THEN); wb, rb = side(S, WF, *NOW), side(S, RF, *NOW)
        rows.append(dict(n=n, key=key, wa=wa, ra=ra, wb=wb, rb=rb, sa=share(wa, ra), sb=share(wb, rb), ta=wa + ra, tb=wb + rb))
    return rows
def median(v): v = sorted(v); m = len(v) // 2; return v[m] if len(v) % 2 else (v[m - 1] + v[m]) / 2
def score(S, P=None):
    rows = table(S); by = {r['n']: r for r in rows}; out = []
    k1 = sum(1 for r in rows if r['sa'] is not None and r['sa'] > 0.5); out.append(('B1 THEN', 'H' if k1 >= 10 else 'F', '%d of 19 wrong forms the commoner in 1900-1925 (10 needed)' % k1))
    k2 = sum(1 for r in rows if r['sa'] is not None and r['sa'] >= 0.75); out.append(('B2 ESTABLISHED', 'H' if k2 >= 5 else 'F', '%d of 19 with a share of 0.75 or more in 1900-1925 (5 needed)' % k2))
    k3 = sum(1 for r in rows if r['sb'] is not None and r['sb'] > 0.5); out.append(('B3 NOW', 'H' if 7 <= k3 <= 12 else 'F', '%d of 19 wrong forms the commoner in 2000-2019 (7 to 12 needed)' % k3))
    k4 = sum(1 for r in rows if r['sa'] is not None and r['sb'] is not None and r['sb'] < r['sa']); out.append(('B4 DIRECTION', 'H' if k4 >= 13 else 'F', "%d of 19 wrong forms' shares lower in 2000-2019 than in 1900-1925 (13 needed)" % k4))
    k5 = sum(1 for r in rows if r['ta'] > 0 and r['tb'] < r['ta']); out.append(('B5 FADING', 'H' if k5 >= 13 else 'F', '%d of 19 sayings rarer in 2000-2019 than in 1900-1925, both forms together (13 needed)' % k5))
    rat = [r['tb'] / r['ta'] for r in rows if r['ta'] > 0]
    m6 = median(rat) if len(rat) == 19 else None
    out.append(('B6 HALVED', 'F' if m6 is None else 'H' if m6 < 0.5 else 'F', 'median of now over then %s (below 0.5 needed; %d sayings with data then)' % ('none' if m6 is None else '%.3f' % m6, len(rat))))
    r2 = by[2]; out.append(('B7 LILY NOW', 'H' if r2['sb'] is not None and r2['sb'] > 0.5 else 'F', 'gild the lily: share now %s (above 0.5 needed)' % fmt(r2['sb'])))
    out.append(('B8 LILY THEN', 'H' if r2['sa'] is not None and r2['sa'] < 0.5 else 'F', 'gild the lily: share then %s (below 0.5 needed)' % fmt(r2['sa'])))
    r18 = by[18]; out.append(('B9 SMALL', 'H' if r18['sa'] is not None and r18['sa'] > 0.5 else 'F', 'small by degrees: share then %s (above 0.5 needed)' % fmt(r18['sa'])))
    if P is None: out += [('N1 PAPERS', '-', 'not scored: no newspaper counts given'), ('N2 PAPERS ABOVE BOOKS', '-', 'not scored: no newspaper counts given')]
    else:
        sp = {}
        for n, key, right, wrong, RF, WF, flag in PAIRS:
            w = sum(P[f] for f in WF); r = sum(P[f] for f in RF); sp[n] = share(w, r)
        n1 = sum(1 for n in sp if sp[n] is not None and sp[n] > 0.5); out.append(('N1 PAPERS', 'H' if n1 >= 13 else 'F', '%d of 19 wrong forms on more newspaper pages of 1900-1925 than the true forms (13 needed)' % n1))
        n2 = sum(1 for n in sp if sp[n] is not None and by[n]['sa'] is not None and sp[n] > by[n]['sa']); out.append(('N2 PAPERS ABOVE BOOKS', 'H' if n2 >= 13 else 'F', "%d of 19 wrong forms' shares higher in the newspapers than in the books of 1900-1925 (13 needed)" % n2))
    return rows, out
def fmt(s): return 'no data' if s is None else '%.3f' % s
if __name__ == '__main__':
    S = json.load(open(sys.argv[1])); P = json.load(open(sys.argv[2])) if len(sys.argv) > 2 else None
    rows, out = score(S, P)
    print('pair            then: wrong    true   share |  now: wrong    true   share | now/then     (frequencies in thousand-millionths)')
    for r in rows:
        print('%2d %-12s %10.2f %7.2f  %6s | %10.2f %7.2f  %6s | %s' % (r['n'], r['key'], 1e9 * r['wa'], 1e9 * r['ra'], fmt(r['sa']), 1e9 * r['wb'], 1e9 * r['rb'], fmt(r['sb']), '%.3f' % (r['tb'] / r['ta']) if r['ta'] > 0 else 'no data'))
    if P is not None:
        print('newspaper pages 1900-1925 (wrong, true, share):')
        for n, key, right, wrong, RF, WF, flag in PAIRS:
            w = sum(P[f] for f in WF); r = sum(P[f] for f in RF); print('%2d %-12s %7d %7d  %s' % (n, key, w, r, fmt(share(w, r))))
    for name, v, why in out: print('%-22s %s   %s' % (name, {'H': 'HELD', 'F': 'FAILED', '-': 'NOT SCORED'}[v], why))
    print('SCORE: ' + ' '.join(v for name, v, why in out))
