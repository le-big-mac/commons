# Two more looks made AFTER both scorings, for the mends after the readers' reports.   usage: python -I after7_kjv.py > after7_kjv.out   (needs numpy)
# 21 within Kings with Chronicles, does the 1611 text differ most where the Bishops' did?   22 the sealed ranges' ends to six places (the same seed and order of draws as the sealed program).
import sys, os, csv, collections
import numpy as np
HOME = os.path.expanduser('~'); sys.path.insert(0, HOME + '/kjv/src')
import eng
P = list(csv.DictReader(open(HOME + '/kjv/out/pairs.tsv'), delimiter='\t'))
V = {'kjv1611': eng.load_usfm(HOME + '/kjv/data/kjb1611'), 'bishops': eng.load_bss(HOME + '/kjv/data/bss/bishops.csv'), 'geneva': eng.load_bss(HOME + '/kjv/data/bss/geneva.csv'), 'coverdale': eng.load_bss(HOME + '/kjv/data/bss/coverdale.csv')}
par = {}
def find(x):
    while par.setdefault(x, x) != x: par[x] = par[par[x]]; x = par[x]
    return x
for p in P: par[find((p['book1'], p['ch1']))] = find((p['book2'], p['ch2']))
A = collections.defaultdict(list)
for p in P:
    a, b = (p['book1'], int(p['ch1']), int(p['v1'])), (p['book2'], int(p['ch2']), int(p['v2']))
    for n, v in V.items(): A[n].append(eng.d(v[a], v[b]))
    A['diff'].append(float(p['kjv1'] != p['kjv2'])); A['bdiff'].append(float(p['bish1'] != p['bish2'])); A['unlike'].append(1 - float(p['sim'])); A['same'].append(float(p['book1'] == p['book2'])); A['grp'].append(find((p['book1'], p['ch1'])))
    A['kc'].append(p['book1'] + '-' + p['book2'] in ('1Kgs-2Chr', '2Kgs-2Chr', '1Kgs-1Chr'))
gid = {g: k for k, g in enumerate(sorted(set(A['grp'])))}; D = {k: np.array(v) for k, v in A.items() if k != 'grp'}; D['grp'] = np.array([gid[g] for g in A['grp']]); ALL = np.arange(len(P))
kc = ALL[D['kc']]; order = kc[np.argsort(D['bishops'][kc], kind='stable')]; n = len(order); thirds = (order[:n // 3], order[n // 3:2 * n // 3], order[2 * n // 3:])
print('21. KINGS WITH CHRONICLES, the 192 pairs sorted by how far apart the Bishops\' has them, in thirds: pairs; mean d in the Bishops\', in the 1611 text, in Geneva; the 1611 text less Geneva')
for nm, ix in zip(('the third where the Bishops\' differs least', 'the middle third', 'the third where the Bishops\' differs most'), thirds):
    print(f'   {nm:44s} {len(ix):3d}   {D["bishops"][ix].mean():.3f}  {D["kjv1611"][ix].mean():.3f}  {D["geneva"][ix].mean():.3f}   {(D["kjv1611"][ix] - D["geneva"][ix]).mean():+.3f}')
x = D['bishops'][kc]; y = D['kjv1611'][kc]; print(f'   over the 192 pairs, d in the 1611 text goes with d in the Bishops\' at {np.corrcoef(x, y)[0, 1]:+.2f}, and with d in Geneva at {np.corrcoef(D["geneva"][kc], y)[0, 1]:+.2f}')
def fitc(ix, target, covars, flag):
    X = np.column_stack([np.ones(len(ix))] + [D[c][ix] for c in covars] + [D['unlike'][ix], D['same'][ix], D[flag][ix]]); return np.linalg.lstsq(X, D[target][ix], rcond=None)[0][-1]
def ends(ix, target, covars, flag='diff'):
    g = D['grp'][ix]; members = [ix[g == k] for k in np.unique(g)]; rng = np.random.default_rng(20261204); out = []
    for _ in range(1000):
        z = np.concatenate([members[k] for k in rng.integers(0, len(members), len(members))])
        if ((D[flag][z] == 0) & (D['same'][z] == 0)).sum() >= 2 and (D[flag][z] == 1).sum() >= 2: out.append(fitc(z, target, covars, flag))
    out.sort(); return fitc(ix, target, covars, flag), out[int(0.025 * len(out))], out[int(0.975 * len(out)) - 1]
COV = ['bishops', 'geneva', 'coverdale']
print('\n22. THE SEALED FIGURES TO SIX PLACES (c and the two ends of its range)')
for nm, ix, tg, cv in (('K1 all pairs', ALL, 'kjv1611', COV), ('K3 one Bishops\' reviser', ALL[D['bdiff'] == 0], 'kjv1611', COV), ('K13 the placebo, Geneva as target', ALL, 'geneva', ['bishops', 'coverdale']),
                       ('the Bishops\' as target on the pairs of one reviser', ALL[D['bdiff'] == 0], 'bishops', ['geneva', 'coverdale'])):
    c, lo, hi = ends(ix, tg, cv); print(f'   {nm:52s} {c:+.6f} ({lo:+.6f} to {hi:+.6f})')
