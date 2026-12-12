# looks.py : two questions put to a census table (census.tsv), each with what chance alone would give.
#
#   neighbours : how many pairs of bars with more than one winning bite are neighbours (one side the same, the other
#                differing by one), against a shuffle that keeps, for every number of rows, how many such bars there
#                are and puts them on bars of that many rows at random.
#   tight      : how many bars with more than one winning bite have their bites in rows at most two apart (each bite
#                and the next), against rows drawn at random from 2..a without repeats.
#
# usage: looks.py CENSUS.tsv REGIONS [SHUFFLES SEED]     REGIONS e.g. "old" or "old,new" or "new"
import sys, random
from itertools import combinations

def read(path, regions):
    bars = {}
    for k, line in enumerate(open(path)):
        if k == 0:
            continue
        a, b, reg, copies, cnt, where = line.rstrip('\n').split('\t')
        if reg in regions:
            bars[(int(a), int(b))] = [tuple(map(int, x.split(','))) for x in where.split()]
    return bars

def canon(a, b):
    return (a, b) if a <= b else (b, a)

def neighbour_pairs(multi):
    s = set(multi)
    pairs = set()
    for (a, b) in s:
        for other in (canon(a, b + 1), canon(a, b - 1), canon(a + 1, b), canon(a - 1, b)):
            if other in s and other != (a, b):
                pairs.add(frozenset(((a, b), other)))
    return pairs

def neighbours(bars, shuffles, seed):
    multi = [k for k, v in bars.items() if len(v) > 1]
    found = neighbour_pairs(multi)
    by_rows = {}
    for (a, b) in bars:
        by_rows.setdefault(a, []).append((a, b))
    for a in by_rows:
        by_rows[a].sort()
    count = {}
    for (a, b) in multi:
        count[a] = count.get(a, 0) + 1
    rng = random.Random(seed)
    sims = []
    for _ in range(shuffles):
        placed = []
        for a in sorted(count):
            placed.extend(rng.sample(by_rows[a], count[a]))
        sims.append(len(neighbour_pairs(placed)))
    sims.sort()
    mean = sum(sims) / len(sims)
    p95 = sims[int(0.95 * len(sims))]
    as_many = sum(1 for x in sims if x >= len(found)) / len(sims)
    return found, mean, p95, as_many

def is_tight(cells):
    rows = sorted(i for i, j in cells)
    return all(rows[k + 1] - rows[k] <= 2 for k in range(len(rows) - 1))

def tight_chance(a, k):
    # the chance that k rows drawn from 2..a without repeats lie each at most two from the next
    rows = range(2, a + 1)
    combos = list(combinations(rows, k))
    return sum(1 for c in combos if all(c[q + 1] - c[q] <= 2 for q in range(k - 1))) / len(combos)

def tight(bars):
    multi = sorted(k for k, v in bars.items() if len(v) > 1)
    n_tight = sum(1 for k in multi if is_tight(bars[k]))
    expect = sum(tight_chance(k[0], len(bars[k])) for k in multi)
    return n_tight, len(multi), expect

if __name__ == '__main__':
    path, regions = sys.argv[1], set(sys.argv[2].split(','))
    shuffles = int(sys.argv[3]) if len(sys.argv) > 3 else 20000
    seed = int(sys.argv[4]) if len(sys.argv) > 4 else 1
    bars = read(path, regions)
    multi = sorted(k for k, v in bars.items() if len(v) > 1)
    print('regions %s: %d bars, %d with more than one winning bite' % (','.join(sorted(regions)), len(bars), len(multi)))
    found, mean, p95, as_many = neighbours(bars, shuffles, seed)
    print('neighbour pairs: %d  (%s)' % (len(found), '; '.join(sorted('%dx%d~%dx%d' % tuple(x for bar in sorted(p) for x in bar) for p in found))))
    print('  shuffled %d times (seed %d): mean %.3f, 95th percentile %d, share of shuffles with as many or more %.4f' % (shuffles, seed, mean, p95, as_many))
    n_tight, n_multi, expect = tight(bars)
    print('tight (bites in rows at most two apart): %d of %d; rows drawn at random would give %.2f on average' % (n_tight, n_multi, expect))
