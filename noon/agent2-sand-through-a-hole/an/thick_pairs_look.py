"""thick_pairs_look.py RUNS-FOLDER : the plain reader's one thing at its look of 8 December (the speeds in nineteen more bins), counted.
It read off the page: "A stiff inner ring slows the bin 22 to 27 in 100, the discs at most 8: it thins the stream.  A load adds speed;
the places take thickness."  Bins that are alike but for one place (the nine pairs of speed_pairs_look.py for each of the four places near
the hole).  For each pair, at 2,000 and at 4,000 discs, the bin WITH the place stiff over the bin without: the RATE between pauses (as
score13.py takes it: gaps of a time unit or more left out, discs after the first 300), the SPEED of the discs as they pass the level of
the bottom, and the rate's ratio over the speed's, which is how much thinner or thicker the stream comes.  Then, place by place, how
many of the nine pairs lose more of their rate by a thinner stream than by slower discs."""
import sys, glob, math, numpy as np
R = sys.argv[1].rstrip('/') + '/'
def name(s, far=False):
    s = ''.join(sorted(s, key='HMNU'.index))
    if far: return {'HMNU': 'S-mur0.3', 'MNU': 'P-but-H', 'HNU': 'P-but-M', 'HMU': 'P-but-N', 'HMN': 'P-but-U'}[s]
    if s == '': return 'S-base'
    if len(s) == 1: return 'P-only-' + s
    if s == 'HMNU': return 'P-but-F'
    return 'Q-' + s
def both(cond):
    q = []; v = []
    for p in sorted(glob.glob(R + cond + '/s*.exits')):
        E = np.loadtxt(p, ndmin=2)[300:]; g = np.diff(E[:, 0]); b = g[g < 1.0]; q.append(len(b) / float(b.sum())); v.append(float(E[:, 3].mean()))
    return float(np.mean(q)), float(np.mean(v)), len(q)
WORD = {'H': 'the wedges', 'M': 'the mouth', 'N': 'the inner ring', 'U': 'the outer ring'}; cache = {}
def bv(c):
    if c not in cache: cache[c] = both(c)
    return cache[c]
for pl in 'MNUH':
    others = [x for x in 'HMNU' if x != pl]; subsets = [''.join(o for i, o in enumerate(others) if k >> i & 1) for k in range(8)]
    pairs = [(name(s), name(s + pl)) for s in subsets] + [(name(''.join(others), far=True), name('HMNU', far=True))]; rows = []
    print('stiff rolling in %s: the bin with it over the bin without (rate, speed, thickness = rate over speed)' % WORD[pl])
    for a, b in pairs:
        out = []
        for tag in ('low', 'high'):
            qa, va, na = bv(a + '-' + tag); qb, vb, nb = bv(b + '-' + tag); out.append((qb / qa, vb / va, (qb / qa) / (vb / va)))
        rows.append(out); print('     %-9s -> %-9s  2,000 discs: rate %.3f speed %.3f thickness %.3f   4,000 discs: rate %.3f speed %.3f thickness %.3f' % ((a, b) + out[0] + out[1]))
    for k, tag in ((0, '2,000'), (1, '4,000')):
        q = [x[k][0] for x in rows]; v = [x[k][1] for x in rows]; th = [x[k][2] for x in rows]; more = sum(1 for x in rows if x[k][2] < x[k][1]); slower = sum(1 for x in q if x < 1)
        print('FIG %s_%s rate %.7f to %.7f (lower in %d of 9); speed %.7f to %.7f; thickness %.7f to %.7f (thinner in %d of 9); the thinning is the larger part of the loss in %d of the %d pairs that lose rate' % (pl, tag.replace(',', ''), min(q), max(q), slower, min(v), max(v), min(th), max(th), sum(1 for x in th if x < 1), sum(1 for x in rows if x[k][0] < 1 and x[k][2] < x[k][1]), slower))
