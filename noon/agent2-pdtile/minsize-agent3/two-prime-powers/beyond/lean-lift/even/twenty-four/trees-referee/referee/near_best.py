# Referee: trees NEAR the best one-at-a-time tree, for the larger sizes (up to forty), counted exactly by tables
# (alltrees.py, held against true counts over signings by brute_trees.py).
# The best one-at-a-time tree of m elements (my own search) is taken; its partings are put on levels at random so that
# several classes part at one level (a parting comes after its parent's); then, with some chance, the tree is disturbed:
# one element is moved between two sister classes (odd classes arise), or a class that stays whole gets a parting into
# random parts at a random later level.  The count outside "sum 0" bad at some level is compared with D(m).
# usage: near_best.py SEED SECONDS m1 m2 ...
import sys, random, time, math
from functools import lru_cache
from alltrees import table_of_tree, value_of_table
sys.setrecursionlimit(100000)
def c0(s): return math.comb(s, s // 2) if s % 2 == 0 else 0
def ee(a, b, c):
    t = 0
    for u in range(-min(a, b, c), min(a, b, c) + 1):
        if u == 0 or (a - u) % 2 or (b - u) % 2 or (c - u) % 2: continue
        t += math.comb(a, (a + u) // 2) * math.comb(b, (b + u) // 2) * math.comb(c, (c + u) // 2)
    return t
def even_splits(x):
    for a in range(x - 2, 0, -2):
        for b in range(min(a, x - a), -1, -2):
            c = x - a - b
            if c > b or c < 0 or b == 0: continue
            yield (a, b, c)
@lru_cache(maxsize=None)
def val(state):
    best = (0, None)
    prev = None
    for i, x in enumerate(state):
        if x == prev or x < 2: continue
        prev = x
        rest = state[:i] + state[i + 1:]
        p = 1
        for s in rest: p *= c0(s)
        for sp in even_splits(x):
            new = tuple(sorted(rest + tuple(t for t in sp if t)))
            v = ee(*sp) * p + val(new)[0]
            if v > best[0]: best = (v, (x, sp, new))
    return best
def best_path(m):
    out = []; state = (m,)
    while True:
        v, step = val(state)
        if step is None: return out
        out.append((step[0], step[1])); state = step[2]

def build(node, depth, H):
    # node = [size, level at which it parts or None, children]
    if depth == H: return node[0]
    if node[1] == depth + 1:
        return tuple(build(ch, depth + 1, H) for ch in node[2] if ch[0] > 0)
    return (build(node, depth + 1, H),)

def make(m, rng):
    path = best_path(m)
    root = [m, None, []]
    whole = [(root, 0)]          # classes not yet parted, with the level of their parent's parting
    top = 0
    for (x, sp) in path:
        cands = [t for t in whole if t[0][0] == x]
        node, plev = rng.choice(cands)
        whole.remove((node, plev))
        mode = rng.random()
        if mode < 0.5:
            lev = rng.randint(plev + 1, max(plev + 1, top))      # share a level that is in use
        else:
            lev = rng.randint(plev + 1, top + 1)
        top = max(top, lev)
        node[1] = lev; node[2] = [[t, None, []] for t in sp if t]
        for ch in node[2]: whole.append((ch, lev))
    kinds = []
    # disturbances
    r = rng.random()
    if r < 0.6:
        n = rng.choice([1, 1, 2, 3])
        for _ in range(n):
            k = rng.random()
            if k < 0.5:
                # move one element between two sisters
                stack = [root]; parents = []
                while stack:
                    nd = stack.pop()
                    if len(nd[2]) >= 2: parents.append(nd)
                    stack += nd[2]
                if parents:
                    nd = rng.choice(parents)
                    i, j = rng.sample(range(len(nd[2])), 2)
                    def shift(node, d):
                        node[0] += d
                        if node[2]:
                            if d < 0:
                                c = [ch for ch in node[2] if ch[0] > 0]
                                shift(rng.choice(c), d)
                            else:
                                shift(rng.choice(node[2]), d)
                    if nd[2][i][0] >= 1:
                        shift(nd[2][i], -1); shift(nd[2][j], +1); kinds.append("moved")
            else:
                cands = [t for t in whole if t[0][0] >= 2 and t[0][1] is None]
                if cands:
                    node, plev = rng.choice(cands)
                    x = node[0]
                    a = rng.randrange(0, x + 1); b = rng.randrange(0, x - a + 1)
                    sp = [t for t in (a, b, x - a - b) if t]
                    if len(sp) >= 2:
                        lev = rng.randint(plev + 1, top + 1); top = max(top, lev)
                        node[1] = lev; node[2] = [[t, None, []] for t in sp]
                        whole.remove((node, plev))
                        for ch in node[2]: whole.append((ch, lev))
                        kinds.append("parted")
    return build(root, 0, top), top, kinds

def facts(tree, h):
    """(some level with two or more classes parting, some class of odd size)"""
    per = {}; odd = [False]
    def size(t, d):
        if isinstance(t, int): s = t
        else:
            s = sum(size(ch, d + 1) for ch in t)
            if len(t) > 1: per[d] = per.get(d, 0) + 1
        if s % 2: odd[0] = True
        return s
    size(tree, 0)
    return any(v >= 2 for v in per.values()), odd[0]

if __name__ == "__main__":
    rng = random.Random(int(sys.argv[1])); secs = float(sys.argv[2]); ms = [int(t) for t in sys.argv[3:]]
    t0 = time.time()
    n = more = equal = two = odd = 0; share = {m: 0.0 for m in ms}; cnt = {m: 0 for m in ms}; plain_ok = {m: None for m in ms}
    for m in ms:
        d = val((m,))[0]
        # the undisturbed tree, one parting a level, must give exactly D(m)
        path = best_path(m)
        root = [m, None, []]; whole = [root]; lev = 0
        for (x, sp) in path:
            node = next(t for t in whole if t[0] == x); whole.remove(node); lev += 1
            node[1] = lev; node[2] = [[t, None, []] for t in sp if t]; whole += node[2]
        v = value_of_table(table_of_tree(build(root, 0, lev), lev))
        plain_ok[m] = (v == d)
        print(f"NEARBEST m={m}: the best one-at-a-time tree ({len(path)} partings, one a level), counted by table: {v}; D(m) = {d}; equal: {v == d}", flush=True)
    while time.time() - t0 < secs:
        m = rng.choice(ms)
        tree, h, kinds = make(m, rng)
        v = value_of_table(table_of_tree(tree, h))
        d = val((m,))[0]
        f2, fo = facts(tree, h)
        n += 1; cnt[m] += 1; two += f2; odd += fo
        if v > d:
            more += 1; print("MORE THAN D", m, h, v, d, tree, flush=True)
        if v == d: equal += 1
        if (f2 or fo) and v / d > share[m]: share[m] = v / d
    print(f"NEARBEST seed {sys.argv[1]}: trees {n} (by size: {cnt}); with two or more classes parting at some level {two}; with a class of odd size {odd}; "
          f"more than D(m): {more}; equal to D(m): {equal}; largest share of D(m) among the trees with classes parting together or odd classes, by size: "
          + ", ".join(f"{m}: {share[m]:.5f}" for m in ms))
