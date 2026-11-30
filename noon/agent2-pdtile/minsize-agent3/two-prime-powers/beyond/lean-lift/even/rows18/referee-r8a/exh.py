# Referee's exhaustive check of Statement N14++ on Z_35 for the structures of 7 of case (C) that fit on Z_35
# (one full group at level 1 of 7, a single element, no pair, fourteen elements): (8,1^6), (6,3,1^5), (5,4,1^5),
# (4,3,3,1^4).  Every assignment of residues modulo 5, one from each orbit of the affine maps of Z_5 and of the
# permutations of the classes modulo 7 of equal size (badness at 5, 7, 35 depends only on the seven classes as an
# unordered family: at 7 and 35 a signing is bad exactly if the seven slices are equal, (F1)).
# usage: exh.py NAME SECONDS
import sys, time, itertools
import numpy as np
import rc

STR = {'8': (8, 1, 1, 1, 1, 1, 1), '63': (6, 3, 1, 1, 1, 1, 1), '54': (5, 4, 1, 1, 1, 1, 1), '433': (4, 3, 3, 1, 1, 1, 1)}
name = sys.argv[1]; secs = float(sys.argv[2])
st = STR[name]
t0 = time.time()
m = 35
maps = [(u, v) for u in (1, 2, 3, 4) for v in range(5)]
def image(ms, g):
    u, v = g
    return tuple(sorted((u * x + v) % 5 for x in ms))
def msets(r):
    return list(itertools.combinations_with_replacement(range(5), r))
IMG = {}
def img(ms, gi):
    key = (ms, gi)
    if key not in IMG:
        IMG[key] = image(ms, maps[gi])
    return IMG[key]
# blocks: the sizes with their multiplicities; a block of k classes of size r is an unordered k-tuple of multisets
blocks = []
for r in sorted(set(st), reverse=True):
    blocks.append((r, st.count(r)))
def block_choices(r, k):
    if r == 1:
        return [tuple((x,) for x in c) for c in itertools.combinations_with_replacement(range(5), k)]
    return list(itertools.combinations_with_replacement(msets(r), k))
choices = [block_choices(r, k) for r, k in blocks]
def canon_img(cfg, gi):
    return tuple(tuple(sorted(img(ms, gi) for ms in blk)) for blk in cfg)
S = rc.signs(14)
allsame = np.zeros(S.shape[0], dtype=bool); allsame[0] = True
_el = {}
def el(c7, r5):
    if (c7, r5) not in _el:
        _el[(c7, r5)] = [x for x in range(35) if x % 7 == c7 and x % 5 == r5][0]
    return _el[(c7, r5)]
raw = 0; orbits = 0
stat = {}
def inc(k, v=1):
    stat[k] = stat.get(k, 0) + v
fails = []
complete = True
for cfg in itertools.product(*choices):
    raw += 1
    if any(canon_img(cfg, gi) < cfg for gi in range(1, 20)):
        continue
    if time.time() - t0 > secs:
        complete = False
        break
    orbits += 1
    A = []
    c7 = 0
    for blk in cfg:
        for ms in blk:
            A += [el(c7, x) for x in ms]
            c7 += 1
    assert len(A) == 14 and c7 == 7
    mk, bm = rc.nprime_mask(A, m)
    sizes = rc.class_sizes(A, 5)
    live = len(sizes) == 5
    big = max(sizes.values())
    seven = (bm[7] | bm[35]) & mk          # N_7x by its definition for these structures (35 only if 5 is live)
    if not live:
        seven = bm[7] & mk
        inc('no live level of 5')
        if np.any(mk & ~allsame):
            fails.append(('(i)', A))
    if np.any(seven):
        inc('N_7x not empty')
        stat['least largest class beside N_7x'] = min(stat.get('least largest class beside N_7x', 99), big)
        stat['largest N_7x'] = max(stat.get('largest N_7x', 0), 2 * int(seven.sum()))
        if not live or big < 6:
            fails.append(('(ii)', A))
    if live and big < 6:
        inc('live level of 5, classes of at most five')
        if np.any(mk & ~bm[5] & ~allsame):
            fails.append(('(iii)', A))
    elif live:
        inc('live level of 5, a class of six or more')
    stat['largest N-prime'] = max(stat.get('largest N-prime', 0), 2 * int(mk.sum()))
print('exh.py: structure of 7 %s on Z_35: %s; %d assignments gone through, %d orbits counted, %.0f seconds'
      % (st, 'ALL orbits' if complete else 'STOPPED BY THE CLOCK', raw, orbits, time.time() - t0))
for k in sorted(stat):
    print('   %s: %s' % (k, stat[k]))
print('   FAILURES: %d' % len(fails))
for f in fails[:10]:
    print('   FAIL', f)
