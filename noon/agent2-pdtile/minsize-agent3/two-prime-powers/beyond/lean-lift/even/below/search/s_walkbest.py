# Kind K6: a walk from the best built multiset (read from results.jsonl: the largest count at this m on this modulus).
# usage: python -B s_walkbest.py SEED "25,7,11,13" STEPS SECONDS m [m ...]
# Moves: one element, or two elements of one class, change their class at one of the coordinates (a coordinate is the
# class modulo one entry of the list: 25 means the class modulo 25); a move is kept if the exact count does not fall
# (and with probability exp(-loss/(0.002*best)) if it falls).
import sys, json, math, random, time
import nlib


def main():
    seed = int(sys.argv[1])
    P = [int(x) for x in sys.argv[2].split(',')]
    steps = int(sys.argv[3])
    secs = float(sys.argv[4])
    ms = [int(a) for a in sys.argv[5:]]
    n = 1
    for p in P:
        n *= p
    rows = [json.loads(l) for l in open('results.jsonl')]
    out = open('results.jsonl', 'a')
    for m in ms:
        rng = random.Random(seed * 101 + m)
        t0 = time.time()
        cand = [r for r in rows if r['m'] == m and r['n'] == n]
        if not cand:
            print('m=%d: no multiset on Z_%d in results.jsonl' % (m, n))
            continue
        st = max(cand, key=lambda r: r['count'])
        els = []
        for b, c in zip(st['res'], st['mult']):
            els += [tuple(b % p for p in P)] * c
        cache = {}
        skipped = [0]

        def val(els):
            res, mult = nlib.to_resmult([nlib.crt(e, P) for e in els], n)
            key = (tuple(res), tuple(mult))
            if key not in cache:
                try:
                    cache[key] = nlib.count(n, res, mult)
                except nlib.TooMany:
                    cache[key] = -1
                    skipped[0] += 1
            return cache[key]

        cur = val(els)
        assert cur == st['count']
        best = (cur, list(els))
        done = 0
        moved = 0
        for step in range(steps):
            if time.time() - t0 > secs:
                break
            done += 1
            i = rng.randrange(m)
            a = rng.randrange(len(P))
            c = rng.randrange(P[a])
            if c == els[i][a]:
                continue
            new_els = list(els)
            e = list(els[i])
            e[a] = c
            new_els[i] = tuple(e)
            if rng.random() < 0.6:
                mates = [t for t in range(m) if t != i and els[t][a] == els[i][a]]
                if mates:
                    t = rng.choice(mates)
                    e2 = list(els[t])
                    e2[a] = c
                    new_els[t] = tuple(e2)
            new = val(new_els)
            if new >= cur or (new > 0 and rng.random() < math.exp((new - cur) / (0.002 * best[0]))):
                if new != cur or new_els != els:
                    moved += 1
                els, cur = new_els, new
                if cur > best[0]:
                    best = (cur, list(els))
        res, mult = nlib.to_resmult([nlib.crt(e, P) for e in best[1]], n)
        val2, parts = nlib.count(n, res, mult, parts=True)
        assert val2 == best[0]
        print('m=%d n=%d walk from the best built multiset (%d, kind %s): %d steps, %d moves kept, %d different multisets counted (%d not countable), best %d (%s); parts %s  [%.0f s]' % (
            m, n, st['count'], st['kind'], done, moved, len(cache), skipped[0], best[0], 'no gain' if best[0] == st['count'] else 'GAIN %d' % (best[0] - st['count']),
            parts, time.time() - t0), flush=True)
        out.write(json.dumps(dict(kind='K6 walk from the best built', m=m, n=n, res=res, mult=mult, count=best[0], counted=len(cache), seed=seed, parts=parts)) + '\n')
        out.flush()
    out.close()


main()
