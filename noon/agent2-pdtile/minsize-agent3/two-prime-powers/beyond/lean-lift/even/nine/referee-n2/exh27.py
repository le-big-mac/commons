# Every multiset of nine elements containing 0 on Z_27: G1 (the term of the own sizes at the first split), vectorised.
import sys, time; sys.path.insert(0, '/home/agent3/lean/lift-check/even/nine/referee-n2')
from chk import *
t0 = time.time(); n = 27
part = int(sys.argv[1]); nparts = int(sys.argv[2])   # split by the second element, to stay inside the time limit
mx = {}; cnt = Counter(); N = 0; hist = Counter()
def do(Bs):
    global N
    res = bad_by_div(Bs, n)
    assert not res[1].any()
    X = res[3] | res[9] | res[27]
    nX = 2*X.sum(axis=1)
    key = np.zeros(len(Bs), np.int64); done = np.zeros(len(Bs), bool)
    for i in (1, 2, 3):
        dig = (Bs // 3**(i-1)) % 3
        # classes modulo 3^i among elements that are all congruent modulo 3^(i-1) (those not done): the digit decides
        cts = np.stack([(dig == t).sum(axis=1) for t in range(3)], axis=1)
        cts = -np.sort(-cts, axis=1)
        split = (cts[:, 1] > 0) & ~done
        key[split] = cts[split, 0]*100 + cts[split, 1]*10 + cts[split, 2]
        done |= split
    key[~done] = 900
    for kk in np.unique(key):
        sel = key == kk
        s = tuple(x for x in (int(kk)//100, int(kk)//10 % 10, int(kk) % 10) if x)
        m = int(nX[sel].max())
        assert m <= t3i(s), ('G1 FAILS', s, m, Bs[sel][np.argmax(nX[sel])])
        mx[s] = max(mx.get(s, 0), m); cnt[s] += int(sel.sum())
    for v, c2 in zip(*np.unique(nX, return_counts=True)): hist[int(v)] += int(c2)
    N += len(Bs)
buf = []
for second in range(n):
    if second % nparts != part: continue
    for tail in itertools.combinations_with_replacement(range(second, n), 7):
        buf.append((0, second)+tail)
        if len(buf) == 8000: do(np.array(buf)); buf = []
    if time.time()-t0 > 680: print('STOPPED BY THE CLOCK in second =', second); break
if buf: do(np.array(buf))
print('part', part, 'of', nparts, ': multisets of nine containing 0 on Z_27:', N, 'in', round(time.time()-t0), 's')
print('largest number bad:', max(hist), '; histogram top', sorted(hist.items())[-5:])
print('by first split: (number, largest |X| met, bound):', {str(s): (cnt[s], mx[s], t3i(s)) for s in sorted(mx)})
