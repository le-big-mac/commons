# A search aimed at more than 17394 on Z_255255: (a) every change of one residue (one element, one prime) of a multiset of Theorem 2;
# (b) random changes of two or three residues of it; (c) climbing from built starts.  Every multiset met goes through main17.analyse.
import sys, random, time
from collections import Counter
sys.path.insert(0, '/home/agent3/lean/lift-check/even/seventeen/referee-t17b')
import main17 as M

PR = (3, 5, 7, 11, 13, 17)
N = 255255

def to_res(B):
    return [[b % p for b in B] for p in PR]

def from_res(res):
    return M.crt(res, PR)[0]

def run(seed, ta, tb, tc):
    rng = random.Random(seed)
    nfail = 0; top = 0
    def look(B, tag, cnt):
        nonlocal nfail, top
        info, fails = M.analyse(B, N)
        cnt[info['count']] += 1
        top = max(top, info['count'])
        if fails:
            nfail += 1
            print('FAILURE', tag, fails, B, info, flush=True)
        return info['count']
    # a start with all nine conditions on Z_255255
    starts = []
    while len(starts) < 2:
        B, n, kind = M.gen_thm2(rng, 'fam')
        if n != N:
            continue
        info, fails = M.analyse(B, n)
        if info['count'] == 17394:
            starts.append(B)
    t = time.time(); ca = Counter(); na = 0
    for B in starts:
        res = to_res(B)
        for pi, p in enumerate(PR):
            for k in range(17):
                for r in range(p):
                    if r != res[pi][k] and time.time() - t < ta:
                        r2 = [row[:] for row in res]; r2[pi][k] = r
                        look(from_res(r2), 'one residue', ca); na += 1
    print('(a) one residue changed, from %d multisets of Theorem 2: %d multisets; counts above 17300 and how often: %r; largest %d' % (len(starts), na, sorted((c, v) for c, v in ca.items() if c > 17300), max(ca)))
    t = time.time(); cb = Counter(); nb = 0
    while time.time() - t < tb:
        res = to_res(rng.choice(starts))
        for _ in range(rng.choice((2, 2, 3))):
            pi = rng.randrange(6); k = rng.randrange(17)
            if rng.random() < 0.5:
                res[pi][k] = rng.randrange(PR[pi])
            else:
                k2 = rng.randrange(17); res[pi][k], res[pi][k2] = res[pi][k2], res[pi][k]
        look(from_res(res), 'two or three residues', cb); nb += 1
    print('(b) two or three residues changed or exchanged: %d multisets; counts above 17300 and how often: %r; largest %d' % (nb, sorted((c, v) for c, v in cb.items() if c > 17300), max(cb)))
    t = time.time(); cc = Counter(); nc = 0; bests = []
    while time.time() - t < tc:
        B, n, kind = M.gen_near(rng) if rng.random() < 0.5 else M.gen_target(rng)
        if n != N:
            continue
        res = to_res(B); cur = look(B, 'climb start', cc); nc += 1
        stale = 0
        while stale < 60 and time.time() - t < tc:
            r2 = [row[:] for row in res]
            pi = rng.randrange(6); k = rng.randrange(17)
            if rng.random() < 0.6:
                r2[pi][k] = r2[pi][rng.randrange(17)] if rng.random() < 0.5 else rng.randrange(PR[pi])
            else:
                k2 = rng.randrange(17); r2[pi][k], r2[pi][k2] = r2[pi][k2], r2[pi][k]
            c = look(from_res(r2), 'climb', cc); nc += 1
            if c >= cur:
                stale = 0 if c > cur else stale + 1
                res, cur = r2, c
            else:
                stale += 1
        bests.append(cur)
    print('(c) climbing from built starts: %d multisets counted, %d starts; best count of each start, sorted: %r' % (nc, len(bests), sorted(bests, reverse=True)))
    print('nbr seed %d: %d multisets with a failed assertion; largest count met %d' % (seed, nfail, top))

run(int(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]))
