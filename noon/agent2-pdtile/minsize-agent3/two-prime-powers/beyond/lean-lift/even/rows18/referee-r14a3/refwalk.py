# refwalk.py -- a walk over the multisets with the largest count known: from a start, every neighbour by one move on
# one prime-power component (one element, or two equal elements together) that keeps the 3-split (14,2,2) is counted
# exactly; neighbours with the same count are put in a queue and treated in the same way; a neighbour with MORE is printed.
# usage: refwalk.py N b1,b2,... SECONDS SEED
import sys, time, random
import refcnt as rc

n = int(sys.argv[1]); B0 = [int(x) for x in sys.argv[2].split(',')]; secs = float(sys.argv[3]); rng = random.Random(int(sys.argv[4]))
comps = [p ** a for p, a in rc.factorize(n).items()]


def split_ok(B):
    j0 = rc.split_level(B, 3, 1, rc.v_p(n, 3))
    return j0 is not None and tuple(len(c) for c in rc.classes(B, 3 ** j0)) == (14, 2, 2)


def move(b, q, r):
    m = n // q
    return (b + m * (((r - b) * pow(m, -1, q)) % q)) % n


t0 = time.time()
top, _ = rc.total_bad(B0, n)
seen = {tuple(sorted(B0))}
queue = [B0]
counted = 0; expanded = 0; more = []; hist = {}
while queue and time.time() - t0 < secs:
    Bc = queue.pop(rng.randrange(len(queue)))
    expanded += 1
    groups = [[i] for i in range(len(Bc))]
    pairs = {}
    for i, b in enumerate(Bc):
        pairs.setdefault(b, []).append(i)
    groups += [v for v in pairs.values() if len(v) > 1]
    for g in groups:
        for q in comps:
            for r in range(q):
                if time.time() - t0 > secs:
                    break
                B = Bc[:]
                for i in g:
                    B[i] = move(Bc[i], q, r)
                key = tuple(sorted(B))
                if key in seen:
                    continue
                seen.add(key)
                if not split_ok(B):
                    continue
                tb, _ = rc.total_bad(B, n)
                counted += 1
                hist[tb] = hist.get(tb, 0) + 1
                if tb > top:
                    more.append((tb, B))
                elif tb == top:
                    queue.append(B)
print('refwalk: Z_%d from %s (%d bad signings): %d multisets with that count taken from the queue (the last one perhaps cut by the clock), %d left in the queue, %d different neighbours with the 3-split (14,2,2) counted, %.0f seconds' % (n, B0, top, expanded, len(queue), counted, time.time() - t0))
print('neighbours with MORE than %d: %d %s' % (top, len(more), more[:5]))
print('largest values (value: number):', sorted(hist.items(), reverse=True)[:8])
