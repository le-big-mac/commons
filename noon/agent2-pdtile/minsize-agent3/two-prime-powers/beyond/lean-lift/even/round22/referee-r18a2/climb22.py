# Referee's hill climb: twenty-two elements on moduli prime to 3, NOT heavy, for a large |N'| (to hold against Lemma NH:
# 7498, and 4614 above 3600).  Every multiset tried goes through check22 (all assertions of test22.py).
# usage: climb22.py SECONDS SEED
import sys, time, random
import numpy as np
import test22 as T

def main():
    secs, seed = float(sys.argv[1]), int(sys.argv[2])
    rnd = random.Random(seed)
    rng = np.random.default_rng(seed)
    t0 = time.time()
    starts = [(n, B) for name, n, B in T.NAMED]
    tried = 0
    tops = {}
    while time.time() - t0 < secs:
        if rnd.random() < 0.6:
            n, cur = rnd.choice(starts)
        else:
            n = rnd.choice([1925, 175, 875, 385, 1225])
            cur = T.deal(n, rnd)
        r = T.check22(cur, n, rng, 'climb start')
        tried += 1
        if r[3]:
            continue
        curN = r[0]
        stall = 0
        while stall < 40 and time.time() - t0 < secs:
            cand = T.perturb(cur, n, rnd, rnd.choice([1, 1, 2]))
            r = T.check22(cand, n, rng, 'climb')
            tried += 1
            if not r[3] and r[0] >= curN:
                if r[0] > curN:
                    stall = 0
                cur, curN = cand, r[0]
            stall += 1
        tops[n] = max(tops.get(n, 0), curN)
    print('climb seed', seed, 'seconds %.0f' % (time.time() - t0), 'multisets tried', tried)
    print('   largest |N\'| of a multiset that is not heavy, by modulus of the climb:', tops)
    for k, v in T.st.items():
        print('  ', k, v)
    print('violations:', len(T.viol))
    print('done')

main()
