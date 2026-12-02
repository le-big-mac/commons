"""inkcross.py -- across copies: does a copy whose print grows more toward the head of its table also read darker there?  (If print leaked into the
paper measure, the two slopes would go together: more ink at the head, lower L at the head.)  Also: how far the page-to-page ink within a copy is
just the smooth run along the table (then 'ink in the fit' cannot part ink from the place in the table)."""
import csv, sys
import numpy as np
sys.path.insert(0, '/home/agent2/wear')
W = '/home/agent2/wear/'
def load(which):
    if which == '2':
        import mend_e as M
        C = M.copies(W + 'tones-2.csv', W + 'tables-23.csv', '/home/agent2/wear-data/items23', W + 'set-23.txt', cands=W + 'candidates-23.csv', anchors=W + 'anchors-2e.csv'); ok = set(open(W + 'confirmed-2e.txt').read().split()); inkf = W + 'ink-2.csv'
    else:
        import mend as M
        C = M.copies(W + 'tones-1.csv', W + 'tables.csv', '/home/agent2/wear-data/items', W + 'set-test.txt', cands=W + 'candidates.csv', anchors=W + 'anchors-1.csv'); ok = set(open(W + 'confirmed-1.txt').read().split()); inkf = W + 'ink-1.csv'
    return [c for c in C if c['identifier'] in ok and c['kind'] == 'log'], {(r['identifier'], int(r['leaf'])): (float(r['ink']), 100 * float(r['dark'])) for r in csv.DictReader(open(inkf))}
def rank(v): return np.argsort(np.argsort(v)).astype(float)
for which in ('2', '1'):
    C, INK = load(which)
    for name, V in (('short', [c for c in C if not c['long']]), ('long', [c for c in C if c['long']])):
        if len(V) < 8: continue
        for col, cn in ((0, 'ink'), (1, 'dark')):
            sL, sI, r2 = [], [], []
            for c in V:
                lv = c['leaves']; x = 100000 / np.array(c['m']); L = np.array(c['L']); par = np.array([l % 2 for l in lv]); ink = np.array([INK[(c['identifier'], l)][col] for l in lv]); sides = sorted(set(par.tolist())); k = len(sides)
                X = np.stack([(par == s).astype(float) for s in sides] + [x], 1); bL = np.linalg.lstsq(X, L, rcond=None)[0]; bI = np.linalg.lstsq(X, ink, rcond=None)[0]
                X0 = np.stack([(par == s).astype(float) for s in sides], 1); r0 = ink - X0 @ np.linalg.lstsq(X0, ink, rcond=None)[0]; r1 = ink - X @ bI
                sL.append(bL[k]); sI.append(bI[k] / ink.mean()); r2.append(1 - (r1 @ r1) / (r0 @ r0) if r0 @ r0 > 0 else np.nan)
            sL, sI = np.array(sL), np.array(sI)
            print('set %s %-5s (%d copies), ink measure %-4s: across copies the slope of L and the relative slope of ink correlate at %+.2f (by ranks %+.2f); share of a copy\'s page-to-page ink that is the smooth run along the table: median %.2f' % (which, name, len(V), cn, np.corrcoef(sL, sI)[0, 1], np.corrcoef(rank(sL), rank(sI))[0, 1], float(np.nanmedian(r2))))
