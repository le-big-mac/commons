# COUNTS-A: candidates near the top outside the setting M, built from the brief's multiset on Z_111546435:
# K elements (K = 2 or 4, argument) outside S_7 are put into the class modulo 7 of one single element of 7,
# giving (15,3,1^5) or (13,5,1^5) at 7.  K = 2: ALL pairs and all six single elements; K = 4: a random sample.
# usage: ca_cand.py K SEED SECONDS
import sys, time, random, itertools
from ca_count import Counter, classes
from ca_search import BRIEF, PR, N, to_res, from_res, case_of

K, seed, secs = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])
rnd = random.Random(seed)
R0 = to_res(BRIEF)


def singles(p):
    cnt = {}
    for r in R0:
        cnt[r[p]] = cnt.get(r[p], 0) + 1
    return [j for j, r in enumerate(R0) if cnt[r[p]] == 1]


S3, S5, S7 = singles(3), singles(5), singles(7)
assert (len(S3), len(S5), len(S7)) == (2, 4, 6)
rest = [j for j in range(23) if j not in S7]
kindof = lambda j: 'S3' if j in S3 else 'S5' if j in S5 else 'K'
cands = [(c, u) for c in itertools.combinations(rest, K) for u in S7]
if K != 2:
    rnd.shuffle(cands)
t0 = time.time()
hist = {}
bykind = {}
best = (0, None)
done = 0
nref = 0
for c, u in cands:
    if time.time() - t0 > secs:
        break
    R = [dict(r) for r in R0]
    for j in c:
        R[j][7] = R0[u][7]
    B = from_res(R)
    cs, bound = case_of(B)
    assert cs != 'M'
    total, res = Counter(B, N).by_least()
    done += 1
    if total > bound:
        nref += 1
        print('REFUTATION', cs, total, bound, sorted(B), res)
    hist[total] = hist.get(total, 0) + 1
    kk = (cs, tuple(sorted(kindof(j) for j in c)))
    if kk not in bykind or total > bykind[kk][0]:
        bykind[kk] = (total, res)
    if total > best[0]:
        best = (total, sorted(B), res, cs)
        print('  best so far', total, cs, res, 'moved:', [kindof(j) for j in c], 'at %.0f s' % (time.time() - t0))
        sys.stdout.flush()
print('K = %d: candidates counted exactly: %d of %d; seconds %.0f; counts above the bound of their case: %d'
      % (K, done, len(cands), time.time() - t0, nref))
print('different counts (count: candidates), from the top:', sorted(hist.items(), reverse=True)[:12])
print('the largest count by (case, kinds of the moved elements):')
for kk in sorted(bykind):
    print('  ', kk, bykind[kk][0], bykind[kk][1])
print('best:', best)
