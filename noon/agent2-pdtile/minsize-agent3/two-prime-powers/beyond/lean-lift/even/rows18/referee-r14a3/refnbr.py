# refnbr.py -- all neighbours of a multiset by one move on one prime-power component (one element, or one pair of
# equal elements together): exact count of every neighbour that still has the 3-split (14,2,2).
# usage: refnbr.py N b1,b2,... SECONDS
import sys, time
import refcnt as rc

n = int(sys.argv[1]); B0 = [int(x) for x in sys.argv[2].split(',')]; secs = float(sys.argv[3])
comps = [p ** a for p, a in rc.factorize(n).items()]


def split_ok(B):
    j0 = rc.split_level(B, 3, 1, rc.v_p(n, 3))
    return j0 is not None and tuple(len(c) for c in rc.classes(B, 3 ** j0)) == (14, 2, 2)


def move(b, q, r):
    """b with its residue modulo q replaced by r"""
    m = n // q
    return (b + m * (((r - b) * pow(m, -1, q)) % q)) % n


t0 = time.time()
base, _ = rc.total_bad(B0, n)
seen = {tuple(sorted(B0))}
hist = {}
best = (base, B0)
done = 0; skipped = 0; cut = False
groups = [[i] for i in range(len(B0))]
pairs = {}
for i, b in enumerate(B0):
    pairs.setdefault(b, []).append(i)
groups += [v for v in pairs.values() if len(v) > 1]
for g in groups:
    for q in comps:
        for r in range(q):
            if time.time() - t0 > secs:
                cut = True
                break
            B = B0[:]
            for i in g:
                B[i] = move(B0[i], q, r)
            key = tuple(sorted(B))
            if key in seen:
                continue
            seen.add(key)
            if not split_ok(B):
                skipped += 1
                continue
            tb, _ = rc.total_bad(B, n)
            done += 1
            hist[tb] = hist.get(tb, 0) + 1
            if tb > best[0]:
                best = (tb, B)
print('refnbr: Z_%d %s has %d bad signings; neighbours by one move on one component (single elements and pairs of equal elements): %d counted, %d left the 3-split (14,2,2) and were not counted, stopped by the clock: %s, %.0f seconds' % (n, B0, base, done, skipped, cut, time.time() - t0))
print('largest values among the neighbours (value: number):', sorted(hist.items(), reverse=True)[:8])
print('best:', best)
