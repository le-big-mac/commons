# COUNTS-A: ALL 330 candidates of the kind of Proposition X: two of the eleven elements of the brief's multiset outside
# S_3, S_5, S_7 are put into the class modulo 7 of one of the six single elements of 7 (55 pairs times 6).
# usage: ca_cand_kk.py SECONDS
import sys, time, itertools
from ca_count import Counter
from ca_search import BRIEF, N, to_res, from_res, case_of

secs = float(sys.argv[1])
R0 = to_res(BRIEF)


def singles(p):
    cnt = {}
    for r in R0:
        cnt[r[p]] = cnt.get(r[p], 0) + 1
    return [j for j, r in enumerate(R0) if cnt[r[p]] == 1]


S3, S5, S7 = singles(3), singles(5), singles(7)
K = [j for j in range(23) if j not in S3 + S5 + S7]
assert len(K) == 11
cands = [(c, u) for c in itertools.combinations(K, 2) for u in S7]
t0 = time.time()
hist = {}
tables = {}
done = 0
for c, u in cands:
    if time.time() - t0 > secs:
        break
    R = [dict(r) for r in R0]
    for j in c:
        R[j][7] = R0[u][7]
    B = from_res(R)
    cs, bound = case_of(B)
    assert cs == 'O3-153'
    total, res = Counter(B, N).by_least()
    assert total <= bound
    done += 1
    hist[total] = hist.get(total, 0) + 1
    tables[tuple(sorted(res.items()))] = tables.get(tuple(sorted(res.items())), 0) + 1
print('candidates of the kind of Proposition X counted exactly: %d of %d; seconds %.0f' % (done, len(cands), time.time() - t0))
print('different counts (count: candidates):', sorted(hist.items(), reverse=True))
print('different tables by least divisor:', len(tables))
for t, k in tables.items():
    print('   %d candidates: %s' % (k, dict(t)))
