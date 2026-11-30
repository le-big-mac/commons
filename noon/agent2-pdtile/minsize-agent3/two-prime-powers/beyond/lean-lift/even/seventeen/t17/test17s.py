"""After the reports, for the third referee's (a): layings of the residues modulo 3 of a multiset with the five
structures (the family of Theorem 2 reduced modulo 85085) as (11,5,1) and as (13,3,1); asserted beside everything
of test17r.check17: at most 13748 for (11,5,1), at most 13688 when the four single elements of 5 lie in the class
of five, and the rows of Remark S17'.  usage: test17s.py SEED SECONDS"""
import sys, time, random
import test17r
from test17r import *
test17r.ROW2[(11, 5, 1)] = 13748
def gen_lay(rng):
    B0, n0 = gen_family(rng); m = 17; R = [b % 85085 for b in B0]
    c5 = [b % 5 for b in R]; S5 = [i for i in range(m) if c5.count(c5[i]) == 1]; T5 = [i for i in range(m) if i not in S5]
    c7 = [b % 7 for b in R]; T7 = [i for i in range(m) if c7.count(c7[i]) > 1]
    split = (11, 5, 1) if rng.random() < 0.65 else (13, 3, 1); k = split[1]; mode = rng.random(); case3 = False
    if split == (11, 5, 1) and mode < 0.35:
        C = S5 + [rng.choice(T5)]; u = rng.choice([i for i in range(m) if i not in C]); case3 = True
    elif mode < 0.7:
        pool = [i for i in T5 if i in T7]; rng.shuffle(pool)
        if len(pool) < k + 1: pool = T5[:]; rng.shuffle(pool)
        C = pool[:k]; u = pool[k]
    else:
        idx = list(range(m)); rng.shuffle(idx); C = idx[:k]; u = idx[k]
        case3 = split == (11, 5, 1) and set(S5) <= set(C)
    r3 = [0] * m
    for i in C: r3[i] = 1
    r3[u] = 2
    return [crt([r3[i], R[i]], [3, 85085]) for i in range(m)], 255255, split, case3
if __name__ == '__main__':
    seed, secs = int(sys.argv[1]), float(sys.argv[2]); rng = random.Random(seed); t0 = time.time(); k = 0; best = {}; n3 = 0
    while time.time() - t0 < secs:
        B, n, split, case3 = gen_lay(rng); r = check17(B, n, 'lay'); k += 1
        assert r['split'] == split
        if case3:
            assert r['total'] <= 13688, ('S_5 in the class of five', r['total'], B); n3 += 1; best['(11,5,1) with S_5 in the class of five'] = max(best.get('(11,5,1) with S_5 in the class of five', 0), r['total'])
        best[split] = max(best.get(split, 0), r['total'])
    print('lay seed', seed, ':', k, 'multisets of seventeen elements with 3-split (11,5,1) or (13,3,1), no failure;', n3, 'with the single elements of 5 in the class of five; largest counts met:', sorted(best.items(), key=str))
