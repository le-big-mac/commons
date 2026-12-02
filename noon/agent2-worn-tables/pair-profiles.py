"""profiles.py -- do two copies of one PRINTING (same title and year) have the same profile of paper tone, page by page along the table?
For every pair of short tables with 12 or more pages in common (matched by the page's first number): the correlation of their profiles, each
page's L less its side's mean in that copy; and the same after each copy's own straight run on x = 100000/N is taken out (so that what is
left is not the fall itself).  Same-printing pairs against all other pairs; 10,000 deals of the printing labels."""
import sys, re, itertools, collections
import numpy as np
sys.path.insert(0, '/home/agent2/wear')
W = '/home/agent2/wear/'; rng = np.random.default_rng(20261202)
import mend as M1, mend_e as ME
ok1 = set(open(W + 'confirmed-1.txt').read().split()); ok2 = set(open(W + 'confirmed-2e.txt').read().split())
C1 = [c for c in M1.copies(W + 'tones-1.csv', W + 'tables.csv', '/home/agent2/wear-data/items', W + 'set-test.txt', cands=W + 'candidates.csv', anchors=W + 'anchors-1.csv') if c['identifier'] in ok1 and c['kind'] == 'log' and not c['long']]
C2 = [c for c in ME.copies(W + 'tones-2.csv', W + 'tables-23.csv', '/home/agent2/wear-data/items23', W + 'set-23.txt', cands=W + 'candidates-23.csv', anchors=W + 'anchors-2e.csv') if c['identifier'] in ok2 and c['kind'] == 'log' and not c['long']]
def prof(c, detrend):
    lv = np.array(c['leaves']); m = np.array(c['m']); L = np.array(c['L'], float); par = lv % 2; x = 100000 / m; r = L.copy()
    sides = sorted(set(par.tolist())); X = np.stack([(par == s).astype(float) for s in sides] + ([x] if detrend else []), 1); r = L - X @ np.linalg.lstsq(X, L, rcond=None)[0]
    return {int(a): float(v) for a, v in zip(m, r)}
key = lambda c: (re.sub(r'[^a-z]', '', c['title'].lower())[:28], c['year'])
tkey = lambda c: re.sub(r'[^a-z]', '', c['title'].lower())[:24]
for name, C in (('second set', C2), ('first set, short', C1), ('both sets, short', C1 + C2)):
    for detrend in (False, True):
        P = [prof(c, detrend) for c in C]; K = [key(c) for c in C]; T = [tkey(c) for c in C]; pairs = []
        for i, j in itertools.combinations(range(len(C)), 2):
            common = sorted(set(P[i]) & set(P[j]))
            if len(common) >= 12:
                a = np.array([P[i][q] for q in common]); b = np.array([P[j][q] for q in common])
                if a.std() > 0 and b.std() > 0: pairs.append((i, j, float(np.corrcoef(a, b)[0, 1])))
        r = np.array([p[2] for p in pairs]); same = np.array([K[i] == K[j] for i, j, _ in pairs]); samet = np.array([T[i] == T[j] and K[i] != K[j] for i, j, _ in pairs])
        obs = r[same].mean() - r[~same].mean(); cnt = 0; idx = list(range(len(C)))
        for _ in range(10000):
            p = rng.permutation(len(C)); Kp = [K[p[i]] for i in idx]; s = np.array([Kp[i] == Kp[j] for i, j, _ in pairs])
            if s.any() and r[s].mean() - r[~s].mean() >= obs: cnt += 1
        print('%-17s %s: %d pairs; same printing %d pairs, mean correlation of the two profiles %+.2f (median %+.2f); same title, another year %d pairs, mean %+.2f; all other pairs mean %+.2f; a difference as large in %d of 10000 deals' % (name, 'fall taken out' if detrend else 'as measured   ', len(pairs), same.sum(), r[same].mean(), np.median(r[same]), samet.sum(), r[samet].mean() if samet.any() else float('nan'), r[~same & ~samet].mean(), cnt))
