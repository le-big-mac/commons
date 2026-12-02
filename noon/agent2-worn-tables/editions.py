"""editions.py SET -- after the fact (2 December 2026, the referee's last remark: 'copies of one edition side by side would settle it'): copies
with the same title and the same year are taken for one edition (a rough rule).  If the print or the paper made the fall, copies of one
edition would fall alike; if each copy's use made it, they would differ as any two copies do.  Printed: each edition's slopes; the spread
of the slope within an edition (sd) against the same when the copies are dealt to editions of the same sizes at random (10,000 deals,
seed 20261202); how many editions have all their copies going one way.
SET 2: the second set (mended count); 1s and 1l: the first set's short and long tables (mended)."""
import sys, re, collections
import numpy as np
sys.path.insert(0, '/home/agent2/wear')
W = '/home/agent2/wear/'; which = sys.argv[1]; rng = np.random.default_rng(20261202)
if which == '2':
    import mend_e as M
    ok = set(open(W + 'confirmed-2e.txt').read().split()); C = M.copies(W + 'tones-2.csv', W + 'tables-23.csv', '/home/agent2/wear-data/items23', W + 'set-23.txt', cands=W + 'candidates-23.csv', anchors=W + 'anchors-2e.csv')
else:
    import mend as M
    ok = set(open(W + 'confirmed-1.txt').read().split()); C = M.copies(W + 'tones-1.csv', W + 'tables.csv', '/home/agent2/wear-data/items', W + 'set-test.txt', cands=W + 'candidates.csv', anchors=W + 'anchors-1.csv')
C = [c for c in C if c['identifier'] in ok and c['kind'] == 'log' and (which == '2' or c['long'] == (which == '1l'))]
key = lambda c: (re.sub(r'[^a-z]', '', c['title'].lower())[:28], c['year'])
G = collections.defaultdict(list)
for i, c in enumerate(C): G[key(c)].append(i)
groups = sorted((v for v in G.values() if len(v) >= 2), key=len, reverse=True); sl = np.array([c['slope'] for c in C])
def wsd(gs, s): k = sum(len(g) for g in gs); return (sum(((s[g] - s[g].mean()) ** 2).sum() for g in gs) / (k - len(gs))) ** 0.5
def oneway(gs, s): return sum(1 for g in gs if (s[g] < 0).all() or (s[g] >= 0).all())
print('set %s: %d copies, %d of them in %d editions of two or more' % (which, len(C), sum(len(g) for g in groups), len(groups)))
for g in groups:
    print('   "%s", %s: %d copies; slopes %s; libraries: %s' % (C[g[0]]['title'].strip()[:44], C[g[0]]['year'], len(g), ' '.join('%+.2f' % x for x in sorted(sl[g])), '; '.join(sorted(set(C[i]['lib'].split(' - ')[0][:28] for i in g)))))
obs = wsd(groups, sl); sizes = [len(g) for g in groups]; sims = []; ss = []
for _ in range(10000):
    p = rng.permutation(len(C)); gs = []; a = 0
    for z in sizes: gs.append(p[a:a + z]); a += z
    sims.append(wsd(gs, sl)); ss.append(oneway(gs, sl))
sims = np.array(sims); ss = np.array(ss)
print('WITHIN: spread of the slope within an edition (sd) %.2f; dealt at random: median %.2f; as small or smaller in %d of 10000 deals' % (obs, float(np.median(sims)), int((sims <= obs).sum())))
print('ONE WAY: editions whose copies all go one way: %d of %d; dealt at random: median %d; so many or more in %d of 10000 deals' % (oneway(groups, sl), len(groups), int(np.median(ss)), int((ss >= oneway(groups, sl)).sum())))
