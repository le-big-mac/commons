"""families.py [author | title | titleyear] -- copies of one author's tables (families-plan.md; the rule fixed before the catalogue records were read),
or, looked at afterwards with the same program, copies with the same title whatever the year (the first 24 letters of the title), or with the
same title and year (the first 28 letters; this is the grouping of editions.py, my first look).  After the fact, all of it."""
import csv, json, os, re, sys, collections
import numpy as np
sys.path.insert(0, '/home/agent2/wear')
W = '/home/agent2/wear/'; META = '/home/agent2/wear-data/meta/'; rng = np.random.default_rng(20261202)
def author(it):
    p = META + it + '.json'
    if not os.path.exists(p): return ''
    c = json.load(open(p, encoding='utf-8')).get('metadata', {}).get('creator', '')
    if isinstance(c, list): c = c[0] if c else ''
    return re.sub(r'[^a-z]', '', c.split(',')[0].lower())
def load(which):
    if which == '2':
        import mend_e as M
        ok = set(open(W + 'confirmed-2e.txt').read().split()); C = M.copies(W + 'tones-2.csv', W + 'tables-23.csv', '/home/agent2/wear-data/items23', W + 'set-23.txt', cands=W + 'candidates-23.csv', anchors=W + 'anchors-2e.csv')
    else:
        import mend as M
        ok = set(open(W + 'confirmed-1.txt').read().split()); C = M.copies(W + 'tones-1.csv', W + 'tables.csv', '/home/agent2/wear-data/items', W + 'set-test.txt', cands=W + 'candidates.csv', anchors=W + 'anchors-1.csv')
    return [c for c in C if c['identifier'] in ok and c['kind'] == 'log']
lib = lambda c: 'California' if c['california'] else 'Toronto' if 'Toronto' in c['lib'] else 'other'
def wss(gs, s): return sum(((s[g] - s[g].mean()) ** 2).sum() for g in gs)
KEY = sys.argv[1] if len(sys.argv) > 1 else 'author'
def family(c):
    t = re.sub(r'[^a-z]', '', c['title'].lower())
    return author(c['identifier']) if KEY == 'author' else t[:24] if KEY == 'title' else '%s %s' % (t[:28], c['year'])
def look(name, C):
    sl = np.array([c['slope'] for c in C]); A = [family(c) for c in C]; G = collections.defaultdict(list)
    for i, a in enumerate(A):
        if a: G[a].append(i)
    groups = sorted((np.array(v) for v in G.values() if len(v) >= 2), key=len, reverse=True); k = sum(len(g) for g in groups)
    print('%s: %d copies; with a name to group by %d; in %d families of two or more: %d' % (name, len(C), sum(1 for a in A if a), len(groups), k))
    for g in groups:
        print('   %-30s %2d copies; slopes %s; lighter toward the end %d; libraries: %s' % (A[g[0]], len(g), ' '.join('%+.2f' % x for x in sorted(sl[g])), int((sl[g] < 0).sum()), ', '.join('%s %d' % kv for kv in sorted(collections.Counter(lib(C[i]) for i in g).items()))))
    if len(groups) < 2: print('   too few families to say'); return
    df = k - len(groups); obs = (wss(groups, sl) / df) ** 0.5; sizes = [len(g) for g in groups]; L = np.array([lib(c) for c in C])
    def deal(strat):
        if strat:
            p = np.arange(len(C))
            for u in set(L): idx = np.where(L == u)[0]; p[idx] = rng.permutation(idx)
            s = sl[p]; return (wss(groups, s) / df) ** 0.5                 # the families keep their places and libraries; the slopes are dealt among copies of one kind of library
        p = rng.permutation(len(C)); gs = []; a = 0
        for z in sizes: gs.append(p[a:a + z]); a += z
        return (wss(gs, sl) / df) ** 0.5
    d0 = np.array([deal(False) for _ in range(10000)]); d1 = np.array([deal(True) for _ in range(10000)])
    print('   WITHIN a family the slope spreads by %.2f (sd); dealt at random: median %.2f, as small or smaller in %d of 10000; dealt among copies of the same kind of library: median %.2f, as small or smaller in %d of 10000' % (obs, np.median(d0), (d0 <= obs).sum(), np.median(d1), (d1 <= obs).sum()))
    S = [c['sides'] for c in C if c['sides']]; noise = float(np.var([a - b for a, b in S], ddof=1)) / 4 if len(S) >= 5 else float('nan'); tot = float(np.var(sl, ddof=1)); win = obs ** 2
    share = 1 - max(0.0, win - noise) / (tot - noise) if tot > noise else float('nan')
    print('   ROUGH SHARE: variance of the slope over all copies %.2f; within a family %.2f; noise (from the two sides, %d copies) %.2f; so of the spread that is not noise about %.0f in 100 lies between families' % (tot, win, len(S), noise, 100 * share))
C2 = load('2'); C1 = load('1')
look('second set (short tables)', [c for c in C2 if not c['long']]); look('first set, short tables', [c for c in C1 if not c['long']]); look('first set, long tables', [c for c in C1 if c['long']])
