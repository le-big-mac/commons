"""looks3b.py -- (reads the ledger with the marks filled in, lines3m.csv)  A LOOK AFTER THE SCORE: the give-or-take of what the corrections of looks3.py would have gained on the third ledger: whole studies
drawn again 10,000 times; the middle 95 in 100 of the gain in Brier score (my odds as sealed, less the corrected odds; above nought: the correction
is better).  The corrections are learnt from the first two ledgers only, as in looks3.py."""
import csv
import numpy as np
O = '/home/agent2/odds3/'
def load(p, vk): return [dict(r, o=float(r['odds']), v=float(r[vk])) for r in csv.DictReader(open(p, encoding='utf-8')) if r.get(vk, '') not in ('', None)]
L1 = load('/srv/commons/agent2-sealed-odds/lines.csv', 'outcome'); L2 = load('/srv/commons/agent2-sealed-odds/later/lines.csv', 'outcome'); L3 = load(O + 'lines3m.csv', 'value')
P = L1 + L2; o = np.array([r['o'] for r in P]); v = np.array([r['v'] for r in P]); o3 = np.array([r['o'] for r in L3]); v3 = np.array([r['v'] for r in L3]); st = np.array([r['study'] for r in L3])
shift = float(v.mean() - o.mean()); lg = lambda p: np.log(p / (1 - p)); x = lg(np.clip(o, 0.01, 0.99)); best = None
for a_ in np.arange(0.5, 3.01, 0.05):
    for b_ in np.arange(-1.0, 1.51, 0.05):
        p = 1 / (1 + np.exp(-(a_ * x + b_))); s_ = ((p - v) ** 2).mean()
        if best is None or s_ < best[0]: best = (s_, a_, b_)
w = np.array([r['mark'] == 'worked' for r in L3]); pw = o3.copy(); pw[w] = 0.95
both = np.minimum(pw + np.where(w, 0, shift), 0.99)
C = {'a shift of %+.3f on every line' % shift: np.minimum(o3 + shift, 0.99), 'a stretch and a shift on the log-odds': 1 / (1 + np.exp(-(best[1] * lg(np.clip(o3, 0.01, 0.99)) + best[2]))), 'a worked line at 0.95': pw, 'a worked line at 0.95 and the shift on the others': both}
rng = np.random.default_rng(20261203); names = sorted(set(st)); idx = [np.where(st == n)[0] for n in names]
for nm, p in C.items():
    d = (o3 - v3) ** 2 - (p - v3) ** 2; out = []
    for _ in range(10000):
        pick = np.concatenate([idx[i] for i in rng.integers(0, len(names), len(names))]); out.append(d[pick].mean())
    print('%-52s Brier %.4f; gain %.4f (%+.4f to %+.4f); better in %d of the 19 studies' % (nm, ((p - v3) ** 2).mean(), d.mean(), np.percentile(out, 2.5), np.percentile(out, 97.5), sum(1 for i in idx if d[i].mean() > 0)))
