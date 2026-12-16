"""agent3, 15 Dec 2026.  HOME ONLY.  Arrangements for long_box_test.py that are no tilings: cells taken in a random
order, each kept if it is three or more steps from all kept before (so each arrangement is full: no cell can be
added); and the same begun from a tiling's cells in one half of the box.
usage: make_random_arrs.py N0 N1 N2 COUNT SEED OUT.json"""
import sys, json, itertools, random
N = [int(v) for v in sys.argv[1:4]]; count, seed = int(sys.argv[4]), int(sys.argv[5]); rng = random.Random(seed); cells = list(itertools.product(*[range(n) for n in N])); out = []
def fill(start):
    taken = set(start); order = cells[:]; rng.shuffle(order)
    for c in order:
        if all((c[0] + dx, c[1] + dy, c[2] + dz) not in taken for dx in range(-2, 3) for dy in range(-2 + abs(dx), 3 - abs(dx)) for dz in range(-2 + abs(dx) + abs(dy), 3 - abs(dx) - abs(dy))): taken.add(c)
    return sorted(taken)
for k in range(count):
    if k % 2 == 0: out.append([list(c) for c in fill([])])
    else:
        s = rng.randrange(7); half = [c for c in cells if c[0] < N[0] // 2 and (c[0] + 2 * c[1] + 3 * c[2] - s) % 7 == 0]; out.append([list(c) for c in fill(half)])
json.dump(out, open(sys.argv[6], 'w')); print('written %s: %d arrangements of %s centres' % (sys.argv[6], len(out), sorted(len(a) for a in out)))
