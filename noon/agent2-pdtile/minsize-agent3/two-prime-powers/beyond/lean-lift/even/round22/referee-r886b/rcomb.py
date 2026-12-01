# Referee: Lemma S886 (c) as a statement about residues modulo powers of 5 only (no counting): random triples
# X (8), X' (8), Y (6) of residues modulo 625, laid by patterns on up to four levels; "special", "large", "one full
# group", "live" straight from the definitions.  usage: rcomb.py SAMPLES SEED
import sys, random
import rlib

N = 625
def special(A, ypos):
    g = rlib.one_full_group(A, N, 5)
    if g is None:
        return None
    i, c = g
    if sorted(len(v) for v in c.values()) != [2, 2, 2, 2, 6]:
        return None
    big = [v for v in c.values() if len(v) == 6][0]
    return i if sorted(big) == ypos else None

def lst(A):
    g = rlib.one_full_group(A, N, 5)
    if g is None:
        return None, None
    return g[0], tuple(sorted((len(v) for v in g[1].values()), reverse=True))

def lay(sizes, rng, depth_prefix, prefix):
    """elements: common prefix digits (levels 1..depth_prefix), then the classes of 'sizes' at the next level,
    then digits that are constant on each class or random"""
    out = []
    digs = list(range(5))
    rng.shuffle(digs)
    for s, d in zip(sizes, digs):
        tail_const = rng.random() < 0.6
        tail = [rng.randrange(5) for _ in range(4)]
        for _ in range(s):
            ds = list(prefix[:depth_prefix]) + [d] + (tail if tail_const else [rng.randrange(5) for _ in range(4)])
            ds = ds[:4]
            out.append(sum(ds[k] * 5 ** k for k in range(4)))
    return out

if __name__ == "__main__":
    samples, seed = int(sys.argv[1]), int(sys.argv[2])
    rng = random.Random(seed)
    cnt = {"samples": 0}
    def bump(k):
        cnt[k] = cnt.get(k, 0) + 1
    pats8 = [(2, 2, 2, 2), (8,), (4, 4), (2, 2, 2, 2), (6, 2), (2, 2, 2, 2), (8,), (4, 2, 2), (2, 2, 4), (1, 1, 2, 2, 2)]
    pats6 = [(6,), (6,), (6,), (2, 2, 2), (4, 2), (3, 3), (6,)]
    for _ in range(samples):
        prefix = [rng.randrange(5) for _ in range(4)]
        pool = [prefix, [prefix[0]] + [rng.randrange(5) for _ in range(3)], [rng.randrange(5) for _ in range(4)],
                prefix[:2] + [rng.randrange(5), rng.randrange(5)]]
        X = lay(rng.choice(pats8), rng, rng.choice([0, 0, 1, 1, 2]), rng.choice(pool))
        Xp = lay(rng.choice(pats8), rng, rng.choice([0, 0, 1, 1, 2, 3]), rng.choice(pool))
        Y = lay(rng.choice(pats6), rng, rng.choice([0, 1, 1, 2, 2, 3]), rng.choice(pool))
        if len(X) != 8 or len(Xp) != 8 or len(Y) != 6:
            continue
        cnt["samples"] += 1
        A1, A2, A3, B = X + Xp, X + Y, Xp + Y, X + Xp + Y
        s2 = special(A2, list(range(8, 14)))
        s3 = special(A3, list(range(8, 14)))
        iB, LB = lst(B)
        i1, L1 = lst(A1)
        large = L1 in ((4, 4, 4, 2, 2), (6, 4, 2, 2, 2), (8, 2, 2, 2, 2))
        if s2:
            bump("A_2 special at level %d" % s2)
        if s3:
            bump("A_3 special at level %d" % s3)
        if s2 and s3:
            c1 = (LB == (14, 2, 2, 2, 2) and large and L1 == (8, 2, 2, 2, 2))
            c2 = (LB == (6, 4, 4, 4, 4) and not rlib.live_levels(A1, N, 5))
            if c2:
                g = rlib.one_full_group(B, N, 5)[1]
                big = [v for v in g.values() if len(v) == 6][0]
                c2 = sorted(big) == list(range(16, 22))
            assert c1 or c2, ("(c) fails", X, Xp, Y)
            assert not (c1 and c2)
            bump("both special, levels %d and %d: %s" % (s2, s3, "(14,2,2,2,2), A_1 large" if c1 else "(6,4,4,4,4), A_1 not live"))
            if c1:
                assert s2 != s3 and iB == min(s2, s3)
            else:
                assert s2 == s3 == iB
        if LB == (6, 4, 4, 4, 4) and (s2 or s3):
            assert s2 and s3, ("(c), last sentence fails", X, Xp, Y)
            bump("B (6,4,4,4,4) with a special union (then both)")
        if LB == (6, 4, 4, 4, 4):
            bump("B (6,4,4,4,4)")
        if LB == (14, 2, 2, 2, 2):
            bump("B (14,2,2,2,2)")
            if (s2 is None) != (s3 is None):
                bump("B (14,2,2,2,2) with exactly one special union")
    for k in sorted(cnt):
        print("  ", k, cnt[k])
