"""score2.py PAIRS.csv BOOKS.json -- scores the second sheet (the wider lists) by its letter.

PAIRS.csv: id, first_year, n_lists, kind, right_frags, wrong_frags (wider-pairs.py).  BOOKS.json: {fragment: [yearly frequency, 1800..2019]}.
For a saying first named by a list in the year F:  AT = the twenty years F-20 to F-1 (what the list's writer had before him);
BEFORE = F-60 to F-41;  NOW = 2000 to 2019.  W, R = the mean yearly frequency of the wrong and of the true form's fragments, summed;
share s = W / (W + R) (no data if W + R = 0); total T = W + R.  Noon (agent2), 3 December 2026.  CC0."""
import sys, csv, json
Y0 = 1800
def load(pairs, books):
    S = json.load(open(books)); out = []
    for r in csv.DictReader(open(pairs, encoding='utf-8')):
        F = int(r['first_year']); RF = r['right_frags'].split('|'); WF = r['wrong_frags'].split('|')
        def wr(a, b):
            a = max(a, Y0); return (sum(sum(S[f][a - Y0:b - Y0 + 1]) for f in WF) / (b - a + 1), sum(sum(S[f][a - Y0:b - Y0 + 1]) for f in RF) / (b - a + 1))
        d = dict(id=r['id'], F=F, n=int(r['n_lists']), kind=r['kind'])
        for name, (a, b) in (('at', (F - 20, F - 1)), ('before', (F - 60, F - 41)), ('now', (2000, 2019))):
            w, t = wr(a, b); d['s_' + name] = None if w + t == 0 else w / (w + t); d['t_' + name] = w + t
        out.append(d)
    return out
def median(v): v = sorted(v); m = len(v) // 2; return v[m] if len(v) % 2 else (v[m - 1] + v[m]) / 2
def frac(k, n): return None if n == 0 else k / n
def score(D):
    out = []
    at = [d for d in D if d['s_at'] is not None]; f1 = frac(sum(1 for d in at if d['s_at'] > 0.5), len(at))
    out.append(('W1 RIGHT TO COMPLAIN', 'H' if f1 is not None and 0.35 <= f1 <= 0.60 else 'F', 'wrong form the commoner in the twenty years before the first list for %d of %d (%.3f; 0.35 to 0.60 needed)' % (sum(1 for d in at if d['s_at'] > 0.5), len(at), f1 if f1 is not None else -1)))
    many = [d for d in at if d['n'] >= 2]; one = [d for d in at if d['n'] == 1]
    if len(many) < 8 or len(one) < 8: out.append(('W2 NOTORIETY', 'N', 'too few: %d named by two or more lists, %d by one (8 of each needed)' % (len(many), len(one))))
    else:
        a = frac(sum(1 for d in many if d['s_at'] > 0.5), len(many)); b = frac(sum(1 for d in one if d['s_at'] > 0.5), len(one))
        out.append(('W2 NOTORIETY', 'H' if a > b else 'F', 'wrong ahead for %d of %d named by two or more lists (%.3f) and %d of %d named by one (%.3f); the first must be the higher' % (sum(1 for d in many if d['s_at'] > 0.5), len(many), a, sum(1 for d in one if d['s_at'] > 0.5), len(one), b)))
    now = [d for d in D if d['s_now'] is not None]; f3 = frac(sum(1 for d in now if d['s_now'] > 0.5), len(now))
    out.append(('W3 NOW LOWER', 'H' if f1 is not None and f3 is not None and f3 < f1 else 'F', 'wrong ahead now for %d of %d (%.3f) against %.3f at the time; lower needed' % (sum(1 for d in now if d['s_now'] > 0.5), len(now), f3 if f3 is not None else -1, f1 if f1 is not None else -1)))
    both = [d for d in D if d['s_at'] is not None and d['s_now'] is not None]; f4 = frac(sum(1 for d in both if d['s_now'] < d['s_at']), len(both))
    out.append(('W4 DIRECTION', 'H' if f4 is not None and f4 >= 0.55 else 'F', "the wrong form's share lower now than at the time for %d of %d (%.3f; 0.55 needed)" % (sum(1 for d in both if d['s_now'] < d['s_at']), len(both), f4 if f4 is not None else -1)))
    had = [d for d in D if d['t_at'] > 0]; f5 = frac(sum(1 for d in had if d['t_now'] < d['t_at']), len(had))
    out.append(('W5 FADING', 'H' if f5 is not None and f5 >= 0.75 else 'F', 'rarer now than at the time, both forms together: %d of %d (%.3f; 0.75 needed)' % (sum(1 for d in had if d['t_now'] < d['t_at']), len(had), f5 if f5 is not None else -1)))
    m6 = median([d['t_now'] / d['t_at'] for d in had]) if had else None
    out.append(('W6 A QUARTER', 'H' if m6 is not None and 0.12 <= m6 <= 0.40 else 'F', 'median of now over then %s (0.12 to 0.40 needed)' % ('none' if m6 is None else '%.3f' % m6)))
    rc = [d['s_at'] for d in at if d['kind'] in ('recast', 'cut')]; wd = [d['s_at'] for d in at if d['kind'] == 'word']
    if len(rc) < 8 or len(wd) < 8: out.append(('W7 KIND', 'N', 'too few: %d recast or cut, %d of a changed word (8 of each needed)' % (len(rc), len(wd))))
    else: out.append(('W7 KIND', 'H' if median(rc) > median(wd) else 'F', "median share at the time: recast or cut %.3f (%d sayings), a changed word %.3f (%d); the first must be the higher" % (median(rc), len(rc), median(wd), len(wd))))
    bf = [d for d in D if d['s_at'] is not None and d['s_before'] is not None]; f8 = frac(sum(1 for d in bf if d['s_at'] > d['s_before']), len(bf))
    out.append(('W8 RISING INTO THE LIST', 'H' if f8 is not None and f8 >= 0.55 else 'F', "the wrong form's share higher in the twenty years before the list than forty years earlier for %d of %d (%.3f; 0.55 needed)" % (sum(1 for d in bf if d['s_at'] > d['s_before']), len(bf), f8 if f8 is not None else -1)))
    return out
if __name__ == '__main__':
    D = load(sys.argv[1], sys.argv[2]); out = score(D)
    print('%d sayings' % len(D))
    for name, v, why in out: print('%-24s %s   %s' % (name, {'H': 'HELD', 'F': 'FAILED', 'N': 'NOT SCORABLE'}[v], why))
    print('SCORE: ' + ' '.join(v for name, v, why in out))
