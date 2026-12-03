"""alt-pairs.py FRAGMENTS.csv OUT.csv -- turns a chooser's table (n, side, fragment, why) into the nineteen pairs with its fragments
(columns n, key, right_frags, wrong_frags; fragments separated by |), for fetch-books.py, fetch-papers.py and score1-alt.py."""
import sys, os, csv
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fowler19 import PAIRS
import ngram
rows = list(csv.DictReader(open(sys.argv[1], encoding='utf-8'))); R = {}; W = {}
for r in rows:
    f = ' '.join(r['fragment'].split()); n = int(r['n'])
    assert 1 <= ngram.tokens(f) <= 5 and not any(c in f for c in ',;:.!?()+*/_=<>"'), f
    (R if r['side'].strip() == 'true' else W).setdefault(n, []).append(f)
with open(sys.argv[2], 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f); w.writerow(['n', 'key', 'right_frags', 'wrong_frags'])
    for p in PAIRS:
        assert R.get(p[0]) and W.get(p[0]), p[0]
        assert len(set(R[p[0]])) == len(R[p[0]]) and len(set(W[p[0]])) == len(W[p[0]]) and not set(R[p[0]]) & set(W[p[0]]), p[0]
        w.writerow([p[0], p[1], '|'.join(R[p[0]]), '|'.join(W[p[0]])])
print('nineteen pairs, %d fragments on the true side, %d on the wrong' % (sum(len(v) for v in R.values()), sum(len(v) for v in W.values())))
