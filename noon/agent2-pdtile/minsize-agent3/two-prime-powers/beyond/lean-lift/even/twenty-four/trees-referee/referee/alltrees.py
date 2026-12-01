# Referee's own enumeration of ALL trees of classes with a given number of levels, and for each the exact number of
# signings that are outside "sum 0" and bad at some power of 3, from the criterion alone:
#   a signing is bad at a level exactly if every class one level above has three equal sub-sums (an empty subclass has sum 0).
# A class of x elements with h levels below it is described by a table  (sum, set of levels at which every class inside it
# has three equal sub-sums) -> number of its signings.  Levels are numbered from the bottom (bit h-1 is the class's own parting).
# Two subtrees with the same table can be exchanged in any larger tree without changing any count, so each table is kept once.
# A class may part into one, two or three subclasses of any sizes ("one" = it waits a level).
# usage: alltrees.py H m1 m2 ...      (H levels in all; every tree with at most H levels is covered, by waiting)
import sys, math, time

def wait_table(x, h):
    """a class of x elements that never parts in the h levels below it"""
    full = (1 << h) - 1
    t = {}
    for k in range(x + 1):
        s = 2 * k - x
        key = (s, full if s == 0 else 0)
        t[key] = t.get(key, 0) + math.comb(x, k)
    return t

def pair_stage(T1, T2):
    G = {}
    for (s1, m1), c1 in T1.items():
        for (s2, m2), c2 in T2.items():
            key = (s1 if s1 == s2 else None, s1 + s2, m1 & m2)
            G[key] = G.get(key, 0) + c1 * c2
    return G

def third_stage(G, T3, topbit):
    F = {}
    for (eq, s12, m12), c in G.items():
        for (s3, m3), c3 in T3.items():
            mask = (m12 & m3) | (topbit if eq == s3 else 0)
            key = (s12 + s3, mask)
            F[key] = F.get(key, 0) + c * c3
    return F

def root_value(G, T3):
    v = 0
    for (eq, s12, m12), c in G.items():
        for (s3, m3), c3 in T3.items():
            if s12 + s3 != 0 and ((m12 & m3) or eq == s3):
                v += c * c3
    return v

def splits(x):
    """(a, b, c), a >= b >= c >= 0, a + b + c = x, a >= 1"""
    for c in range(0, x // 3 + 1):
        for b in range(c, (x - c) // 2 + 1):
            a = x - b - c
            if a >= b and a >= 1:
                yield (a, b, c)

_gen = {}
def gen(x, h):
    """list of (table, flags): every distinct table of a class of x elements with h levels below;
    flags: 1 = some tree with this table has only classes of even size, 2 = some tree with it has a class of odd size"""
    key = (x, h)
    if key in _gen: return _gen[key]
    if x == 0:
        res = [({(0, (1 << h) - 1): 1}, 1)]
    elif h == 0:
        res = [(wait_table(x, 0), 1 if x % 2 == 0 else 2)]
    else:
        out = {}
        topbit = 1 << (h - 1)
        for (a, b, c) in splits(x):
            A = gen(a, h - 1); B = gen(b, h - 1); Cc = gen(c, h - 1)
            oddsplit = (a % 2 or b % 2 or c % 2)
            for i, (T1, f1) in enumerate(A):
                for j, (T2, f2) in enumerate(B):
                    if a == b and j < i: continue
                    G = pair_stage(T1, T2)
                    for k, (T3, f3) in enumerate(Cc):
                        if b == c and k < j: continue
                        F = third_stage(G, T3, topbit)
                        if oddsplit:
                            fl = 2
                        else:
                            fl = (1 if (f1 & f2 & f3 & 1) else 0) | (2 if ((f1 | f2 | f3) & 2) else 0)
                        fk = frozenset(F.items())
                        if fk in out:
                            out[fk][1] |= fl
                        else:
                            out[fk] = [F, fl]
        res = [(F, fl) for F, fl in out.values()]
    _gen[key] = res
    return res

def root_max(m, h):
    """largest count outside sum 0 over all trees of m elements with h levels: (all, trees with only even classes,
    trees with a class of odd size, trees whose first parting is into parts not all even, number of triples tried)"""
    best = [0, 0, 0, 0]; n = 0
    for (a, b, c) in splits(m):
        A = gen(a, h - 1); B = gen(b, h - 1); Cc = gen(c, h - 1)
        oddsplit = (a % 2 or b % 2 or c % 2)
        for i, (T1, f1) in enumerate(A):
            for j, (T2, f2) in enumerate(B):
                if a == b and j < i: continue
                G = pair_stage(T1, T2)
                for k, (T3, f3) in enumerate(Cc):
                    if b == c and k < j: continue
                    v = root_value(G, T3); n += 1
                    if oddsplit:
                        fl = 2
                    else:
                        fl = (1 if (f1 & f2 & f3 & 1) else 0) | (2 if ((f1 | f2 | f3) & 2) else 0)
                    if v > best[0]: best[0] = v
                    if (fl & 1) and v > best[1]: best[1] = v
                    if (fl & 2) and v > best[2]: best[2] = v
                    if oddsplit and v > best[3]: best[3] = v
    return best, n

def table_of_tree(tree, h):
    """the table of one explicit tree: an int (a class that is a leaf, h must be 0) or a tuple of subtrees"""
    if h == 0:
        return wait_table(tree, 0)
    subs = list(tree) + [None] * (3 - len(tree))
    tabs = [table_of_tree(s, h - 1) if s is not None else {(0, (1 << (h - 1)) - 1): 1} for s in subs]
    return third_stage(pair_stage(tabs[0], tabs[1]), tabs[2], 1 << (h - 1))

def value_of_table(F):
    return sum(c for (s, mask), c in F.items() if s != 0 and mask != 0)

if __name__ == "__main__":
    H = int(sys.argv[1])
    D = {}
    for line in open("own_numbers-40.out"):
        if line.startswith("DNUM"):
            D[int(line.split("m=")[1].split(":")[0])] = int(line.split("even parts, two or three ")[1].split(";")[0])
    for m in [int(t) for t in sys.argv[2:]]:
        t0 = time.time()
        best, n = root_max(m, H)
        d = D[m]
        verdict = "equal" if best[0] == d else ("MORE THAN D" if best[0] > d else "less")
        print(f"OWNALLTREES m={m} levels<={H}: triples of subtree tables tried at the top {n}; largest count outside sum 0 over all trees {best[0]}; D(m)={d}: {verdict}; "
              f"over trees with only even classes {best[1]}; over trees with a class of odd size {best[2]}; over trees whose first parting is into parts not all even {best[3]}; "
              f"distinct tables kept below the top: {sum(len(v) for v in _gen.values())}; seconds {time.time() - t0:.0f}", flush=True)
