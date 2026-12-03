# Kind K5: built multisets: a tower at 5 (nested lists: the heaviest class split again at the next level) with the
# best lists at 7 (and 11, 13 where the count is feasible), several arrangements; exact count by nlib.count().
# usage: python -B s_built.py SEED LEVELS "7[,11[,13]]" SECONDS m [m ...]
#   LEVELS = 1, 2 or 3 levels of 5.  Arrangements: 'overlap' (the small classes of every prime are taken from the same
#   end of the elements), 'disjoint' (the small classes of each further prime are taken from the heaviest cell of the
#   tower, one after the other), 'random' (2 shuffles).  The environment variable ARR restricts the arrangements
#   (ARR=overlap for the large sizes, where the other arrangements take minutes each).
import sys, json, random, time
import nlib
from s_lists import parts_exact


import os
ARRS = os.environ.get('ARR', 'overlap,disjoint,random,random').split(',')


def even_lists(total, k):
    return [[2 * h for h in half] for half in parts_exact(total // 2, k)]


def tower_candidates(m, levels, top=3):
    """nested lists (L1, L2, L3): L_(i+1) splits the first (largest) class of L_i; ranked by the exact count on Z_(5^levels)"""
    c1 = sorted(((nlib.count_prime(5, l), l) for l in even_lists(m, 5)), reverse=True)[:2 * top]
    out = []
    for _, l1 in c1:
        if levels == 1:
            out.append((l1,))
            continue
        l2s = [None] + (even_lists(l1[0], 5) if l1[0] >= 10 else [])
        sc = []
        for l2 in l2s:
            sc.append((tower_count((l1, l2)), l2))
        sc.sort(key=lambda x: -x[0])
        for _, l2 in sc[:top]:
            if levels == 2 or l2 is None:
                out.append((l1, l2))
                continue
            l3s = [None] + (even_lists(l2[0], 5) if l2[0] >= 10 else [])
            sc3 = sorted(((tower_count((l1, l2, l3)), l3) for l3 in l3s), key=lambda x: -x[0])
            for _, l3 in sc3[:2]:
                out.append((l1, l2, l3))
    return out


def tower_digits(m, tw):
    """digits (d1, d2, d3) of the elements 0..m-1: class 0 of each list = the first elements"""
    digs = [[0, 0, 0] for _ in range(m)]
    size = m
    for lev, lst in enumerate(tw):
        if lst is None:
            break
        pos = 0
        for c, s in enumerate(lst):
            for i in range(pos, pos + s):
                digs[i][lev] = c
            pos += s
        assert pos == size
        size = lst[0]
    return digs, size


def tower_count(tw):
    m = sum(tw[0])
    digs, _ = tower_digits(m, tw)
    K = len(tw)
    res, mult = nlib.to_resmult([d[0] + 5 * d[1] + 25 * d[2] for d in digs], 5 ** K)
    return nlib.count_tree(5, K, None, res, mult)


def main():
    seed = int(sys.argv[1])
    levels = int(sys.argv[2])
    extra = [int(x) for x in sys.argv[3].split(',')]
    secs = float(sys.argv[4])
    ms = [int(a) for a in sys.argv[5:]]
    out = open('results.jsonl', 'a')
    P = [5 ** levels] + extra
    n = 1
    for p in P:
        n *= p
    for m in ms:
        rng = random.Random(seed * 31 + m)
        t0 = time.time()
        tws = tower_candidates(m, levels)
        tws = sorted(tws, key=lambda tw: -tower_count(tw))
        tws = tws[int(os.environ.get('SKIPTOWERS', '0')):]   # SKIPTOWERS=1: start at the second best tower
        print('m=%d towers tried (best first): %s' % (m, [(tower_count(tw), tw) for tw in tws[:4]]), flush=True)
        lists = []
        for p in extra:
            ls = []
            if m >= 2 * p:
                ls = sorted(((nlib.count_prime(p, l), l) for l in even_lists(m, p)), reverse=True)
                ls = [l for _, l in ls[:(2 if p == 7 else 1)]]
            if not ls:
                ls = [None]
            lists.append(ls)
        combos = [[]]
        for ls in lists:
            combos = [c + [l] for c in combos for l in ls]
        best = (-1, None, None)
        counted = 0
        skipped = 0
        timeout = False
        for tw in tws:
            digs, core = tower_digits(m, tw)
            tv = [d[0] + 5 * d[1] + 25 * d[2] for d in digs]
            for combo in combos:
                for arr in ARRS:
                    if time.time() - t0 > secs:
                        timeout = True
                        break
                    cols = []
                    ptr = 0
                    for li, lst in enumerate(combo):
                        col = [0] * m
                        if lst is not None:
                            s = m - lst[0]
                            mode = arr
                            if arr == 'cross':
                                # the small classes of the first further prime (7) inside the heaviest cell of the
                                # tower (so that the small classes of 5 lie in the large class of 7): a cross on the
                                # table of 5 and 7; the other primes as in 'overlap'
                                mode = 'disjoint' if li == 0 else 'overlap'
                            if mode == 'overlap':
                                order = list(range(m - s, m))
                            elif mode == 'disjoint':
                                order = [(ptr + t) % m for t in range(s)]
                                ptr = (ptr + s) % max(core, 1)
                            else:
                                order = rng.sample(range(m), s)
                            pos = 0
                            for c, sz in enumerate(lst[1:], start=1):
                                for i in order[pos:pos + sz]:
                                    col[i] = c
                                pos += sz
                        cols.append(col)
                    els = [nlib.crt([tv[i]] + [c[i] for c in cols], P) for i in range(m)]
                    res, mult = nlib.to_resmult(els, n)
                    try:
                        v, parts = nlib.count(n, res, mult, parts=True)
                    except nlib.TooMany:
                        skipped += 1
                        continue
                    counted += 1
                    if v > best[0]:
                        best = (v, (res, mult), dict(tower=tw, lists=combo, arrangement=arr, parts={k: (v_ if not isinstance(v_, dict) else v_) for k, v_ in parts.items()}))
                if timeout:
                    break
            if timeout:
                break
        if best[1] is None:
            print('m=%d n=%d: nothing countable (%d skipped)' % (m, n, skipped), flush=True)
            continue
        res, mult = best[1]
        print('m=%d n=%d built (levels of 5: %d; further primes %s): %d multisets counted, %d not countable%s, best %d; %s  [%.0f s]' % (
            m, n, levels, extra, counted, skipped, ' (time limit reached)' if timeout else '', best[0], json.dumps(best[2]), time.time() - t0), flush=True)
        out.write(json.dumps(dict(kind='K5 built 5^%d x %s' % (levels, sys.argv[3]), m=m, n=n, res=res, mult=mult, count=best[0], counted=counted,
                                  seed=seed, detail=best[2])) + '\n')
        out.flush()
    out.close()


if __name__ == '__main__':
    main()
